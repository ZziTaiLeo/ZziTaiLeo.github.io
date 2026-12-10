---
title: "DDPM：从闭式加噪到 L_simple"
date: 2026-12-09
published: "2020-06"
source: arXiv
arxiv: "2006.11239"
tags:
  - 类别/扩散数学
  - 知识点/DDPM
  - 知识点/ELBO
status: in-progress
updated: 2026-12-09
---

> [!abstract] 一句话
> 前向逐步加高斯噪声、有闭式可以一步跳到任意 $t$；训练目标来自似然下界 ELBO，拆成一串高斯 KL，均值用噪声参数化后变成 $\lVert\epsilon-\epsilon_\theta\rVert^2$，去掉权重就是 $L_{simple}$。

- **论文**：[Denoising Diffusion Probabilistic Models（arXiv:2006.11239）](https://arxiv.org/abs/2006.11239)
- **所属系列**：[[diffusion-math/index|∂ 扩散数学]] 第 1 篇
- **进度**：🔄 手推中（✅ 第 1 关 → 下一步：第 2 关 ELBO）

> [!tip] 怎么读这篇
> 每关正文是自己手推熟练后写的；==高亮== 标出的是复习时没说清、后来纠正的地方，复习时优先看。

## 🗺️ 推导地图

| 关卡 | 已知 → 目标 | 关键工具 | 性质 | 状态 |
| :---: | :--- | :--- | :---: | :---: |
| 1 | 单步加噪 → 闭式 $x_t=\sqrt{\bar\alpha_t}x_0+\sqrt{1-\bar\alpha_t}\,\epsilon$ | 独立高斯相加、归纳 | 严格推导 | ✅ |
| 2 | $\log p_\theta(x_0)$ → ELBO | 乘除 $q$、Jensen | 严格推导 | ⏳ |
| 3 | ELBO → $L_T+\sum L_{t-1}+L_0$ | 马尔可夫性、贝叶斯翻转、望远镜相消 | 严格推导 | ⏳ |
| 4 | 后验 $q(x_{t-1}\mid x_t,x_0)$ 的 $\tilde\mu_t,\tilde\beta_t$ | 高斯密度配方 | 严格推导 | ⏳ |
| 5 | 同方差高斯 KL → 均值差平方 | 高斯期望 | 严格推导 | ⏳ |
| 6 | 均值差 → 噪声差 → $L_{simple}$ | 代入 $x_0$ 消去 $x_t$ | 最后一步去权重是**工程选择** | ⏳ |

## 第 1 关 · 闭式加噪

*（正文待手写）*

> [!warning] 复习卡点（2026-12-09）
> **为什么系数是 $\sqrt{1-\beta_t}$**
> - $\mathrm{Var}(x_t)=(1-\beta_t)\,\mathrm{Var}(x_{t-1})+\beta_t$：缩掉多少信号就补回多少噪声，方差保持 1（Variance Preserving）。
> - 数据方差不是 1 也没关系：$\mathrm{Var}(x_t)-1=\bar\alpha_t\big(\mathrm{Var}(x_0)-1\big)$，偏差被逐步压掉。
> - ==不乘这个系数的危害==：写成 $x_t=x_{t-1}+\sqrt{\beta_t}\,\epsilon$ 时方差 $=\mathrm{Var}(x_0)+\sum\beta_t$，线性调度下涨到约 11（Variance Exploding，NCSN / SMLD 路线）；各时间步输入尺度差很多，网络难学；终点不是 $\mathcal N(0,I)$，采样起点要另外确定。
>
> **保持的是什么**
> - 原以为每一步均值、方差、分布都不变。==实际只保持方差（尺度）；均值按 $\sqrt{\bar\alpha_t}$ 缩到 0；分布从数据分布被拉向 $\mathcal N(0,I)$，后者是这个过程的不动点。==
> - 协方差看得最清楚：$\mathrm{Cov}(x_t)=\bar\alpha_t\,\mathrm{Cov}(x_0)+(1-\bar\alpha_t)\,I$。对角线保持约 1，==像素间相关性衰减到 0，结构就是这样被抹掉的==。
>
> **"每一步都是严格的高斯"指什么**
> - ==条件概率竖线右边的都当常数==：给定一张图，$x_0$ 是常数，常数 + 高斯噪声 = 高斯，所以 $q(x_t\mid x_0)=\mathcal N(\sqrt{\bar\alpha_t}x_0,(1-\bar\alpha_t)I)$ 每一步都严格是高斯。
> - 不给定 $x_0$ 时，边缘分布 $q(x_t)$ 是以 $\sqrt{\bar\alpha_t}x_0$ 为中心的高斯混合，不是高斯；$\bar\alpha_t\to0$ 时各中心收拢到 0 才塌缩成 $\mathcal N(0,I)$。==趋向高斯是因为信号项被缩没了，不是中心极限定理。==
> - 例：数据只有 0 和 3 两点。$t$ 小时 $q(x_t)$ 双峰，$t$ 大时合成 $\mathcal N(0,1)$；固定其中一点看，任何时刻都是单峰高斯。
> - 用处：训练手里有具体的 $x_0$，所以 `q_sample` 一行就能采出 $x_t$；反向去噪难在面对的是边缘分布的混合。
>
> **两个噪声项为什么能合并**
> - 展开到 $x_{t-2}$ 时新噪声系数是 $\sqrt{1-\alpha_t\alpha_{t-1}}$；==$\sqrt{1-\bar\alpha_t}$ 是一路展开到 $x_0$ 时的系数==。一般地，从第 $s$ 步到第 $t$ 步，信号系数 $\sqrt{\prod_{k=s+1}^{t}\alpha_k}$，噪声系数 $\sqrt{1-\prod_{k=s+1}^{t}\alpha_k}$，平方和恒为 1。
> - 原以为靠「同高斯分布、方差相加」。==两个噪声项其实不同分布（方差不同），能合并靠的是：① 相互独立，方差才能直接相加；② 独立高斯的线性组合仍是高斯。==

## 第 2 关 · ELBO

*（正文待手写）*

> [!warning] 复习卡点（2026-12-09）
> **为什么需要 ELBO**
> - 我的理解：$p_\theta(x_0)$ 的积分算不出来，想让模型给数据更高的概率，就把下界整体抬高，抬高用到了 Jensen（$\log$ 是凹函数）。
> - 积分为什么算不出来：$p_\theta(x_0)=\int p_\theta(x_{0:T})\,dx_{1:T}$ 要对 $T$ 个、每个都和整张图一样大的变量积分，没有闭式；从 $p_\theta$ 随机采一条链去估计，几乎不可能恰好落到这张 $x_0$，方差极大。
> - ==Jensen 是用来**得到**下界的，不是用来**抬高**下界的==：$\log\mathbb E_q[\cdot]\ge\mathbb E_q[\log\cdot]$ 把算不了的 log 积分变成能算的期望；抬高靠的是对 ELBO 关于 $\theta$ 做梯度上升。
> - ==Jensen 之前还有关键一步：乘一个 $q(x_{1:T}\mid x_0)$ 再除一个==。选 $q$ 是因为前向加噪我们会采样，期望才能用采样来估。
> - ==抬高下界为什么能抬高似然==：$\log p_\theta(x_0)=\text{ELBO}+\mathrm{KL}\big(q(x_{1:T}\mid x_0)\,\|\,p_\theta(x_{1:T}\mid x_0)\big)$，KL $\ge0$ 就是下界和真值的差距。DDPM 的 $q$ 固定不学，只有 $\theta$ 在动，抬高 ELBO 既推高似然、也缩小差距；等号在 $p_\theta$ 的反向后验恰好等于 $q$ 时成立。

## 第 3 关 · 拆成一串 KL

*（正文待手写）*

## 第 4 关 · 后验均值与方差

*（正文待手写）*

## 第 5 关 · 同方差高斯 KL

*（正文待手写）*

## 第 6 关 · 均值差 → 噪声差 → $L_{simple}$

*（正文待手写）*
