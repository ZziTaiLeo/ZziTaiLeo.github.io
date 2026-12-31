---
title: 学习计划
---

> [!info] 三阶段论文学习法
> 1. **Overview & Pipeline 拆解**：吃透背景、架构图/训练管线、核心创新点与实验结论。
> 2. **交互 Q&A 精读**：结合常见提问清单与自身困惑逐项追问、彻底搞懂。
> 3. **知识编译发布**：将精华沉淀为双向链接笔记与概念卡片，自动构建发布。

## 进行中

| 论文 | 来源 | 开始日期 | 当前阶段 | 核心关注点 |
| :--- | :--- | :---: | :--- | :--- |
| [[diffusion-math/2026-12-31-code-flow-matching\|读代码学扩散]] | [flow_matching](https://github.com/facebookresearch/flow_matching) · [tiny-diffusion](https://github.com/tanelp/tiny-diffusion) | 2026-12-30 | 🔄 第 1 关 Flow Matching ✅；接下来 DDPM → DDIM（动手改采样）→ 真实图片 | 训练四步、分步采样、只看当前状态 |
| [[llm/2026-12-25-rlhf-book\|RLHF Book]] | [arXiv:2504.12501](https://arxiv.org/abs/2504.12501) | 2026-12-25 | 🔄 第 1、3 章，第 6 章 GRPO、第 7 章已完成（Q1–Q6）；接下来第 5、14 章 | SFT 与 RL 的信号、优势、限幅、KL |
| [[image-generation/2026-12-24-flow-grpo\|Flow-GRPO]] | [arXiv:2505.05470](https://arxiv.org/abs/2505.05470) | 2026-12-24 | ✅ 宏观概览 + Q1–Q4 完成（2026-12-28） | ODE→SDE、奖励作弊、KL |
| [[llm/2026-12-21-lora\|LoRA]] | [arXiv:2106.09685](https://arxiv.org/abs/2106.09685) | 2026-12-21 | ✅ 宏观 + 代码已整理（Q1–Q4） | 低秩改动量、初始化 / 缩放 / 合并、FLUX LoRA 挂层 |
| [[image-foundation/2026-12-14-qwen-image-2-1\|Qwen-Image-2.1 (7B 因果单流 DiT)]] | [arXiv:2612.18943](https://arxiv.org/abs/2612.18943) | 2026-12-14 | ✅ 导读完成（价值有限，带走 3 个要点，不深挖） | 稀缺透明数据靠潜空间对齐搭便车、专家 RL + on-policy 蒸馏 |
| [[multimodal/2026-12-14-qwen-svg\|Qwen-SVG]] | [arXiv:2612.15631](https://arxiv.org/abs/2612.15631) | 2026-12-14 | ⏹ 只做 Stage 1（宏观总结 + 问题清单），不再深入 | 代码即表示 |
| [[image-generation/2026-12-12-code-as-pixels\|Code as Pixels]] | [arXiv:2612.17346](https://arxiv.org/abs/2612.17346) | 2026-12-12 | 🔄 Stage 2 交互 Q&A（✅ A0–A6：宏观分工、人物编辑边界、介入时机、效率与结果、依赖、训推一致性、中途修改的具体操作） | 代码改像素 + 掩码局部重渲染、Agent 闭环、Training-free |
| [[image-foundation/2026-12-09-moss-image\|MOSS-Image (5B 单流 DiT)]] | [arXiv:2610.23374](https://arxiv.org/abs/2610.23374) | 2026-12-09 | ✅ 已精读（M1–M19 + 复习要点 / 易错点） | 只标注不过滤、版式 JSON 与换行、Agentic Layout PE |
| [[image-foundation/2026-12-07-z-image\|Z-Image (6B 单流 DiT)]] | [arXiv:2511.22699](https://arxiv.org/abs/2511.22699) | 2026-12-07 | ✅ Stage 2 主体完成（数据、架构、训练成本与蒸馏、评估；可选追问留到复习） | 单流 DiT、314K GPUh 数据基建、D-DMD + DMDR |

## 待读队列

- [ ] **复习 Z-Image**（读完 MOSS-Image 后，结合横向对比回顾）
- [ ] **Boogu-Image-0.1**（[arXiv:2607.13125](https://arxiv.org/abs/2607.13125)）— 图像大模型横向对比：概念曝光阈值约 4,500 次、缺陷写进 caption、头部概念降采样
- [ ] **[[diffusion-math/index|扩散数学]] 系列**（手写推导）：DDPM → DDIM → Score SDE（选读）→ Flow Matching → Rectified Flow
- [ ] *(随时追加想读的论文或学习主题)*

### 🧭 探索路线：LLM 的数据与 RL（2026-12-21 制定）

> 选文标准：引用高、GitHub 星多、出自顶级团队。按组内顺序读，默认先用宏观模式，值得的再转深度模式。引用数和星数为 2026-12-21 查询（Semantic Scholar / OpenAlex / GitHub），只作量级参考。

**A. 数据与预训练** → 归入 `llm/`，知识点「数据策略」「Scaling Law」

- [x] **[[llm/2026-12-21-physics-of-lms-3-1|Physics of LMs 3.1：知识存储与提取]]**（[arXiv:2309.14316](https://arxiv.org/abs/2309.14316)）· Meta FAIR · 引用约 390 · ⭐370 — ✅ 2026-12-23 完成
- [x] **[[llm/2026-12-23-physics-of-lms-3-3|Physics of LMs 3.3：知识容量定律]]**（[arXiv:2404.05405](https://arxiv.org/abs/2404.05405)）· Meta FAIR · 引用约 250 — 约 2 bit/参数的出处 — ✅ 2026-12-23 完成
- [ ] **Chinchilla**（[arXiv:2203.15556](https://arxiv.org/abs/2203.15556)）· DeepMind · 引用约 8.2k — 参数量和数据量怎么配
- [ ] **Scaling Data-Constrained LMs**（[arXiv:2305.16264](https://arxiv.org/abs/2305.16264)）· Hugging Face · 引用约 560 · ⭐350 — 数据不够时重复几轮
- [ ] **DoReMi**（[arXiv:2305.10429](https://arxiv.org/abs/2305.10429)）· Google / Stanford · 引用约 660 · ⭐360 — 数据配比自动搜索
- [ ] **FineWeb**（[arXiv:2406.17557](https://arxiv.org/abs/2406.17557)）· Hugging Face · 引用约 2.3k · ⭐3.5k — 工业级清洗，每一步有消融
- [ ] **DCLM**（[arXiv:2406.11794](https://arxiv.org/abs/2406.11794)）· UW / Apple / TRI 等 · 引用约 730 · ⭐1.5k — 固定模型、只比数据
- [ ] **Textbooks Are All You Need（Phi-1）**（[arXiv:2306.11644](https://arxiv.org/abs/2306.11644)）· Microsoft · 引用约 730 — 合成数据、质量胜过数量

**A′. 图像侧对照：概念学习与记忆**（2026-12-23 加入）→ 读完 Physics of LMs 3.1 / 3.3 后接着读，按顺序

- [x] **[[multimodal/2026-12-23-no-zero-shot|No "Zero-Shot" Without Exponential Data]]**（[arXiv:2404.04125](https://arxiv.org/abs/2404.04125)）· NeurIPS 2024 · Bethge 组（Tübingen）/ Cambridge / Oxford · 引用约 150 · ⭐94 — 概念频率要指数增长、效果才线性提升，测了 24 个文生图模型；对照「概念约 5000 次」和 3.3 的曝光次数 — ✅ 2026-12-24 完成
- [x] **[[image-generation/2026-12-24-diffusion-dont-memorize|Why Diffusion Models Don't Memorize]]**（[arXiv:2505.17638](https://arxiv.org/abs/2505.17638)）· NeurIPS 2025 Oral · Mézard / Biroli（ENS Paris、Bocconi）· 引用约 150 — 先学会生成、后开始背图，背图时间随数据量线性推后（偏理论） — 🔖 2026-12-24 粗读（未完全掌握，供引用）
- [x] **[[image-generation/2026-12-24-analytic-creativity|Analytic Theory of Creativity]]**（[arXiv:2412.20292](https://arxiv.org/abs/2412.20292)）· ICML 2025 Oral · Stanford（Kamb / Ganguli）· 引用约 150 — 扩散模型的「创造力」来自局部图块的重新拼接 — 🔖 2026-12-24 粗读（未完全掌握，供引用）
- [x] **[[image-generation/2026-12-24-compositional-abilities|Compositional Abilities Emerge Multiplicatively]]**（[arXiv:2310.09336](https://arxiv.org/abs/2310.09336)）· NeurIPS 2023 · Hidenori Tanaka 组 — Physics of LMs 风格的扩散版：合成概念图控制变量，组合能力 = 子概念能力的乘积 — 🔖 2026-12-24 粗读（未完全掌握，供引用）
- [x] **[[image-generation/2026-12-24-phyworld|How Far is Video Generation from World Model]]**（[arXiv:2411.02385](https://arxiv.org/abs/2411.02385)）· ICML 2025 · 字节 / 清华 / Technion · 引用约 320 · ⭐181 — 视频模型靠找相似样本，不靠物理规律；组合种类越多，没见过的组合越好 — 🔖 2026-12-24 粗读（未完全掌握，供引用）

**B. RL 后训练** → 归入 `llm/`，知识点「RL 后训练」；Flow-GRPO 归入 `image-generation/`

- [ ] **[[llm/2026-12-25-rlhf-book|RLHF Book]]**（[arXiv:2504.12501](https://arxiv.org/abs/2504.12501)）· Nathan Lambert · ⭐2.6k — 先打基础：第 1、3 章 ✅ → 第 6 章（GRPO）、第 7 章 ✅ → 第 5 章（奖励模型）→ 第 14 章（过度优化）
- [ ] **InstructGPT**（[arXiv:2203.02155](https://arxiv.org/abs/2203.02155)）· OpenAI · 引用约 33.6k — RLHF 起点
- [ ] **DPO**（[arXiv:2305.18290](https://arxiv.org/abs/2305.18290)）· Stanford · 引用约 12.3k · ⭐2.9k — 不训奖励模型的偏好对齐
- [ ] **DeepSeekMath（GRPO）**（[arXiv:2402.03300](https://arxiv.org/abs/2402.03300)）· DeepSeek · 引用约 12.4k · ⭐3.5k
- [ ] **DeepSeek-R1**（[arXiv:2501.12948](https://arxiv.org/abs/2501.12948)）· DeepSeek · 引用约 6.9k · ⭐92k — 纯 RL 激发推理
- [ ] **DAPO**（[arXiv:2503.14476](https://arxiv.org/abs/2503.14476)）· 字节 Seed / 清华 AIR · 引用约 4.5k · ⭐2.0k — 大规模 RL 工程改进
- [ ] **Does RL Really Incentivize Reasoning…?**（[arXiv:2504.13837](https://arxiv.org/abs/2504.13837)）· 清华 LeapLab 等 · 引用约 1.4k · ⭐360 — RL 是教新能力还是挑出底座已有的
- [x] **[[image-generation/2026-12-24-flow-grpo|Flow-GRPO]]**（[arXiv:2505.05470](https://arxiv.org/abs/2505.05470)）· 港中文 MMLab / 快手等 · 引用约 910 · ⭐2.6k — GRPO 搬到图像 flow 模型，接回主线

**C. 视频与世界模型** → 读到时新建 `world-model/` 类别

- [ ] **V-JEPA 2**（[arXiv:2506.09985](https://arxiv.org/abs/2506.09985)）· Meta FAIR · 引用约 1.9k · ⭐5.0k — 接 [[concepts/JEPA|JEPA]]
- [ ] **Genie**（[arXiv:2402.15391](https://arxiv.org/abs/2402.15391)）· DeepMind · 引用约 1.3k — 无标注视频学可交互世界模型

**D. 近期论文：数据、基座、世界模型**（2026-12-29 加入）→ 先宏观概览，值得的再精读

> 都是 2026 年 10–12 月的新论文，基本还没有引用数据。排序看机构、实验扎实程度、开源情况，再兼顾和当前重心的关系。

- [x] **WeLM-Image**（[arXiv:2611.07392](https://arxiv.org/abs/2611.07392)）· 微信视觉 — 视觉词表 + 图像聚类，把概念图谱用到数据配比上
- [x] **MARINER**（[arXiv:2612.28402](https://arxiv.org/abs/2612.28402)）· Stanford（Percy Liang 组）— 小而精的数据重复多少遍开始有害
- [x] **Hy-Nomas**（[arXiv:2610.36729](https://arxiv.org/abs/2610.36729)）· 腾讯混元 · ⭐661 — 能用文字和镜头连续操控的视频世界
- [x] **How World Models Misjudge Actions**（[arXiv:2612.32755](https://arxiv.org/abs/2612.32755)）· ICLR 2027 · Johns Hopkins — 世界模型为什么判错动作的后果
- [x] **Mind the Tail**（[arXiv:2610.21007](https://arxiv.org/abs/2610.21007)）· UT Austin / OSU / MIT 等 — 按概念覆盖挑数据，补长尾
- [x] **Reading, Not Adapting**（[arXiv:2611.34719](https://arxiv.org/abs/2611.34719)）· 复旦 · ⭐16 — 冻结底座、读中间层做 AIGC 检测；做检测测试时再看

🔖 2026-12-30 六篇都已粗读，见 [[quick-reads/2026-12-30-data-base-world|粗读速记：数据、基座、世界模型]]

**E. 近期论文：概念剂量、整图检测、局部偏好**（2026-12-30 加入）→ 只做宏观概览

- [x] **概念级 Scaling Law**（[arXiv:2612.32625](https://arxiv.org/abs/2612.32625)）· Stanford / Juelich — 每个概念要看多少次才学会
- [x] **OneReal**（[arXiv:2612.43231](https://arxiv.org/abs/2612.43231)）· 暨南大学 — 一张真图造四张，训练整图检测器
- [x] **RePair**（[arXiv:2612.24868](https://arxiv.org/abs/2612.24868)）· 电子科大等 — 按区域学好坏的 DPO
- [x] **FutureBench**（[arXiv:2612.30021](https://arxiv.org/abs/2612.30021)）· 中国科大 — 新照片 + 压缩对齐的检测考卷；后续自己跑一遍

🔖 2026-12-30 四篇都已粗读，见 [[quick-reads/2026-12-30-concept-detect-rl|粗读速记：概念剂量、整图检测、局部偏好]]

## 复习日程

> 间隔复习：**1 → 3 → 7 → 21 天**。自测题见 [[review|复习总页]]，复习完在下表打勾。

| 论文 | 最近学习 | +1 天 | +3 天 | +7 天 | +21 天 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| [[image-foundation/2026-12-07-z-image\|Z-Image]] | 2026-12-08 | 12-09 ☐ | 12-11 ☐ | 12-15 ☐ | 12-29 ☐ |
| [[multimodal/2026-12-17-siglip2\|SigLIP 2]] | 2026-12-20 | 12-21 ☐ | 12-23 ☐ | 12-27 ☐ | 01-10 ☐ |
| [[llm/2026-12-21-lora\|LoRA]] | 2026-12-21 | 12-22 ☐ | 12-24 ☐ | 12-28 ☐ | 01-11 ☐ |
| [[llm/2026-12-21-physics-of-lms-3-1\|Physics of LMs 3.1]] | 2026-12-23 | 12-24 ☐ | 12-26 ☐ | 12-30 ☐ | 01-13 ☐ |
| [[llm/2026-12-23-physics-of-lms-3-3\|Physics of LMs 3.3]] | 2026-12-23 | 12-24 ☐ | 12-26 ☐ | 12-30 ☐ | 01-13 ☐ |
| [[image-generation/2026-12-16-repa\|REPA]] | 2026-12-23 | 12-24 ☐ | 12-26 ☐ | 12-30 ☐ | 01-13 ☐ |
| [[multimodal/2026-12-23-no-zero-shot\|No "Zero-Shot"]] | 2026-12-24 | 12-25 ☐ | 12-27 ☐ | 12-31 ☐ | 01-14 ☐ |

## 粗读（供引用，未完全掌握）

> 不进间隔复习。需要时从引用卡 [[concepts/概念组合与绑定|概念组合与绑定]] 查，或转成深度模式重读。

- [[image-generation/2026-12-24-phyworld|How Far is Video Generation]]
- [[image-generation/2026-12-24-analytic-creativity|Analytic Theory of Creativity]]
- [[image-generation/2026-12-24-compositional-abilities|Compositional Abilities]]
- [[image-generation/2026-12-24-diffusion-dont-memorize|Why Diffusion Models Don't Memorize]]
- 数据、基座、世界模型六篇，见 [[quick-reads/2026-12-30-data-base-world|粗读速记]]
- 概念剂量、整图检测、局部偏好四篇，见 [[quick-reads/2026-12-30-concept-detect-rl|粗读速记]]（以后的粗读都放 [[quick-reads/index|粗读速记]]）

## 已完成

| 论文 | 完成日期 | 一句话收获 | 复习状态 |
| :--- | :---: | :--- | :---: |
| [[multimodal/2026-12-23-no-zero-shot\|No "Zero-Shot"]] | 2026-12-24 | CLIP 的效果和概念频率的对数近似线性；长尾要定向补且形态各异，文生图证据弱；学到「逐个排除别的解释」的实验方法 | 待第 1 轮（12-25） |
| [[image-generation/2026-12-16-repa\|REPA]] | 2026-12-23 | 让 DiT 前 8 层对齐 DINOv2 的特征，一个损失项就大幅加快收敛；老师看特征质量不看大小，文生图证据还不足 | 待第 1 轮（12-24） |
| [[llm/2026-12-23-physics-of-lms-3-3\|Physics of LMs 3.3]] | 2026-12-23 | 每条知识约 1000 次曝光时约 2 bit/参数；随机垃圾拖慢有用知识的学习，来源标记能救回大半 | 待第 1 轮（12-24） |
| [[llm/2026-12-21-physics-of-lms-3-1\|Physics of LMs 3.1]] | 2026-12-23 | 背得出 ≠ 取得出：知识要在预训练里以多种写法（换措辞 + 换顺序）出现，才会挂到人名上、能被问出来；要的是多样性不是次数 | 待第 1 轮（12-24） |
| [[multimodal/2026-12-17-siglip2\|SigLIP 2]] | 2026-12-20 | sigmoid 损失不变，叠加 LocCa / 自蒸馏 / 遮挡预测，「贵的放后面」；ACID 用挑数据代替显式蒸馏 | 待第 1 轮（12-21） |
