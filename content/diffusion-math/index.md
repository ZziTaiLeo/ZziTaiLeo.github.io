---
title: 扩散数学
date: 2026-12-09
updated: 2026-12-31
---

扩散模型与 Flow Matching 的数学主线：DDPM、DDIM、Score SDE、Flow Matching 这类**需要手写推导**的论文放在这里。读完这一组，再回看 [[image-foundation/2026-12-07-z-image|Z-Image]] 的 Flow Matching 训练目标、logit-normal 时间采样和 DMD 里的 score，就都能对上。

## 🗺️ 主线

```mermaid
flowchart LR
  A["DDPM<br/>离散加噪 + ELBO"] --> B["DDIM<br/>同边缘分布的非马尔可夫采样"]
  A --> C["Score SDE<br/>连续时间统一 DDPM 与 SMLD"]
  B --> C
  C --> D["Flow Matching<br/>直接回归速度场"]
  D --> E["Rectified Flow<br/>直线路径、少步采样"]
  E --> F["Z-Image / SD3<br/>工业界训练目标"]
```

> [!tip] 先看总览
> 想先宏观掌握 DDIM → Rectified Flow → Flow Matching 这条线，从 [[diffusion-math/overview|主线总览]] 开始：一张表、每篇四件事、几篇怎么接上、自测题。Rectified Flow 与 Flow Matching 是 2022 年 9、10 月的同期独立工作，上图的先后只是阅读顺序。

## 📚 论文

| 顺序 | 论文 | 核心推导 | 状态 |
| :---: | :--- | :--- | :---: |
| 1 | [[diffusion-math/ddpm\|DDPM]]（Ho et al., 2020，[arXiv:2006.11239](https://arxiv.org/abs/2006.11239)） | 闭式加噪、后验、ELBO → $L_{simple}$ | 🔄 手推中 |
| 2 | DDIM（Song et al., 2020，[arXiv:2010.02502](https://arxiv.org/abs/2010.02502)） | 非马尔可夫前向、确定性采样、$\eta$ 退化关系 | ⏳ 待读 |
| 3 | Score SDE（Song et al., 2020，[arXiv:2011.13456](https://arxiv.org/abs/2011.13456)）*选读* | VP / VE SDE、逆向 SDE、概率流 ODE | ⏳ 待读 |
| 4 | Flow Matching（Lipman et al., 2022，[arXiv:2210.02747](https://arxiv.org/abs/2210.02747)） | 条件 FM 与边缘 FM 梯度等价 | ⏳ 待读 |
| 5 | Rectified Flow（Liu et al., 2022，[arXiv:2209.03003](https://arxiv.org/abs/2209.03003)） | 直线插值、Reflow | ⏳ 待读 |

## 💻 读代码

| 笔记 | 内容 | 状态 |
| :--- | :--- | :---: |
| [[diffusion-math/2026-12-31-code-flow-matching\|读代码学扩散（一）：Flow Matching 只有四步]] | 训练四步、`forward` / `step`、为什么要分步走、和 DDIM 的关系 | 🔄 第 1 关完成，接着看 DDPM |

## ✍️ 这一类论文怎么读

> [!info] 推导类论文的流程
> 1. **推导地图**：把论文拆成 5–8 个关卡，每关写清「已知 → 目标 → 关键工具」，并标出哪步是严格推导、哪步是工程选择。
> 2. **手推练熟**：先在纸上推；卡住时拍照对照，按「方向 → 关键恒等式 → 完整推导」三级提示推进。
> 3. **自己写正文**：熟练后用 Markdown + LaTeX 自己写一遍，作为博客正文；校对只改数学错误、符号和链接。
> 4. **代码只放关键片段**：笔记里放 15 行以内的验算片段（默认折叠），完整脚本放在仓库根目录 `code/`，不进博客。
> 5. **复习用默写**：只给起点和终点默写中间推导，或遮住关键一步补全。

## 🔣 符号对照表（随阅读补充）

> [!warning] 最大的坑：时间方向不统一
> DDPM、SD3：$t$ 越大越接近噪声。Lipman 的 Flow Matching、Rectified Flow：$t=0$ 是噪声、$t=1$ 是数据。Z-Image 的 Figure 10 里干净参考图标为 $t=1$。读每篇时先确认方向。

| 概念 | DDPM / DDIM | Flow Matching / Rectified Flow |
| :--- | :--- | :--- |
| 时间 | 离散 $t=0,\dots,T$，$t=0$ 为数据 | 连续 $t\in[0,1]$，$t=1$ 为数据 |
| 加噪 / 插值 | $x_t=\sqrt{\bar\alpha_t}\,x_0+\sqrt{1-\bar\alpha_t}\,\epsilon$，$\bar\alpha_t=\prod_{s\le t}(1-\beta_s)$ | Rectified Flow：$x_t=t\,x_1+(1-t)\,x_0$，$x_0$ 为噪声、$x_1$ 为数据 |
| 网络预测 | 噪声 $\epsilon_\theta(x_t,t)$ | 速度 $v_\theta(x_t,t)$，直线路径下目标为 $x_1-x_0$ |
| 采样 | DDPM 随机逐步；DDIM $\eta=0$ 时确定性 | 解 ODE $\mathrm{d}x/\mathrm{d}t=v_\theta$ |
