---
title: "读代码学扩散（一）：Flow Matching 只有四步"
date: 2026-12-31
updated: 2026-12-31
categories:
  - 扩散数学
tags:
  - 类别/扩散数学
  - 知识点/Flow-Matching
  - 知识点/DDIM
  - 知识点/代码实践
status: in-progress
---

> [!abstract] 一句话
> 训练：抽数据、抽噪声、按 $t$ 混合，让模型猜速度。生成：从噪声出发，一小步一小步问「现在该往哪走」。
> **难的不在代码，在「答案互相打架，为什么还能训对」。**

- **代码**：[facebookresearch/flow_matching · standalone_flow_matching.ipynb](https://github.com/facebookresearch/flow_matching/blob/main/examples/standalone_flow_matching.ipynb)（前半本，无条件生成）
- **公式和推导**：看 [[diffusion-math/overview|主线总览]]，这页只讲代码

> [!tip] 📌 复习要点
> - 模型只看 `(x_t, t)`：现在在哪、现在几点。
> - `forward` 报速度，`step` 真的走一步；训练只用 `forward`。
> - 单条训练路径是直线，模型学到的是**平均方向**，所以实际走的路是弯的，要分步走。
> - DDIM 也是只看当前往下推，直接复用 DDPM 训好的模型，只换采样。

> [!warning] ⚠️ 易错点
> - 标准答案是 `dx_t`（速度），不是 `dt`；它等于 `x_1 - x_0`，**和 `t` 无关**。
> - `x_0`（噪声）也是随机抽的，每次抽三样：`x_1`、`x_0`、`t`。
> - 模型不是「计划好整条路」，每次只报**这一瞬间**的速度。
> - `make_moons` 的 `noise=0.15` 是让月牙线抖一抖，不是扩散里加的噪声。

## 1. 训练：四步

```python
x_1 = torch.tensor(make_moons(256, noise=0.15, ...)[0], ...)  # 数据：两个月牙
x_0 = torch.randn_like(x_1)                                   # 噪声
t   = torch.rand(len(x_1), 1)                                 # 时间，0=噪声，1=数据

x_t  = (1 - t) * x_0 + t * x_1                                # 混合
dx_t = x_1 - x_0                                              # 标准答案：速度
loss_fn(flow(t=t, x_t=x_t), dx_t).backward()                  # MSE
```

`make_moons` 就是这个玩具实验的数据集：一个二维点相当于一张图，两个月牙相当于真实图片的分布。

**放大到文生图**：二维点换成图像 latent，小 MLP 换成大 Transformer，再多给一个文本输入，骨架不变。

## 2. `forward` 和 `step`

| | `forward` | `step` |
| :--- | :--- | :--- |
| 比喻 | 导航：报方向和速度 | 踩油门：把车开过去一段 |
| 输出 | 速度 | 新位置 |
| 用在哪 | 训练、生成都用 | 只在生成时用 |

`step` 就是「新位置 = 老位置 + 时间 × 速度」。它先试探着走半步，用**中间点**的速度走完整步，所以一次 `step` 会调用两次模型。

## 3. 为什么只要 `(x_t, t)` 就够

- **不给 `x_1`**：那是答案，生成时根本没有。
- **必须给 `t`**：同一个位置，早期可能去任何一个月牙，后期就该靠到最近的那个。
- **目的地在权重里**：只学一种数据，就不用告诉它去哪；文生图则靠文本告诉它。

这就是**马尔可夫**：当前状态的信息足够推下一步，再翻历史也不会更准。推出来的可以是一个确定结果，也可以是一组概率。

> [!example]- 联系 RL：为什么常说 RL 需要马尔可夫
> 平衡杆只给角度、不给角速度时，「正在往回摆」和「正在往下倒」看起来一样，该做的动作却相反，策略和价值都说不清。把角速度加进状态就分开了。
>
> 它是让理论成立的**标准假设**，不是缺了就完全不能做。常用办法是把缺的信息塞进状态：游戏叠几帧画面，语言模型带上已经生成的全部文字。
>
> 去噪也能这样看（类比）：状态是 `(x_t, t, 文本)`，动作是走一步。[[image-generation/2026-12-24-flow-grpo|Flow-GRPO]] 把每一步改成带随机性的，才有不同结果可以比好坏。

## 4. 为什么不能一步走完

噪声和数据是随便配对的，经过同一个 `x_t` 的线可能通向不同的终点。MSE 遇到互相打架的答案，学到的是**平均**。

分 8 步走，最后聚成两个月牙：

![分 8 步生成：噪声逐步聚成两个月牙](../assets/diffusion-code/fm-steps8.png)

只走 1 步，糊成一条斜带子：

![只走 1 步：糊成斜带子](../assets/diffusion-code/fm-steps1.png)

*（两张图是用 notebook 原代码在 CPU 上跑出来的。）*

起点是纯噪声，去哪都有可能，这时报的方向大致朝向所有数据的中间。一步走到底，点就落在中间附近；分步走，越往后去向越明确，方向才越准。

「平均方向」为什么仍能把噪声搬成正确的数据分布，是 Flow Matching 论文证明的部分（Theorem 2），见 [[diffusion-math/overview|主线总览]]。

## 5. 和 DDPM、DDIM 的关系

| | 模型预测 | 走一步有没有随机性 | 能不能跳步 |
| :--- | :--- | :--- | :--- |
| DDPM | 噪声 | 有 | 原版逐步走 |
| DDIM（$\eta=0$） | 噪声 | 没有 | 能 |
| Flow Matching | 速度 | 没有 | 能 |

DDIM 每一步是两个动作：先**猜终点**（减掉预测的噪声，得到干净图），再**按下一时刻的比例重新混合**。

> [!example]- 换成直线比例，DDIM 就是沿速度走一步
> 这里令 $t=1$ 为噪声（和上面的 notebook 相反）：$x_t=(1-t)\,x_0+t\,\epsilon$，速度 $v=\epsilon-x_0$。
>
> 于是 $\hat x_0=x_t-t\,v$，$\hat\epsilon=x_t+(1-t)\,v$。代入「重新混合」：
> $$x_s=(1-s)\,\hat x_0+s\,\hat\epsilon=x_t-(t-s)\,v$$
> 正好是沿速度走一步。

## 6. 进度

- [x] **第 1 关** Flow Matching：说得出训练四步，看过采样聚拢的过程
- [ ] **第 2 关** DDPM：[tiny-diffusion/ddpm.py](https://github.com/tanelp/tiny-diffusion/blob/master/ddpm.py) 的 `add_noise`、训练循环、`step`
- [ ] **第 3 关** DDIM：思路已懂，还没动手；自己改 `step`，不重新训练，用更少步数出图
- [ ] **第 4 关** 真实图片：`flow_matching/examples/image/training/train_loop.py`
- [ ] 选修：`2d_rectified_flows.ipynb`，把弯路拉直

## 7. 自测

1. 不看代码，说出训练的四步。
2. 为什么 `dx_t` 里没有 `t`，模型却要输入 `t`？
3. 每一对都是直线，为什么一步走不到？
4. DDIM 为什么不用重新训练？
