"""Builds static/downloads/computational-thinking-12-activities.pdf from the 12 activity posts.
Run it again after changing an activity:  python3 -I tools/make-activities-pdf.py   (needs Google Chrome)."""
import glob, html, json, pathlib, subprocess, tempfile
from PIL import Image

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "static/downloads/computational-thinking-12-activities.pdf"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
SITE = "narishakti.in/guides/computational-thinking-activities/"

def front(path):
    d, key = {}, None
    for line in path.read_text(encoding="utf-8").split("\n---\n", 1)[0].split("\n")[1:]:
        if line.startswith("  - ") and key:
            d[key].append(json.loads(line[4:]))
        elif ":" in line and not line.startswith(" "):
            key, value = line.split(":", 1)
            value = value.strip()
            d[key] = [] if not value else json.loads(value) if value[0] in '"[' else value
    return d

posts = [front(pathlib.Path(p)) for p in glob.glob(str(ROOT / "posts/2026/*.md"))]
acts = sorted((p for p in posts if p.get("layout") == "activity"), key=lambda p: int(p["card_order"]))
assert len(acts) == 12, len(acts)

e = html.escape
uri = lambda rel: (ROOT / rel.lstrip("/")).as_uri()
fonts = ROOT / "themes/hugo-supernormal/static/fonts"
face = "".join(
    f'@font-face{{font-family:"{name}";src:url("{f.as_uri()}");font-weight:100 900}}'
    for name, folder in (("Jakarta", "plus-jakarta-sans"), ("InterX", "inter"))
    for f in [sorted(f for f in (fonts / folder).iterdir() if f.suffix in (".woff2", ".woff", ".ttf") and "talic" not in f.name)[0]])
think = uri("media/think-first/thinking-face.svg")

SMALL = tempfile.TemporaryDirectory()

def small(rel):
    """A lighter JPEG copy of a picture, so the PDF opens quickly on a phone."""
    im = Image.open(ROOT / rel.lstrip("/")).convert("RGBA")
    im.thumbnail((1000, 1000))
    flat = Image.new("RGB", im.size, "white")
    flat.paste(im, mask=im.getchannel("A"))
    out = pathlib.Path(SMALL.name) / (pathlib.Path(rel).stem + ".jpg")
    flat.save(out, quality=80)
    return out.as_uri()

cover = f'''<section class="cover"><img class="logo" src="{uri("static/media-email/logo.png")}">
<h1>12 no-screen activities to get your child thinking</h1>
<p>Computational thinking for ages 8 to 12. Free. No computer science degree or expensive equipment needed.</p>
<ol>{"".join(f'<li><b>{e(a["title"])}</b><span>{e(a["card_label"])} · {e(a["card_time"])} · {e(a["card_need"])}</span></li>' for a in acts)}</ol>
<p class="hello"><img src="{think}"><span><b>Look for this face.</b> When you see it, stop and think.</span></p></section>'''

def sheet(a):
    """The line and the link for an activity that has its own printed sheet."""
    if not a.get("sheet"):
        return ""
    return f'<p>{e(a["intro"])} <a href="https://narishakti.in{a["sheet"]}">{e(a["sheet_label"])}</a></p>'

pages = "".join(f'''<section><p class="meta">Activity {n} of 12 · {e(a["card_label"])} · {e(a["card_time"])} · {e(a["card_need"])}</p>
<h2>{e(a["title"])}</h2><img class="pic" src="{small(a["image"])}">
{sheet(a)}<ol class="steps">{"".join(f"<li>{e(s)}</li>" for s in a["steps"])}</ol>{"<p>" + e(a["extra"]) + "</p>" if a.get("extra") else ""}
<div class="ask"><img src="{think}"><div><b>Then ask</b><p>{e(a["ask"])}</p></div></div>
<p class="why">They’re learning: {e(a["learning"])}</p>
<footer>NariShakti · {SITE}</footer></section>''' for n, a in enumerate(acts, 1))

css = face + '''
@page{size:A4;margin:0}*{box-sizing:border-box}
body{margin:0;font-family:"Jakarta",sans-serif;color:#121212;font-size:15pt;line-height:1.5;-webkit-print-color-adjust:exact;print-color-adjust:exact}
section{width:210mm;height:296.5mm;padding:16mm 18mm;position:relative;overflow:hidden;break-after:page}
section:last-child{break-after:auto}
h1,h2{font-family:"InterX",sans-serif;color:#5b197b;line-height:1.15;letter-spacing:-.02em}
h1{font-size:30pt;margin:8mm 0 4mm}h2{font-size:26pt;margin:2mm 0 6mm}
.logo{width:45mm}.cover ol{margin:8mm 0;padding-left:8mm;font-size:13pt}.cover li{margin-bottom:2.2mm}
.cover li span{display:block;font-size:10.5pt;color:#4a4450}
.hello,.ask{display:flex;gap:5mm;align-items:center}.hello img{width:15mm}
.meta{margin:0;font-size:11pt;color:#4a4450}
.pic{display:block;width:100%;height:92mm;object-fit:contain;margin-bottom:6mm}
.steps{padding-left:8mm;margin:0 0 6mm}.steps li{margin-bottom:3mm}
.ask{background:#fdc05c;border-radius:5mm;padding:5mm 6mm}.ask img{width:17mm}.ask p{margin:0;font-size:17pt}
.why{color:#4a4450;font-size:13pt}
footer{position:absolute;bottom:9mm;left:18mm;font-size:9pt;color:#4a4450}'''

with tempfile.TemporaryDirectory() as tmp:
    page = pathlib.Path(tmp) / "activities.html"
    page.write_text(f'<!doctype html><meta charset="utf-8"><title>12 no-screen activities · NariShakti</title><style>{css}</style>{cover}{pages}', encoding="utf-8")
    subprocess.run([CHROME, "--headless", "--disable-gpu", "--no-pdf-header-footer", "--allow-file-access-from-files",
                    "--virtual-time-budget=10000", f"--user-data-dir={tmp}/chrome", f"--print-to-pdf={OUT}", page.as_uri()],
                   check=True, capture_output=True, timeout=120)
print(OUT.relative_to(ROOT), OUT.stat().st_size // 1024, "KB")
