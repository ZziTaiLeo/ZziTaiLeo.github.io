---
title: Decoupled DMD & DMDR
date: 2026-12-07
tags:
  - concept
  - distillation
  - rlhf
---

# Decoupled DMD & DMDR（解耦分布匹配蒸馏与强化学习融合）

## 背景痛点

标准 **DMD（Distribution Matching Distillation）** 虽然能把扩散模型从 ~100 步压缩到 4–8 步，但在实际工程中常出现**高频纹理模糊**与**整体偏色**问题；而直接在少步模型上做 RL 又极易引发 **Reward Hacking**（高分但画面失真）。

## 核心机制

1. **Decoupled DMD（D-DMD）**
   - 洞察：传统 DMD 实际包含两个相互协作但职责不同的机制：
     - **CFG-Augmentation (CA)**：真正驱动少步生成能力形成的主引擎。
     - **Distribution Matching (DM)**：主要承担正则化与去伪影、稳定训练的职责。
   - 做法：把 CA 与 DM 显式解耦，为两者分别设计独立的 renoising schedule，避免互相牵制，从而在 8 NFE 下恢复锐利细节与准确色彩。
2. **DMDR（DMD meets RL）**
   - 洞察：既然 DM 本质是高质量分布正则器，就可以直接把 DM 项与 RL 目标结合。
   - 效果：RL 负责对齐人类偏好与美学，DM 作为内在约束锁住真实分布、防止 reward hacking。

## 相关论文

- [[papers/generation/2026-12-07-z-image|Z-Image (arXiv:2511.22699)]] — 将 D-DMD 与 DMDR 组合用于构建 8 步推理的 `Z-Image-Turbo`，在保持低延迟的同时超越 100 步 SFT 教师模型的主观观感。
