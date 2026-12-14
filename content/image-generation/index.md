---
title: 图像生成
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
.kb-pill-date { font-size: 0.72rem; padding: 2px 8px; border-radius: 6px; background: var(--highlight); color: var(--secondary); }
</style>

<div class="kb-papers">
  <a class="kb-paper-card internal" href="../image-foundation/2026-12-07-z-image">
    <img class="kb-paper-thumb" src="../assets/z-image/fig10-s3dit-architecture.png" alt="Z-Image S3-DiT Architecture" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Z-Image · 6B 单流 S3-DiT</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-11</span>
        <span class="kb-pill">Alibaba</span>
        <span class="kb-pill">314K GPUh</span>
        <span class="kb-pill-date">📝 2026-12-07</span>
        <span class="kb-pill-status">8 NFE</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="../image-generation/2026-12-12-code-as-pixels">
    <img class="kb-paper-thumb" src="../assets/code-as-pixels/fig3-pipeline.png" alt="Code as Pixels Pipeline" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Code as Pixels · 代码改像素</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2026-12</span>
        <span class="kb-pill">USC</span>
        <span class="kb-pill">Training-free</span>
        <span class="kb-pill-date">📝 2026-12-12</span>
        <span class="kb-pill-status">GenEval 2 ↑</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="../image-foundation/2026-12-09-moss-image">
    <img class="kb-paper-thumb" src="../assets/moss-image/fig2-overview.png" alt="MOSS-Image Overview" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">MOSS-Image · 5B 单流 DiT</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2026-10</span>
        <span class="kb-pill">OpenMOSS</span>
        <span class="kb-pill">LLTB 96.3</span>
        <span class="kb-pill-date">📝 2026-12-09</span>
        <span class="kb-pill-status">版式 JSON</span>
      </div>
    </div>
  </a>
</div>
