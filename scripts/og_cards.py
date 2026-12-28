"""Draw the preview cards listed by _plugins/og_cards.rb.

Run after `jekyll build`. It reads .jekyll-cache/og-cards.json and writes one
1200x630 PNG per entry into _site. The GitHub Actions workflow runs it before
publishing; locally, run `python3 scripts/og_cards.py` after a build to see them.

Layout: the site's yellow card, with the marque above the title, both
centered. The bottom of the card stays clear because X overlays the site's
domain in the bottom-left corner of preview images.

The homepage image, assets/images/social-image.png, is drawn by hand rather
than on every build. Run `python3 scripts/og_cards.py --homepage` to redraw it
after changing the design or the sentence below.
"""

import json
import sys
from functools import lru_cache
from itertools import combinations
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
MANIFEST = ROOT / ".jekyll-cache" / "og-cards.json"
SITE = ROOT / "_site"
FONTS = ROOT / "assets" / "fonts"
MARQUE = Path(__file__).resolve().parent / "og-marque.png"
GRAIN = Path(__file__).resolve().parent / "card-grain.png"  # the site uses the WebP copy in assets/images
HOMEPAGE_IMAGE = ROOT / "assets" / "images" / "social-image.png"

W, H, PAD = 1200, 630, 90
# Match --card-color, --card-text and --card-emboss in _sass/_variables.scss
YELLOW, INK = "#F5CB35", "#1D1A10"
HIGHLIGHT = (255, 255, 255, 115)  # pale lower edge that makes the type look pressed in
MARQUE_SIZE = 96
TOP, BOTTOM = 72, 96  # clear space above the marque and below the title

# The homepage image. Words in *asterisks* are bold, italic and underlined, like the card.
HOMEPAGE_LINES = ["Hello, my name is *Freddie Harrison*.", "I’m a *writer and (accidental) marketer*."]


@lru_cache(maxsize=None)  # loading a font is slow, and cards share sizes
def font(size, italic=True, weight=700, optical_size=60):
    name = "fh-serif-italic.woff2" if italic else "fh-serif-roman.woff2"
    face = ImageFont.truetype(str(FONTS / name), size)
    face.set_variation_by_axes([weight, optical_size])
    return face


@lru_cache(maxsize=None)
def blank_card():
    """Card yellow with the site's paper grain tiled over it."""
    im = Image.new("RGBA", (W, H), YELLOW)
    grain = Image.open(GRAIN).convert("RGBA")
    for x in range(0, W, grain.width):
        for y in range(0, H, grain.height):
            im.alpha_composite(grain.crop((0, 0, min(grain.width, W - x), min(grain.height, H - y))), (x, y))
    return im


def press(im, mask):
    """Print a mask of the text onto the card in ink, with a highlight just below it."""
    highlight = Image.new("RGBA", im.size, HIGHLIGHT[:3] + (0,))
    highlight.putalpha(ImageChops.offset(mask, 0, 2).point(lambda a: a * HIGHLIGHT[3] // 255))
    im.alpha_composite(highlight)
    im.paste(INK, (0, 0), mask)


def add_marque(im, y, size):
    """Draw the marque flat, as on the site: embossing makes it look blurry."""
    alpha = Image.open(MARQUE).convert("RGBA").getchannel("A").resize((size, size), Image.LANCZOS)
    im.paste(INK, ((W - size) // 2, y), alpha)


def save(im, path):
    # A limited palette keeps the grain from bloating the file
    path.parent.mkdir(parents=True, exist_ok=True)
    im.convert("RGB").quantize(64, dither=Image.Dither.NONE).save(path, compress_level=6)


def balanced_lines(words, face, max_width, lines_allowed):
    """Split words into the fewest lines that fit, keeping line lengths even."""
    for count in range(1, lines_allowed + 1):
        best = None
        for cuts in combinations(range(1, len(words)), count - 1):
            bounds = (0, *cuts, len(words))
            lines = [" ".join(words[a:b]) for a, b in zip(bounds, bounds[1:])]
            widths = [face.getlength(line) for line in lines]
            if max(widths) > max_width:
                continue
            spread = max(widths) - min(widths)
            if best is None or spread < best[0]:
                best = (spread, lines)
        if best:
            return best[1]
    return None


def fit_title(title, max_width):
    """Largest size that fits in two lines, then three, then four at the smallest size."""
    words = title.split()
    for lines_allowed, sizes in ((2, range(136, 75, -4)), (3, range(104, 59, -4)), (4, range(76, 47, -4))):
        for size in sizes:
            face = font(size)
            lines = balanced_lines(words, face, max_width, lines_allowed)
            if lines:
                return face, size, lines
    # A single word too long for the card: draw it at the smallest size anyway
    return font(48), 48, [title]


def draw_card(title, out_path):
    im = blank_card().copy()
    mask = Image.new("L", (W, H))
    draw = ImageDraw.Draw(mask)

    add_marque(im, TOP, MARQUE_SIZE)

    # Center the title in the space between the marque and the clear strip
    face, size, lines = fit_title(title, W - 2 * PAD)
    leading = round(size * 1.06)
    top = TOP + MARQUE_SIZE
    y = top + (H - BOTTOM - top) / 2 - leading * (len(lines) - 1) / 2
    for line in lines:
        draw.text((W / 2, y), line, font=face, fill=255, anchor="mm")
        y += leading

    press(im, mask)
    save(im, out_path)


def draw_homepage():
    im = blank_card().copy()
    mask = Image.new("L", (W, H))
    draw = ImageDraw.Draw(mask)
    size = 62
    plain, detail = font(size, italic=False, weight=500, optical_size=32), font(size)

    add_marque(im, 118, 120)
    y = 352
    for line in HOMEPAGE_LINES:
        # Every second part sits between asterisks
        parts = [(text, detail if i % 2 else plain) for i, text in enumerate(line.split("*"))]
        x = (W - sum(face.getlength(text) for text, face in parts)) / 2
        for text, face in parts:
            draw.text((x, y), text, font=face, fill=255, anchor="ls")
            width = face.getlength(text)
            if face is detail:
                draw.rectangle((x, y + 11, x + width, y + 15), fill=255)
            x += width
        y += 96

    press(im, mask)
    save(im, HOMEPAGE_IMAGE)


def main():
    if "--homepage" in sys.argv[1:]:
        draw_homepage()
        print(f"Drew {HOMEPAGE_IMAGE.relative_to(ROOT)}")
        return
    if not MANIFEST.exists():
        sys.exit(f"{MANIFEST} not found. Run `jekyll build` first.")
    cards = json.loads(MANIFEST.read_text(encoding="utf-8"))
    for card in cards:
        draw_card(card["title"], SITE / card["path"].lstrip("/"))
    print(f"Drew {len(cards)} preview cards")


if __name__ == "__main__":
    main()
