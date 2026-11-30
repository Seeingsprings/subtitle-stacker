# Subtitle Stacker | 电影字幕纵向拼接

[English](#english) · [简体中文](#简体中文)

Turn movie screenshots into clean subtitle stacks, without redrawing the original frames.  
把连续影视截图拼成字幕长图，不重绘画面、不改写台词。

## How it works | 拼接原理

![Subtitle stacking workflow / 字幕拼接流程示意图](examples/demo.svg)

## Real example | 真实影视截图示例

### Input | 四张原始截图

*Interstellar (2014) · 星际穿越 — 4 screenshots, in reading order / 按从左到右、从上到下的顺序排列。*

![Four input screenshots from Interstellar / 星际穿越四张原始截图](examples/interstellar-inputs.jpg)

### Output | 一张完整拼接图

Keep the first video frame, remove outer black borders, and stack the next three subtitle strips. / 保留第一张完整电影画面，去除外围黑边，依次拼接后三张字幕条带。

![Stacked subtitle output / 星际穿越四句台词拼接成品](examples/interstellar-output.png)

[Download v0.1.0](https://github.com/Seeingsprings/subtitle-stacker/releases/tag/v0.1.0) · [MIT License](LICENSE)

## English

### What it does

- Keeps the first screenshot in full by default.
- Crops later screenshots to subtitle strips, preserving order and bilingual captions.
- Matches widths without stretching and exports a PNG.
- Uses exact pixel cropping, not generative image editing.

### Use as an Agent Skill

**ChatGPT:** If Skills are available in your account/workspace, download the [release ZIP](https://github.com/Seeingsprings/subtitle-stacker/releases/tag/v0.1.0), then use **Plugins → Skills → Add → Upload from your computer**. Follow the in-product instructions. Availability and menu labels may vary. [OpenAI Skills help](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

**Codex on macOS (Terminal):**

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME/.agents/skills/subtitle-stacker"
```

**Codex on Windows (PowerShell):**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME\.agents\skills\subtitle-stacker"
```

Restart Codex if the Skill is not discovered. In Codex, use `$subtitle-stacker` or `/skills` to select it. Other Agent Skills-compatible agents may use a different skill directory; follow that agent's documentation. A Python environment with Pillow and access to the screenshots is required to run the bundled script.

Example request: “Use subtitle-stacker. Keep the first screenshot in full, crop the remaining screenshots to their subtitle lines, preserve the order, and return one PNG.”

### Download and run without an agent

Install [Git](https://git-scm.com/downloads) and [Python 3.9+](https://www.python.org/downloads/).

**macOS (Terminal):**

```bash
git clone https://github.com/Seeingsprings/subtitle-stacker.git
cd subtitle-stacker
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/stack_subtitles.py first.png second.png third.png --strip-height 145 -o result.png
```

**Windows (PowerShell):**

```powershell
git clone https://github.com/Seeingsprings/subtitle-stacker.git
cd subtitle-stacker
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe scripts\stack_subtitles.py first.png second.png third.png --strip-height 145 -o result.png
```

Put your screenshots in the repository folder, or replace the filenames with their actual paths. Input order is output order. Quote paths containing spaces.

For exact crops, replace `--strip-height 145` with `--crops full,800:1080,800:1080` for 1920×1080 screenshots whose subtitles fit in those bottom strips. Crop coordinates are pixels in the original image and the end coordinate is excluded. Adjust them to your own screenshots. The script does **not** automatically detect subtitles; preview the result and adjust crops to avoid clipping text.

## 简体中文

### 功能介绍

Subtitle Stacker 是一个开源 Agent Skill，也是一款可独立运行的 Python 工具。它把连续的电影或剧集截图纵向拼成一张长图：第一张默认完整保留，后续截图只保留字幕区域，按上传顺序拼接，统一宽度并输出 PNG。它直接裁剪和拼接原始像素，不使用生成式 AI 重绘画面或字幕。

上方示例使用了用户提供并明确同意公开展示的《星际穿越》截图：第一张保留完整电影画面并去除外围黑边，第二至第四张只保留底部字幕条带。影视画面的权利仍归相应权利人所有。

### 导入 AI Agent

**ChatGPT：** 如果你的账号或工作区支持 Skills，先从 [v0.1.0 发布页](https://github.com/Seeingsprings/subtitle-stacker/releases/tag/v0.1.0)下载 ZIP，再按产品界面进入 **Plugins → Skills → Add → Upload from your computer** 上传，并按提示检查、确认安装。功能是否可用及菜单名称可能因账号和版本不同而变化。参阅 [OpenAI Skills 帮助](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)。

**Codex（Mac 终端）：**

```bash
mkdir -p "$HOME/.agents/skills"
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME/.agents/skills/subtitle-stacker"
```

**Codex（Windows PowerShell）：**

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME\.agents\skills\subtitle-stacker"
```

如果 Codex 没有发现 Skill，请重启 Codex。在 Codex 中输入 `$subtitle-stacker` 或通过 `/skills` 选择。其他兼容 Agent Skills 的工具可能使用不同的技能目录，请按对应工具的官方说明安装。运行附带脚本需要 Python、Pillow，以及 Agent 能够读取用户上传的截图。

上传截图后，可以这样要求 AI：

> 使用 subtitle-stacker。按上传顺序纵向拼接：第一张保留完整画面，后续图片只保留中英文字幕区域，输出一张 PNG。

### Windows / Mac 命令行下载与运行

先安装 [Git](https://git-scm.com/downloads) 和 [Python 3.9 或以上版本](https://www.python.org/downloads/)。

**Mac（终端）：**

```bash
git clone https://github.com/Seeingsprings/subtitle-stacker.git
cd subtitle-stacker
python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
.venv/bin/python scripts/stack_subtitles.py first.png second.png third.png --strip-height 145 -o result.png
```

**Windows（PowerShell）：**

```powershell
git clone https://github.com/Seeingsprings/subtitle-stacker.git
cd subtitle-stacker
py -3 -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe scripts\stack_subtitles.py first.png second.png third.png --strip-height 145 -o result.png
```

把截图放在项目目录中，或者把命令里的文件名替换成实际路径。文件名的先后顺序就是最终拼接顺序；路径包含空格时请加引号。

如果截图尺寸为 1920×1080，且后两张字幕完整位于底部 280 像素内，可以用下面的精确裁剪参数替换 `--strip-height 145`：

```bash
--crops full,800:1080,800:1080
```

裁剪坐标以原图像素为单位，结束坐标不包含在裁剪范围内。不同视频的字幕位置可能不同，需要按实际截图调整。当前版本**不会自动识别字幕位置**，请检查输出图，避免切掉字幕。

### 测试

安装依赖后，在项目根目录运行：

```bash
python -m unittest discover -s tests -v
```

### 许可证与影视截图说明

项目代码采用 MIT License，欢迎使用、修改和提交 Pull Request。MIT 许可不涵盖电影、电视剧截图本身。仓库中的演示截图由用户提供，并经用户明确同意用于公开示例；这不代表项目作者拥有影视画面的版权，也不代表其他人可不受限制地再利用这些画面。提交自己的示例时，请确认拥有相应分享权利。
