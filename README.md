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

Runse 是一套中文改稿规则，给 Codex、Claude Code 或普通聊天窗口里的 AI 用。手里有篇稿子，某一段来回说的是同一件事，或者事情讲到一半就跳到了结论，可以把原稿交给 Runse 改。它也能重排长稿，或者只给审稿意见。

改稿时，先圈出你不想动的地方。比如原稿写的是“高峰时可能要排队”，删掉“可能”就改了意思。判断是你的，Runse 帮你把它说清楚。

## 开始改稿

选一段试试。装过 Skill 就点名 Runse；在普通聊天窗口里，先贴 [编辑规则](runse-skill/SKILL.md)，再贴原稿。文字规则本身不用 Python。

```text
用 Runse 改下面这段，读者是第一次接触这个项目的同事。
只改这一段，保留原稿里的时间条件和我的判断。
[贴原稿]
```

整篇要重排，就把完整稿件交给它，说明哪几处可以重写。只想听意见，直接说“只审稿”。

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

能读本地文件的代理，可以直接让它读 [`SKILL.md`](runse-skill/SKILL.md)。各平台的安装路径和来源见 [来源与归属](docs/SOURCES.md)。

## 只有聊天窗口

打开 [`SKILL.md`](runse-skill/SKILL.md)，复制正文给模型。改整篇文章时，把 [全文改写规则](runse-skill/references/full-rewrite.md) 也贴进去。接着发原稿，告诉它文章写给谁看、哪一段能动。用附件也可以，先确认模型读到了正文。

## 工作方式

改整篇时，Runse 会读原稿，再决定要不要挪段落。比如前面提到了上线延期，到了文末才解释为什么，改稿就可以把依据挪到读者第一次需要它的地方。交稿前再对照材料，看看挪过来以后有没有漏掉条件或误引了谁的话。只改一段时，读过上下文就在原位改，旁边已定稿的内容留着。

公众号、博客和 PPT 文案都可以用。如果你只有一叠材料，先说清楚想讲什么，再请 Runse 整理初稿；缺的细节留给作者补。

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

公众号稿默认按来源首次出现的顺序编号，并在文末列出来源。改动段落后，回头点开链接，确认它确实支持对应的说法。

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

当前主分支为 v0.1.3，页首保留 v0.1.2 固定版下载。新版可在 `audit_prose.py` 命令中加入 `--read-through`，按 Markdown 标题列出每节首尾正文和行号，供人连读。这个选项会在本地输出原段，注意保护稿件。标题下只有列表、引用或图表时请回原稿阅读。

v0.1.2 是首个公开实验版。发稿前请自己读一遍，拿不准的地方回原稿核对。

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

试过以后，欢迎在 [Issues](https://github.com/immoumou/runse-skill/issues) 贴一小段你有权分享的原稿和改稿，说说改得好在哪儿，或者哪句话改走样了。[贡献指南](CONTRIBUTING.md) · [安全说明](SECURITY.md)

