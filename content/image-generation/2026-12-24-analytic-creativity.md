---
title: "Analytic Theory of Creativity：扩散模型的「创造力」来自局部图块拼接"
date: 2026-12-24
published: "2024-12"
source: ICML 2025 Oral
organization: Stanford
categories:
  - 图像生成
tags:
  - 时间/2024
  - 类别/图像生成
  - 来源/ICML
  - 知识点/扩散理论
  - 知识点/组合泛化
arxiv: "2412.20292"
status: skimmed
updated: 2026-12-24
---

> [!abstract] 一句话核心结论（TL;DR）
> 学得完美的扩散模型只会背训练图。卷积模型能画出新图，是因为它**每次只看局部**，于是把不同训练图的小块拼在一起。作者据此写出公式，不训练网络就能逐张预测模型会画出什么。

- 原文：[arXiv abs](https://arxiv.org/abs/2412.20292) · [PDF](https://arxiv.org/pdf/2412.20292) · [代码](https://github.com/Kambm/convolutional_diffusion)（本笔记基于 v2，2025-06）
- 学习状态：🔖 粗读收尾（2026-12-24）。只做了宏观概览，**没有完全掌握**；作为引用素材，见 [[concepts/概念组合与绑定|概念组合与绑定]]
- 前置：[[image-generation/2026-12-24-diffusion-dont-memorize|Why Diffusion Models Don't Memorize]]、[[image-generation/2026-12-24-compositional-abilities|Compositional Abilities]]

## 1. 实验设计

- 从理论上的最优解出发，逐个加上卷积网络的限制，每种限制都能直接写出公式：
  - 不加限制（IS）：只会复现训练图。
  - 只能看局部（LS）：每个位置的小块，来自训练图**同一位置**的小块。
  - 只能看局部，且不知道自己在哪（ELS）：小块可以来自**任意位置**；作者另外加入了图像边界的影响。
- 用同一份初始噪声，分别交给公式和训练好的网络，逐像素比较两张图（每种配置 100 张，报告 r² 中位数）。
- 对照组是 IS，也就是「模型只是在背图」这一假设。
- 网络：ResNet、UNet，均无注意力；数据：MNIST、FashionMNIST、CIFAR10、CelebA 32×32。

<a class="kb-fig" href="../assets/analytic-creativity/fig5-theory-vs-model.png" target="_blank" rel="noopener" data-router-ignore><img src="../assets/analytic-creativity/fig5-theory-vs-model.png" alt="公式预测与训练好的模型输出对比（原文 Figure 5）" /></a>

*原文 Figure 5：每对图左边是公式算的，右边是网络画的。(c) 是三条腿的裤子、三只袖子的上衣。*

## 2. 四个发现

1. **公式能逐张预测输出**（Table 1）：CIFAR10 ResNet 上 r² 为 0.95，「只背图」的对照是 0.42。
2. **先看大范围，后看小范围**（图 4）：去噪早期感受野大，末期缩到约 3×3。
3. **多手多脚的来源**（§5.3，图 5c）：去噪后期（t < 0.3）视野小于约 5 像素，相隔较远的部位各画各的，不知道一共画了几条腿。
4. **注意力让画面更连贯**（§6，图 6）：带注意力的 UNet，公式仍有 0.77（对照 0.48）。作者观察到它像是从拼图里「抠」出完整物体，但没有给出定量理论。

## 3. 局限

- 只有 32×32 级别的小图、小型卷积网络，没有文字条件，没有潜空间，也没有 DiT。
- 每一步「看多大范围」是从训练好的网络上量出来的，不是理论推出来的（App. C.2）。
- r² 是逐像素相似度，不代表语义正确；FashionMNIST 上「只背图」也有 0.68–0.80，所以要看差距，不能只看绝对值（我的判断）。

> [!warning] 原文数字前后不一
> §5.2 正文写 ResNet 在 CIFAR10、FashionMNIST 上是 0.90，对应 Table 2（网络采样 20 步）；摘要和 Table 1（150 步）是 0.95、0.94。本笔记用 Table 1。
