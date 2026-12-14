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
| [[image-generation/2026-12-12-code-as-pixels\|Code as Pixels]] | [arXiv:2612.17346](https://arxiv.org/abs/2612.17346) | 2026-12-12 | 🔄 Stage 2 交互 Q&A（✅ A0–A5：宏观分工、人物编辑边界、介入时机、效率与结果、依赖、训推一致性） | 代码改像素 + 掩码局部重渲染、Agent 闭环、Training-free |
| [[image-foundation/2026-12-09-moss-image\|MOSS-Image (5B 单流 DiT)]] | [arXiv:2610.23374](https://arxiv.org/abs/2610.23374) | 2026-12-09 | 🔄 Stage 2 交互 Q&A（✅ 宏观总结、数据 M1–M5、标注 M6–M9、架构 M10） | 只标注不过滤、版式 JSON 与换行、Agentic Layout PE |
| [[image-foundation/2026-12-07-z-image\|Z-Image (6B 单流 DiT)]] | [arXiv:2511.22699](https://arxiv.org/abs/2511.22699) | 2026-12-07 | ✅ Stage 2 主体完成（数据、架构、训练成本与蒸馏、评估；可选追问留到复习） | 单流 DiT、314K GPUh 数据基建、D-DMD + DMDR |

## 待读队列

- [ ] **复习 Z-Image**（读完 MOSS-Image 后，结合横向对比回顾）
- [ ] **Boogu-Image-0.1**（[arXiv:2607.13125](https://arxiv.org/abs/2607.13125)）— 图像大模型横向对比：概念曝光阈值约 4,500 次、缺陷写进 caption、头部概念降采样
- [ ] **[[diffusion-math/index|扩散数学]] 系列**（手写推导）：DDPM → DDIM → Score SDE（选读）→ Flow Matching → Rectified Flow
- [ ] *(随时追加想读的论文或学习主题)*

## 复习日程

> 间隔复习：**1 → 3 → 7 → 21 天**。自测题见 [[review|复习总页]]，复习完在下表打勾。

| 论文 | 最近学习 | +1 天 | +3 天 | +7 天 | +21 天 |
| :--- | :---: | :---: | :---: | :---: | :---: |
| [[image-foundation/2026-12-07-z-image\|Z-Image]] | 2026-12-08 | 12-09 ☐ | 12-11 ☐ | 12-15 ☐ | 12-29 ☐ |

## 已完成

| 论文 | 完成日期 | 一句话收获 | 复习状态 |
| :--- | :---: | :--- | :---: |
| *(完成 Stage 2 深度精读后移入此处)* | | | |
