# Subtitle Stacker

[简体中文](README.zh-CN.md)

An open-source Agent Skill and standalone Python tool for combining movie or TV screenshots into a clean, vertical subtitle image.

![Subtitle stacking diagram](examples/demo.svg)

## What it does

- Preserves the first screenshot in full by default.
- Crops subsequent screenshots to subtitle strips, keeping the supplied order.
- Matches widths without stretching and exports a PNG.
- Uses pixel-based cropping, not generative image editing.

```text
┌───────────────────┐
│ First full frame  │
│    Subtitle 1     │
├───────────────────┤
│    Subtitle 2     │
├───────────────────┤
│    Subtitle 3     │
└───────────────────┘
```

## Use as an Agent Skill

Download or clone this repository, and import the `subtitle-stacker` folder into a tool supporting Agent Skills. Follow your tool's installation instructions. A Python environment with Pillow and access to the input images is required to execute the script. See [SKILL.md](SKILL.md).

Example request: “Stack these screenshots in order, keeping the first frame and only the subtitles of the rest.”

## Use with Python

Install Python 3.9+ and the dependency:

```sh
python -m pip install -r requirements.txt
python scripts/stack_subtitles.py first.png second.png third.png --strip-height 145 -o result.png
```

For precise crops, supply one entry per image; coordinates are original-image pixels, with the bottom coordinate excluded.

```sh
python scripts/stack_subtitles.py first.png second.png third.png --crops full,760:920,755:920 -o result.png
```

Adjust crop coordinates to your actual screenshots. The script does not automatically detect subtitles. Preview results to avoid clipped text. If the first screenshot has clearly extraneous top or bottom padding, you can explicitly crop it using a coordinate range instead of `full`.

## Tests

```sh
python -m unittest discover -s tests -v
```

## License and contributions

MIT. Issues and pull requests are welcome. Use screenshots you have permission to share when contributing examples; the license covers the project, not third-party film images.
