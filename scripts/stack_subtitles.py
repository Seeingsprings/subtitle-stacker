#!/usr/bin/env python3
"""Precisely stack screenshots with subtitle-only strips."""
import argparse
from pathlib import Path
from PIL import Image


def main():
    ap = argparse.ArgumentParser(description="Stack screenshots into a PNG")
    ap.add_argument("images", nargs="+", type=Path)
    ap.add_argument("--output", "-o", type=Path, default=Path("subtitle_stack.png"))
    ap.add_argument("--strip-height", type=int, default=145)
    ap.add_argument("--crops", help="Comma-separated full or top:bottom for each image")
    args = ap.parse_args()
    if len(args.images) < 2:
        ap.error("At least two screenshots are required")
    if args.strip_height <= 0:
        ap.error("Strip height must be positive")
    crops = args.crops.split(",") if args.crops else None
    if crops and len(crops) != len(args.images):
        ap.error("Provide one crop per screenshot")
    source = []
    for i, path in enumerate(args.images):
        with Image.open(path) as img:
            im = img.convert("RGB")
        if crops and not (i == 0 and crops[0] == "full"):
            try:
                top, bottom = (int(x) for x in crops[i].split(":"))
            except ValueError:
                ap.error(f"Invalid crop for image {i+1}; use top:bottom")
        elif i == 0:
            top, bottom = 0, im.height
        else:
            top, bottom = max(0, im.height - args.strip_height), im.height
        if not (0 <= top < bottom <= im.height):
            ap.error(f"Crop exceeds image {i+1} bounds")
        part = im.crop((0, top, im.width, bottom))
        if i > 0 and part.width != source[0].width:
            height = max(1, round(part.height * source[0].width / part.width))
            part = part.resize((source[0].width, height), Image.Resampling.LANCZOS)
        source.append(part)
    width = source[0].width
    height = sum(im.height for im in source)
    result = Image.new("RGB", (width, height))
    cursor = 0
    for part in source:
        result.paste(part, (0, cursor))
        cursor += part.height
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.save(args.output, "PNG", optimize=True)
    print(f"Saved: {args.output} ({width}x{height})")


if __name__ == "__main__":
    main()
