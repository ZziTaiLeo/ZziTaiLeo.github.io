---
title: ZziTaiLeo 知识库
---

<style>
.kb-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
  margin: 18px 0 28px;
}
@media (max-width: 640px) {
  .kb-grid { grid-template-columns: 1fr; }
}
.kb-cat {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 16px 18px;
  border-radius: 12px;
  border: 1px solid var(--lightgray);
  background: color-mix(in srgb, var(--lightgray) 28%, transparent);
  text-decoration: none !important;
  transition: transform 0.16s ease, border-color 0.16s ease, background 0.16s ease;
}
.kb-cat:hover {
  transform: translateY(-2px);
  border-color: var(--secondary);
  background: color-mix(in srgb, var(--secondary) 10%, transparent);
}
.kb-cat-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
}
.kb-cat-title {
  font-size: 1.05rem;
  font-weight: 700;
  color: var(--dark);
}
.kb-badge {
  font-size: 0.72rem;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 999px;
  background: color-mix(in srgb, var(--secondary) 16%, transparent);
  color: var(--secondary);
}
.kb-cat-sub {
  font-size: 0.82rem;
  color: var(--gray);
}
.kb-papers {
  display: grid;
  grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
  gap: 16px;
  margin: 14px 0 28px;
}
.kb-paper-card {
  display: flex;
  flex-direction: column;
  border-radius: 12px;
  overflow: hidden;
  border: 1px solid var(--lightgray);
  background: color-mix(in srgb, var(--lightgray) 20%, transparent);
  text-decoration: none !important;
  transition: transform 0.16s ease, border-color 0.16s ease;
}
.kb-paper-card:hover {
  transform: translateY(-3px);
  border-color: var(--secondary);
}
.kb-paper-thumb {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: contain;
  background: #ffffff;
  padding: 8px;
  box-sizing: border-box;
  margin: 0 !important;
  border-bottom: 1px solid var(--lightgray);
}
.kb-paper-body {
  padding: 14px 16px;
}
.kb-paper-title {
  font-size: 1rem;
  font-weight: 700;
  color: var(--dark);
  margin-bottom: 8px;
}
.kb-meta-row {
  display: flex;
  flex-wrap: wrap;
  gap: 6px;
}
.kb-pill {
  font-size: 0.72rem;
  padding: 2px 8px;
  border-radius: 6px;
  border: 1px solid var(--lightgray);
  color: var(--darkgray);
}
.kb-bar {
  display: flex;
  flex-wrap: wrap;
  gap: 10px;
  margin-top: 10px;
}
</style>

<div class="kb-grid">
  <a class="kb-cat internal" href="./image-generation/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">🎨 图像生成</span>
      <span class="kb-badge">1 篇</span>
    </div>
    <span class="kb-cat-sub">DiT · 少步蒸馏 · 文字渲染</span>
  </a>
  <a class="kb-cat internal" href="./image-editing/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">✂️ 图像编辑</span>
      <span class="kb-badge">1 篇</span>
    </div>
    <span class="kb-cat-sub">指令编辑 · 视角与 ID 保持</span>
  </a>
  <a class="kb-cat internal" href="./llm/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">🧠 大语言模型</span>
      <span class="kb-badge">待补充</span>
    </div>
    <span class="kb-cat-sub">预训练 · RLHF · 推理加速</span>
  </a>
  <a class="kb-cat internal" href="./multimodal/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">🌐 多模态与推理</span>
      <span class="kb-badge">待补充</span>
    </div>
    <span class="kb-cat-sub">VLM · 统一理解生成 · Agent</span>
  </a>
</div>

## 论文画廊

<div class="kb-papers">
  <a class="kb-paper-card internal" href="./image-generation/2026-12-07-z-image">
    <img class="kb-paper-thumb" src="./assets/z-image/fig10-s3dit-architecture.png" alt="Z-Image S3-DiT Architecture" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Z-Image · 6B 单流 S3-DiT</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-11</span>
        <span class="kb-pill">Alibaba</span>
        <span class="kb-pill">8 NFE 蒸馏</span>
        <span class="kb-pill">🔄 精读中</span>
      </div>
    </div>
  </a>
</div>

## 核心概念

[[concepts/Single-Stream DiT|Single-Stream DiT]] · [[concepts/Decoupled DMD & DMDR|Decoupled DMD & DMDR]]

---

[[catalog|四维分类索引]] · [[plan|学习计划]] · [[about|关于与致谢]]
