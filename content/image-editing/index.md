---
title: 图像编辑
---

<style>
.kb-papers { display: grid; grid-template-columns: repeat(auto-fill, minmax(280px, 1fr)); gap: 16px; margin: 16px 0; }
.kb-paper-card { display: flex; flex-direction: column; border-radius: 12px; overflow: hidden; border: 1px solid var(--lightgray); background: color-mix(in srgb, var(--lightgray) 20%, transparent); text-decoration: none !important; transition: transform 0.16s ease, border-color 0.16s ease; }
.kb-paper-card:hover { transform: translateY(-3px); border-color: var(--secondary); }
.kb-paper-thumb { width: 100%; aspect-ratio: 16 / 9; object-fit: contain; background: #ffffff; padding: 8px; box-sizing: border-box; margin: 0 !important; border-bottom: 1px solid var(--lightgray); }
.kb-paper-body { padding: 14px 16px; }
.kb-paper-title { font-size: 1rem; font-weight: 700; color: var(--dark); margin-bottom: 8px; }
.kb-meta-row { display: flex; flex-wrap: wrap; gap: 6px; }
.kb-pill { font-size: 0.72rem; padding: 2px 8px; border-radius: 6px; border: 1px solid var(--lightgray); color: var(--darkgray); }
</style>

<div class="kb-papers">
  <a class="kb-paper-card internal" href="../image-generation/2026-12-07-z-image">
    <img class="kb-paper-thumb" src="../assets/z-image/fig11-training-pipeline.png" alt="Z-Image-Edit Pipeline" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Z-Image-Edit · 指令编辑</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-11</span>
        <span class="kb-pill">Alibaba</span>
        <span class="kb-pill">Omni-Pretrain</span>
        <span class="kb-pill">SigLIP 2</span>
      </div>
    </div>
  </a>
</div>
