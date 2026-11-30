"""Conservative local OCR subtitle-band proposals; never rewrites image text."""
import csv
import io
import shutil
import subprocess
from collections import defaultdict

from PIL import Image


class DetectionError(RuntimeError):
    pass


def resolve_language(requested=None):
    if not shutil.which("tesseract"):
        raise DetectionError("未找到 Tesseract。请安装 Tesseract 及字幕语言包，或改用 --crops。")
    try:
        proc = subprocess.run(["tesseract", "--list-langs"], capture_output=True,
                              text=True, check=True, timeout=10)
    except (subprocess.SubprocessError, OSError) as exc:
        raise DetectionError(f"无法读取 Tesseract 语言包：{exc}") from exc
    installed = set(proc.stdout.splitlines()[1:])
    if requested:
        missing = set(requested.split("+")) - installed
        if missing:
            raise DetectionError("缺少 OCR 语言包：" + ", ".join(sorted(missing)))
        return requested
    chosen = [lang for lang in ("chi_sim", "chi_tra", "eng") if lang in installed]
    if not chosen:
        raise DetectionError("未发现简体中文、繁体中文或英文 OCR 语言包；请指定 --ocr-lang。")
    return "+".join(chosen)


def obvious_dark_borders(image):
    """Suggest paired, broad, near-uniform dark margins, else keep full frame."""
    width, height = image.size
    limit = int(height * .24)
    minimum = max(16, int(height * .025))
    if limit < minimum:
        return 0, height
    def edge_run(indices):
        count = 0
        for y in indices:
            channels = image.crop((0, y, width, y+1)).getextrema()
            if any(hi > 42 or hi-lo > 40 for lo, hi in channels):
                break
            count += 1
        return count
    top = edge_run(range(limit))
    lower = edge_run(range(height-1, height-limit-1, -1))
    if (minimum <= top < limit and minimum <= lower < limit
            and abs(top-lower) <= max(12, int(height*.04))):
        return top, height-lower
    return 0, height


def detect_subtitle(image, language):
    """Return a proposed (top, bottom, excerpt) or raise on insufficient evidence.

    Search central lower portion of the frame. Group credible OCR words into
    lines, prioritize a central bottom line and merge neighboring lines.
    A generous reserve above a single detected line helps preserve adjacent
    bilingual subtitles, but cannot guarantee completeness.
    """
    width, height = image.size
    left = int(width * .05)
    offset = int(height * .45)
    roi = image.crop((left, offset, width - left, height))
    scale = min(2.0, 2300 / max(1, roi.width))
    roi = roi.resize((max(1, round(roi.width * scale)),
                      max(1, round(roi.height * scale))), Image.Resampling.LANCZOS)
    sx = roi.width / (width - 2 * left)
    sy = roi.height / (height - offset)
    data = io.BytesIO()
    roi.save(data, "PNG")
    try:
        proc = subprocess.run(
            ["tesseract", "stdin", "stdout", "-l", language, "--psm", "11", "tsv"],
            input=data.getvalue(), capture_output=True, check=True, timeout=45
        )
    except (subprocess.SubprocessError, OSError) as exc:
        raise DetectionError(f"OCR 执行失败：{exc}") from exc

    grouped = defaultdict(list)
    for row in csv.DictReader(io.StringIO(proc.stdout.decode("utf-8", errors="replace")),
                              delimiter="\t"):
        try:
            word = (row.get("text") or "").strip()
            if row["level"] != "5" or not any(c.isalnum() for c in word):
                continue
            confidence = float(row["conf"])
            x = left + int(row["left"]) / sx
            y = offset + int(row["top"]) / sy
            w = int(row["width"]) / sx
            h = int(row["height"]) / sy
            if confidence < 45 or not (.006 * height <= h <= .11 * height):
                continue
            key = tuple(row[name] for name in ("block_num", "par_num", "line_num"))
            grouped[key].append((x, y, x+w, y+h, confidence, word))
        except (ValueError, KeyError, TypeError):
            continue
    lines = []
    for words in grouped.values():
        x1 = min(w[0] for w in words)
        y1 = min(w[1] for w in words)
        x2 = max(w[2] for w in words)
        y2 = max(w[3] for w in words)
        text = " ".join(w[5] for w in sorted(words))
        confidence = sum(w[4] for w in words) / len(words)
        count = sum(c.isalnum() for c in text)
        cjk = sum("\u3400" <= c <= "\u9fff" for c in text)
        # Reject likely logos, stray marks and far-side objects. Short genuine
        # subtitles can fail closed; give the user the manual-crop alternative.
        if (confidence < 55 or (count < 4 and cjk < 2)
                or not (.25 * width <= (x1+x2)/2 <= .75 * width)
                or not (.55 * height <= y1 < y2 <= height)
                or y2-y1 > .13 * height):
            continue
        lines.append((x1, y1, x2, y2, text))
    if not lines:
        raise DetectionError("未找到可信的字幕行；请使用 --crops 指定实际字幕范围。")
    # Anchor near the bottom, merging adjacent lines with reasonable overlap.
    anchor = max(lines, key=lambda line: line[3])
    selected = [anchor]
    top, bottom = anchor[1], anchor[3]
    for line in sorted(lines, key=lambda line: line[3], reverse=True):
        if line == anchor:
            continue
        if (line[1] < top and line[3] >= top - .065 * height
                and bottom - line[1] <= .20 * height
                and abs((line[0]+line[2])/2 - (anchor[0]+anchor[2])/2) <= .20 * width):
            selected.append(line)
            top = min(top, line[1])
    # A single detected line may be only the English half of bilingual captions.
    # Reserve one extra line above and explicitly ask the user to verify.
    margin_top = max(8, round(height * (.075 if len(selected) == 1 else .023)))
    margin_bottom = max(5, round(height * .02))
    start, end = max(0, int(top)-margin_top), min(height, round(bottom)+margin_bottom)
    _, frame_end = obvious_dark_borders(image)
    # Trim only uniform outer padding beyond the OCR line, not visible text.
    if bottom + 3 <= frame_end < end:
        end = frame_end
    if end - start > .32 * height:
        raise DetectionError("字幕候选范围过宽，可能误识别画面文字；请手动指定 --crops。")
    excerpt = " / ".join(line[4] for line in sorted(selected, key=lambda line: line[1]))
    return start, end, excerpt[:120]
