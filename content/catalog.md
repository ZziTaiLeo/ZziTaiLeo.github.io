---
title: 分类索引
---

## 按发表时间

| 发表时间 | 论文 | 类别 | 来源 | 笔记时间 |
| :---: | :--- | :--- | :--- | :---: |
| 2026-12 | [[image-generation/2026-12-12-code-as-pixels\|Code as Pixels]] | 图像生成 / 编辑 / 多模态 Agent | USC 等 · arXiv | 2026-12-12 |
| 2025-11 | [[image-foundation/2026-12-07-z-image\|Z-Image (6B 单流 DiT)]] | 图像大模型 / 生成 / 编辑 | Alibaba · arXiv | 2026-12-07 |
| 2025-02 | [[multimodal/2026-12-17-siglip2\|SigLIP 2]] | 多模态 / 视觉编码器 | Google DeepMind · arXiv | 2026-12-17 |
| 2024-04 | [[llm/2026-12-23-physics-of-lms-3-3\|Physics of LMs 3.3]] | 大语言模型 / 知识容量 / 数据策略 | Meta FAIR · arXiv | 2026-12-23 |
| 2023-09 | [[llm/2026-12-21-physics-of-lms-3-1\|Physics of LMs 3.1]] | 大语言模型 / 知识存储 / 数据策略 | Meta FAIR · arXiv | 2026-12-21 |
| 2021-06 | [[llm/2026-12-21-lora\|LoRA]] | 大语言模型 / 参数高效微调 | Microsoft · arXiv | 2026-12-21 |

## 按类别

- [[image-foundation/index|🧱 图像大模型]] — [[image-foundation/2026-12-07-z-image|Z-Image (6B 单流 DiT)]]
- [[image-generation/index|🎨 图像生成]] — [[image-foundation/2026-12-07-z-image|Z-Image (6B 单流 DiT)]] · [[image-generation/2026-12-12-code-as-pixels|Code as Pixels]]
- [[image-editing/index|✂️ 图像编辑]] — [[image-foundation/2026-12-07-z-image|Z-Image-Edit]] · [[image-generation/2026-12-12-code-as-pixels|Code as Pixels]]
- [[llm/index|🧠 大语言模型]] — [[llm/2026-12-21-lora|LoRA]] · [[llm/2026-12-21-physics-of-lms-3-1|Physics of LMs 3.1]] · [[llm/2026-12-23-physics-of-lms-3-3|Physics of LMs 3.3]]
- [[multimodal/index|🌐 多模态与推理]] — [[image-generation/2026-12-12-code-as-pixels|Code as Pixels（VLM 编码 Agent）]] · [[multimodal/2026-12-17-siglip2|SigLIP 2]]
- [[diffusion-math/index|∂ 扩散数学]] — *(待补充：DDPM → DDIM → Score SDE → Flow Matching → Rectified Flow)*

## 按来源 / 机构

- **USC Physical Superintelligence Lab 等**：[[image-generation/2026-12-12-code-as-pixels|Code as Pixels]]
- **Meta FAIR · MBZUAI**：[[llm/2026-12-21-physics-of-lms-3-1|Physics of LMs 3.1]] · [[llm/2026-12-23-physics-of-lms-3-3|Physics of LMs 3.3]]
- **Microsoft**：[[llm/2026-12-21-lora|LoRA]]
- **Google DeepMind**：[[multimodal/2026-12-17-siglip2|SigLIP 2]]
- **Alibaba / 通义**：[[image-foundation/2026-12-07-z-image|Z-Image (6B 单流 DiT)]]

## 按核心知识点

- **Diffusion Transformer**：[[concepts/Single-Stream DiT|Single-Stream DiT]]
- **少步蒸馏 & RLHF**：[[concepts/Decoupled DMD & DMDR|Decoupled DMD & DMDR]]
- **数据策略（过滤 vs 覆盖分布）**：[[image-foundation/2026-12-07-z-image|Z-Image (6B 单流 DiT)]] · [[image-foundation/2026-12-09-moss-image|MOSS-Image (5B 单流 DiT)]] · [[multimodal/2026-12-17-siglip2|SigLIP 2（ACID 数据即蒸馏）]] · [[llm/2026-12-21-physics-of-lms-3-1|Physics of LMs 3.1（多样写法才取得出）]] · [[llm/2026-12-23-physics-of-lms-3-3|Physics of LMs 3.3（来源标记救回垃圾数据）]]
- **视觉编码器 / 自监督（自蒸馏、遮挡预测）**：[[multimodal/2026-12-17-siglip2|SigLIP 2]] · [[concepts/JEPA|JEPA]]
- **双语文字渲染**：[[image-foundation/2026-12-07-z-image|Z-Image (6B 单流 DiT)]] · [[image-generation/2026-12-12-code-as-pixels|Code as Pixels]]（推理时用代码补）
- **Training-free 编辑 / Agent 闭环**：[[image-generation/2026-12-12-code-as-pixels|Code as Pixels]]
- **知识存储 / 合成数据 / 探针**：[[llm/2026-12-21-physics-of-lms-3-1|Physics of LMs 3.1]] · [[llm/2026-12-23-physics-of-lms-3-3|Physics of LMs 3.3]]
- **参数高效微调**：[[llm/2026-12-21-lora|LoRA]]
