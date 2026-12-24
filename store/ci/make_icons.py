#!/usr/bin/env python3
"""Create Android launcher icons from icon-512x512.png.

Usage: python3 make_icons.py <res_dir> <icon_512.png>
"""
import sys
from PIL import Image, ImageDraw

res_dir, icon_path = sys.argv[1], sys.argv[2]
src = Image.open(icon_path).convert("RGBA")
W, H = src.size
p = src.load()
for y in range(H):
    for x in range(W):
        r, g, b, a = p[x, y]
        if r > 243 and g > 243 and b > 243:
            p[x, y] = (r, g, b, 0)

sq = src.resize((512, 512), Image.LANCZOS)
dens = {"mdpi": 1, "hdpi": 1.5, "xhdpi": 2, "xxhdpi": 3, "xxxhdpi": 4}
for d, f in dens.items():
    full = int(48 * f)
    sq.resize((full, full), Image.LANCZOS).save(f"{res_dir}/mipmap-{d}/ic_launcher.png")
    mask = Image.new("L", (full, full), 0)
    ImageDraw.Draw(mask).ellipse((0, 0, full - 1, full - 1), fill=255)
    r = Image.new("RGBA", (full, full), (0, 0, 0, 0))
    r.paste(sq.resize((full, full), Image.LANCZOS), (0, 0), mask)
    r.save(f"{res_dir}/mipmap-{d}/ic_launcher_round.png")
    fg = int(108 * f)
    sq.resize((fg, fg), Image.LANCZOS).save(f"{res_dir}/mipmap-{d}/ic_launcher_foreground.png")

with open(f"{res_dir}/values/ic_launcher_background.xml", "w") as fp:
    fp.write(
        '<?xml version="1.0" encoding="utf-8"?>\n<resources>\n'
        '    <color name="ic_launcher_background">#6820A8</color>\n</resources>\n'
    )
print("icons written to", res_dir)
