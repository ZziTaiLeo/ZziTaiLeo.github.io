---
title: Single-Stream DiT
date: 2026-12-07
tags:
  - concept
  - diffusion-transformer
  - architecture
---

# Single-Stream DiT（单流多模态扩散 Transformer）

## 核心定义

与 SD3 / FLUX / Qwen-Image 等为文本流和图像流分配独立权重投影的**双流 MM-DiT（Dual-Stream）**不同，**Single-Stream DiT** 在极早期就将不同模态（文本 token、图像 VAE latent token、参考图语义 token）拼接为一条**统一序列**，送入共享权重的 Transformer 主干进行密集跨模态自注意力交互。

## 为什么有效？

- **极高的参数复用率**：不再为文本分支维护独立的大型 QKV / FFN 权重，适合在较小参数量（如 6B）下最大化有效容量。
- **多任务统一接口**：无论是文生图（文本 + 加噪图）还是图像编辑（文本 + 干净参考图 + 语义 token + 加噪目标图），本质上只是在统一序列里增减 token 段，天然兼容 omni-pre-training。
- **关键稳定性配件**：单流共享权重更容易出现跨模态激活尺度失衡，通常需要配合 **轻量模态前置处理器（Modality Processor）**、**QK-Norm**、**Sandwich-Norm** 与 **3D Unified RoPE** 稳住训练。

## 相关论文

- [[papers/generation/2026-12-07-z-image|Z-Image (arXiv:2511.22699)]] — 提出 6.15B 参数的 S3-DiT，以单流架构结合 3D Unified RoPE 与低秩条件投影，实现文生图与图像编辑统一建模。
