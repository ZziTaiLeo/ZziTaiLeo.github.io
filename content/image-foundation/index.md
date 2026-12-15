---
title: 图像大模型
---

<style>
.content-meta { display: none !important; }
.kb-papers { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 16px; margin: 16px 0; }
.kb-paper-card { display: flex; flex-direction: column; border-radius: 14px; overflow: hidden; border: 1px solid var(--lightgray); background: color-mix(in srgb, var(--light) 65%, #ffffff 35%); box-shadow: 0 2px 10px rgba(36, 52, 71, 0.05); text-decoration: none !important; transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease; }
:root[saved-theme="dark"] .kb-paper-card { background: color-mix(in srgb, var(--light) 82%, #ffffff 18%); box-shadow: 0 4px 14px rgba(0, 0, 0, 0.26); }
.kb-paper-card:hover { transform: translateY(-3px); border-color: var(--secondary); box-shadow: 0 8px 22px rgba(59, 118, 168, 0.16); }
.kb-paper-thumb { width: 100%; aspect-ratio: 16 / 9; object-fit: contain; background: #f2f6fa; padding: 10px; box-sizing: border-box; margin: 0 !important; border-bottom: 1px solid var(--lightgray); }
.kb-paper-body { padding: 14px 16px; }
.kb-paper-title { font-size: 0.98rem; font-weight: 700; color: var(--dark); margin-bottom: 8px; }
.kb-meta-row { display: flex; flex-wrap: wrap; gap: 6px; }
.kb-pill { font-size: 0.72rem; padding: 2px 8px; border-radius: 6px; border: 1px solid var(--lightgray); color: var(--gray); }
.kb-pill-status { font-size: 0.72rem; font-weight: 600; padding: 2px 8px; border-radius: 6px; background: color-mix(in srgb, var(--tertiary) 15%, transparent); color: var(--tertiary); }
</style>

<style>
.kb-pill-date { font-size: 0.72rem; padding: 2px 8px; border-radius: 6px; background: var(--highlight); color: var(--secondary); }
</style>

> [!info] 阅读框架
> 图像基座大模型统一按三个维度拆解：**① 数据策略 → ② 模型架构 → ③ 评估策略**（训练与后训练单列），并在下方做同系列横向对比。

<div class="kb-papers">
  <a class="kb-paper-card internal" href="./2026-12-07-z-image">
    <img class="kb-paper-thumb" src="../assets/z-image/fig10-s3dit-architecture.png" alt="Z-Image S3-DiT Architecture" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Z-Image · 6B 单流 S3-DiT</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-11</span>
        <span class="kb-pill">Alibaba</span>
        <span class="kb-pill-date">📝 2026-12-07</span>
        <span class="kb-pill-status">已精读</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./2026-12-09-moss-image">
    <img class="kb-paper-thumb" src="../assets/moss-image/fig2-overview.png" alt="MOSS-Image Overview" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">MOSS-Image · 5B 单流 DiT + 版式 PE</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2026-10</span>
        <span class="kb-pill">OpenMOSS</span>
        <span class="kb-pill">只标注不过滤</span>
        <span class="kb-pill-date">📝 2026-12-09</span>
        <span class="kb-pill-status">已精读</span>
      </div>
    </div>
  </a>
</div>

## 横向对比

### ① 数据策略

| 维度 | [[image-foundation/2026-12-07-z-image\|Z-Image]] | [[image-foundation/2026-12-09-moss-image\|MOSS-Image]]（[arXiv:2610.23374](https://arxiv.org/abs/2610.23374)） |
| :--- | :--- | :--- |
| 数据来源 | 内部大规模版权数据 | ReLAION / DataComp / OmniCorpus 等公开数据（约 5B → 3B 张） |
| 去重 | pHash + k-NN 社区发现语义去重 | SSCD 去重 |
| 去 AIGC | ✅ 自训分类器 | ✅ 自训检测器 |
| 质量过滤 | 多维严筛（压缩、退化、熵、美学、图文相关） | 不额外过滤（Annotate rather than filter） |
| 覆盖 / 均衡 | 知识图谱 + BM25 均衡采样 + Active Curation 长尾回捞 | 保留原始分布与比例 |
| Caption | Z-Captioner：OCR 先行 CoT、多层级标注 | gemma4 多粒度标注 + 布局 JSON，缺陷写进 caption |

> [!tip] 观察
> 去重 + 去 AIGC 是共识底线；分歧在于画质特征用来**剔除**还是用来**打标签 / 重加权**。MOSS 的消融里额外过滤让 OneIG 文字分从 0.524 降到 0.118（App. B.2）。详见 [[image-foundation/2026-12-07-z-image#3. 数据策略（Section 2–3）|Z-Image §3]]。

### ② 模型架构

| 维度 | Z-Image | MOSS-Image |
| :--- | :--- | :--- |
| 主干 | 6.15B 单流 S3-DiT，30 层 × 3840，30 头 × 128 维 | 5B 单流 DiT，从零预训练，42 层 × 3072，24 头 × 128 维（深而窄） |
| 文本编码器 | Qwen3-4B（只以 token 形式进入序列） | Qwen3.5-9B（冻结，取最后一层 4096 维） |
| VAE / 语义编码 | Flux VAE；编辑额外加 SigLIP 2 | FLUX.2 VAE（32 通道）；无编辑分支 |
| 模态处理器 | 每模态 2 层 Transformer block | 只有文本侧 2 层精炼层 |
| 位置编码 | 3D Unified RoPE (32, 48, 48)；编辑参考图在 t 上错开 1 | 4D RoPE (r, t, w, h)，r 占 32 维且恒为 0（为参考图预留）；空间坐标以画面中心为 0 |
| 稳定性 | QK-Norm + Sandwich-Norm（RMSNorm） | QK-Norm + SiTU-GLU（β·tanh 平滑截断前向激活） |
| 条件注入 | 仅 timestep，256 维低秩 adaLN（scale + tanh gate，无 shift） | 仅 timestep，**共享调制**（全网一套 scale + shift） |

### ③ 评估策略

| 维度 | Z-Image | MOSS-Image |
| :--- | :--- | :--- |
| 人类偏好 | AA Arena 开源第 1（Elo 1,161）、阿里 AI Arena 第 4、对 FLUX.2 GSB（内部，222 样本） | 自建 RLA 人评（61 题，BT 拟合 Elo）：端到端第二（1699，GPT Image 2 1844），共享提示词主干第一（1807，区间与第二重叠） |
| 定量 Benchmark | CVTG-2K、LongText、OneIG、GenEval、DPG、GEdit | LongTextBench、自建 LLTB（长文本）、7Bench（布局）、自建 RealLayoutArena |
| 评测时 PE 状态 | 大多未披露（仅展示图明确关闭） | 写得清楚：LLTB 不开 PE；RLA 端到端开 Layout PE（GPT-6 规划）；消融用旧版 PE |
| 可信度备注 | 第三方 Arena + 文字榜单最可信；DPO 目标与榜单重合 | LLTB 只算召回且预算换行；RLA 覆盖率 19.6–38.6%、每题 1 张图；7Bench 只有 MOSS 训过 bbox JSON；无写实 / 人像基准 |
