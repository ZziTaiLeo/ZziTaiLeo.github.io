---
name: paper-study-system
description: >-
  Structured end-to-end academic paper learning system with three stages:
  (1) fetch and synthesize a clear paper overview plus tailored Q&A prompt checklist,
  (2) conduct interactive Q&A to resolve doubts and record key insights, and
  (3) compile structured Obsidian/Quartz 4 Markdown notes with bidirectional wiki-links,
  update the study plan, and publish to the user's GitHub Pages site (ZziTaiLeo.github.io).
  Use whenever the user shares a paper (arXiv URL/ID, PDF, title) to study, asks to
  analyze a paper with Q&A, or asks to organize/publish study notes to their github.io site.
---

# Paper Study System (论文系统化学习与知识库发布)

## Configuration

- **Local Quartz 4 Repo**: `/Users/snow/.gemini/antigravity/scratch/ZziTaiLeo.github.io`
- **GitHub Pages Site**: `https://ZziTaiLeo.github.io`
- **Content Layout**:
  - `content/index.md` — 首页与近期学习动态
  - `content/plan.md` — 学习计划、阅读队列与复习追踪
  - `content/papers/` — 每篇论文的结构化精读与 Q&A 笔记
  - `content/concepts/` — 沉淀的跨论文核心概念卡片（双向链接目标）

---

## Stage 1: 获取论文 & 输出结构化 Overview + 常见 Q&A 清单

1. **获取论文原文**
   - 如果是 arXiv 链接或 ID：使用 `literature-search-arxiv` skill（遵守速率限制与引用/许可提示），抓取元数据并下载 PDF 或 HTML 全文到 `/tmp/paper-study/<arxiv-id>/`（避免污染知识库仓库）。
   - 如果是本地 PDF 或其他来源：直接读取全文，必要时借助 `paper-processing` 或 `paper-finder`。
   - 必须基于论文原文（包含方法细节、核心图表与实验数据），不要只看摘要臆测。

2. **输出结构化 Overview**（简明清晰、先给直觉再给细节）：
   - **元信息**：标题、作者/机构、发布时间、arXiv/原文链接、建议标签。
   - **一句话核心结论（TL;DR）**：这篇论文最核心做了什么、取得了什么结果。
   - **研究背景与核心痛点**：之前的方法卡在哪里？为什么这个问题重要？
   - **核心方法与创新点**：用直觉解释关键机制、架构或核心公式（列出 2-4 个真正的创新点，而非堆砌术语）。
   - **关键实验与结论**：列出最有说服力的定量结果与消融实验（Ablation）证明了什么。
   - **局限性与边界条件**：作者承认或你识别出的局限、假设前提、计算/工程代价。

3. **提供针对本论文的「常见 Q&A 提问清单」**
   - 参考 [qa-checklist.md](./references/qa-checklist.md)，结合本篇论文的具体内容，精选 **5-8 个最有价值的切入问题**（按编号列出，方便用户直接回复编号或自由提问）。

4. **暂停并等待用户交互**：不要在用户还没消化 Overview 和提问前就直接写最终笔记并 push。明确提示用户看完 Overview 后可以直接挑编号提问或自由追问。

---

## Stage 2: 交互式提问与深度拆解

1. **忠实于原文的深度解答**
   - 回答用户的每个问题时，尽量标明对应的论文 Section / Table / Figure / 公式，区分「论文原文结论」与「延伸分析/直觉类比」。
   - 遇到复杂机制，用具体例子、小规模数值演算或 Mermaid 流程图帮助理解。

2. **隐式记录 Q&A 精华**
   - 在对话中记住所有真正有价值的追问、用户的顿悟点、纠偏点与对比思考，准备在 Stage 3 提炼进笔记（整理成清晰可读的 Q&A 区块，而非杂乱的聊天流水账）。

3. **收尾检验（可选）**
   - 当用户表示基本看懂时，可主动询问是否需要 2-3 个费曼自测题，或者直接进入 Stage 3 归档发布。

---

## Stage 3: 编译笔记、更新学习计划 & 发布到 `github.io`

当用户示意「整理笔记 / 归档 / 发到 github.io」时执行：

1. **生成论文笔记**
   - 按 [paper-note-template.md](./resources/paper-note-template.md) 创建 `content/papers/<YYYY-MM-DD>-<slug>.md`。
   - 内容必须包含：Frontmatter（title, date, tags, arxiv, status）、**全链路 Overview Pipeline（Mermaid 流程图 + 从原文 PDF 裁剪并嵌入 `content/assets/<slug>/` 的核心架构/训练管线图）**、Overview 精华、Stage 2 的精选交互 Q&A 记录（使用 Quartz/Obsidian Callout 语法 `> [!question]` / `> [!tip]`）、关键概念的双向链接 `[[concepts/<概念名>]]`、个人收获与后续跟进。

2. **沉淀核心概念页（LLM Wiki 增量编译）**
   - 从本篇论文中挑选 1-3 个值得跨论文复用的核心概念，在 `content/concepts/<概念名>.md` 中创建或补充条目，并反向链接到这篇论文 `[[papers/<filename>|论文简称]]`。

3. **更新学习计划与首页索引**
   - 更新 `content/plan.md`：将该论文标记为已完成（或需要二刷），记录完成日期、一句话收获和下次复习建议。
   - 更新 `content/index.md`：在「近期论文笔记」和「核心概念卡片」中加入新笔记的双向链接。

4. **多设备同步安全检查与推送**
   - 写入或提交前先在仓库根目录执行 `git pull --rebase`（如有 remote），避免多台电脑同时更新造成冲突。
   - 仓库采用 `quartz-community/action@v1` 纯笔记架构，执行 `git status` 检查变更后，`git add`、`git commit -m "notes: add <paper-short-title>"`、`git push`，GitHub Actions 将自动构建并发布到 `https://ZziTaiLeo.github.io`。
   - 向用户汇报已生成的本地文件路径、提交信息以及发布后的 `https://ZziTaiLeo.github.io` 访问路径。
