# Subtitle Stacker — 电影字幕纵向拼接

[English](README.md)

一个开源 Agent Skill，同时也是可独立运行的 Python 工具。将多张电影或剧集截图按顺序纵向合成一张图片：第一张默认完整保留，后续截图只保留字幕横条。统一宽度，无缝拼接，输出 PNG；不使用生成式 AI 重绘字幕或画面。

![Subtitle stacking diagram](examples/demo.svg)

## 作为 Skill 使用

下载或克隆仓库，将 subtitle-stacker 文件夹按所用 AI 工具的 Agent Skills 安装说明导入。执行脚本需要可访问原图且安装 Pillow 的 Python 环境。详见 [SKILL.md](SKILL.md)。

示例指令：「按顺序拼接这些截图，保留第一张完整画面，之后只保留台词。」

## 独立运行

安装 Python 3.9+，执行：

```sh
python -m pip install -r requirements.txt
python scripts/stack_subtitles.py first.png second.png third.png --strip-height 145 -o result.png
```

默认保留后续图片底部 145 像素。可按原图实际字幕位置指定裁剪区间：

```sh
python scripts/stack_subtitles.py first.png second.png third.png --crops full,760:920,755:920 -o result.png
```

坐标为原图垂直像素范围，结束坐标不包含。首图也可明确指定上下边距裁剪范围。脚本并不自动识别字幕，请预览并调整参数，避免截断文字。

## 测试

```sh
python -m unittest discover -s tests -v
```

## 开源许可

MIT License。欢迎提交 Issue 和 Pull Request。请仅分享有权公开的演示截图；代码许可不覆盖第三方影视画面。
