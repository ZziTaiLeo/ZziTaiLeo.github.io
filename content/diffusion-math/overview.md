---
title: "主线总览：DDPM → DDIM → Rectified Flow → Flow Matching"
date: 2026-12-14
updated: 2026-12-14
tags:
  - 类别/扩散数学
  - 知识点/DDIM
  - 知识点/Rectified-Flow
  - 知识点/Flow-Matching
---

> [!abstract] 一句话主线
> **DDPM 定下「加噪—去噪」的训练方式 → DDIM 发现采样可以走确定性捷径 → Rectified Flow 干脆把路径拉成直线 → Flow Matching 把「选什么路径」变成通用框架。**
> 整条线在回答同一个问题：**从噪声走到数据，走哪条路最省步数？**

> [!tip] 怎么读这页（从粗到细）
> 第 ① 层只看一句话和一张表；第 ② 层每篇抓「问题 → 想法 → 一个公式 → 带来什么」；第 ③ 层看几篇之间怎么接上；第 ④ 层用自测题检查。每篇的完整推导放在各自的笔记里手写。

## ① 一张图、一张表

```mermaid
flowchart LR
  A["DDPM<br/>随机去噪 1000 步"] -->|"训练只依赖边缘分布<br/>同一网络换走法"| B["DDIM<br/>确定性 ODE、可跳步"]
  B -->|"路径是弯的<br/>步数少就偏"| C["Rectified Flow<br/>直线插值 + Reflow"]
  C -->|"同期独立工作<br/>一般化"| D["Flow Matching<br/>条件路径框架、OT 路径"]
  D --> E["SD3 / FLUX / Z-Image<br/>工业界训练目标"]
```

| | 路径形状 | 网络预测 | 采样 | 少步能力 | 时间方向 |
| :--- | :--- | :--- | :--- | :--- | :--- |
| [[diffusion-math/ddpm\|DDPM]] | 弯（VP） | $\epsilon$ | 随机，约 1000 步 | 弱 | $t$ 大 = 噪声 |
| DDIM | 与 DDPM 同（边缘分布不变） | $\epsilon$（直接复用 DDPM 网络） | $\eta=0$ 确定性，可跳步 | 中（路径弯） | $t$ 大 = 噪声 |
| Rectified Flow | 直线插值 | 速度 $v$ | 解 ODE | 强（Reflow 后可一步） | $X_0$ 噪声，$X_1$ 数据 |
| Flow Matching | 任选；推荐 OT 直线 | 速度 $v$ | 解 ODE | 取决于路径 | $t=0$ 噪声，$t=1$ 数据 |

## ② 每篇抓四件事

### DDIM（Song, Meng, Ermon；[arXiv:2010.02502](https://arxiv.org/abs/2010.02502)，2020-10）

- **问题**：DDPM 采样要上千步，而且每步加随机噪声，同一个起点每次结果不同。
- **想法**：DDPM 的训练目标 *only depends on the marginals* $q(x_t\mid x_0)$（§3）。于是换一族**非马尔可夫**的前向过程（§3.1），边缘分布不变，**训练好的 DDPM 网络直接拿来用**。
- **一个公式**（Eq. 12，用 DDPM 记号写；论文里的 $\alpha_t$ 就是 DDPM 的 $\bar\alpha_t$）：
  $$x_{t'}=\sqrt{\bar\alpha_{t'}}\,\underbrace{\frac{x_t-\sqrt{1-\bar\alpha_t}\,\hat\epsilon}{\sqrt{\bar\alpha_t}}}_{\hat x_0}+\sqrt{1-\bar\alpha_{t'}-\sigma_t^2}\;\hat\epsilon+\sigma_t z$$
  先由噪声预测估出 $\hat x_0$，再按目标时刻 $t'$（可以跳很多步）重新加回「该有的噪声量」。$\sigma_t$ 由 $\eta$ 控制（Eq. 16）：$\eta=1$ 退化为 DDPM，$\eta=0$ 完全确定。
- **带来什么**：
  - **跳步**：10–50 步出图；
  - **确定性**：同一噪声对应同一张图，可以在噪声空间插值（§5.3）；
  - **能反演**：图映射回噪声（§5.4），SDEdit、FlowEdit 这类编辑都依赖它；
  - **本质是 ODE**：§4.3 证明 $\eta=0$ 的 DDIM 是一个 ODE 的欧拉离散（Eq. 14）。
- **宏观读**：§3 开头 + §3.1、§4.1、§4.3。

### Rectified Flow（Liu, Gong, Liu；[arXiv:2209.03003](https://arxiv.org/abs/2209.03003)，2022-09）

- **问题**：DDIM 的 ODE 路径是弯的，步数一少，欧拉法沿切线走就偏离曲线，图会糊。
- **想法**：直接用**直线**连接噪声 $X_0\sim\pi_0$ 和数据 $X_1\sim\pi_1$（Eq. 1）：
  $$X_t=tX_1+(1-t)X_0,\qquad \min_v\int_0^1\mathbb E\big\|(X_1-X_0)-v(X_t,t)\big\|^2dt$$
  网络学速度 $v$，采样解 $dZ_t=v(Z_t,t)\,dt$。
- **为什么叫「矫正」**（§2.1，Figure 2）：许多条配对直线会**交叉**，交叉点上网络只能学到各方向的平均速度。结果是 ODE 轨迹**不会交叉**（*cannot cross each other*），相当于在交点处把线「重新接」了一遍。代价是整体流不再是直线。
- **Reflow**：用训练好的流生成配对 $(Z_0,Z_1)$ 再训一遍，$Z^{k+1}=\text{RectFlow}((Z_0^k,Z_1^k))$。每轮更直，最终可一步采样（Figure 3）。附带的保证：边缘分布不变（Theorem 3.3），凸传输代价不增（Theorem 3.5）。
- **宏观读**：§2.1（四个小标题：Rectified flow / Flows avoid crossing / Rectified flows reduce transport costs / Straight line flows yield fast simulation）+ Figure 2、3。

### Flow Matching（Lipman, Chen, Ben-Hamu, Nickel, Le；[arXiv:2210.02747](https://arxiv.org/abs/2210.02747)，2022-10）

- **问题**：连续归一化流（CNF）原本要靠模拟 ODE 来训练，很慢；能不能像扩散模型那样直接回归？
- **想法**：想要的边缘速度场 $u_t(x)$ 写不出来，但**单个数据点的条件速度场** $u_t(x\mid x_1)$ 写得出来，而且两种损失**梯度相同**（Theorem 2）：
  $$\mathcal L_{\text{FM}}=\mathbb E\,\|v_t(x)-u_t(x)\|^2,\qquad \mathcal L_{\text{CFM}}=\mathbb E\,\|v_t(x)-u_t(x\mid x_1)\|^2,\qquad \nabla_\theta\mathcal L_{\text{FM}}=\nabla_\theta\mathcal L_{\text{CFM}}$$
- **路径自由选**（§4）：高斯条件路径 $\mathcal N(\mu_t(x_1),\sigma_t(x_1)^2I)$，速度场 $u_t(x\mid x_1)=\frac{\sigma_t'}{\sigma_t}(x-\mu_t)+\mu_t'$（Theorem 3）。
  - 选扩散路径（VE、VP）回到 Score SDE / DDPM（§4.1 Example I）；
  - 选 **OT 路径** $\mu_t=tx_1,\ \sigma_t=1-(1-\sigma_{\min})t$（Eq. 20），速度场 $u_t(x\mid x_1)=\dfrac{x_1-(1-\sigma_{\min})x}{1-(1-\sigma_{\min})t}$（Eq. 21），轨迹是直线。$\sigma_{\min}=0$ 时和 Rectified Flow 的目标一致。
- **宏观读**：§3（3.1、3.2，抓 Theorem 2）+ §4.1 Example II。

## ③ 几篇怎么接上

1. **DDPM → DDIM：训练不变，采样换路。** 关键句是「目标只依赖边缘分布」。从此「怎么训」和「怎么采」可以分开考虑。
2. **DDIM → Rectified Flow：既然是解 ODE，就让 ODE 好解。** DDIM 的轨迹弯，欧拉步长一大就偏；直线轨迹上欧拉法一步就精确。
3. **Rectified Flow ↔ Flow Matching：同期独立的两条路，最后汇合。** RF 先给「直线 + 不交叉 + Reflow」的直觉和传输理论；FM 从 CNF 出发给出「条件路径可以任选、梯度相同」的一般框架。两篇提交只差一个月，不是谁继承谁。
4. **「直线」只对单个配对成立。** 数据不止一个点时，整体速度场仍然是弯的。例如数据只有 $\{-1,+1\}$ 两点，少步采样会落在中间（糊）。这正是 Reflow 要解决的事。
5. **时间方向的坑。** DDPM/DDIM 是 $t$ 大为噪声；RF 和 Lipman 的 FM 是 $t=0$ 噪声、$t=1$ 数据；SD3、FLUX 以及不少代码实现又反过来，令 $t=1$ 为噪声，速度目标写成 $\epsilon-x_0$。看到公式先确认方向，见 [[diffusion-math/index|符号对照表]]。

> [!example]- 三段最小代码（各不到 10 行，只为把公式和代码对上）
> ```python
> # DDIM 一步（eta=0）：ab, ab_prev 是 ᾱ_t 和 ᾱ_{t'}
> x0_hat = (x - (1 - ab).sqrt() * eps) / ab.sqrt()
> x = ab_prev.sqrt() * x0_hat + (1 - ab_prev).sqrt() * eps
>
> # Rectified Flow 训练（x0: 噪声, x1: 数据, 与论文方向一致）
> t = torch.rand(B, 1, 1, 1)
> xt = t * x1 + (1 - t) * x0
> loss = ((model(xt, t) - (x1 - x0)) ** 2).mean()
>
> # Euler 采样：从 t=0（噪声）积分到 t=1（数据）
> for i in range(N):
>     x = x + model(x, i / N) / N
> ```

## ④ 自测（从粗到细）

**粗：能用一句话答**
1. DDIM 为什么不用重新训练？
2. DDIM 的 $\eta$ 取 0 和 1 分别是什么？
3. Rectified Flow 里「矫正」指的是什么？
4. Flow Matching 为什么可以只回归「条件速度场」？

**中：能画图或举例**

5. 画出两条交叉的配对直线，说明网络在交点学到什么、ODE 轨迹最后长什么样。
6. 为什么直线轨迹上欧拉法一步就精确，弯的轨迹不行？
7. 把 OT 路径的 $\sigma_{\min}$ 设成 0，说明它和 Rectified Flow 的目标是同一个东西。

**细：留给各篇的推导关卡**

8. DDIM：从「边缘分布不变」出发，推出 Eq. 12 里 $\sqrt{1-\bar\alpha_{t'}-\sigma_t^2}$ 这一项从哪来。
9. DDIM：$\eta=1$ 时 $\sigma_t^2$ 等于 DDPM 的后验方差 $\tilde\beta_t$。
10. Flow Matching：证明 Theorem 2（两种损失只差一个与 $\theta$ 无关的常数）。
11. Flow Matching：由高斯路径推出 Theorem 3 的速度场公式，再代入 OT 路径得到 Eq. 21。
