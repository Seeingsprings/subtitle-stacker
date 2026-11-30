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

### Installation

#### Method 1: One-command installation with npx (recommended)

Requires [Node.js](https://nodejs.org/) (with npx) and Git. In Terminal (macOS/Linux) or PowerShell (Windows), run:

```bash
npx skills add https://github.com/Seeingsprings/subtitle-stacker.git --skill subtitle-stacker -g
```

Select the agents you use when prompted (such as Claude Code or Codex). The [Skills CLI](https://github.com/vercel-labs/skills) installs the skill in the appropriate user-level directory. Omit `-g` for a project-level installation.

#### Method 2: Clone with Git

Install [Git](https://git-scm.com/downloads), then choose the commands for your agent.

**macOS / Linux (Terminal):**

```bash
# Claude Code
mkdir -p ~/.claude/skills
git clone https://github.com/Seeingsprings/subtitle-stacker.git ~/.claude/skills/subtitle-stacker

# Codex
mkdir -p ~/.agents/skills
git clone https://github.com/Seeingsprings/subtitle-stacker.git ~/.agents/skills/subtitle-stacker
```

**Windows (PowerShell):**

```powershell
# Claude Code
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME\.claude\skills\subtitle-stacker"

# Codex
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME\.agents\skills\subtitle-stacker"
```

#### Method 3: Manual installation

1. Download the [ZIP of the repository](https://github.com/Seeingsprings/subtitle-stacker/archive/refs/heads/main.zip) and extract it.
2. Rename the extracted folder to `subtitle-stacker` and copy it into your agent's personal skills directory:

   | Agent | macOS / Linux | Windows |
   | --- | --- | --- |
   | Claude Code | `~/.claude/skills/` | `%USERPROFILE%\.claude\skills\` |
   | Codex | `~/.agents/skills/` | `%USERPROFILE%\.agents\skills\` |

3. Check that `SKILL.md` is directly inside the skill folder and that the script and requirements file are present:

   ```text
   subtitle-stacker/
   ├── SKILL.md
   ├── README.md
   ├── requirements.txt
   └── scripts/
       └── stack_subtitles.py
   ```

#### ChatGPT: Upload the skill

For accounts/workspaces with skill uploads enabled, download the skill ZIP from the [release page](https://github.com/Seeingsprings/subtitle-stacker/releases/tag/v0.1.0). In ChatGPT, go to **Plugins → Skills → Add → Upload from your computer**, then follow the prompts. See the [official guide](https://help.openai.com/en/articles/20001066-skills-in-chatgpt).

#### Verify installation

If the skill does not appear, reload skills or restart your agent. Select or invoke it as follows:

| Agent | Invocation |
| --- | --- |
| Claude Code | `/subtitle-stacker` |
| Codex | `$subtitle-stacker` or select it via `/skills` |
| ChatGPT | Select `subtitle-stacker` with `@` if available, or ask to use it |

The bundled script requires Python 3.9+ and Pillow (see `requirements.txt`). The agent also needs access to the screenshots and permission to run the script. Install the Python dependencies in its execution environment if needed.

[Claude Code skills documentation](https://code.claude.com/docs/en/skills) · [Codex skills documentation](https://developers.openai.com/codex/skills/)

### Usage

**Upload screenshots:** Attach two or more screenshots in dialogue order and ask:

```text
Use subtitle-stacker to stack these screenshots vertically.
Keep the first frame intact (remove only obvious outer padding).
Keep only the subtitle strips of later frames, preserve their order
and export one PNG.
```

**Use local image files:** Provide paths to the screenshots in your agent's working environment:

```text
Use subtitle-stacker to combine first.png, second.png, third.png
and fourth.png in that order. Save the result as result.png.
```

You can also specify the dialogue order in your request. The skill should preserve the original subtitles rather than rewriting or regenerating them.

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

### 安装

#### 方法一：通过 npx 一键安装（推荐）

先安装 [Node.js](https://nodejs.org/)（包含 npx）和 Git，然后在 macOS / Linux 终端或 Windows PowerShell 中运行：

```bash
npx skills add https://github.com/Seeingsprings/subtitle-stacker.git --skill subtitle-stacker -g
```

按提示选择你使用的 Agent（例如 Claude Code、Codex）。[Skills CLI](https://github.com/vercel-labs/skills) 会将技能安装到对应的用户级目录。若只想安装到当前项目，可去掉 `-g`。

#### 方法二：通过 Git 克隆

先安装 [Git](https://git-scm.com/downloads)，根据你使用的 Agent 选择对应的命令。

**macOS / Linux（终端）：**

```bash
# Claude Code
mkdir -p ~/.claude/skills
git clone https://github.com/Seeingsprings/subtitle-stacker.git ~/.claude/skills/subtitle-stacker

# Codex
mkdir -p ~/.agents/skills
git clone https://github.com/Seeingsprings/subtitle-stacker.git ~/.agents/skills/subtitle-stacker
```

**Windows（PowerShell）：**

```powershell
# Claude Code
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME\.claude\skills\subtitle-stacker"

# Codex
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME\.agents\skills\subtitle-stacker"
```

#### 方法三：手动安装

1. [下载本项目的 ZIP 文件](https://github.com/Seeingsprings/subtitle-stacker/archive/refs/heads/main.zip)并解压。
2. 将解压后的文件夹重命名为 `subtitle-stacker`，复制到对应 Agent 的个人技能目录：

   | Agent | macOS / Linux | Windows |
   | --- | --- | --- |
   | Claude Code | `~/.claude/skills/` | `%USERPROFILE%\.claude\skills\` |
   | Codex | `~/.agents/skills/` | `%USERPROFILE%\.agents\skills\` |

3. 确保 `SKILL.md` 直接位于技能文件夹中，并保留脚本与依赖文件：

   ```text
   subtitle-stacker/
   ├── SKILL.md                 # 技能定义文件
   ├── README.md                # 使用说明
   ├── requirements.txt         # Python 依赖
   └── scripts/
       └── stack_subtitles.py   # 字幕拼接脚本
   ```

#### ChatGPT：上传 Skill

如果账号或工作区支持技能上传，从 [Release 发布页](https://github.com/Seeingsprings/subtitle-stacker/releases/tag/v0.1.0)下载 Skill ZIP，然后进入 **Plugins → Skills → Add → Upload from your computer**，按提示完成安装。详见 [ChatGPT 官方帮助](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)。

#### 验证安装

如果技能尚未出现，请重新加载技能或重启 Agent，然后选择或调用：

| Agent | 调用方式 |
| --- | --- |
| Claude Code | `/subtitle-stacker` |
| Codex | `$subtitle-stacker`，或在 `/skills` 中选择 |
| ChatGPT | 如支持，可通过 `@` 选择 `subtitle-stacker`，也可直接要求使用该技能 |

运行拼接脚本需要 Python 3.9 或以上版本、Pillow（见 `requirements.txt`），以及 Agent 能读取图片、执行脚本的权限。如有必要，请在实际执行环境中安装 Python 依赖。

[Claude Code 技能文档](https://code.claude.com/docs/en/skills) · [Codex 技能文档](https://developers.openai.com/codex/skills/)

### 使用

**上传截图：** 按台词顺序上传两张或多张影视截图，然后输入：

```text
请使用 subtitle-stacker，把这些截图按上传顺序纵向拼接。
第一张保留完整电影画面（仅裁去明显的外围留边），
后续图片只保留底部中英文字幕区域，输出一张 PNG 图片。
```

**拼接本地图片文件：** 如果 Agent 可以读取本地文件，可以提供图片路径：

```text
请使用 subtitle-stacker，按 first.png、second.png、
third.png、fourth.png 的顺序拼接，输出 result.png。
```

也可以直接指定台词的先后顺序。Skill 会按照指定顺序裁剪并拼接原始画面，不重绘或改写字幕。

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
