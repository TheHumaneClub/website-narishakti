"""Convert the WordPress export to Markdown and data files for Hugo.

Usage:  python3 scripts/convert.py EXPORT.xml [OUTPUT_ROOT]

Needs pandoc, and reports/image-map.csv from scripts/media.py.
The output folders (posts, pages, events, products) are rebuilt on every run.
"""
import csv
import html
import json
import re
import shutil
import subprocess
import sys
import unicodedata
import urllib.parse
import xml.etree.ElementTree as ET
from collections import defaultdict
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

NS = {
    "wp": "http://wordpress.org/export/1.2/",
    "c": "http://purl.org/rss/1.0/modules/content/",
    "e": "http://wordpress.org/export/1.2/excerpt/",
    "dc": "http://purl.org/dc/elements/1.1/",
}
SITE = "https://narishakti.in"
UPLOADS = "/wp-content/uploads/sites/9/"
FOLDERS = {"post": "posts", "page": "pages", "wp_block": "posts", "event": "events", "product": "products"}
# Login, commerce and search pages are not carried over.
REMOVED = {"/login/", "/checkout/", "/confirmation/", "/orders/", "/payment-history/",
           "/billing-and-plans/", "/pricing/", "/wish-list/", "/search/", "/contact-us/"}
EMAIL = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")
BLOCK = re.compile(r"<!--\s*(/)?wp:([a-z][\w/-]*)\s*(\{(?:(?!-->).)*?\})?\s*(/)?-->", re.S)


def text(node, tag):
    return node.findtext(tag, "", NS) or ""


def meta(item):
    return {text(m, "wp:meta_key"): text(m, "wp:meta_value") for m in item.findall("wp:postmeta", NS)}


def nfc(value):
    return unicodedata.normalize("NFC", value)


def attr(value):
    """Quote a value for a Hugo shortcode parameter."""
    value = re.sub(r"[ \t\r\n]+", " ", html.unescape(str(value))).strip()  # keep special spaces in filenames
    return '"' + value.replace("\\", "\\\\").replace('"', '\\"') + '"'


def short(name, /, close=False, **params):
    inner = "".join(f" {k}={attr(v)}" for k, v in params.items() if v not in (None, ""))
    return "{{< " + ("/" if close else "") + name + inner + " >}}"


def php(value):
    """Read a PHP-serialised value; return None if it cannot be read."""
    data = value.encode()

    def read(at):
        kind = data[at:at + 1]
        if kind == b"N":
            return None, at + 2
        end = data.index(b":" if kind in (b"s", b"a") else b";", at + 2)
        if kind in (b"i", b"b", b"d"):
            return float(data[at + 2:end]) if kind == b"d" else int(data[at + 2:end]), end + 1
        if kind == b"s":
            length, start = int(data[at + 2:end]), end + 2
            return data[start:start + length].decode(errors="replace"), start + length + 2
        if kind == b"a":
            count, at, result = int(data[at + 2:end]), end + 2, {}
            for _ in range(count):
                key, at = read(at)
                result[key], at = read(at)
            return result, at + 1
        raise ValueError(kind)

    try:
        return read(0)[0]
    except (ValueError, IndexError):
        return None


# The theme's named colours, read from the live site.
PALETTE = {"primary-main": "#5b197b", "primary-dark": "#5b197b", "primary-faded": "#f0eef6", "secondary-main": "#ddcaed",
           "primary-pastel": "#b96eb2",
           "brightness-7": "#121212", "brightness-46": "#767676", "brightness-86": "#dbdbdb", "brightness-93": "#ededed",
           "brightness-97": "#f6f6f6", "brightness-100": "#ffffff"}


def colour(attrs, kind="background"):
    """A block's background or text colour as #rrggbb, or "" if it has none."""
    named = attrs.get("backgroundColor" if kind == "background" else "textColor", "")
    value = PALETTE.get(named) or ((attrs.get("style") or {}).get("color") or {}).get(kind, "")
    return value if re.fullmatch(r"#[0-9a-fA-F]{6}", value) else ""


def is_dark(value):
    return bool(value) and sum(int(value[i:i + 2], 16) * w for i, w in ((1, .299), (3, .587), (5, .114))) < 110


# ---------------------------------------------------------------- source data

class Site:
    def __init__(self, xml, root):
        channel = ET.parse(xml).getroot().find("channel")
        self.channel = channel
        self.items = channel.findall("item")
        self.by_id = {text(i, "wp:post_id"): i for i in self.items}
        self.terms = {text(t, "wp:term_id"): text(t, "wp:category_nicename")
                      for t in channel.findall("wp:category", NS)}
        self.tags = {text(t, "wp:term_id"): text(t, "wp:tag_slug") for t in channel.findall("wp:tag", NS)}
        self.authors = {}
        for a in channel.findall("wp:author", NS):
            login, name = text(a, "wp:author_login"), text(a, "wp:author_display_name")
            slug = re.sub(r"[^a-z0-9]+", "-", EMAIL.sub("", name or login).split("@")[0].lower()).strip("-")
            self.authors[login] = {"slug": slug or "author", "name": EMAIL.sub("", name).strip() or slug}
        self.published = [i for i in self.items
                          if text(i, "wp:status") == "publish" and text(i, "wp:post_type") in FOLDERS]
        self.images = {}
        with open(root / "reports" / "image-map.csv", newline="") as handle:
            for row in csv.DictReader(handle):
                self.images[self.key(row["old"])] = "/" + row["new"]
                self.images.setdefault("exact:" + nfc(row["old"]).lower(), "/" + row["new"])
        self.reports = defaultdict(set)
        self.external = json.loads((Path(__file__).parent / "external-images.json").read_text())
        # Captured from narishakti.in on 8 Dec 2026: what the theme shows that the export does not say.
        self.live_pages = json.loads((Path(__file__).parent / "live-pages.json").read_text())
        self.live_nav = json.loads((Path(__file__).parent / "live-nav.json").read_text())

    def list_page(self, playlist):
        """Address of the page that shows a playlist in full, if there is one."""
        marker = re.compile(r'wp:humane-blocks/automated [^>]*"playlist_id":"?%s\b' % playlist)
        for item in self.published:
            if text(item, "wp:post_type") == "page" and marker.search(text(item, "c:encoded")):
                return self.url(text(item, "link"))
        return ""

    @staticmethod
    def key(path):
        path = nfc(urllib.parse.unquote(path)).lower()
        path = re.sub(r"-\d+x\d+(?=\.\w+$)", "", path)
        path = re.sub(r"-(scaled|rotated)(?=\.\w+$)", "", path)
        return re.sub(r"-e\d{10,}(?=\.\w+$)", "", path)

    def url(self, link, where=""):
        """Rewrite one link or image address."""
        link = html.unescape(link.strip())
        match = re.match(r"(?:https?://(?:www\.)?narishakti\.in)?" + UPLOADS + r"([^?#]+)", link)
        if match:
            old = match[1]
            if re.search(r"\.(jpe?g|jfif|png|gif|webp)$", old, re.I):
                new = self.images.get("exact:" + nfc(urllib.parse.unquote(old)).lower()) or self.images.get(self.key(old))
                if new:
                    return new
                self.reports["missing-images"].add((where, link))
            return UPLOADS + old
        if link in self.external:  # copied into media/ from another site
            return self.external[link]
        if link not in GONE_IMAGES and re.match(r"https?://(?:[\w-]+\.)?humane\.club/wp-content/", link):
            self.reports["external-images"].add((where, link))
        path = re.sub(r"^https?://(www\.)?narishakti\.in(?=/|$)", "", link) or "/"
        return self.forward(path) if path.startswith("/") else path

    def forward(self, path):
        """Resolve addresses that WordPress forwards, which a static site cannot."""
        moved = {"/computational-thinking-for-pre-teens/": "/books/computational-thinking-for-pre-teens/",
                 "/live/outdoors/about/": "/parenting/outdoor-activities/"}
        path = moved.get(path, path)
        path = re.sub(r"^/responsible/", "/civic-participation/", path)
        path = re.sub(r"^/note/([^/?#]+)/?", r"/evergreen-notes/\1/", path)
        path = re.sub(r"^(/civic-participation/fempanel/join-us)$", r"\1/", path)
        by_number = re.match(r"^/(?:evergreen-notes/|\?p=)(\d+)/?$", path)
        item = self.by_id.get(by_number[1]) if by_number else None
        if item is not None and text(item, "wp:status") == "publish":
            return re.sub(r"^https?://(www\.)?narishakti\.in", "", text(item, "link"))
        return path

    def path_of(self, post_id):
        item = self.by_id.get(str(post_id))
        if item is None:
            return ""
        return self.url(text(item, "link"))


# ---------------------------------------------------------------- blocks

def parse(content):
    """Split Gutenberg markup into a tree of (name, attrs, children) and HTML strings."""
    top = ("root", {}, [])
    stack, at = [top], 0
    for match in BLOCK.finditer(content):
        stack[-1][2].append(content[at:match.start()])
        at = match.end()
        closing, name, raw, selfclosing = match.groups()
        if closing:
            if len(stack) > 1:
                stack.pop()
            continue
        try:
            attrs = json.loads(raw) if raw else {}
        except ValueError:
            attrs = {}
        node = (name, attrs, [])
        stack[-1][2].append(node)
        if not selfclosing:
            stack.append(node)
    stack[-1][2].append(content[at:])
    return top[2]


class Document:
    """Turns one item's blocks into HTML with placeholders, then into Markdown."""

    def __init__(self, site, item):
        self.site, self.item = site, item
        self.where = site.url(text(item, "link")) if text(item, "link").startswith(SITE) else text(item, "link")
        self.keep, self.extra, self.align = [], {}, ""

    def hold(self, value):
        self.keep.append(value)
        return f"KEEP{len(self.keep) - 1}END"

    def line(self, value):
        return f"<p>{self.hold(value)}</p>"

    def wrap(self, name, inner, /, **params):
        # {{% %}} makes Hugo read the Markdown between the tags; {{< >}} would print it as it is.
        opening = "{{%" + short(name, **params)[3:-3] + "%}}"
        return self.line(opening) + inner + self.line("{{% /" + name + " %}}")

    def note(self, report, detail):
        self.site.reports[report].add((self.where, detail))

    def add(self, key, value):
        self.extra.setdefault(key, []).append(value)
        return len(self.extra[key]) - 1

    def children(self, nodes, depth):
        return "".join(n if isinstance(n, str) else self.block(*n, depth=depth) for n in nodes)

    def plain(self, nodes):
        for node in nodes:
            if isinstance(node, str):
                yield re.sub(r"<[^>]+>", " ", node).strip()
            else:
                yield from self.plain(node[2])

    def block(self, name, attrs, nodes, depth):
        inner = lambda: self.children(nodes, depth)
        if attrs.get("show") is False:  # switched off in WordPress, so visitors never saw it
            self.note("hidden-sections", f"{name} {re.sub(r'<[^>]+>|<!--.*?-->|[ \t\r\n]+', ' ', ' '.join(self.plain(nodes)))[:80].strip()}")
            return ""
        if name == "block":
            ref = self.site.by_id.get(str(attrs.get("ref")))
            if ref is None or depth > 5:
                self.note("unhandled", f"missing reusable block {attrs.get('ref')}")
                return ""
            return self.children(parse(text(ref, "c:encoded")), depth + 1)
        if name in ("spacer", "humane-blocks/preview"):
            return ""
        if name in ("separator", "ub/divider"):
            return "<hr>"
        if name == "embed":
            return self.embed(attrs.get("url", ""))
        if name == "html":
            return self.raw_html(inner())
        if name == "wpzoom-recipe-card/block-recipe-card":
            return self.recipe(attrs)
        if name in ("humane-blocks/automated", "humane-blocks/subcategories"):
            return self.line(short("listing", id=attrs.get("playlist_id"), title=attrs.get("playlist_name"),
                                   kind="subcategories" if name.endswith("subcategories") else "",
                                   layout="list" if self.where in self.site.live_pages["feeds"] else ""))
        if name in ("humane-blocks/carousel", "humane-blocks/topten"):
            if attrs.get("playlist_id"):
                return self.line(short("listing", id=attrs["playlist_id"], title=attrs.get("playlist_name"),
                                       limit=10, more=self.site.list_page(attrs["playlist_id"])))  # carousels stop at ten
            ids = ",".join(str(x) for x in attrs.get("posts_list", []))
            if not ids:
                self.note("unhandled", f"{name} with neither a list nor posts")
            return self.line(short("cards", ids=ids)) if ids else ""
        if name == "humane-blocks/tenthousand":
            self.note("needs-data", f"Ten thousand collection {attrs.get('tenthousand_id')}: {attrs.get('tenthousand_name')}")
            return self.line(short("collection", id=attrs.get("tenthousand_id"), name=attrs.get("tenthousand_name")))
        if name == "humane-blocks/contact":  # forms are not carried over
            return ""
        if name == "humane-blocks/people":
            people = [{"name": p.get("name", ""), "bio": EMAIL.sub("", p.get("bio", "")),
                       "photo": self.site.url(p.get("photo", ""), self.where) if p.get("photo") else "",
                       **{k: p[k] for k in ("designation", "twitter", "linkedin") if p.get(k) and not EMAIL.search(str(p[k]))}}
                      for p in attrs.get("data", [])]
            return self.line(short("people", index=str(self.add("people", people))))
        if name == "cognitively-blocks/testimonial":
            quotes = [{"quote": re.sub(r"<[^>]+>", "", q.get("desc", "")), "name": re.sub(r"<[^>]+>", "", q.get("position") or q.get("name", "")).lstrip("~ "),
                       "image": self.site.url(q["avatarUrl"], self.where) if "wp-content/uploads" in q.get("avatarUrl", "") else ""}
                      for q in attrs.get("items", [])]
            return self.line(short("testimonial", index=str(self.add("testimonials", quotes))))
        if name == "query":
            q = attrs.get("query", {})
            tax = q.get("taxQuery") or {}
            categories = [self.site.terms.get(str(t), str(t)) for t in tax.get("category", [])]
            tags = [self.site.tags.get(str(t), str(t)) for t in tax.get("post_tag", [])]
            rows = any(n == "columns" for n, _, _ in walk(nodes))  # title beside picture, not a grid
            return self.line(short("postlist", layout="list" if rows else "", categories=",".join(categories), tags=",".join(tags),
                                   count=str(q.get("perPage", 10)), offset=str(q.get("offset") or "")))
        if name.startswith(("post-", "query-")):
            return ""
        if name in ("ub/styled-box",):
            return self.wrap("callout", inner(), style=attrs.get("mode"))
        if name == "ub/content-toggle-panel-block":
            return self.wrap("details", inner(), summary=attrs.get("panelTitle"))
        if name == "columns":
            return self.columns(attrs, nodes, depth)
        if name == "super-normal/humane-container" and depth == 0:
            background = attrs.get("background_color", "")
            if re.fullmatch(r"#[0-9a-fA-F]{6}", background) and background.lower() != "#ffffff":  # a full-width band
                return self.wrap("band", inner(), bg=background, dark="true" if is_dark(background) or background.lower() == PALETTE["primary-pastel"] else "")
        if name in ("heading", "paragraph"):
            return self.styled(attrs, inner(), heading=name == "heading")
        if name == "group" and colour(attrs):
            return self.wrap("columns", self.column(attrs, nodes, inner()))
        if name == "media-text":
            return self.wrap("media-text", inner(), position=attrs.get("mediaPosition"))
        if name == "cover":
            image = self.site.url(attrs["url"], self.where) if attrs.get("url") else ""
            body = re.sub(r"<img[^>]*wp-block-cover__image-background[^>]*>", "", inner())
            return self.wrap("cover", body, image=image)
        if name == "gallery":
            return self.wrap("gallery", inner())
        if name == "buttons":
            self.align = (attrs.get("layout") or {}).get("justifyContent", "")
            out = inner()
            self.align = ""
            return out
        if name == "button":
            background, words = colour(attrs), colour(attrs, "text")
            custom = background not in ("", PALETTE["primary-dark"])
            return self.buttons(inner(), bg=background if custom else "", color=words if custom else "",
                                align=self.align if self.align in ("center", "right") else "",
                                style="outline" if "outline" in attrs.get("className", "") else "")
        if name == "code":
            return self.code(inner())
        if name == "table":
            return self.table(inner())
        known = {"paragraph", "heading", "list", "list-item", "image", "column", "group", "buttons", "quote",
                 "pullquote", "video", "file", "ub/content-toggle-block", "ub/styled-box-notification-content",
                 "ub/styled-box-bordered-content", "humane-blocks/container", "super-normal/humane-container"}
        if name not in known:
            self.note("unhandled", f"block {name}")
        return inner()

    def embed(self, url):
        video = re.search(r"(?:youtu\.be/|youtube\.com/(?:watch\?(?:.*&)?v=|embed/|shorts/|live/))([\w-]{11})", url)
        if video:
            start = re.search(r"[?&](?:t|start)=(\d+)", url)
            return self.line(short("youtube", id=video[1], start=start[1] if start else ""))
        tweet = re.search(r"(?:twitter|x)\.com/(\w+)/status/(\d+)", url)
        if tweet:
            return self.line(short("x", user=tweet[1], id=tweet[2]))
        if url.startswith(SITE):
            return self.line(short("postcard", url=self.site.url(url)))
        self.note("unhandled", f"embed {url}")
        return f'<p><a href="{url}">{url}</a></p>'

    def raw_html(self, body):
        gram = re.findall(r'data-instgrm-permalink="https://www\.instagram\.com/(?:p|reel|tv)/([\w-]+)', body)
        if gram:
            return "".join(self.line(short("instagram", id=g)) for g in gram)
        if "datawrapper.dwcdn.net" in body:
            charts = re.findall(r"<iframe\b[^>]*>", body)
            out = []
            for tag in charts:
                found = dict(re.findall(r'([\w-]+)="([^"]*)"', tag))
                ident = re.search(r"dwcdn\.net/(\w+)/(\d+)", found.get("src", ""))
                if ident:
                    out.append(self.line(short("datawrapper", id=ident[1], version=ident[2],
                                               title=found.get("title") or found.get("aria-label"),
                                               height=found.get("height"))))
            return "".join(out)
        if "sib-form" in body or "Brevo Form" in body:
            number = len({v for _, v in self.site.reports["brevo-forms"]}) + 1
            name = f"form-{number}"
            partial = self.site.root / "layouts" / "_partials" / "brevo" / f"{name}.html"
            partial.parent.mkdir(parents=True, exist_ok=True)
            partial.write_text(body.strip() + "\n")
            self.site.reports["brevo-forms"].add((self.where, name))
            return self.line(short("brevo", form=name))
        if "gcse-search" in body:
            return ""
        if "creativecommons.org/licenses/by/4.0" in body and "<img" in body:
            return self.line(short("license", type="by/4.0"))
        if re.search(r"<(script|iframe|form|style)\b", body):
            self.note("unhandled", "custom HTML with script, iframe, form or style")
        return body

    def recipe(self, a):
        flat = lambda v: v if isinstance(v, str) else "".join(x for x in (v or []) if isinstance(x, str))
        clean = lambda v: html.unescape(re.sub(r"<[^>]+>", "", flat(v))).strip()
        rows = lambda key, field, other: [
            {"text": clean(x.get(field) or x.get(other, "")), **({"group": True} if x.get("isGroup") else {})}
            for x in a.get(key, [])]
        image = (a.get("image") or {}).get("url")
        recipe = {
            "title": clean(a.get("recipeTitle", "")),
            "summary": clean(a.get("summary", "")),
            "image": self.site.url(image, self.where) if image else "",
            "course": a.get("course", []),
            "cuisine": a.get("cuisine", []),
            "details": [{"label": d.get("label"), "value": clean(str(d.get("value", ""))), "unit": d.get("unit", "")}
                        for d in a.get("details", []) if d.get("value")],
            "ingredients": rows("ingredients", "name", "jsonName"),
            "steps": rows("steps", "text", "jsonText"),
            "notes": [clean(n) for n in re.findall(r"<li>(.*?)</li>", flat(a.get("notes", "")), re.S)]
                     or [n for n in [clean(a.get("notes", ""))] if n],
        }
        return self.line(short("recipe", index=str(self.add("recipes", recipe))))

    def styled(self, attrs, body, heading):
        """Keep a heading's or paragraph's colour, capitals and centring, as Markdown attributes."""
        style = attrs.get("style") or {}
        words = colour(attrs, "text").lower()
        names = [{PALETTE["primary-dark"]: "main", PALETTE["primary-pastel"]: "pastel", "#e8b84b": "gold"}.get(words)]
        names = [f"t-{n}" for n in names if n]
        if (style.get("typography") or {}).get("textTransform") == "uppercase":
            names.append("caps")
        if "center" in (attrs.get("textAlign"), attrs.get("align")):
            names.append("center")
        if not names or not re.sub(r"<[^>]+>|&nbsp;|\s", "", body):
            return body
        mark = " ".join(f".{n}" for n in names)
        if heading:
            return re.sub(r"(</h[1-6]>)", lambda m: self.hold(f" {{{mark}}}") + m[1], body, count=1)
        return re.sub(r"(</p>)", lambda m: self.hold(f"\n{{{mark}}}") + m[1], body, count=1)

    def column(self, attrs, nodes, rendered, width=""):
        """One column or coloured box, with the parts of its WordPress styling that show."""
        classes = attrs.get("className", "")
        background = colour(attrs)
        first = next((n for n in nodes if not isinstance(n, str) and n[0] != "spacer"), None)
        headings = [n[1] for n in nodes if not isinstance(n, str) and n[0] == "heading"]
        return self.wrap(
            "column", rendered, width=width, bg=background, dark="true" if is_dark(background) else "",
            border="true" if "hc-border-primary-main" in classes else "",
            accent=next((c for c in (colour(h, "text") for h in headings)
                         if c and c not in PALETTE.values()), ""),
            align="center" if headings and all(h.get("textAlign") == "center" for h in headings) else "",
            valign="middle" if attrs.get("verticalAlignment") == "center" else "",
            eyebrow="true" if first and first[0] == "paragraph" and
            ((first[1].get("style") or {}).get("typography") or {}).get("textTransform") == "uppercase" else "")

    def columns(self, attrs, nodes, depth):
        found = [n for n in nodes if not isinstance(n, str) and n[0] == "column"]
        rendered = [self.children(c[2], depth) for c in found]
        if re.search(r"\bletter\b", attrs.get("className", "")):  # a journal page on yellow paper
            return self.wrap("letter", "".join(rendered))
        filled = [bool(re.sub(r"<(?!img|iframe|video|hr)[^>]*>|&nbsp;|\s", "", r)) for r in rendered]
        styled = any(colour(c[1]) or "hc-border-primary-main" in c[1].get("className", "") for c in found)
        if sum(filled) < 2 and not styled:  # nothing to put side by side
            return "".join(rendered)
        widths = [float(str(c[1].get("width") or "0").rstrip("%") or 0) for c in found]
        if any(widths):  # columns without a width share what is left
            share = max(100 - sum(widths), 0) / (widths.count(0) or 1)
            widths = [w or share for w in widths]
        inner = "".join(self.column(c[1], c[2], r, width=f"{w:g}" if w else "")
                        for c, r, w in zip(found, rendered, widths))
        return self.wrap("columns", inner, stack="never" if attrs.get("isStackedOnMobile") is False else "")

    def buttons(self, body, **style):
        out = []
        for tag, label in re.findall(r"<a\b([^>]*)>(.*?)</a>", body, re.S):
            href = re.search(r'href="([^"]*)"', tag)
            label = re.sub(r"<[^>]+>", "", label).strip()
            if label:
                out.append(self.line(short("button", url=self.site.url(href[1], self.where) if href else "", text=label, **style)))
        return "".join(out)

    def code(self, body):
        match = re.search(r"<code[^>]*>(.*)</code>", body, re.S)
        if not match:
            return body
        source = match[1]
        if re.search(r"<(strong|em|a|mark|b|i)\b", source):  # a formatted "card", not code
            parts = re.split(r"(?:<br\s*/?>|\n)\s*(?:<br\s*/?>|\n)", source)
            inner = "".join(f"<p>{p.strip().replace(chr(10), '<br>')}</p>" for p in parts if p.strip())
            return self.wrap("card", inner)
        plain = html.unescape(re.sub(r"<br\s*/?>", "\n", source))
        return self.line(f"```text\n{plain.strip()}\n```")

    def table(self, body):
        table = re.search(r"<table\b.*</table>", body, re.S)
        if not table:
            return body
        caption = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", body, re.S)
        tail = f"<p>{caption[1]}</p>" if caption else ""
        if re.search(r"(colspan|rowspan)=|<br|<(ul|ol|p)\b", table[0]):
            cleaned = re.sub(r'\s(style|class)="[^"]*"', "", table[0])
            cleaned = re.sub(r'(href|src)="([^"]*)"', lambda m: f'{m[1]}="{self.site.url(m[2], self.where)}"', cleaned)
            self.note("raw-html", "table kept as HTML")
            return self.line(re.sub(r"\n\s*\n", "\n", cleaned)) + tail
        simple = table[0]
        if "<thead" not in simple:  # Markdown tables need a header row
            simple = re.sub(r"<tbody[^>]*>", "", simple)
            simple = simple.replace("</tbody>", "")
            simple = re.sub(r"<tr\b[^>]*>(.*?)</tr>",
                            lambda m: "<thead><tr>" + m[1].replace("<td", "<th").replace("</td>", "</th>") + "</tr></thead><tbody>",
                            simple, count=1, flags=re.S)
            simple = simple.replace("</table>", "</tbody></table>")
        return re.sub(r"<colgroup>.*?</colgroup>", "", simple, flags=re.S) + tail

    def figures(self, body):
        def figure(match):
            whole = match[0]
            image = re.search(r"<img\b[^>]*>", whole)
            caption = re.search(r"<figcaption[^>]*>(.*?)</figcaption>", whole, re.S)
            if not image:
                return whole
            found = dict(re.findall(r'([\w-]+)="([^"]*)"', image[0]))
            link = re.search(r'<a\b[^>]*href="([^"]*)"[^>]*>\s*<img', whole)
            if not caption:
                tag = f'<img src="{found.get("src", "")}" alt="{found.get("alt", "")}">'
                return f'<p><a href="{link[1]}">{tag}</a></p>' if link else f"<p>{tag}</p>"
            words = re.sub(r'<a\b[^>]*href="([^"]*)"[^>]*>(.*?)</a>',
                           lambda m: f"[{m[2]}]({self.site.url(m[1], self.where)})", caption[1], flags=re.S)
            return self.line(short("figure", src=self.site.url(found.get("src", ""), self.where),
                                   alt=found.get("alt", ""), caption=re.sub(r"<[^>]+>", "", words),
                                   link=self.site.url(link[1], self.where) if link else ""))

        # innermost figures only, so galleries keep each of their images
        return re.sub(r"<figure\b[^>]*>(?:(?!<figure\b).)*?</figure>", figure, body, flags=re.S)

    def markdown(self, content):
        body = self.children(parse(content), 0)
        body = re.sub(r"\[/?humane_\w+[^\]]*\]", "", body)
        body = re.sub(r'<div class="[^"]*hc-user-hidden[^"]*">[^<]*</div>', "", body)
        body = body.replace("{{<", "{ {<").replace("{{%", "{ {%") if "{{" in content else body
        body = re.sub(r"<video\b[^>]*?src=\"([^\"]*)\"[^>]*>.*?</video>",
                      lambda m: self.line(short("video", src=self.site.url(m[1], self.where))), body, flags=re.S)
        body = re.sub(r"<object\b[^>]*?data=\"([^\"]*)\"[^>]*>.*?</object>",
                      lambda m: self.line(short("file", src=self.site.url(m[1], self.where))), body, flags=re.S)
        body = self.figures(body)
        body = re.sub(r"<(script|style|svg)\b.*?</\1>|<(meta|link)\b[^>]*>|<!--.*?-->", "", body, flags=re.S)
        body = re.sub(r"<iframe\b.*?</iframe>", lambda m: self.line(m[0]), body, flags=re.S)
        def mark(match):  # coloured words stay coloured; anything else is a highlight
            tag, words = match[1], ""
            if "rgba(0, 0, 0, 0)" in tag:
                named = re.search(r"has-([\w-]+?)-color", tag.replace("has-inline-color", ""))
                inline = re.search(r"[;\"]color:\s*(#[0-9a-fA-F]{6})", tag)
                words = inline[1] if inline else PALETTE.get(named[1], "") if named else ""
            opening = f'<mark style="color:{words}">' if words else "<mark>"
            return self.hold(opening) + match[2] + self.hold("</mark>")

        body = re.sub(r"<mark\b([^>]*)>(.*?)</mark>", mark, body, flags=re.S)
        if self.where not in self.site.live_pages["no_title"]:  # else the page's own h1 is its title
            body = re.sub(r"<(/?)h1\b", r"<\1h2", body)
        body = re.sub(r"</?span\b[^>]*>", "", body)  # spans carry only styling
        # A Markdown heading is one line, so its line breaks are kept as <br>.
        body = re.sub(r"(<h[1-6]\b[^>]*>)(.*?)(</h[1-6]>)",
                      lambda m: m[1] + re.sub(r"<br\s*/?>\s*", lambda _: self.hold("<br>"), m[2].strip()) + m[3], body, flags=re.S)
        # Spaces just inside bold or italics would leave the ** markers showing; move them outside.
        space = r"(?:&nbsp;|\xa0|[ \t\n]|<br\s*/?>)+"
        for _ in range(2):
            body = re.sub(rf"({space})(</(?:strong|em|b|i)>)", r"\2\1", body)
            body = re.sub(rf"(<(?:strong|em|b|i)(?:\s[^>]*)?>)({space})", r"\2\1", body)
            body = re.sub(r"<(strong|em|b|i)(?:\s[^>]*)?></\1>", "", body)
        # Bold punctuation on its own, and back-to-back bold runs, also leave markers showing.
        body = re.sub(r"<(strong|b)(?:\s[^>]*)?>([.,:;!?()\u2013\u2014-]+)</\1>", r"\2", body)
        body = re.sub(r"</(strong|em)><\1>", "", body)
        body = re.sub(r'(<(?:a|img)\b[^>]*?\s(?:href|src)=")([^"]*)(")',
                      lambda m: m[1] + html.escape(self.site.url(m[2], self.where)) + m[3], body)
        markdown = subprocess.run(
            ["pandoc", "-f", "html-native_divs-native_spans", "-t", "gfm-raw_html", "--wrap=none"],
            input=body, capture_output=True, text=True, check=True).stdout
        for _ in range(3):  # placeholders can be nested
            markdown = re.sub(r"KEEP(\d+)END", lambda m: self.keep[int(m[1])], markdown)
        markdown = re.sub(r"(?m)^-{5,}$", "---", markdown)
        markdown = re.sub(r"(?:^---\n\n)+(?=---$)", "", markdown, flags=re.M)
        markdown = re.sub(r"\A(\s*---\n)+|(\n---\s*)+\Z", "", markdown.strip())
        return re.sub(r"\n{3,}", "\n\n", markdown).strip()


# ---------------------------------------------------------------- YAML

def yaml(value, indent=0):
    """Block-style YAML; every string is quoted the JSON way, which YAML accepts."""
    pad = "  " * indent
    if isinstance(value, dict) and value:
        out = []
        for k, v in value.items():
            key = k if re.fullmatch(r"[A-Za-z_][\w-]*", str(k)) else json.dumps(str(k), ensure_ascii=False)
            if isinstance(v, (dict, list)) and v and not scalar_list(v):
                out.append(f"{pad}{key}:\n{yaml(v, indent + 1)}")
            else:
                out.append(f"{pad}{key}: {json.dumps(v, ensure_ascii=False)}")
        return "\n".join(out)
    if isinstance(value, list) and value:
        out = []
        for v in value:
            if isinstance(v, (dict, list)) and v:
                out.append(f"{pad}- {yaml(v, indent + 1).lstrip()}")
            else:
                out.append(f"{pad}- {json.dumps(v, ensure_ascii=False)}")
        return "\n".join(out)
    return pad + json.dumps(value, ensure_ascii=False)


def scalar_list(value):
    return isinstance(value, list) and all(not isinstance(v, (dict, list)) for v in value)


# ---------------------------------------------------------------- items

def stamp(value):
    return value.replace(" ", "T") + "+05:30" if value and not value.startswith("0000") else ""


def seo(value, title):
    value = value.replace("#separator_sa", "-").replace("#site_title", "NariShakti").replace("#post_title", title)
    return "" if re.search(r"#[a-z_]{4,}", value) else value.strip()


def terms(item, domain):
    return [c.get("nicename") for c in item.findall("category") if c.get("domain") == domain]


def aliases(site, item, url, live):
    found = set()
    kind, slug = text(item, "wp:post_type"), text(item, "wp:post_name")
    for m in item.findall("wp:postmeta", NS):
        if text(m, "wp:meta_key") == "_wp_old_slug" and text(m, "wp:meta_value"):
            found.add(url.replace(f"/{slug}/", f"/{text(m, 'wp:meta_value')}/"))
    if kind == "post":
        found.add(f"/{slug}/")
    return sorted(a for a in found if a not in live)


def front_matter(site, item, doc, live):
    m, kind = meta(item), text(item, "wp:post_type")
    title = html.unescape(text(item, "title"))
    url = site.url(text(item, "link"))
    author = site.authors.get(text(item, "dc:creator"), {})
    thumb = site.by_id.get(m.get("_thumbnail_id", ""))
    fm = {
        "title": title,
        "seo_title": seo(m.get("_aioseo_title", ""), title),
        "date": stamp(text(item, "wp:post_date")),
        "lastmod": stamp(text(item, "wp:post_modified")),
        "slug": urllib.parse.unquote(text(item, "wp:post_name")),
        "url": urllib.parse.unquote(url),
        "wp_id": int(text(item, "wp:post_id")),
        "type": FOLDERS[kind],
        "author": author.get("slug", ""),
        "categories": terms(item, "category"),
        "tags": terms(item, "post_tag"),
        "writing_format": terms(item, "writing_format"),
        "excerpt": EMAIL.sub("", text(item, "e:encoded")).strip(),
        "description": seo(m.get("_aioseo_description", ""), title),
        "image": site.url(text(thumb, "wp:attachment_url"), url) if thumb is not None else "",
        "aliases": aliases(site, item, url, live),
        "hide_cover": m.get("humane_hide_cover") == "1",
    }
    for key, field in (("previous", "humane_guided_tour_previous"), ("next", "humane_guided_tour_next")):
        if m.get(field, "").isdigit() and site.path_of(m[field]):
            fm[key] = site.path_of(m[field])
    for key, path in zip(("previous", "next"), site.live_nav.get(urllib.parse.unquote(url), [])):
        if path:  # what the live page links to, which also covers book chapters
            fm[key] = path
    if url in site.live_pages["no_title"]:
        fm["hide_title"] = True
    trail = re.findall(r"\[(post|cat)-(\d+)\]", m.get("humane_custom_breadcrumb", ""))
    if trail:
        crumbs = [site.path_of(i) if k == "post" else (f"/{site.terms[i]}/" if i in site.terms else "") for k, i in trail]
        fm["breadcrumbs"] = [c for c in crumbs if c]
    if kind == "wp_block":
        fm["evergreen_note"] = True  # kept out of "latest posts" blocks
    if kind == "event":
        for name in ("address", "maps_link", "start_time", "end_time", "timezone", "video"):
            fm[f"event_{name}"] = m.get(f"humane_events_{name}", "")
    if kind == "product":
        specs = php(m.get("humane_product_specification", ""))
        if isinstance(specs, str):  # stored serialised twice
            specs = php(specs)
        if not isinstance(specs, dict):
            specs = {}
            if m.get("humane_product_specification"):
                site.reports["unhandled"].add((url, "product specifications could not be read"))
        fm["specifications"] = [{"label": s.get("label", ""), "value": s.get("value", "")}
                                for s in specs.values() if isinstance(s, dict) and s.get("label")]
    return {k: v for k, v in fm.items() if v not in ("", [], False, None)}


def target(item, url):
    kind = text(item, "wp:post_type")
    slug = urllib.parse.unquote(text(item, "wp:post_name")) or text(item, "wp:post_id")
    slug = slug.replace("/", "-")
    if kind in ("post", "wp_block"):
        date = text(item, "wp:post_date")[:10]
        return Path("posts") / date[:4] / f"{date}-{slug}.md"
    if kind == "page":
        return Path("pages") / (urllib.parse.unquote(url).strip("/") + ".md" if url != "/" else "home.md")
    return Path(FOLDERS[kind]) / f"{slug}.md"


# Images that no longer exist anywhere: the link around each one is kept, with these words.
GONE = "https://humane.club/wp-content/uploads/sites/6/"
GONE_IMAGES = {
    GONE + "2021/01/Listen-On-iTunes@3x-1024x290-1.png": "Listen on Apple Podcasts",
    GONE + "2021/01/Listen-On-Spotify@3x-1024x290-1.png": "Listen on Spotify",
    GONE + "2021/01/Listen-On-Google-Podcasts@3x-1024x290-1.png": "Listen on Google Podcasts",
    GONE + "2020/11/5HxwYmrF_400x400.jpg": "Global Shapers Gurugram",
}


def convert_item(site, item, live):
    doc = Document(site, item)
    body = doc.markdown(text(item, "c:encoded"))
    for image, words in GONE_IMAGES.items():
        body = re.sub(r"!\[[^\]]*\]\(" + re.escape(image) + r"\)", words, body)
    fm = front_matter(site, item, doc, live)
    fm.update(doc.extra)
    if fm["url"] == "/":  # the home template renders this page itself
        fm["build"] = {"render": "never", "list": "never"}
    path = site.root / target(item, site.url(text(item, "link")))
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"---\n{yaml(fm)}\n---\n\n{body}\n")
    for address in EMAIL.findall(path.read_text()):
        if not re.search(r"\.(webp|png|jpe?g)$", address, re.I):
            site.reports["email-addresses"].add((fm["url"], str(path.relative_to(site.root))))
    return fm["url"], path


# ---------------------------------------------------------------- site data

BOOK_LISTS = {"490", "491", "492"}


def listings(site, written):
    """What each playlist shows, in the order the live site showed it.

    The export's "attached_playlists" tags many more items than the site displays, so the
    lists come from live-lists.json, captured from narishakti.in on 8 Dec 2026.
    """
    names = {}
    for item in site.published:
        for _, attrs, _ in walk(parse(text(item, "c:encoded"))):
            if attrs.get("playlist_id"):
                names.setdefault(str(attrs["playlist_id"]), attrs.get("playlist_name", ""))
    shown = json.loads((Path(__file__).parent / "live-lists.json").read_text())
    out = {}
    for key in sorted(names, key=int):
        items = shown.get(key, [])
        for ident in items:
            if str(ident) not in written:
                site.reports["unlisted-items"].add((key, ident))
        out[key] = {"name": html.unescape(names[key]), "items": [i for i in items if str(i) in written]}
        if key in BOOK_LISTS:
            out[key]["add"] = "end"  # chapters read in order, so a new one goes last
        if not items:
            site.reports["empty-listings"].add((key, names[key]))
    return out


def walk(nodes):
    for node in nodes:
        if not isinstance(node, str):
            yield node
            yield from walk(node[2])


def menus(site):
    out = defaultdict(list)
    entries = [i for i in site.items if text(i, "wp:post_type") == "nav_menu_item" and text(i, "wp:status") == "publish"]
    for item in sorted(entries, key=lambda i: int(text(i, "wp:menu_order") or 0)):
        m = meta(item)
        kind, ref = m.get("_menu_item_type"), m.get("_menu_item_object_id", "")
        name, url = html.unescape(text(item, "title")), m.get("_menu_item_url", "")
        name = re.sub(r"<\?xml.*?\?>|<!--.*?-->|<svg\b.*?</svg>|<[^>]+>", "", name, flags=re.S).strip()  # icons pasted into titles
        if kind == "post_type" and ref in site.by_id:
            url = site.path_of(ref)
            name = name or html.unescape(text(site.by_id[ref], "title"))
        elif kind == "taxonomy" and ref in site.terms:
            url = f"/{site.terms[ref]}/"
            name = name or site.terms[ref].replace("-", " ").title()
        url = site.url(url) if url else ""
        if url in REMOVED:
            continue
        parent = m.get("_menu_item_menu_item_parent", "0")
        entry = {"id": int(text(item, "wp:post_id")), "name": name, "url": url}
        if parent != "0":
            entry["parent"] = int(parent)
        for menu in terms(item, "nav_menu"):
            out[urllib.parse.unquote(menu)].append(entry)
    return dict(out)


def metadata(site, written_urls):
    channel = site.channel
    categories = []
    for t in channel.findall("wp:category", NS):
        slug = text(t, "wp:category_nicename")
        entry = {"slug": slug, "name": html.unescape(text(t, "wp:cat_name"))}
        if text(t, "wp:category_parent"):
            entry["parent"] = text(t, "wp:category_parent")
        if f"/{slug}/" in written_urls:
            entry["url"] = f"/{slug}/"
        categories.append(entry)
    used = {text(i, "dc:creator") for i in site.published}
    return {
        "title": "NariShakti",
        "tagline": channel.findtext("description") or "",
        "base_url": SITE,
        "language": "en",
        "analytics": {"ga4": "G-PHX25TTVFE", "gtm": "GTM-TBWVBJRM"},
        "authors": {a["slug"]: a["name"] for login, a in site.authors.items() if login in used},
        "categories": categories,
        "tags": [{"slug": text(t, "wp:tag_slug"), "name": html.unescape(text(t, "wp:tag_name"))}
                 for t in channel.findall("wp:tag", NS)],
        "menus": menus(site),
    }


def aggregations(site):
    out = []
    for item in site.items:
        if text(item, "wp:post_type") != "aggregation" or text(item, "wp:status") != "publish":
            continue
        m = meta(item)
        image = m.get("humane_aggregations_featured_image", "")
        entry = {
            "wp_id": int(text(item, "wp:post_id")),
            "title": html.unescape(text(item, "title")),
            "url": m.get("humane_aggregations_redirect_to_url") or text(item, "link"),
            "domain": m.get("humane_aggregations_domain", ""),
            "date": stamp(text(item, "wp:post_date")),
            "published_at": m.get("humane_aggregations_published_at", ""),
            "image": site.url(image, "aggregations") if image else "",
            "categories": terms(item, "category"),
            "tags": terms(item, "post_tag"),
        }
        out.append({k: v for k, v in entry.items() if v not in ("", [])})
    return sorted(out, key=lambda e: e["date"], reverse=True)


def redirect_pages(root):
    """GitHub Pages has no server redirects, so each removed address gets a page that forwards home."""
    page = ('<!DOCTYPE html>\n<html lang="en"><head><meta charset="utf-8"><title>NariShakti</title>'
            f'<link rel="canonical" href="{SITE.rstrip("/")}/"><meta name="robots" content="noindex">'
            '<meta http-equiv="refresh" content="0; url=/"></head>'
            '<body><a href="/">Continue to NariShakti</a></body></html>\n')
    for url in sorted(REMOVED):
        target = root / "static" / url.strip("/") / "index.html"
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(page)


def main(xml, root="."):
    root = Path(root)
    site = Site(xml, root)
    site.root = root
    for folder in FOLDERS.values():
        for path in (root / folder).rglob("*.md"):
            if re.search(r"^wp_id:", path.read_text(), re.M):  # keep posts written by hand
                path.unlink()
    shutil.rmtree(root / "layouts" / "_partials" / "brevo", ignore_errors=True)

    keep = [i for i in site.published if site.url(text(i, "link")) not in REMOVED]
    live = {site.url(text(i, "link")) for i in keep}
    # Brevo forms are numbered in order of conversion, so those items go first and one at a time.
    forms = [i for i in keep if "Brevo Form" in text(i, "c:encoded")]
    results = [convert_item(site, i, live) for i in forms]
    with ThreadPoolExecutor(8) as pool:
        results += pool.map(lambda i: convert_item(site, i, live), [i for i in keep if i not in forms])

    written = {text(i, "wp:post_id") for i in keep}
    written |= {text(i, "wp:post_id") for i in site.items
                if text(i, "wp:post_type") == "aggregation" and text(i, "wp:status") == "publish"}
    data = root / "data"
    data.mkdir(exist_ok=True)
    (data / "listings.yml").write_text(yaml(listings(site, written)) + "\n")
    (data / "aggregations.yml").write_text(yaml(aggregations(site)) + "\n")
    redirect_pages(root)
    (data / "redirects.yml").write_text(yaml({u: "/" for u in sorted(REMOVED)}) + "\n")
    (root / "metadata.yml").write_text(yaml(metadata(site, {u for u, _ in results})) + "\n")

    reports = root / "reports"
    for old in reports.glob("convert-*.csv"):
        old.unlink()
    for name, rows in sorted(site.reports.items()):
        with open(reports / f"convert-{name}.csv", "w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(("where", "detail"))
            writer.writerows(sorted(rows))
        print(f"  {name}: {len(rows)}")
    paths = [p for _, p in results]
    print(f"written {len(paths)} files ({len(set(paths))} distinct), skipped {len(site.published) - len(keep)} removed pages")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    main(*sys.argv[1:3])
