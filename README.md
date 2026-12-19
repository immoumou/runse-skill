<div align="center">

<img src="assets/runse-banner.svg" alt="Runse 润色：把完整的意思写成连贯的中文" width="900">

# Runse · 润色

**把中文稿改顺，别把原意改丢。**

[![License: MIT](https://img.shields.io/badge/License-MIT-3b82f6.svg)](LICENSE)
[![Stage: Experimental](https://img.shields.io/badge/Stage-Experimental-d97706.svg)](#现状与局限)
[![Core: Text only](https://img.shields.io/badge/Core-Text_only-0f766e.svg)](#只有聊天窗口)
[![Helpers: Python 3.10+](https://img.shields.io/badge/Helpers-Python_3.10%2B-7c3aed.svg)](#可选脚本)

[怎么用](#开始改稿) · [安装到本地代理](#安装到本地代理) · [只有聊天窗口](#只有聊天窗口) · [下载 v0.1.2 固定版](https://github.com/immoumou/runse-skill/archive/e4fd08d6e4a6f8873e7c709c5b2b33670e43f94b.zip)

</div>

Runse 是一套给 AI 用的中文编辑规则。手里已有稿子，觉得段落散、句子套话多，或者例子和论点接不上，可以用它改一节，也可以用它重排全文。公众号、博客和 PPT 文案都能从一小段试起。

例如，你手上有一次项目延期的完整经过，但线索散在四段里。可以让 Runse 先把过程讲顺，保留你对延期原因的判断，再回原稿找有没有漏掉条件。题目想讲什么、证据够不够、哪些话值得署名，还是你决定。

**想马上试：** 在 Codex 或 Claude Code 装好后，点名 Runse 并给它一段原稿；只用聊天窗口，就把 [编辑规则](runse-skill/SKILL.md) 贴进去，再说清楚要改哪儿。用文字规则本身不需要 Python。

## 开始改稿

把用途、范围和必须保留的内容说清楚，就可以开始。下面的说明可直接复制，替换括号内容：

```text
请按 Runse 处理下面的中文稿件。
用途与读者：[例如面向技术管理者的公众号分析文章]
范围：[全文改写 / 只润色第 3 节 / 只审稿]
必须保留：[观点、术语、数据、反例、经历或其他要求]
材料与联网：[只用所给材料 / 可核实资料并说明新增来源]
交付：[完整正文，以及必要的事实缺口说明]

请读完材料后再改稿。写好后通读一遍，遇到不确定的意思就回原文核对。
不要编经历，也不要为了简洁吞掉条件、过程和作者判断。
以下是原稿：
[粘贴正文或提供可读取的文件]
```

如果只想听编辑意见，写“只审稿”。只想动一节，就把节名或段落标出来。

## 安装到本地代理

安装单位是整个 [`runse-skill/`](runse-skill/) 文件夹，保留 `SKILL.md`、`references/`、`scripts/` 与 `agents/` 的相对关系。只复制入口会丢失全文流程。无需 API 密钥、包管理器、外部模型服务或额外 Python 依赖。

可用 `git clone https://github.com/immoumou/runse-skill.git`，或从本仓库的 **Code → Download ZIP** 下载并解压。下面从**仓库根目录**执行。

### Codex

按 [OpenAI 官方技能说明](https://learn.chatgpt.com/docs/build-skills)，项目级目录使用 `.agents/skills/`，用户级目录使用 `~/.agents/skills/`。以下采用项目级安装，便于核对和移除。

<details>
<summary>Windows PowerShell</summary>

```powershell
# 若目标已有同名技能，先比较版本；不要直接覆盖。
$target = '<你的项目目录>/.agents/skills'
if (Test-Path "$target/runse-skill") { throw '目标已存在，请先比较版本' }
New-Item -ItemType Directory -Force -Path $target | Out-Null
Copy-Item -Recurse -LiteralPath './runse-skill' -Destination $target
```

</details>

<details>
<summary>macOS / Linux shell</summary>

```sh
target='<你的项目目录>/.agents/skills'
# 目标存在则停止，不覆盖现有版本。
if [ -e "$target/runse-skill" ]; then
  echo '目标已存在，请先比较版本' >&2
else
  mkdir -p "$target" && cp -R ./runse-skill "$target/"
fi
```

</details>

在目标项目启动或重新打开 Codex，确认技能可见，再写：

```text
请使用 $runse-skill，按原意改写 article.md。
读者是……，必须保留……，交付完整正文。
```

若技能没有被发现，检查安装路径及宿主设置，也可明确要求代理读取 `runse-skill/SKILL.md`。不要同时安装多份同名版本期待它们自动合并。

### Claude Code

按 [Claude Code 官方说明](https://code.claude.com/docs/en/skills)，项目级目录为 `.claude/skills/runse-skill/`，个人目录为 `~/.claude/skills/runse-skill/`。将上面复制命令中的 `.agents/skills` 换成 `.claude/skills`，保留完整目录。启动后确认技能可见，再使用：

```text
/runse-skill 请润色 article.md，保留原观点与技术限定，交付完整正文。
```

`agents/openai.yaml` 是 Codex 的界面元数据，正文规则不依赖它，其他宿主可以忽略。平台发现机制、权限和自动调用受宿主版本及组织设置影响。

### 其他代理

能够读取本地文件的代理，可明确指向 `SKILL.md` 并要求按链接读取必要参考。没有官方核实的宿主，按这一通用文本方式使用，不假定它会自动发现目录、执行脚本或支持某条斜杠命令。

Codex 与 Claude Code 的安装说明依据官方文档整理；其他宿主采用上述通用文本方式。平台说明及核查日期见 [来源与归属](docs/SOURCES.md)。

## 只有聊天窗口

ChatGPT、Grok、DeepSeek、Kimi 等聊天窗口都可尝试**文本提供方式**。这只是把编辑规则作为当前对话的输入，不表示这些产品都原生支持 `SKILL.md`，也不保证账户能够上传文件、自动读目录或保留全部长文上下文。

1. 打开 [`SKILL.md`](runse-skill/SKILL.md)，复制正文并说明“这是本次编辑规则”。支持附件时可上传，但请确认模型实际读到了内容。
2. 全文改写或公众号材料起草，再提供 [`full-rewrite.md`](runse-skill/references/full-rewrite.md) 的正文。局部润色无需默认提供全部参考。
3. 给出任务、读者、编辑范围、必须保留的内容和原稿。可先让模型复述任务与材料范围，确认后开始写。
4. 如果遇到否定范围、跨段条件、引注归属或作者口吻问题，再提供相应参考正文。模型看不到本地链接时不能声称已经读取。
5. 收到改稿后对照原文人工复审。发现遗漏，指出具体原句、条件与位置，再要求修订。


## 适用任务

| 你要做的事 | Runse 的处理方式 | 需要守住什么 |
| :--- | :--- | :--- |
| 局部润色 | 在指定段落、页或回答内整理语序与衔接 | 范围、格式、术语、已有观点 |
| 全文改写 | 依原意重新组织，展开过程与论证，再核对内容 | 独立思想、关键证据、必要条件与作者经历 |
| 材料起草 | 按用途和读者把已有材料写成正文 | 材料不足的部分明确留缺口 |
| 只审稿 | 指出真实位置、阅读后果和修复方向 | 不把泛泛评价当作已完成修改 |
| PPT 源文案 | 保留页内层级，按页面用途调整密度和表达 | 关键数据、适用条件、受众与交付格式 |


## 工作方式

| 环节 | 实际要解决的问题 |
| :--- | :--- |
| 按原意写 | 整篇想让谁理解什么？事件怎样发生，论点凭什么成立，各节怎样共同完成任务？ |
| 单读成稿 | 放下修改意图，检查正文是否仍在重复开场、堆资料卡、跳步骤或只报重要性。 |
| 回源核对 | 核对事实、对象、时点、数字、权限、限定、归属、反例及作者态度，防止合句和删并改坏意思。 |
| 人工复审 | 判断观点是否成立、材料是否够、标题是否有吸引力，文章是否仍像作者愿意发表的文字。 |

默认风格偏向连贯、直接的说明与分析。短句、否定、冒号、排比和第一人称都可能有必要作用，应根据上下文判断；它们并非错误词表。叙事节奏、真实批评、幽默和作者感情可以保留，用户明确的文风要求优先。

核心入口只路由当前需要的参考。全文任务常规加载 [完整改写流程](runse-skill/references/full-rewrite.md)；否定、衔接、证据和口吻问题再按需查阅，不要求每篇加载全部文件或生成审计包。

## 长文、分块与引用

长稿优先提供完整材料。若超过当前环境能可靠处理的长度，先按章节或完整论证单元划分；不要从某个条件与其结论中间截断。每块注明原文范围，附必要的前后文、全篇问题、术语口径、必须保留的内容及作者立场。

```text
这是第 2/4 块，原文第 3 节。
全篇要解释：……
前一块已交代：……
本块必须保留：……
后一块将转到：……
本块暂不写全文结尾；所有块完成后再合稿检查。
```

合稿后重新检查标题与各节推进、重复引子、条件的作用范围、称谓和观点一致性。不能只把每块各自通过当作整篇完成，也不能反复以压缩版为底稿，逐轮丢失原始过程与深度。若连完整合稿也无法读入，明确说明只完成分块核对，并安排人工通读。

公众号默认使用按首次出现编号的脚注与文末来源表。重排后同步更新编号，检查各来源支持哪项事实，必要时复引；特定出版物、学术或内部格式按用户要求保留。引用标号齐全不证明来源支持结论，也不代表资料已获再发布授权。

## 可选脚本

Python **3.10+**，仅使用标准库。输入为 UTF-8 纯文本或 Markdown，支持 UTF-8 BOM；Word/PDF 先提取正文，不直接传二进制文件。以下在仓库根目录执行，其他位置请使用实际脚本路径：

```sh
python -B -X utf8 runse-skill/scripts/audit_prose.py "article.md"
python -B -X utf8 runse-skill/scripts/audit_prose.py --kind opening_without_internal_break,colon_in_prose "article.md"
python -B -X utf8 runse-skill/scripts/scan_negative_framing.py "article.md"
```

环境只提供 `python3` 时替换命令名。可在一次调用中提供多个文件路径；含空格路径必须加引号。

`audit_prose.py` 默认保留全部候选。`--kind` 可用逗号分隔以下类别，只显示所选项：`opening_without_internal_break`（段首候选）、`colon_in_prose`（冒号）、`external_link_in_body`（正文外链）。`external_link` 也可作为外链类别的简写。筛选只影响显示，段落统计仍覆盖整份输入。

| 脚本 | 输出 | 不能据此判断 |
| :--- | :--- | :--- |
| `audit_prose.py` | JSON：无句内停顿的首句、正文冒号、外部链接候选及行号 | 首句有错、标点非法、文章自然或来源可靠 |
| `scan_negative_framing.py` | JSON：否定及相关词形的行列、上下文、代码区域与字面提示 | 否定应删、作者来自 AI、语义完整或质量通过 |

脚本只读输入并向终端输出，不联网、不改稿、不主动写日志或缓存。**输出含稿件片段和输入路径**，保存或分享输出时按原稿的保密级别处理。扫描器使用有限的 Markdown 启发式，不是完整解析器；表格、嵌套列表、特殊引文或内联语法可能被跳过或误判，需要人工查漏。

命中是候选，零命中也只是没有匹配到这些形态。两个扫描器采用相同退出码：`0` 表示扫描完成（有命中也返回 0），`1` 表示文件读取或编码错误，`2` 表示命令参数错误。失败时错误写入标准错误流，不输出部分成功的 JSON。

## 现状与局限

v0.1.2 是首个公开实验版。发稿前请对照原稿复核事实、条件和引用，尤其留意润色后语气变得更肯定的地方；本工具不是 AI 检测器，也不替作者判断。

## 项目结构与维护

```text
runse-skill/
├── SKILL.md                 # 入口与任务路由
├── agents/openai.yaml       # Codex 界面元数据
├── references/              # 全文流程及按需修复参考
└── scripts/                 # 两个可选、只读的候选扫描器
assets/                      # 原创 README 图形
docs/                        # 来源、许可范围与发布维护说明
scripts/validate_release.py  # 发布文件、链接与隐私模式检查
CHANGELOG.md                 # 版本与实际修改记录
.github/ISSUE_TEMPLATE/      # 问题反馈表单
```

研究语料、原始评语、私人文章、日志和实验存档留在维护者本地。维护流程见 [发布清单](docs/RELEASE.md)，版本变化见 [更新记录](CHANGELOG.md)。每次公开前核对文件清单、引用链接与仓库可见性。

## 许可与贡献

本仓库中由项目提供的规则、代码、文档和原创图形按 [MIT License](LICENSE) 提供，保留版权和许可声明。MIT 的适用范围与排除项见 [许可与来源说明](docs/SOURCES.md)：用户稿件、第三方文章、外链内容、软件和商标仍遵守各自权利与条款，不因使用 Runse 而被重新授权。

欢迎提交能复现的具体失败、误伤反例和有依据的改进，参见 [贡献指南](CONTRIBUTING.md)。只提交有权分享的最小文本；安全与隐私问题见 [安全说明](SECURITY.md)。README 的视觉组织参考及官方能力资料均列在 [来源记录](docs/SOURCES.md)，没有复制第三方商标或整段文案。

