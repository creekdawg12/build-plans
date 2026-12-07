#!/usr/bin/env python3
"""Cut a card cover (960 x 720, 4:3) from one of a plan's own images.

    python3 tools/make_cover.py hero.png the-plan
    python3 tools/make_cover.py hero.png the-plan --x0 0.2 --x1 1.0 --y 0.5

Writes covers/the-plan.jpg. The crop spans x0 to x1 of the image's width (0 to 1)
and is centered at y of its height. With no options it takes the full width,
centered. Use a render or photo from the plan itself. No photos from the web.

Needs: pip install Pillow
"""
import os
import sys

from PIL import Image


def main():
    args = sys.argv[1:]
    opts = {"--x0": 0.0, "--x1": 1.0, "--y": 0.5}
    plain = []
    i = 0
    while i < len(args):
        if args[i] in opts:
            opts[args[i]] = float(args[i + 1])
            i += 2
        else:
            plain.append(args[i])
            i += 1
    if len(plain) != 2:
        sys.exit(__doc__)
    src, slug = plain
    root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    dst = os.path.join(root, "covers", slug + ".jpg")

    im = Image.open(src).convert("RGB")
    w, h = im.size
    cw = (opts["--x1"] - opts["--x0"]) * w
    ch = cw * 3 / 4
    if ch > h:                              # too wide for its height: narrow the crop
        ch = h
        cw = ch * 4 / 3
    left = min(max(0, opts["--x0"] * w), w - cw)
    top = min(max(0, opts["--y"] * h - ch / 2), h - ch)
    crop = im.crop((int(left), int(top), int(left + cw), int(top + ch)))
    crop.resize((960, 720), Image.LANCZOS).save(dst, "JPEG", quality=84, progressive=True, optimize=True)
    print(f'Wrote covers/{slug}.jpg  ({os.path.getsize(dst) / 1000:.0f} KB)')
    print(f'For plans.json:  "cover": "covers/{slug}.jpg"')


if __name__ == "__main__":
    main()
