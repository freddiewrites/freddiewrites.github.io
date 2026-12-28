"""Make the smaller WebP copies of post photos that browsers download.

For each JPEG or PNG in uploads/, this saves up to two copies beside it:

    photo.webp       the same size
    photo-960.webp   960px wide, for phones (only if the photo is 1200px or wider)

A copy is skipped if it wouldn't be at least 10% smaller than the original.
The original stays as the version used in link previews, feeds and old browsers.

Run `python3 scripts/webp.py` after adding a photo, then commit the new files.
Photos that already have copies are left alone. Needs Pillow:
`pip3 install -r scripts/requirements.txt`.
"""

from io import BytesIO
from pathlib import Path

from PIL import Image, ImageOps

UPLOADS = Path(__file__).resolve().parent.parent / "uploads"
SMALL = 960
WORTH_SHRINKING = 1200  # a small copy of anything narrower would barely differ
QUALITY = 80


def save_copy(im, target, limit):
    """Save im as WebP if it comes out smaller than limit bytes."""
    if target.exists():
        return
    data = BytesIO()
    im.save(data, "WEBP", quality=QUALITY, method=6, icc_profile=im.info.get("icc_profile"))
    size = data.tell()
    if limit and size > limit:
        print(f"Skipped {target.name}: no real saving")
        return
    target.write_bytes(data.getvalue())
    print(f"Saved {target.relative_to(UPLOADS.parent)} ({size // 1024} KB)")


def main():
    for photo in sorted(UPLOADS.rglob("*")):
        if photo.suffix.lower() not in {".jpg", ".jpeg", ".png"} or photo.stem.endswith(f"-{SMALL}"):
            continue
        with Image.open(photo) as original:
            im = ImageOps.exif_transpose(original)
            im = im.convert("RGBA" if "A" in im.getbands() or "transparency" in im.info else "RGB")
        save_copy(im, photo.with_suffix(".webp"), photo.stat().st_size * 0.9)
        if im.width >= WORTH_SHRINKING:
            small = im.resize((SMALL, round(im.height * SMALL / im.width)), Image.LANCZOS)
            save_copy(small, photo.with_name(f"{photo.stem}-{SMALL}.webp"), photo.stat().st_size * 0.9)


if __name__ == "__main__":
    main()
