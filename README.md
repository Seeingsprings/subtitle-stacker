# Subtitle Stacker | 电影字幕纵向拼接

一个用于电影、电视剧字幕截图拼接的开源 Agent Skill，也是一款可独立运行的 Python 工具。

将多张连续影视截图纵向拼成一张字幕长图，保留第一张完整电影画面，其余截图只保留字幕区域。不重绘画面，不改写台词。

[下载 v0.1.0](https://github.com/Seeingsprings/subtitle-stacker/releases/tag/v0.1.0) · [MIT License](LICENSE)

## How it works | 拼接原理

![Subtitle stacking workflow / 字幕拼接流程示意图](examples/demo.svg)

## Real example | 真实影视截图示例

### Input | 四张原始截图

*Interstellar (2014) · 星际穿越 — 4 screenshots, in reading order / 按从左到右、从上到下的顺序排列。*

![Four input screenshots from Interstellar / 星际穿越四张原始截图](examples/interstellar-inputs.jpg)

### Output | 一张完整拼接图

Keep the first video frame, remove outer black borders, and stack the next three subtitle strips. / 保留第一张完整电影画面，去除外围黑边，依次拼接后三张字幕条带。

![Stacked subtitle output / 星际穿越四句台词拼接成品](examples/interstellar-output.png)




## 安装

### 方法一：通过 npx 一键安装（推荐）

先安装 [Node.js](https://nodejs.org/)（包含 npx）和 [Git](https://git-scm.com/downloads)，然后在终端中运行：

```bash
npx skills add https://github.com/Seeingsprings/subtitle-stacker.git --skill subtitle-stacker -g
```

适用于 macOS、Linux 和 Windows。

按照提示选择 Claude Code、Codex 或其他受支持的 Agent。[Skills CLI](https://github.com/vercel-labs/skills) 会将技能安装到对应的目录。

`-g` 表示全局安装。如果只希望在当前项目中使用，可以省略该参数。

### 方法二：通过 Git 克隆

根据操作系统和使用的 Agent，选择对应的安装命令。

#### macOS / Linux（终端）

Claude Code：

```bash
mkdir -p ~/.claude/skills
git clone https://github.com/Seeingsprings/subtitle-stacker.git ~/.claude/skills/subtitle-stacker
```

Codex：

```bash
mkdir -p ~/.agents/skills
git clone https://github.com/Seeingsprings/subtitle-stacker.git ~/.agents/skills/subtitle-stacker
```

#### Windows（PowerShell）

Claude Code：

```powershell
New-Item -ItemType Directory -Force "$HOME\.claude\skills" | Out-Null
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME\.claude\skills\subtitle-stacker"
```

Codex：

```powershell
New-Item -ItemType Directory -Force "$HOME\.agents\skills" | Out-Null
git clone https://github.com/Seeingsprings/subtitle-stacker.git "$HOME\.agents\skills\subtitle-stacker"
```

### 方法三：手动安装

1. [下载本项目的 ZIP 文件](https://github.com/Seeingsprings/subtitle-stacker/archive/refs/heads/main.zip)并解压。
2. 将解压后的文件夹重命名为 `subtitle-stacker`。
3. 将文件夹复制到对应 Agent 的个人技能目录。

| Agent | macOS / Linux | Windows |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `%USERPROFILE%\.claude\skills\` |
| Codex | `~/.agents/skills/` | `%USERPROFILE%\.agents\skills\` |

4. 确保技能文件夹中至少包含以下文件：

```text
subtitle-stacker/
├── SKILL.md                 # 技能定义文件
├── README.md                # 项目说明
├── requirements.txt         # Python 依赖
└── scripts/
    └── stack_subtitles.py   # 字幕拼接脚本
```

注意：不要只复制 `SKILL.md`，拼接脚本及依赖文件也需要保留。

### 在 ChatGPT 中安装

如果你的 ChatGPT 账号或工作区支持 Skills：

1. 前往 [Release 发布页](https://github.com/Seeingsprings/subtitle-stacker/releases/tag/v0.1.0)，下载 Skill ZIP 文件。
2. 打开 ChatGPT 的 Plugins（插件）页面。
3. 选择 Skills。
4. 点击 Add → Upload from your computer。
5. 上传 ZIP 文件，按照提示完成安装。

具体功能的可用性取决于账号及工作区设置。

参阅：[ChatGPT Skills 官方文档](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)。

### 验证安装

安装完成后，如果技能没有出现，请重新加载技能或重启 Agent。

| Agent | 调用方式 |
| --- | --- |
| Claude Code | `/subtitle-stacker` |
| Codex | `$subtitle-stacker` |
| ChatGPT | 通过 `@` 选择技能，或直接要求使用该技能 |

运行拼接脚本需要 Python 3.9 或以上版本（推荐使用较新的受支持版本）、Pillow，以及 Agent 读取图片和执行脚本的权限。

如果执行环境缺少 Pillow，请在技能目录下安装依赖：

```bash
python -m pip install -r requirements.txt
```

## 使用

### 上传截图

将两张或多张影视截图上传给 Agent，然后输入：

```text
请使用 subtitle-stacker，将这些图片按照上传顺序纵向拼接。

第一张保留完整电影画面，后续图片只保留字幕区域，
最终输出一张 PNG 图片。
```

### 指定台词顺序

如果截图的上传顺序与台词顺序不同，可以直接说明希望采用的拼接顺序。

```text
请使用 subtitle-stacker 拼接这些截图，
按照我指定的台词顺序排列。

第一张保留完整画面，其余图片只保留字幕。
```

### 拼接本地图片

如果 Agent 可以访问本地文件，也可以直接指定文件名：

```text
请使用 subtitle-stacker，依次拼接
first.png、second.png、third.png、fourth.png，
输出 result.png。
```

## 不使用 Agent：通过 Python 命令行运行

Subtitle Stacker 也可以作为独立的 Python 工具使用，无需安装任何 AI Agent。

请先安装：

- [Git](https://git-scm.com/downloads)
- [Python 3.9 或以上版本](https://www.python.org/downloads/)

### macOS / Linux

在终端中运行：

```bash
git clone https://github.com/Seeingsprings/subtitle-stacker.git
cd subtitle-stacker

python3 -m venv .venv
.venv/bin/python -m pip install -r requirements.txt
```

将截图放入项目目录，然后运行：

```bash
.venv/bin/python scripts/stack_subtitles.py first.png second.png third.png fourth.png --strip-height 145 -o result.png
```

### Windows

在 PowerShell 中运行：

```powershell
git clone https://github.com/Seeingsprings/subtitle-stacker.git
cd subtitle-stacker

py -3 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
```

将截图放入项目目录，然后运行：

```powershell
.\.venv\Scripts\python.exe scripts\stack_subtitles.py first.png second.png third.png fourth.png --strip-height 145 -o result.png
```

运行完成后，项目目录中将生成 `result.png`。

图片文件名的排列顺序即最终拼接顺序。如果文件路径包含空格，请使用引号。

### 参数说明

| 参数 | 用途 |
| --- | --- |
| `--strip-height` | 设置后续截图从底部保留的像素高度，默认为 145 |
| `--crops` | 分别指定每张图片的垂直裁剪范围 |
| `-o` / `--output` | 指定输出 PNG 的文件名或路径 |

例如，四张输入图片的尺寸均为 1920×1080，后三张的字幕完整位于底部 280 像素以内，可以使用：

```bash
python scripts/stack_subtitles.py first.png second.png third.png fourth.png --crops "full,800:1080,800:1080,800:1080" -o result.png
```

其中，`full` 表示完整保留第一张截图，`800:1080` 表示从原图纵向第 800 像素裁剪至第 1080 像素（不包含结束坐标）。

如果需要裁去第一张截图的外围留边，也可以将 `full` 替换为实际裁剪坐标。

不同视频的字幕位置可能不同，请根据实际画面调整参数，确保中英文字幕完整保留。

## 注意事项

- 建议使用同一部影视作品、同一场景的连续截图，以获得更自然的拼接效果。
- Python 脚本本身不会自动识别字幕位置，需要手动指定裁剪参数；使用 Agent Skill 时，可由具备图像分析能力的 Agent 判断字幕区域。
- 只有在确认属于画面外的留边时，才应裁去首图的上下边缘。
- 拼接过程不会生成、翻译或改写原有字幕。

## 测试

安装依赖后，在项目根目录运行：

```bash
python -m unittest discover -s tests -v
```

## 许可证

本项目代码采用 [MIT License](LICENSE)，欢迎使用、修改、分享及提交 Pull Request。

仓库中的影视截图仅用于展示字幕拼接效果。相关影视画面、字幕及其他素材的权利归各自权利人所有，不属于本项目 MIT 许可证的授权范围。
