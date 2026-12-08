"""Convert every image in the WordPress media library to WebP.

Usage:  python3 scripts/media.py EXPORT.xml UPLOADS_FOLDER [OUTPUT_ROOT]

Reads the library list from the export (so WordPress's resized copies are
skipped), finds each original under UPLOADS_FOLDER, and writes
media/yyyy/mm/name.webp plus reports/image-map.csv (old name -> new name).
"""
import csv
import io
import subprocess
import sys
import unicodedata
from concurrent.futures import ProcessPoolExecutor
import xml.etree.ElementTree as ET
from pathlib import Path

from PIL import Image, ImageOps

NS = {"wp": "http://wordpress.org/export/1.2/"}
TYPES = {".jpg", ".jpeg", ".jfif", ".png", ".gif", ".webp"}
MAX_WIDTH, QUALITY = 1600, 78


def nfc(text):
    return unicodedata.normalize("NFC", text)


def library(xml):
    """Relative paths (yyyy/mm/name.ext) of the library's images, sorted."""
    found = set()
    for item in ET.parse(xml).getroot().iter("item"):
        if item.findtext("wp:post_type", "", NS) != "attachment":
            continue
        for meta in item.findall("wp:postmeta", NS):
            if meta.findtext("wp:meta_key", "", NS) == "_wp_attached_file":
                path = meta.findtext("wp:meta_value", "", NS)
                if Path(path).suffix.lower() in TYPES:
                    found.add(nfc(path))
    return sorted(found)


def index(folder):
    """Look up downloaded files by their last three path parts."""
    files = {}
    for path in Path(folder).rglob("*"):
        if path.is_file():
            files[nfc("/".join(path.parts[-3:]))] = path
    return files


def encode(image, **options):
    buffer = io.BytesIO()
    image.save(buffer, "WEBP", method=6, **options)
    return buffer.getvalue()


def convert(source, target):
    target.parent.mkdir(parents=True, exist_ok=True)
    suffix = source.suffix.lower()
    if suffix == ".gif":  # keeps animation
        subprocess.run(["gif2webp", "-quiet", "-mixed", str(source), "-o", str(target)], check=True)
        return
    with Image.open(source) as original:
        image = ImageOps.exif_transpose(original)  # apply rotation before metadata is dropped
        icc = original.info.get("icc_profile")
        if image.mode not in ("RGB", "RGBA"):
            image = image.convert("RGBA" if "A" in image.mode or "transparency" in image.info else "RGB")
            icc = None
        if image.width > MAX_WIDTH:
            image = image.resize((MAX_WIDTH, round(image.height * MAX_WIDTH / image.width)), Image.LANCZOS)
        extra = {"icc_profile": icc} if icc else {}
        image.info = {}  # drop location and camera data
        data = encode(image, quality=QUALITY, **extra)
        if suffix == ".png":  # screenshots and line art are often smaller lossless
            data = min(data, encode(image, lossless=True, **extra), key=len)
    target.write_bytes(data)


def attempt(job):
    """Convert one image; return (old, new, old_bytes, new_bytes) or (old, problem)."""
    old, new, source, target = job
    if source is None:
        return old, "not found"
    try:
        convert(source, target)
    except Exception as error:  # report and carry on with the rest
        return old, f"failed: {error}"
    return old, new, source.stat().st_size, target.stat().st_size


def main(xml, uploads, root="."):
    root = Path(root)
    files, taken, jobs = index(uploads), set(), []
    for old in library(xml):
        new = Path("media") / Path(old).with_suffix(".webp")
        if str(new).lower() in taken:  # a.jpg and a.png would collide
            new = new.with_name(f"{new.stem}-{Path(old).suffix[1:].lower()}.webp")
        taken.add(str(new).lower())
        jobs.append((old, str(new), files.get(old), root / new))
    with ProcessPoolExecutor() as pool:
        results = list(pool.map(attempt, jobs))
    mapped = [r for r in results if len(r) == 4]
    problems = [r for r in results if len(r) == 2]

    reports = root / "reports"
    reports.mkdir(parents=True, exist_ok=True)
    for name, head, rows in (
        ("image-map.csv", ("old", "new", "old_bytes", "new_bytes"), mapped),
        ("missing-images.csv", ("old", "problem"), problems),
    ):
        with open(reports / name, "w", newline="") as handle:
            writer = csv.writer(handle)
            writer.writerow(head)
            writer.writerows(rows)

    before, after = sum(r[2] for r in mapped), sum(r[3] for r in mapped)
    print(f"converted {len(mapped)}, problems {len(problems)}")
    print(f"size {before / 1e6:.1f} MB -> {after / 1e6:.1f} MB")


if __name__ == "__main__":
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    main(*sys.argv[1:4])
