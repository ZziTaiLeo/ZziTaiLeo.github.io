---
name: paper-study-system
description: >-
  Structured end-to-end academic paper learning system with three stages:
  (1) fetch (TeX/HTML-first cascade) and synthesize a clear paper overview, pipeline,
  and tailored Q&A prompt checklist,
  (2) conduct interactive Q&A to resolve doubts and record key insights, and
  (3) fact-check against primary source, compile Obsidian/Quartz Markdown notes with
  bidirectional wiki-links and cropped pipeline figures, lint the wiki, update the
  study plan, and publish to ZziTaiLeo.github.io.
  Use whenever the user shares a paper (arXiv URL/ID, PDF, title) to study, asks to
  analyze a paper with Q&A, asks to lint/synthesize the paper wiki, or asks to
  organize/publish study notes to their github.io site.
---

# Paper Study System (论文系统化学习与 LLM Wiki 知识库)

融合社区高星实践（**Karpathy LLM Wiki + Obsidian + Quartz**、TeX/HTML 优先无损抓取、确定性脚本裁图、发布前原文事实核验 Gate 与 Wiki 健康检查）。

## Configuration

- **Local Quartz Repo**: 优先使用当前打开的 `ZziTaiLeo.github.io` 工作区目录；若未打开工作区，则回退默认路径 `/Users/snow/.gemini/antigravity/scratch/ZziTaiLeo.github.io`（在其他电脑上直接将克隆后的仓库设为工作区即可零修改复用）
- **GitHub Pages Site**: `https://ZziTaiLeo.github.io`
- **Content Layout**:
  - `content/index.md` — 首页与近期学习动态
  - `content/plan.md` — 学习计划、阅读队列与复习追踪
  - `content/catalog.md` — 论文四维分类索引（按发表时间、类别、来源/机构、核心知识点归档）
  - `content/<category>/` — 顶层按大方向分文件夹归档论文（如 `image-generation/`、`image-editing/`、`llm/`、`multimodal/`），左侧栏默认折叠只展示类别，避免文章列表堆砌成密密麻麻的文字墙；每个类别的 `index.md` 以**视觉卡片画廊（带架构/管线缩略图 + 精简标签胶囊）**呈现论文
  - `content/image-foundation/` — **图像大模型（基座）专类**：笔记按「① 数据策略 → ② 模型架构 → ③ 评估策略」组织（训练与后训练单列），类别 `index.md` 维护同系列三维横向对比表，每读一篇新基座模型就补一列
  - **笔记时间**：所有论文卡片（首页、类别画廊）除发表时间外，再加 `📝 <笔记日期>` 胶囊（`kb-pill-date`）；`catalog.md` 按时间表含「笔记时间」列；笔记 frontmatter 用 `date`（创建）+ `updated`（最近更新）
  - **复习支持**：① 每篇笔记 TL;DR 后加 `> [!summary] 📌 复习要点`（3–5 条）和 `> [!warning] ⚠️ 易错点`（用户答错或原文矛盾处）；② 交互 Q&A 一律写成可折叠自测卡 `> [!question]- <编号> <问题>`，卡内保留「我的回答」与「对照原文」批改；③ `content/review.md` 按「数据策略 / 模型架构 / 评估策略」汇总各论文自测题（折叠卡 + 简短要点 + 回链），并维护 1→3→7→21 天复习日程；④ 首页「📌 待复习」区块与 `plan.md`「复习日程」表同步更新
  - `content/concepts/` — 沉淀的跨论文核心概念卡片（双向链接与知识图谱节点）
  - `content/surveys/` — 积累 3–5 篇同主题论文后自动编译的跨论文领域对比综述
  - `content/assets/<slug>/` — 从论文原文裁剪的高清架构/训练管线图
- **Helper Scripts**:
  - `scripts/crop_figure.py` — 确定性渲染与精准裁图（基于 `pdftoppm` + `sips`）
  - `scripts/lint_wiki.py` — 检查断链 `[[wikilinks]]`、缺失图片、孤立概念卡与 Frontmatter

---

## Stage 1: 无损获取论文 & 输出结构化 Overview + Pipeline + 常见 Q&A 清单

1. **获取论文原文（TeX / HTML 优先，避免直接把超大 PDF 二进制喂给上下文）**
   - **arXiv 论文抓取级联**：
     1. 优先尝试 `literature-search-arxiv` 下载 HTML 或 LaTeX 源码（`--format html` 或 `download_paper_source.py`）到 `/tmp/paper-study/<arxiv-id>/` —— 可直接拿到无损公式源码与原始插图文件。
     2. 若无 HTML/源码或需精准对照排版：下载 PDF 后**务必先用 `pdftotext paper.pdf paper.txt` 提取纯文本再分段阅读**，切勿直接对大体积 PDF 调用 `read_file`。
     3. 需检查架构图/管线图时，用 `scripts/crop_figure.py render` 仅渲染目标页 PNG 查看。
   - **本地 PDF**：同样先 `pdftotext` 提取文本，必要时结合 `paper-processing`。
   - 必须基于论文全文（方法、公式、表格、消融与局限），禁止只看摘要臆测。

2. **输出结构化 Overview**（简明清晰、先给直觉再给细节）：
   - **元信息**：标题、作者/机构、发布时间、arXiv/代码链接、建议标签。
   - **一句话核心结论（TL;DR）**：最核心做了什么、关键量化结果。
   - **研究背景与核心痛点**：现有方法卡在哪里？为什么重要？
   - **核心方法与创新点**：用直觉解释关键机制、架构与核心公式（2–4 个真正创新点）。
   - **关键实验与结论**：最有说服力的定量结果与消融实验。
   - **局限性与边界条件**：作者承认或你识别出的局限、假设与隐性代价。

3. **提供针对本论文的「常见 Q&A 提问清单」**
   - 参考 [qa-checklist.md](./references/qa-checklist.md)，结合本篇论文具体术语精选 **5–8 个高价值追问**（按编号列出，方便用户直接回复编号或自由提问）。

4. **暂停并等待用户交互**：不要在用户还没消化 Overview 和提问前直接覆盖发布最终笔记。

---

## Stage 2: 交互式提问与深度拆解

1. **忠实于原文的深度解答**
   - 每个回答尽量注明论文对应 Section / Table / Figure / 公式，明确区分「原文证据」与「延伸类比/个人分析」。
   - 复杂机制用具体例子、小规模数值演算或 Mermaid 流程图拆解。

2. **隐式记录 Q&A 精华**
   - 追踪高价值追问、顿悟点、纠偏点与跨论文对比思考，准备在 Stage 3 提炼进笔记（整理为清晰的 Q&A Callout，而非杂乱流水账）。

3. **收尾检验（可选）**
   - 当用户表示基本看懂时，可询问是否来 2–3 道费曼自测题，或直接进入 Stage 3 归档发布。

---

## Stage 3: 原文核验、编译笔记、Wiki Lint & 发布到 `github.io`

当用户示意「整理笔记 / 归档 / 发到 github.io」时执行：

1. **发布前原文事实核验 Gate（防幻觉）**
   - 写盘前逐项核对关键数字（参数量、算力、Benchmark 得分、排名）、公式符号和消融结论是否与提取的原文文本一致。
   - 检查 Obsidian/Quartz KaTeX 兼容性：正文与表格中的货币 `$` 避免裸写触发公式解析（改用 `USD` 或转义）。

2. **生成论文笔记 + 嵌入 Overview Pipeline**
   - 先检查 `content/` 各分类目录下是否已有同 `arxiv` ID 的笔记；若已存在则执行**增量更新**（保留已有心得，补充 Q&A 与更新 `status`），避免覆盖。
   - 按 [paper-note-template.md](./resources/paper-note-template.md) 创建或更新 `content/<category>/<YYYY-MM-DD>-<slug>.md`（侧栏 `title` 保持简短单行，如 `Z-Image (6B 单流 DiT)`）。
   - 必须包含：**端到端 Mermaid Overview Pipeline 流程图** + 使用 `scripts/crop_figure.py` 裁剪保存至 `content/assets/<slug>/` 的原文核心架构/管线图（相对路径 `../assets/<slug>/...`）、Overview 精华（**原文配图一律写成可点击看原图的形式**：`<a class="kb-fig" href="../assets/<slug>/x.png" target="_blank" rel="noopener" data-router-ignore><img src="../assets/<slug>/x.png" alt="..." /></a>`，下一行加 `*🔍 点击图片在新标签页查看原图*`；Mermaid 图由 Quartz 自带放大按钮）、Stage 2 精选交互 Q&A（使用 `> [!question]` / `> [!tip]` Callout）、双向链接 `[[concepts/<概念名>]]`。

3. **增量编译核心概念页 & 领域综述（LLM Wiki 模式）**
   - 从本篇论文提炼 1–3 个跨论文复用的核心概念，在 `content/concepts/<概念名>.md` 创建或补充，并反向链接 `[[papers/<filename>|论文简称]]`。
   - 当同一主题积累达到 **3–5 篇**论文时，主动提议在 `content/surveys/` 生成一篇横向对比综述页。

4. **更新学习计划、视觉画廊卡片、分类索引与首页**
   - 更新 `content/plan.md`：更新论文状态、完成日期、一句话收获与复习建议。
   - 更新 `content/<category>/index.md`（追加一张带架构/管线封面的视觉论文卡片，跨多类别则同步挂入对应类别画廊）与 `content/catalog.md`（按发表时间、类别、来源/机构、核心知识点四维度归档，Frontmatter 填好 `published` 与层级标签）。
   - 更新 `content/index.md`：更新顶部分类 Bento 卡片计数，在「论文画廊」追加视觉卡片，在「核心概念」中补充新概念卡（坚持视觉优先、少字清爽风格，严禁堆砌文字墙）。

5. **Wiki 健康检查（Lint）与多端安全推送**
   - 运行健康检查确认零断链、零缺图：
     ```bash
     python3 ~/.gemini/config/skills/paper-study-system/scripts/lint_wiki.py /Users/snow/.gemini/antigravity/scratch/ZziTaiLeo.github.io/content
     ```
   - 同步 Skill 到仓库副本 `skills/paper-study-system/`（如有改动）。
   - 多设备防冲突：先 `git pull --rebase`（如有 remote），再 `git status` → `git add` → `git commit -m "notes: add <paper-short-title>"` → `git push`（由 `quartz-community/action@v1` 自动构建部署）。
   - 向用户汇报更新的本地文件路径、Lint 结果、提交哈希与 `https://ZziTaiLeo.github.io` 访问地址。
