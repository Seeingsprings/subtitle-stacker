# Subtitle Stacker | 电影字幕纵向拼接 Skill

**Subtitle Stacker 是一个开源 Agent Skill**，适用于 Claude Code、Codex 和支持 Skill 安装的 ChatGPT，也可作为独立 Python 工具运行。

将多张连续影视截图纵向拼成一张字幕长图，自动定位字幕区域，并在执行前确认台词顺序。保留第一张完整电影画面，其余截图只保留字幕区域；不重绘画面，不改写台词。

[下载 v0.2.0](https://github.com/Seeingsprings/subtitle-stacker/releases/tag/v0.2.0) · [MIT License](LICENSE)

## 功能特点

- **自动定位字幕**：分析每张截图的字幕位置，独立计算裁剪范围，尽量保留完整的中英文及多行字幕。
- **执行前确认顺序**：先展示拟定的从上到下拼接顺序，等待用户明确确认；调整顺序后重新确认。
- 首图保留完整电影画面，仅在明确判断为外围留边时裁切。
- 保留原始图像和字幕，等比例统一宽度，输出 PNG。
- 支持 Agent 视觉分析，也支持独立命令行的可选本地 OCR 自动定位和手动裁剪。

## 拼接原理

![字幕拼接流程示意图](examples/demo.svg)

Agent 工作流程：上传截图 → 自动检查字幕位置 → 展示拼接顺序 → 等待用户确认 → 精确裁剪拼接 → 输出 PNG。

## 真实影视截图示例

### 输入：四张原始截图

以《星际穿越》（Interstellar，2014）为例，四张截图按从左到右、从上到下的顺序排列。

![星际穿越四张原始截图](examples/interstellar-inputs.jpg)

### 输出：一张完整拼接图

保留第一张完整电影画面，裁去明确的外围留边，依次拼接后三张字幕条带。

![星际穿越四句台词拼接成品](examples/interstellar-output.png)

## 安装 Agent Skill

根据你使用的工具选择一种安装方式即可，不需要重复安装。如果只想使用 Python，请直接查看[独立命令行工具](#独立命令行工具)。

| 使用环境 | 推荐安装方式 |
| --- | --- |
| Claude Code、Codex 等本地 Agent | npx 一键安装 |
| ChatGPT | 上传 Skill ZIP |
| 不使用 npx 的本地 Agent | Git 克隆或手动解压 |

### 方式一：npx 一键安装（推荐）

适用于 Windows、macOS 和 Linux 上的 Claude Code、Codex 等受支持的 Agent。先安装 [Node.js](https://nodejs.org/)（含 npx）和 [Git](https://git-scm.com/downloads)，然后运行：

```bash
npx skills add https://github.com/Seeingsprings/subtitle-stacker.git --skill subtitle-stacker -g
```

按提示选择 Agent，[Skills CLI](https://github.com/vercel-labs/skills) 会安装到对应目录。`-g` 为用户级安装；只在当前项目中使用时可省略。

### 方式二：ChatGPT 上传 ZIP

1. [下载 subtitle-stacker-skill-v0.2.0.zip](https://github.com/Seeingsprings/subtitle-stacker/releases/download/v0.2.0/subtitle-stacker-skill-v0.2.0.zip)（无需解压）。
2. 在支持 Skills 的 ChatGPT 中打开 **Plugins → Skills → Add → Upload from your computer**。
3. 上传 ZIP，按提示完成安装。

功能可用性取决于账号及工作区设置。参阅 [ChatGPT Skills 官方文档](https://help.openai.com/en/articles/20001066-skills-in-chatgpt)。

### 方式三：Git 克隆或手动安装

不想使用 npx 时，任选一种方式获取技能文件夹：

- 下载[项目源码 ZIP](https://github.com/Seeingsprings/subtitle-stacker/archive/refs/heads/main.zip)，解压并将文件夹重命名为 `subtitle-stacker`。
- 或安装 Git 后，在终端或 PowerShell 中运行：

  ```bash
  git clone https://github.com/Seeingsprings/subtitle-stacker.git
  ```

将整个 `subtitle-stacker` 文件夹复制到对应的个人技能目录（目录不存在时先创建）：

| Agent | macOS / Linux | Windows |
| --- | --- | --- |
| Claude Code | `~/.claude/skills/` | `%USERPROFILE%\.claude\skills\` |
| Codex | `~/.agents/skills/` | `%USERPROFILE%\.agents\skills\` |

确保最终目录结构至少包含以下文件，避免只复制 `SKILL.md`：

```text
subtitle-stacker/
├── SKILL.md
├── requirements.txt
└── scripts/
    ├── stack_subtitles.py
    └── subtitle_detection.py
```

### 验证安装

安装完成后，如未发现技能，请重新加载技能或重启 Agent。

| Agent | 调用方式 |
| --- | --- |
| Claude Code | `/subtitle-stacker` |
| Codex | `$subtitle-stacker` |
| ChatGPT | 通过 `@` 选择技能，或要求使用 subtitle-stacker |

Agent 执行拼接脚本需要 Python 3.9 或以上版本、Pillow，并能够读取图片和执行代码。若其执行环境缺少 Pillow，在技能目录运行 `python -m pip install -r requirements.txt`。使用 Agent 视觉分析或手动裁剪不需要安装 Tesseract；仅命令行 OCR 模式需要它。

## 使用

### 上传截图

将两张或多张影视截图上传给 Agent，然后输入：

```text
请使用 subtitle-stacker，将这些图片按照上传顺序纵向拼接。

第一张保留完整电影画面，后续图片只保留字幕区域，
最终输出一张 PNG 图片。
```

Agent 会先判断每张字幕的实际位置，并列出字幕片段或截图编号。例如：第 1 张保留完整电影画面，第 2 至第 4 张只保留字幕。请回复「确认」后再生成图片；若顺序不对，直接告诉 Agent 调整后的顺序，新清单将再次等待确认。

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

## 独立命令行工具

不使用 AI Agent 时，可直接运行 Python 脚本。先安装 [Python 3.9 或以上版本](https://www.python.org/downloads/)（推荐使用较新的受支持版本），按[方式三](#方式三git-克隆或手动安装)克隆或解压项目源码，进入 `subtitle-stacker` 目录，无需复制到 Agent 的技能目录。

### 第一步：安装 Python 依赖

**macOS / Linux（终端）：**

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

**Windows（PowerShell）：**

```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

以下命令通用于各平台的已激活虚拟环境。如果 PowerShell 限制了激活脚本，可跳过激活步骤，将下文所有 `python` 命令替换为 `.\.venv\Scripts\python.exe`（包括安装依赖的命令），无需更改执行策略。

### 第二步：运行拼接

将截图放在项目目录下，按台词顺序依次指定文件名（含空格的路径请加引号）。

```bash
python scripts/stack_subtitles.py first.png second.png third.png fourth.png --strip-height 145 --confirm-order -o result.png
```

后续每张截图默认从底部保留 145 像素，可根据原图调整。确认顺序后生成 `result.png`。如果希望根据字幕实际位置自动估计裁剪范围，请使用以下可选的 OCR 模式。

### 自动定位字幕（可选 OCR）

如果不使用具备图像分析能力的 Agent，也可以通过本地 [Tesseract OCR](https://github.com/tesseract-ocr/tesseract) 自动估计字幕范围。OCR 只用于定位和显示参考文字，不会重绘字幕，也不会改变图片顺序。

安装 Tesseract 及所需语言包（[官方安装说明](https://tesseract-ocr.github.io/tessdoc/Installation.html)）：

- macOS（Homebrew）：`brew install tesseract tesseract-lang`
- Debian / Ubuntu：`sudo apt install tesseract-ocr tesseract-ocr-eng tesseract-ocr-chi-sim tesseract-ocr-chi-tra`
- Windows：参考官方安装说明中列出的安装程序，安装后将 Tesseract 可执行文件所在目录加入 PATH，并安装所需语言数据。

运行 `tesseract --list-langs` 检查语言包；简体中文为 `chi_sim`，繁体中文为 `chi_tra`，英文为 `eng`。默认使用已安装的中英文语言包。

先预览顺序和裁剪范围，再确认并生成：

```bash
python scripts/stack_subtitles.py first.png second.png third.png fourth.png --auto --plan
python scripts/stack_subtitles.py first.png second.png third.png fourth.png --auto -o result.png
```

第一条命令只展示方案，不生成图片；第二条命令在保存前等待输入 `yes` 或「确认」，其他输入会取消。需要指定简体中文和英文时，增加 `--ocr-lang chi_sim+eng`。如果 OCR 结果不可靠，请检查原图并改用 `--crops`。

### 参数说明

| 参数 | 用途 |
| --- | --- |
| `--auto` | 使用本地 OCR 估计字幕范围，默认等待用户确认 |
| `--plan` | 仅显示顺序与裁剪计划，不生成图片 |
| `--ocr-lang` | 指定 OCR 语言包，例如 `chi_sim+eng`（与 `--auto` 搭配） |
| `--confirm-order` | 手动模式下也等待明确确认 |
| `--strip-height` | 设置后续截图从底部保留的像素高度，默认为 145 |
| `--crops` | 分别指定每张图片的垂直裁剪范围 |
| `-o` / `--output` | 指定输出 PNG 的文件名或路径 |

例如，四张输入图片的尺寸均为 1920×1080，后三张的字幕完整位于底部 280 像素以内，可以使用：

```bash
python scripts/stack_subtitles.py first.png second.png third.png fourth.png --crops "full,800:1080,800:1080,800:1080" -o result.png
```

其中，`full` 表示完整保留第一张截图，`800:1080` 表示从原图纵向第 800 像素裁剪至第 1080 像素（不包含结束坐标）。

如果需要裁去第一张截图的外围留边，也可以将 `full` 替换为实际裁剪坐标。`--auto`、`--strip-height` 和 `--crops` 互斥，请选择一种裁剪方式。

不同视频的字幕位置可能不同，请根据实际画面调整参数，确保中英文字幕完整保留。

## 注意事项

- 建议使用同一部影视作品、同一场景的连续截图，以获得更自然的拼接效果。
- 自动定位依赖 Agent 的视觉能力或本地 OCR。复杂背景、特殊字体、短字幕以及缺失语言包时可能定位不准；请核对建议范围，必要时改用手动裁剪。
- 只有在确认属于画面外的留边时，才应裁去首图的上下边缘。
- 拼接过程不会生成、翻译或改写原有字幕。

## 测试

安装依赖后，在项目根目录运行：

```bash
python -m unittest discover -s tests -v
```

测试覆盖拼接顺序、裁剪、宽度统一、只预览不生成、取消和确认后的生成行为，以及 OCR 语言包可用时的自动定位。

## 许可证

本项目代码采用 [MIT License](LICENSE)，欢迎使用、修改、分享及提交 Pull Request。

仓库中的影视截图仅用于展示字幕拼接效果。相关影视画面、字幕及其他素材的权利归各自权利人所有，不属于本项目 MIT 许可证的授权范围。
