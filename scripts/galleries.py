#!/usr/bin/env python3
"""Rebuild data/collections/*.yml from the old site's "Ten thousand" JSON files.

Run: python3 scripts/galleries.py RAW_DIR
RAW_DIR holds <collection>.json = {"keys": [...], "rows": [[...]]}, saved from the live pages (the
site blocks command-line downloads, so they come from the browser).  Keep it outside the repo.
Only the fields each page shows are kept; pictures are copied into media/ as WebP.
"""
import json, re, subprocess, sys, urllib.parse
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import media  # noqa: E402

ROOT = Path(__file__).resolve().parent.parent
BASE = "https://narishakti.in/wp-content/plugins/humane-evidence/10000ft_data/"
UPLOADS = re.compile(r"https?://narishakti\.in/wp-content/uploads/sites/9/(\d{4}/\d{2})/([^?#]+)")

# card: which field shows where.  modal: what the pop-up lists (layout "side" puts the picture beside the list).
COLLECTIONS = {
    "weaves-of-india": dict(
        name="Weaves of India", data="9_data-17.json", per_page=20,
        card=dict(image="Images", title="Name", subtitle="State_of_Origin"),
        modal=dict(layout="stack", title="Name", badge="State_of_Origin", text="Description", image="Images",
                   fields=[("Type of cloth", "Type_of_cloth"), {"heading": "Weaver's Contact information"},
                           ("Name", "Name_of_Weaver"), ("Mobile", "Mobile"), ("Email", "Email"),
                           ("Website", "Website"), ("Facebook", "Facebook"), ("Instagram", "Instagram")])),
    "fempanel": dict(
        name="Fempanel", data="9_data-18.json", per_page=16,
        card=dict(image="Image_New", title="Name", subtitle="Designation", badge="Industry", hint="Organization"),
        modal=dict(layout="stack", title="Name", badge="City", text="Bio",
                   fields=[("Organization", "Organization"), ("Industry", "Industry"),
                           ("Experience", "Experience"), ("Areas of Expertise", "Areas_of_Expertise")])),
    "outdoors": dict(
        name="Outdoors", data="9_data-23.json", per_page=9,
        card=dict(image="Image", title="Name", subtitle="Category", hint="Project_Section"),
        modal=dict(layout="stack", title="Name", badge="Category", text="Description",
                   fields=[("Type", "Project_Section"), ("Address", "Address"), ("Summer Timings", "Summer_Timing"),
                           ("Winter Timings", "Winter_Timing"), ("Google Map URL", "Google_Maps_Route")])),
    "reading-list-for-6-to-8-yo": dict(
        name="Reading list for 6 to 8 yo", data="9_data-27.json", per_page=6, ratio="5 / 3",
        card=dict(image="Book_Cover_URL", title="Name", subtitle="Author", badge="Type", hint="Genre"),
        modal=dict(layout="side", title="Name", image="Book_Cover_URL",
                   fields=[("Genre", "Genre"), ("Type", "Type"), ("Author", "Author"), ("Description", "Description")])),
}


def fetch(url):
    """curl uses the system certificates, which this Mac's Python does not."""
    return subprocess.run(["curl", "-sfL", "--max-time", "30", "-A", "Mozilla/5.0", url], check=True, capture_output=True).stdout


def image(url, slug, cache):
    """Return the /media path for a picture, downloading it if it is not already in media/."""
    url = (url or "").strip()
    if not url:
        return ""
    if url in cache:
        return cache[url]
    found = UPLOADS.match(url)
    if found:
        month, name = found[1], urllib.parse.unquote(found[2])
        path = f"/media/{month}/{Path(name).stem}.webp"
        if (ROOT / path.lstrip("/")).exists():
            cache[url] = path
            return path
    stem = re.sub(r"[^a-zA-Z0-9]+", "-", Path(urllib.parse.unquote(urllib.parse.urlparse(url).path)).stem).strip("-")[:50]
    path = f"/media/collections/{slug}/{stem or len(cache)}.webp"
    target = ROOT / path.lstrip("/")
    if not target.exists():
        try:
            raw = fetch(url)
        except Exception as error:
            print("  could not fetch", url, error)
            cache[url] = ""
            return ""
        temp = ROOT / "media" / "collections" / ".download"
        temp.parent.mkdir(parents=True, exist_ok=True)
        temp.write_bytes(raw)
        source = temp.with_suffix(Path(url.split("?")[0]).suffix.lower() or ".jpg")
        temp.rename(source)
        try:
            media.convert(source, target)
        except Exception as error:
            print("  could not convert", url, error)
            path = ""
        finally:
            source.unlink(missing_ok=True)
    cache[url] = path
    return path


def q(value):
    return json.dumps(value, ensure_ascii=False)


def main():
    (ROOT / "data" / "collections").mkdir(parents=True, exist_ok=True)
    for slug, c in COLLECTIONS.items():
        saved = json.loads((Path(sys.argv[1]) / f"{slug}.json").read_text())
        rows = [dict(zip(saved["keys"], row)) for row in saved["rows"]]
        shown = set(c["card"].values()) | {c["modal"].get(k) for k in ("title", "badge", "text", "image")}
        shown |= {f[1] for f in c["modal"]["fields"] if isinstance(f, tuple)}
        shown.discard(None)
        images = {c["card"].get("image"), c["modal"].get("image")} - {None}
        cache = {}
        lines = [f"# Replaces the old \"Ten thousand\" collection (data was a JSON file on the old site).",
                 f"# card: what shows on each card.  modal: what the pop-up lists.",
                 f"name: {q(c['name'])}", f"per_page: {c['per_page']}",
                 *([f"card_ratio: {q(c['ratio'])}"] if c.get("ratio") else []),
                 f"card: {json.dumps(c['card'])}", "modal:"]
        m = c["modal"]
        for key in ("layout", "title", "badge", "text", "image"):
            if m.get(key):
                lines.append(f"  {key}: {q(m[key])}")
        lines.append("  fields:")
        for f in m["fields"]:
            lines.append("    - " + (f"heading: {q(f['heading'])}" if isinstance(f, dict) else f"{{label: {q(f[0])}, field: {q(f[1])}}}"))
        lines.append("rows:")
        for row in rows:
            first = True
            for key in row:
                if key not in shown:
                    continue
                value = str(row[key]).replace("\r", "").strip()
                if key in images:
                    value = image(value, slug, cache)
                if not value:
                    continue
                lines.append(("  - " if first else "    ") + f"{key}: {q(value)}")
                first = False
        (ROOT / "data" / "collections" / f"{slug}.yml").write_text("\n".join(lines) + "\n")
        print(slug, len(rows), "rows,", len(cache), "pictures")


if __name__ == "__main__":
    main()
