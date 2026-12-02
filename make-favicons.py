"""Renders the }I{ logo into the favicon PNGs + favicon.ico, and standalone logo PNGs in items/logo/.

The I is centered on the braces' measured ink (same rule as the CSS logo):
gap 0, I height 80% of brace ink, serif 0.18em, stroke 0.05em.
Run: python make-favicons.py
"""
import os
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

# JetBrains Mono, installed system-wide or per-user
FONTS = next(p for p in (Path("C:/Windows/Fonts"), Path(os.environ["LOCALAPPDATA"]) / "Microsoft/Windows/Fonts")
             if (p / "JetBrainsMono-Light.ttf").exists())
OUT = Path(__file__).parent / "items" / "favicon_new"
LOGO_OUT = Path(__file__).parent / "items" / "logo"
BG, FG = (17, 17, 17, 255), (250, 250, 249, 255)


def ink(font, ch):
    """Glyph ink box relative to its left-baseline origin (getbbox gives the advance box horizontally)."""
    im = Image.new("L", (2000, 2000))
    ImageDraw.Draw(im).text((500, 1500), ch, font=font, fill=255, anchor="ls")
    l, t, r, b = im.getbbox()
    return l - 500, t - 1500, r - 500, b - 1500


def icon(size, weight="Light", fill=0.68, radius=0.22, stroke_scale=1.0, bg=BG, fg=FG):
    """bg=None gives a transparent background."""
    SS = max(1, min(8, 4096 // size))  # supersample, then downscale for clean anti-aliasing
    S = size * SS
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if bg:
        d.rounded_rectangle((0, 0, S - 1, S - 1), radius=S * radius, fill=bg)

    # font size so  } + I + {  ink spans `fill` of the icon
    probe = ImageFont.truetype(str(FONTS / f"JetBrainsMono-{weight}.ttf"), 1000)
    l1, t1, r1, b1 = ink(probe, "}")
    l2, _, r2, _ = ink(probe, "{")
    i_w = 0.18 * 1000
    span = (r1 - l1) + i_w + (r2 - l2)
    fs = fill * S * 1000 / span
    font = ImageFont.truetype(str(FONTS / f"JetBrainsMono-{weight}.ttf"), round(fs))
    k = fs / 1000

    l1, t1, r1, b1 = (v * k for v in (l1, t1, r1, b1))
    l2, r2 = l2 * k, r2 * k
    ink_mid = (t1 + b1) / 2                    # relative to baseline (negative = above)
    base = S / 2 - ink_mid                     # brace ink centered vertically
    x0 = (S - (r1 - l1) - i_w * k - (r2 - l2)) / 2

    d.text((x0 - l1, base), "}", font=font, fill=fg, anchor="ls")
    i_left = x0 + (r1 - l1)
    iw, ih = i_w * k, 0.8 * (b1 - t1)
    st = max(0.05 * fs * stroke_scale, SS if size <= 32 else 0)  # >= 1px at small sizes
    top = S / 2 - ih / 2
    d.rectangle((i_left + iw / 2 - st / 2, top, i_left + iw / 2 + st / 2, top + ih), fill=fg)
    d.rectangle((i_left, top, i_left + iw, top + st), fill=fg)
    d.rectangle((i_left, top + ih - st, i_left + iw, top + ih), fill=fg)
    d.text((i_left + iw - l2, base), "{", font=font, fill=fg, anchor="ls")
    return img.resize((size, size), Image.LANCZOS)


if __name__ == "__main__":
    small = dict(weight="Regular", stroke_scale=1.3)
    icons = {
        "favicon-16x16.png": icon(16, fill=0.82, **small),
        "favicon-32x32.png": icon(32, **small),
        "apple-touch-icon.png": icon(180, radius=0),  # iOS rounds the corners itself
        "android-chrome-192x192.png": icon(192),
        "mstile-150x150.png": icon(150),
    }
    for name, im in icons.items():
        im.save(OUT / name)
    icons["favicon-32x32.png"].save(OUT / "favicon.ico", sizes=[(16, 16), (32, 32)],
                                    append_images=[icons["favicon-16x16.png"]])
    print("wrote", ", ".join(icons), "+ favicon.ico")

    # standalone logos: transparent and cropped to the glyphs (plus a small margin), and a square avatar
    LOGO_OUT.mkdir(exist_ok=True)
    for name, color in (("logo-black.png", BG), ("logo-white.png", FG)):
        im = icon(2048, fill=0.95, bg=None, fg=color)
        l, t, r, b = im.getbbox()
        m = round((b - t) * 0.06)
        im.crop((l - m, t - m, r + m, b + m)).save(LOGO_OUT / name)
    icon(1024, radius=0).save(LOGO_OUT / "logo-avatar-1024.png")
    print("wrote items/logo/: logo-black.png, logo-white.png, logo-avatar-1024.png")
