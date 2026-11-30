#!/usr/bin/env python3
"""首图完整、后续字幕区纵向拼接；支持 OCR 建议裁剪和执行前确认。"""
import argparse
from pathlib import Path
from PIL import Image
from subtitle_detection import DetectionError, detect_subtitle, obvious_dark_borders, resolve_language


def crop_range(value, height, index):
    if index == 0 and value == "full":
        return 0, height
    try:
        top, bottom = (int(n) for n in value.split(":"))
    except (ValueError, AttributeError):
        raise ValueError(f"第 {index+1} 张裁剪参数应为 top:bottom（首图可用 full）")
    if not 0 <= top < bottom <= height:
        raise ValueError(f"第 {index+1} 张裁剪范围超出图片高度：{top}:{bottom}")
    return top, bottom


def main():
    ap = argparse.ArgumentParser(description="首张全图、其余字幕区纵向拼接为 PNG")
    ap.add_argument("images", nargs="+", type=Path, help="按目标顺序传入至少两张图片")
    ap.add_argument("--output", "-o", type=Path, default=Path("subtitle_stack.png"))
    mode = ap.add_mutually_exclusive_group()
    mode.add_argument("--strip-height", type=int, default=None, help="其余截图从底部保留的像素数（默认 145）")
    mode.add_argument("--crops", help="逗号分隔，每图一个 top:bottom（首图可用 full）")
    mode.add_argument("--auto", action="store_true", help="用本地 Tesseract 估计字幕区域；先展示方案并要求确认")
    ap.add_argument("--ocr-lang", help="OCR 语言，如 chi_sim+eng；默认使用已安装的中英文包")
    ap.add_argument("--plan", action="store_true", help="只显示顺序、裁剪计划，不生成图片")
    ap.add_argument("--confirm-order", action="store_true", help="手动模式也在保存前等待明确确认")
    args = ap.parse_args()
    if len(args.images) < 2:
        ap.error("至少传入两张截图")
    if args.strip_height is not None and args.strip_height <= 0:
        ap.error("--strip-height 必须大于 0")
    if args.ocr_lang and not args.auto:
        ap.error("--ocr-lang 仅用于 --auto")
    crops = args.crops.split(",") if args.crops else None
    if crops and len(crops) != len(args.images):
        ap.error("--crops 的项目数必须与截图数相同")
    if args.auto:
        try:
            language = resolve_language(args.ocr_lang)
        except DetectionError as exc:
            ap.error(str(exc))
        print(f"OCR 语言：{language}；建议范围可能遗漏字幕，请核对原图。")
    source = []
    plans = []
    for i, path in enumerate(args.images):
        try:
            with Image.open(path) as img:
                im = img.convert("RGB")
            excerpt = ""
            if args.auto:
                try:
                    auto_top, auto_bottom, excerpt = detect_subtitle(im, language)
                except DetectionError as exc:
                    if i != 0:
                        raise DetectionError(f"{path.name}：{exc}") from exc
                    # The first frame is complete, so missed OCR cannot clip it.
                    excerpt = "首图字幕未能辨认"
                if i == 0:
                    top, bottom = 0, im.height
                    if excerpt != "首图字幕未能辨认":
                        frame_top, frame_bottom = obvious_dark_borders(im)
                        if frame_top < auto_top and frame_bottom >= auto_bottom:
                            top, bottom = frame_top, frame_bottom
                else:
                    top, bottom = auto_top, auto_bottom
            elif crops:
                top, bottom = crop_range(crops[i], im.height, i)
            elif i == 0:
                top, bottom = 0, im.height
            else:
                top, bottom = max(0, im.height - (args.strip_height or 145)), im.height
            source.append(im)
            plans.append((path, top, bottom, excerpt))
        except (OSError, DetectionError, ValueError) as exc:
            ap.error(str(exc))
    if args.plan or args.auto or args.confirm_order:
        print("拟定拼接顺序（由上到下）：")
        for i, (path, top, bottom, excerpt) in enumerate(plans, 1):
            desc = ("首图（建议去除外围留边）" if (top != 0 or bottom != source[0].height) else "首图（完整保留）") if i == 1 else "字幕条带"
            text = f"；OCR 参考：{excerpt}" if excerpt else ""
            print(f"{i}. {path} — {desc}，裁剪 {top}:{bottom}{text}")
        print("精确裁剪参数：--crops " + ",".join(f"{top}:{bottom}" for _, top, bottom, _ in plans))
        if args.plan:
            print("仅预览计划，未生成图片。")
            return
        try:
            answer = input("确认顺序和字幕裁剪范围后输入 yes 或 确认；其他输入取消：").strip().lower()
        except (EOFError, KeyboardInterrupt):
            answer = ""
        if answer not in ("yes", "确认"):
            print("已取消，未生成图片。")
            return
    width = source[0].width
    parts = []
    for im, (_, top, bottom, _) in zip(source, plans):
        part = im.crop((0, top, im.width, bottom))
        if part.width != width:
            part = part.resize((width, max(1, round(part.height * width / part.width))), Image.Resampling.LANCZOS)
        parts.append(part)
    height = sum(im.height for im in parts)
    result = Image.new("RGB", (width, height))
    cursor = 0
    for part in parts:
        result.paste(part, (0, cursor))
        cursor += part.height
    args.output.parent.mkdir(parents=True, exist_ok=True)
    result.save(args.output, "PNG", optimize=True)
    print(f"已保存：{args.output}（{width}×{height}）")


if __name__ == "__main__":
    main()
