# 来源、归属与许可范围

核查日期：2026-11-29。此文件记录发布包的来源与所引用的官方说明，不是独立效果证明或第三方权利的全面法律鉴定。

## 项目内容与第三方边界

发布包基于既有 Runse 规则与两个 Python 扫描器整理，新增主页、原创 SVG 图形、维护文档、测试和发布检查。未引入第三方程序包、模型 SDK、字体文件、复制的图标、商标、文章附件或研究语料。Python 代码仅导入标准库；运行时 Python 由使用者自行安装，其本身不随包分发。

沿用项目既有的 `Copyright (c) 2026 Runse contributors` 与 MIT 声明。MIT 适用于本项目有权许可的代码、规则、文档及原创图形，允许在保留版权和许可声明的条件下复用、修改与分发，并附无担保条款。标准条文核对：[MIT 许可说明与文本](https://choosealicense.com/licenses/mit/)。不将 MIT 表述为第三方全文、私人稿件或账户数据的授权。

本地研究中曾阅读其他编辑项目及文章，当前发布包不携带这些检出目录和全文。已审查文件中的显式署名、复制声明、导入与引用，没有发现需随本包分发的第三方库或已标识的第三方代码块。历史材料缺少完整逐行来源记录，本次不声称已证明所有短语的原创性；未来若确认存在应保留的第三方归属，须补足声明或移除对应内容，不能用本项目 MIT 覆盖其许可。

README 的短例是为说明编辑边界新写的合成片段，未使用私人原文或整篇第三方文章。核心参考中的一般性权限、时序和语言示例是编辑说明，不指代真实客户事件，也不作为研究数据。外链网页、软件名称、服务标识及 shields.io 返回的徽章遵守各自权利与条款；外链内容不随本包重新授权。徽章仅表示许可、实验状态和组件要求，不声称第三方认证。

## 官方能力资料

| 来源 | 本项目采用的信息 | 核查范围 |
|---|---|---|
| [OpenAI：Build skills](https://learn.chatgpt.com/docs/build-skills) | Codex 项目级 `.agents/skills/`、用户级 `~/.agents/skills/`，技能入口与按需参考 | 实读官方页；原 Codex skills 地址重定向至此。未做新环境安装演练。 |
| [Claude Code：Extend Claude with skills](https://code.claude.com/docs/en/skills) | `.claude/skills/`、`~/.claude/skills/`、`/skill-name` 调用 | 实读官方页，限本地 Claude Code；不外推到 Cowork、云会话或其他聊天产品。 |
| [GitHub：折叠区块](https://docs.github.com/en/get-started/writing-on-github/working-with-advanced-formatting/organizing-information-with-collapsed-sections) | `<details>` 与 `<summary>` 的 README 用法 | 实读官方页。主页仅使用 GitHub 支持的 Markdown、简单 HTML 与 SVG 图片，不包含执行脚本。 |

ChatGPT、Grok、DeepSeek、Kimi 只提供通用文本工作方式，没有声称逐一验证附件、上下文容量、原生技能或同等效果。Python 的跨平台路径使用 `pathlib`，没有操作系统专属命令；本次实际运行环境见 [VALIDATION.md](VALIDATION.md)。

## README 设计参考

实读了 [sindresorhus/awesome](https://github.com/sindresorhus/awesome) 的页面与目录组织，借鉴可扫描导航和分区；实读了 [cli/cli](https://github.com/cli/cli) 的 README，借鉴产品定位、使用入口与安装信息分层。只借鉴通用组织方式，没有复制其商标、图片、评价、星标、项目状态或整段文案。Runse 的配色、文案和两张 SVG 为本次自制。
