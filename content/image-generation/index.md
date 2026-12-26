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
  <a class="kb-paper-card internal" href="../image-generation/2026-12-24-flow-grpo">
    <img class="kb-paper-thumb" src="../assets/flow-grpo/fig2-overview.png" alt="Flow-GRPO 总览" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Flow-GRPO · 图像模型的 RL</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-05</span>
        <span class="kb-pill">港中文 · 清华 · 快手</span>
        <span class="kb-pill">奖励作弊</span>
        <span class="kb-pill-date">📝 2026-12-24</span>
        <span class="kb-pill-status">进行中</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="../image-generation/2026-12-24-phyworld">
    <img class="kb-paper-thumb" src="../assets/phyworld/fig8-color-over-shape.png" alt="颜色、大小、速度都优先于形状" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">How Far is Video Generation · 视频模型懂物理吗</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2024-11</span>
        <span class="kb-pill">字节 · 清华 · Technion</span>
        <span class="kb-pill">组合覆盖</span>
        <span class="kb-pill-date">📝 2026-12-24</span>
        <span class="kb-pill-status">粗读</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="../image-generation/2026-12-24-analytic-creativity">
    <img class="kb-paper-thumb" src="../assets/analytic-creativity/fig5-theory-vs-model.png" alt="公式预测与模型输出对比" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Analytic Theory of Creativity · 局部拼图</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2024-12</span>
        <span class="kb-pill">Stanford</span>
        <span class="kb-pill">扩散理论</span>
        <span class="kb-pill-date">📝 2026-12-24</span>
        <span class="kb-pill-status">粗读</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="../image-generation/2026-12-24-compositional-abilities">
    <img class="kb-paper-thumb" src="../assets/compositional-abilities/fig5-order.png" alt="概念图与组合能力出现的先后" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Compositional Abilities · 概念组合</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2023-10</span>
        <span class="kb-pill">Harvard · NTT · Michigan</span>
        <span class="kb-pill">概念绑定</span>
        <span class="kb-pill-date">📝 2026-12-24</span>
        <span class="kb-pill-status">粗读</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="../image-generation/2026-12-24-diffusion-dont-memorize">
    <img class="kb-paper-thumb" src="../assets/diffusion-dont-memorize/fig2-memorization.png" alt="不同数据量下的 FID 与背图比例" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Why Diffusion Models Don't Memorize · 何时背图</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-05</span>
        <span class="kb-pill">ENS Paris · Bocconi</span>
        <span class="kb-pill">泛化与记忆</span>
        <span class="kb-pill-date">📝 2026-12-24</span>
        <span class="kb-pill-status">粗读</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="../image-generation/2026-12-16-repa">
    <img class="kb-paper-thumb" src="../assets/repa/fig1-overview.png" alt="REPA 框架与收敛曲线" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">REPA · 表征对齐加速 DiT</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2024-10</span>
        <span class="kb-pill">KAIST · NYU</span>
        <span class="kb-pill">对齐 DINOv2</span>
        <span class="kb-pill-date">📝 2026-12-16</span>
        <span class="kb-pill-status">已整理</span>
      </div>
    </div>
  </a>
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
