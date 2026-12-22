#!/usr/bin/env python3
"""ورقة لقطات: إطار من كل ثانية في صورة واحدة للمراجعة.

الاستخدام:
  1) صدّر إطارًا لكل ثانية من Remotion (30fps مثلًا):
     for s in $(seq 0 59); do npx remotion still src/index.ts MyComp "frames/$s.png" --frame=$((s*30)) --scale=0.25; done
     أو من المتصفح: صوّر الإطارات بأي طريقة واحفظها مرقمة.
  2) python3 contact_sheet.py frames/ sheet.png [--cols 6] [--width 320]

يرتب الملفات رقميًا ويكتب رقم الثانية فوق كل إطار.
"""
import argparse
import re
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont


def num_key(p: Path):
    m = re.findall(r"\d+", p.stem)
    return int(m[-1]) if m else 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("frames_dir")
    ap.add_argument("out")
    ap.add_argument("--cols", type=int, default=6)
    ap.add_argument("--width", type=int, default=320)
    a = ap.parse_args()

    files = sorted(
        [p for p in Path(a.frames_dir).iterdir() if p.suffix.lower() in {".png", ".jpg", ".jpeg"}],
        key=num_key,
    )
    if not files:
        sys.exit("no frames found")

    first = Image.open(files[0])
    w = a.width
    h = round(first.height * w / first.width)
    pad, label = 8, 22
    rows = (len(files) + a.cols - 1) // a.cols
    sheet = Image.new("RGB", (a.cols * (w + pad) + pad, rows * (h + pad + label) + pad), (235, 237, 242))
    draw = ImageDraw.Draw(sheet)
    try:
        font = ImageFont.truetype("/System/Library/Fonts/Supplemental/Arial.ttf", 16)
    except OSError:
        font = ImageFont.load_default()

    for i, f in enumerate(files):
        im = Image.open(f).convert("RGB").resize((w, h))
        r, c = divmod(i, a.cols)
        x = pad + c * (w + pad)
        y = pad + r * (h + pad + label)
        draw.text((x, y), f"{num_key(f)}s", fill=(32, 43, 93), font=font)
        sheet.paste(im, (x, y + label))
        draw.rectangle([x - 1, y + label - 1, x + w, y + label + h], outline=(200, 204, 214))

    sheet.save(a.out)
    print(f"{len(files)} frames -> {a.out} ({sheet.width}x{sheet.height})")


if __name__ == "__main__":
    main()
