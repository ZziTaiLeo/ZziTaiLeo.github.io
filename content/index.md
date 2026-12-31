---
title: ZziTaiLeo 知识库
---

<style>
.content-meta { display: none !important; }
.kb-grid {
  display: grid;
  grid-template-columns: repeat(2, minmax(0, 1fr));
  gap: 14px;
  margin: 16px 0 28px;
}
@media (max-width: 640px) {
  .kb-grid { grid-template-columns: 1fr; }
}
.kb-cat {
  display: flex;
  flex-direction: column;
  justify-content: space-between;
  padding: 16px 18px;
  border-radius: 14px;
  border: 1px solid var(--lightgray);
  background: color-mix(in srgb, var(--light) 65%, #ffffff 35%);
  box-shadow: 0 2px 10px rgba(36, 52, 71, 0.05);
  text-decoration: none !important;
  transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}
:root[saved-theme="dark"] .kb-cat {
  background: color-mix(in srgb, var(--light) 82%, #ffffff 18%);
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.24);
}
.kb-cat:hover {
  transform: translateY(-2px);
  border-color: var(--secondary);
  box-shadow: 0 6px 18px rgba(59, 118, 168, 0.14);
}
.kb-cat-head {
  display: flex;
  align-items: center;
  justify-content: space-between;
  margin-bottom: 6px;
}
.kb-cat-title {
  font-size: 1.02rem;
  font-weight: 700;
  color: var(--dark);
}
.kb-badge {
  font-size: 0.72rem;
  font-weight: 600;
  padding: 2px 9px;
  border-radius: 999px;
  background: var(--highlight);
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
  border-radius: 14px;
  overflow: hidden;
  border: 1px solid var(--lightgray);
  background: color-mix(in srgb, var(--light) 65%, #ffffff 35%);
  box-shadow: 0 2px 10px rgba(36, 52, 71, 0.05);
  text-decoration: none !important;
  transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
}
:root[saved-theme="dark"] .kb-paper-card {
  background: color-mix(in srgb, var(--light) 82%, #ffffff 18%);
  box-shadow: 0 4px 14px rgba(0, 0, 0, 0.26);
}
.kb-paper-card:hover {
  transform: translateY(-3px);
  border-color: var(--secondary);
  box-shadow: 0 8px 22px rgba(59, 118, 168, 0.16);
}
.kb-paper-thumb {
  width: 100%;
  aspect-ratio: 16 / 9;
  object-fit: contain;
  background: #f2f6fa;
  padding: 10px;
  box-sizing: border-box;
  margin: 0 !important;
  border-bottom: 1px solid var(--lightgray);
}
.kb-paper-body {
  padding: 14px 16px;
}
.kb-paper-title {
  font-size: 0.98rem;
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
  color: var(--gray);
}
.kb-pill-status {
  font-size: 0.72rem;
  font-weight: 600;
  padding: 2px 8px;
  border-radius: 6px;
  background: color-mix(in srgb, var(--tertiary) 15%, transparent);
  color: var(--tertiary);
}
.kb-pill-date {
  font-size: 0.72rem;
  padding: 2px 8px;
  border-radius: 6px;
  background: var(--highlight);
  color: var(--secondary);
}
.kb-review {
  display: flex;
  align-items: center;
  justify-content: space-between;
  gap: 12px;
  padding: 14px 18px;
  margin: 10px 0 28px;
  border-radius: 14px;
  border: 1px solid var(--lightgray);
  border-left: 4px solid var(--tertiary);
  background: color-mix(in srgb, var(--light) 65%, #ffffff 35%);
  text-decoration: none !important;
}
:root[saved-theme="dark"] .kb-review {
  background: color-mix(in srgb, var(--light) 82%, #ffffff 18%);
}
.kb-review:hover { border-color: var(--secondary); }
.kb-review-title { font-weight: 700; color: var(--dark); font-size: 0.98rem; }
.kb-review-sub { font-size: 0.8rem; color: var(--gray); margin-top: 2px; }
</style>

<div class="kb-grid">
  <a class="kb-cat internal" href="./image-foundation/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">🧱 图像大模型</span>
      <span class="kb-badge">2 篇</span>
    </div>
    <span class="kb-cat-sub">数据策略 · 模型架构 · 评估策略</span>
  </a>
  <a class="kb-cat internal" href="./image-generation/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">🎨 图像生成</span>
      <span class="kb-badge">7 篇</span>
    </div>
    <span class="kb-cat-sub">DiT · 少步蒸馏 · 文字渲染</span>
  </a>
  <a class="kb-cat internal" href="./image-editing/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">✂️ 图像编辑</span>
      <span class="kb-badge">2 篇</span>
    </div>
    <span class="kb-cat-sub">指令编辑 · 视角与 ID 保持</span>
  </a>
  <a class="kb-cat internal" href="./llm/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">🧠 大语言模型</span>
      <span class="kb-badge">4 篇</span>
    </div>
    <span class="kb-cat-sub">预训练 · RLHF · 推理加速</span>
  </a>
  <a class="kb-cat internal" href="./multimodal/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">🌐 多模态与推理</span>
      <span class="kb-badge">1 篇</span>
    </div>
    <span class="kb-cat-sub">VLM · 统一理解生成 · Agent</span>
  </a>
  <a class="kb-cat internal" href="./quick-reads/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">🔖 粗读速记</span>
      <span class="kb-badge">10 篇</span>
    </div>
    <span class="kb-cat-sub">只看大意 · 没有 Q&amp;A · 供引用</span>
  </a>
  <a class="kb-cat internal" href="./diffusion-math/">
    <div class="kb-cat-head">
      <span class="kb-cat-title">∂ 扩散数学</span>
      <span class="kb-badge">进行中</span>
    </div>
    <span class="kb-cat-sub">DDPM · DDIM · Flow Matching 手推 + 读代码</span>
  </a>
</div>

## 📌 待复习

<a class="kb-review internal" href="./review">
  <div>
    <div class="kb-review-title">Z-Image · 23 道自测题</div>
    <div class="kb-review-sub">下一轮：2026-12-09（第 1 轮）· 数据策略 11 题 · 模型架构 6 题 · 训练 3 题 · 评估 3 题</div>
  </div>
  <span class="kb-pill-status">去复习 →</span>
</a>

<a class="kb-review internal" href="./review">
  <div>
    <div class="kb-review-title">SigLIP 2 · 6 道自测题</div>
    <div class="kb-review-sub">下一轮：2026-12-21（第 1 轮）· 数据策略 2 题 · 模型架构 3 题 · 训练 1 题</div>
  </div>
  <span class="kb-pill-status">去复习 →</span>
</a>

<a class="kb-review internal" href="./review">
  <div>
    <div class="kb-review-title">LoRA · 3 道自测题</div>
    <div class="kb-review-sub">下一轮：2026-12-22（第 1 轮）· 模型架构 3 题</div>
  </div>
  <span class="kb-pill-status">去复习 →</span>
</a>

<a class="kb-review internal" href="./review">
  <div>
    <div class="kb-review-title">Physics of LMs 3.1 · 6 道自测题</div>
    <div class="kb-review-sub">下一轮：2026-12-24（第 1 轮）· 数据策略 6 题</div>
  </div>
  <span class="kb-pill-status">去复习 →</span>
</a>

<a class="kb-review internal" href="./review">
  <div>
    <div class="kb-review-title">Physics of LMs 3.3 · 6 道自测题</div>
    <div class="kb-review-sub">下一轮：2026-12-24（第 1 轮）· 数据策略 4 题 · 模型架构 2 题</div>
  </div>
  <span class="kb-pill-status">去复习 →</span>
</a>

<a class="kb-review internal" href="./review">
  <div>
    <div class="kb-review-title">REPA · 4 道自测题</div>
    <div class="kb-review-sub">下一轮：2026-12-24（第 1 轮）· 训练 4 题</div>
  </div>
  <span class="kb-pill-status">去复习 →</span>
</a>

<a class="kb-review internal" href="./review">
  <div>
    <div class="kb-review-title">No "Zero-Shot" · 5 道自测题</div>
    <div class="kb-review-sub">下一轮：2026-12-25（第 1 轮）· 数据策略 4 题 · 实验思维 1 题</div>
  </div>
  <span class="kb-pill-status">去复习 →</span>
</a>

## 论文画廊

<div class="kb-papers">
  <a class="kb-paper-card internal" href="./diffusion-math/2026-12-31-code-flow-matching">
    <img class="kb-paper-thumb" src="./assets/diffusion-code/fm-steps8.png" alt="读代码学扩散 · Flow Matching" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">读代码学扩散 · Flow Matching</div>
      <div class="kb-meta-row">
        <span class="kb-pill">Meta 官方代码</span>
        <span class="kb-pill">训练四步</span>
        <span class="kb-pill-date">📝 2026-12-31</span>
        <span class="kb-pill-status">进行中</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./llm/2026-12-25-rlhf-book">
    <img class="kb-paper-thumb" src="./assets/rlhf-book/fig25-grpo.png" alt="GRPO 架构" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">RLHF Book · 从零学 RL 后训练</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-04</span>
        <span class="kb-pill">Nathan Lambert</span>
        <span class="kb-pill">GRPO</span>
        <span class="kb-pill-date">📝 2026-12-25</span>
        <span class="kb-pill-status">进行中</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./image-generation/2026-12-24-flow-grpo">
    <img class="kb-paper-thumb" src="./assets/flow-grpo/fig2-overview.png" alt="Flow-GRPO 总览" />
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
  <a class="kb-paper-card internal" href="./image-generation/2026-12-24-phyworld">
    <img class="kb-paper-thumb" src="./assets/phyworld/fig8-color-over-shape.png" alt="颜色、大小、速度都优先于形状" />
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
  <a class="kb-paper-card internal" href="./image-generation/2026-12-24-analytic-creativity">
    <img class="kb-paper-thumb" src="./assets/analytic-creativity/fig5-theory-vs-model.png" alt="公式预测与模型输出对比" />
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
  <a class="kb-paper-card internal" href="./image-generation/2026-12-24-compositional-abilities">
    <img class="kb-paper-thumb" src="./assets/compositional-abilities/fig5-order.png" alt="概念图与组合能力出现的先后" />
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
  <a class="kb-paper-card internal" href="./image-generation/2026-12-24-diffusion-dont-memorize">
    <img class="kb-paper-thumb" src="./assets/diffusion-dont-memorize/fig2-memorization.png" alt="不同数据量下的 FID 与背图比例" />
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
  <a class="kb-paper-card internal" href="./multimodal/2026-12-23-no-zero-shot">
    <img class="kb-paper-thumb" src="./assets/no-zero-shot/fig2-clip-loglinear.png" alt="概念频率与 CLIP 零样本效果" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">No "Zero-Shot" · 概念频率决定效果</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2024-04</span>
        <span class="kb-pill">Tübingen · Cambridge · Oxford</span>
        <span class="kb-pill">长尾概念</span>
        <span class="kb-pill-date">📝 2026-12-23</span>
        <span class="kb-pill-status">已精读</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./image-generation/2026-12-16-repa">
    <img class="kb-paper-thumb" src="./assets/repa/fig1-overview.png" alt="REPA 框架与收敛曲线" />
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
  <a class="kb-paper-card internal" href="./llm/2026-12-23-physics-of-lms-3-3">
    <img class="kb-paper-thumb" src="./assets/physics-lms-3-3/fig8-junk-data.png" alt="Physics of LMs 3.3 垃圾数据与来源标记" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Physics of LMs 3.3 · 知识容量定律</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2024-04</span>
        <span class="kb-pill">Meta FAIR</span>
        <span class="kb-pill">约 2 bit/参数</span>
        <span class="kb-pill-date">📝 2026-12-23</span>
        <span class="kb-pill-status">已整理</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./llm/2026-12-21-physics-of-lms-3-1">
    <img class="kb-paper-thumb" src="./assets/physics-lms-3-1/fig4-p-probing.png" alt="Physics of LMs 3.1 P-probing" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Physics of LMs 3.1 · 知识存储与提取</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2023-09</span>
        <span class="kb-pill">Meta FAIR</span>
        <span class="kb-pill">知识挂在人名上</span>
        <span class="kb-pill-date">📝 2026-12-21</span>
        <span class="kb-pill-status">已整理</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./image-foundation/2026-12-07-z-image">
    <img class="kb-paper-thumb" src="./assets/z-image/fig10-s3dit-architecture.png" alt="Z-Image S3-DiT Architecture" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Z-Image · 6B 单流 S3-DiT</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-11</span>
        <span class="kb-pill">Alibaba</span>
        <span class="kb-pill">8 NFE 蒸馏</span>
        <span class="kb-pill-date">📝 2026-12-07</span>
        <span class="kb-pill-status">已精读</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./image-generation/2026-12-12-code-as-pixels">
    <img class="kb-paper-thumb" src="./assets/code-as-pixels/fig3-pipeline.png" alt="Code as Pixels Pipeline" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">Code as Pixels · 代码改像素</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2026-12</span>
        <span class="kb-pill">USC</span>
        <span class="kb-pill">Training-free</span>
        <span class="kb-pill-date">📝 2026-12-12</span>
        <span class="kb-pill-status">Stage 2 中</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./image-foundation/2026-12-09-moss-image">
    <img class="kb-paper-thumb" src="./assets/moss-image/fig2-overview.png" alt="MOSS-Image Overview" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">MOSS-Image · 5B 单流 DiT + 版式 PE</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2026-10</span>
        <span class="kb-pill">OpenMOSS</span>
        <span class="kb-pill">只标注不过滤</span>
        <span class="kb-pill-date">📝 2026-12-09</span>
        <span class="kb-pill-status">Stage 2 中</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./multimodal/2026-12-17-siglip2">
    <img class="kb-paper-thumb" src="./assets/siglip2/fig1-recipe.png" alt="SigLIP 2 Training Recipe" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">SigLIP 2 · 多语言视觉编码器</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2025-02</span>
        <span class="kb-pill">Google DeepMind</span>
        <span class="kb-pill">LocCa + 自蒸馏</span>
        <span class="kb-pill-date">📝 2026-12-17</span>
        <span class="kb-pill-status">已精读</span>
      </div>
    </div>
  </a>
  <a class="kb-paper-card internal" href="./llm/2026-12-21-lora">
    <img class="kb-paper-thumb" src="./assets/lora/fig1-reparam.png" alt="LoRA Reparametrization" />
    <div class="kb-paper-body">
      <div class="kb-paper-title">LoRA · 低秩适配</div>
      <div class="kb-meta-row">
        <span class="kb-pill">2021-06</span>
        <span class="kb-pill">Microsoft</span>
        <span class="kb-pill">ΔW = BA</span>
        <span class="kb-pill-date">📝 2026-12-21</span>
        <span class="kb-pill-status">已整理</span>
      </div>
    </div>
  </a>
</div>

## 核心概念

[[concepts/Single-Stream DiT|Single-Stream DiT]] · [[concepts/Decoupled DMD & DMDR|Decoupled DMD & DMDR]] · [[concepts/JEPA|JEPA]]

---

[[catalog|四维分类索引]] · [[plan|学习计划]] · [[review|复习总页]] · [[about|关于与致谢]]
