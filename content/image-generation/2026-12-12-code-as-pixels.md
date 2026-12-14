---
title: "Code as Pixels (代码改像素 + 局部重渲染)"
date: 2026-12-12
published: "2026-12"
source: arXiv
organization: USC Physical Superintelligence Lab · Brown · Rice · Cornell · Toyota Research Institute
categories:
  - 图像生成
  - 图像编辑
  - 多模态与推理
tags:
  - 时间/2026
  - 类别/图像生成
  - 类别/图像编辑
  - 类别/多模态-Agent
  - 来源/arXiv
  - 来源/USC
  - 知识点/Training-free
  - 知识点/Flow-Matching编辑
  - 知识点/Agent闭环
  - 知识点/Test-time-Scaling
  - 知识点/文字渲染
arxiv: "2612.17346"
status: in-progress
updated: 2026-12-13
---

> [!abstract] 一句话核心结论（TL;DR）
> 文字 prompt 说不准「几个、在哪、写什么字」，那就**让 VLM 编码 agent 写 Python 直接改像素，再用改动前后的像素差当掩码，让冻结的 Flow Matching 模型只把掩码区域重画自然**。全程不训练：套在 Qwen-Image 上，文生图七项平均从 69.9 提到 79.9，超过 Nano-Banana-Pro（76.4）；套在 MiniMax-H3-Image 上做编辑，GEditBench v2 经 test-time scaling 到 1134.1 Elo，与 Nano-Banana-3（1133.6）持平。

- **论文原文**：[arXiv:2612.17346v1](https://arxiv.org/abs/2612.17346)（2026-12-10）
- **项目主页**：[hongyang-du.github.io/code_as_pixels](https://hongyang-du.github.io/code_as_pixels/) · **代码**：[GitHub](https://github.com/Hongyang-Du/code_as_pixels) · **数据**：[Hugging Face](https://huggingface.co/datasets/Hongyang-Du/code-as-pixels)
- **笔记时间**：2026-12-12 创建（Stage 1）· 2026-12-13 更新（A2–A5：介入时机、效率与结果、依赖项、训推一致性）
- **学习状态**：🔄 Stage 1 拆解完成，Stage 2 交互 Q&A 进行中
- **关联**：[[image-foundation/2026-12-07-z-image|Z-Image]]（同样在攻文字渲染，靠训练 vs 靠推理时补）· [[diffusion-math/index|扩散数学]]（$\hat x_0=x_k-\sigma_k v_\theta$ 是 Flow Matching 下的「由预测还原 $x_0$」）

> [!summary] 📌 复习要点（30 秒速览）
> 1. **分工**：代码负责「精确」（数量、坐标、文字、算术、指定区域不动），冻结扩散模型负责「自然」（光影、纹理、融合）。
> 2. **掩码免费**：改前改后逐像素做差就是掩码，不需要分割模型；掩码外每步重置回原图，没改的像素一个不变。
> 3. **一个 $\lambda$ 统一两种编辑**：$\lambda=0$ 是 SDEdit（改动大），$\lambda=1$ 是 FlowEdit（保细节），agent 按图自选。
> 4. **闭环**：最多 3 轮，每轮选「停 / 调超参 / 改程序 / 渲染后再修」，取最好的一轮；多轮编辑就是把上一轮输出当输入。
> 5. **边界**：能写成短的裁剪、遮罩、文字、合成脚本的编辑才受益；表情、姿态、风格、身份这类「靠感觉」的改动帮不上。

---

## 1. 全链路 Overview Pipeline

```mermaid
flowchart LR
  subgraph G["文生图"]
    P["prompt"] --> N["冻结 Flow 模型采样"] --> K["第 k 步暂停<br/>x̂0 = x_k − σ_k·v"]
  end
  subgraph E["图像编辑"]
    S["源图 x0_src"]
  end
  K --> C["VLM 编码 agent<br/>写 Python 改像素"]
  S --> C
  C --> M["像素差 → 掩码<br/>阈值 2/255，膨胀 8–16 px"]
  M --> R["掩码内重新加噪、去噪<br/>掩码外每步重置回原图"]
  R --> V{"agent 检查<br/>≤ 3 轮"}
  V -->|"调超参 / 改程序 / 再修一刀"| C
  V -->|"满意或用完轮数"| O["输出（取各轮最好）"]
```

### 原文管线图（Figure 3：生成与编辑共用一个像素—代码闭环）

<a class="kb-fig" href="../assets/code-as-pixels/fig3-pipeline.png" target="_blank" rel="noopener" data-router-ignore><img src="../assets/code-as-pixels/fig3-pipeline.png" alt="Code as Pixels Pipeline" /></a>

*🔍 点击图片在新标签页查看原图*
*图源：论文 Figure 3（CC BY 4.0）。例子是「蝌蚪长大后」：模型中途预览出一只还带尾巴的青蛙，agent 写代码用多边形掩码圈出尾巴并用 `cv2.inpaint` 抹掉，再让冻结模型在掩码内接着去噪。纵轴是噪声水平 $\sigma$，$\sigma=1$ 为纯噪声。*

---

## 2. 研究背景与核心创新

### 痛点定位（Figure 2 的三种接口）

| 接口 | 做法 | 问题 |
| :--- | :--- | :--- |
| (a) 纯代码合成 | 直接用代码画图 | 没有自然图像先验，画出来生硬 |
| (b) Prompt agent | LLM 改写 prompt，整张重新生成 | 文字表达不了精确约束；每次重采样全部像素，没改的地方也会漂 |
| (c) **Code as Pixels** | 用 Python 改像素，只在掩码内去噪 | 兼顾精确与自然 |

作者的立论：问题出在**条件接口**上。数量、字形、状态变化、背景保留这些离散约束，放进 prompt 会丢，放进像素就不会（§5）。

### 核心方法与创新点

1. **中途预览（§3.2）**：文生图采样到第 $k$ 步时，用 $\hat x_0^{(k)}=x^{(k)}-\sigma_k v_\theta$ 一步估出干净图并解码，交给 agent 看。50 步模型在第 15、25、34、42 步各看一次；MiniMax-H3 只有 6 步，在第 2–5 步看。
2. **代码改像素 + 免费掩码（§3.1）**：agent 写短的 Python（PIL、NumPy、OpenCV）改图；改前改后逐像素平均差超过 $2/255$ 的位置就是掩码，再膨胀（生成 8 px、编辑 16 px）并缩到 8 倍下采样的潜空间网格。
3. **统一编辑速度（§3.2，Eq. 2，Figure 4）**：
   $$v_\lambda=(1-\lambda)\,v_{\text{tar}}+\lambda\big(v_{\text{tar}}-v_{\text{src}}+\epsilon-x_0^{\text{src}}\big)$$
   $\lambda=0$ 就是 SDEdit，$\lambda=1$ 就是共享噪声的 FlowEdit。掩码内按 $\beta$ 混合加噪后的源图和代码草稿，掩码外每一步都重置回加噪后的源图（Eq. 3–4）；最后用羽化掩码和输入合成，没改的像素完全一致。
4. **闭环控制（§3.3）**：agent 逐图决定 prompt、$(\sigma_k,\lambda,\beta)$、引导强度、作用范围（掩码或整图）和渲染方式（扩散去噪或直接输出代码结果）。最多 3 轮，每轮四选一：提前停、调超参、改程序、渲染后再用代码修。

<a class="kb-fig" href="../assets/code-as-pixels/fig4-unified-velocity.png" target="_blank" rel="noopener" data-router-ignore><img src="../assets/code-as-pixels/fig4-unified-velocity.png" alt="Unified Editing Velocity" /></a>

*🔍 点击图片在新标签页查看原图*
*图源：论文 Figure 4（CC BY 4.0）。$\lambda$ 越大越保细节：换背景用 0.02，变季节用 1.00。*

---

## 3. 关键实验与结论

**基座模型**（全部冻结）：FLUX.1-dev、Qwen-Image、LongCat-Image、MiniMax-H3-Image。**编码 agent**：GPT-6.2 Sol。

- **文生图（7 个基准，Table B）**：开源模型中 6 项第一。Qwen-Image 七项平均 69.9 → 79.9，MiniMax-H3 63.6 → 77.2；GPT-Image-2 是 81.3。涨得最多的是 GenEval 2（计数、空间关系，+36.8~45.3）、WISE（世界知识，+16.3~31.0）和 CVTG-2K（文字渲染）。
- **单轮编辑（Table 1）**：
  - GEditBench v2：MiniMax-H3 本身 1041.4 Elo → CaP 1109.6 → test-time scaling 1134.1（Nano-Banana-3 为 1133.6）。
  - RISEBench++（推理型编辑）：42.0%，高于 Nano-Banana-3 的 40.6%；开源最好基线只有 13.6%。例子：倒计时 00:24 减 20 秒，原模型直接把「20」抄成 00:20，CaP 用 Python 先算再画（Figure 6）。
- **多轮编辑**：LME-Bench 连续 10 轮成功率 96–98%，单轮编辑器只有 0–7%，专门微调的 MT-Forcing 83%。
- **消融**：

| 设置（Qwen-Image，GEdit-Bench v1 $Q_O$，Table 2） | 分数 |
| :--- | :---: |
| 自适应 CaP | **6.89** |
| 固定 FlowEdit | 6.67 |
| 不用掩码、整图去噪 | 6.58 |
| 只用代码 | 6.06 |

  把编码 agent 换成 Claude Fable 5.2，GEditBench v2 为 1117.1 vs 1119.9，基本不变：瓶颈不在写代码的能力（Table K）。

<a class="kb-fig" href="../assets/code-as-pixels/fig9-code-only-vs-cap.png" target="_blank" rel="noopener" data-router-ignore><img src="../assets/code-as-pixels/fig9-code-only-vs-cap.png" alt="Code Only vs CaP" /></a>

*🔍 点击图片在新标签页查看原图*
*图源：论文 Figure 9（CC BY 4.0）。只用代码时替换出来的人物像贴纸；加上局部去噪后光影自然，其他人和背景不变。*

---

## 4. 局限性与边界条件

> [!warning] 值得注意的边界条件
> 1. **延迟**：每张图要多轮调用外部 VLM，比单次去噪慢得多；论文**没给**耗时和成本数字，只提了提前停止和轨迹蒸馏两个方向。
> 2. **看不准就改不准**：杂乱场景里，编辑精度取决于 agent 的视觉定位能力。
> 3. **人物、肖像、风格是弱项**：GEdit v1 人物类（Hum）CaP 为 5.62（MiniMax）/ 6.37（Qwen），约等于 Nano-Banana，低于 Qwen-Image-Edit（6.83）和 GPT-Image-2（6.56）；附录 F 把肖像、镜头运动、风格编辑列为长尾失败；姿态、表情、发型、人脸身份**未单独评测**。
> 4. **只做静态 2D 图**：不支持视频和 3D。
> 5. **适用前提**：作者原话，生成的程序 *remain short cropping, masking, text, and compositing scripts*。改动写不成这类脚本时，agent 只能整块交给模型按 prompt 重画，退化成普通的 SDEdit。

---

## 5. 交互 Q&A 精华记录（Stage 2）

> [!question]- A0 一句话概括这套范式？
> **我的回答**：这是一个编辑 agent，把图像编辑任务拆成多步，或者说直接交给 agent 来做；简单的、对像素的操作直接走代码；抽象的、需要过渡融合的，后面再补一个大模型来生成。思路是用擅长的方式去完成编辑。
>
> **对照原文**：✅ 核心判断对，就是「分工」（Figure 2c）。有四处要说准：
> - **不是二选一，默认每次都两段**：代码先改，扩散模型再在掩码内重画。纯代码输出只用于「锐利的几何或文字叠加」（§3.3）；只用代码 $Q_O$ 6.06，自适应 CaP 6.89（Table 2）。
> - **「后面补大模型」补不了抽象编辑**：代码画不出草图时（表情、姿态），agent 只能把整块交给模型按 prompt 重画，等于退化成 SDEdit；人物、肖像、风格恰恰是弱项（§4 第 3 条）。
> - **「拆多步」要分清两种**：单张图里的多轮是**检查—修正**闭环（最多 3 轮，MiniMax-H3 一半编辑第 1 轮就停），不是事先规划多步；真正的多步是多轮编辑，把上一轮输出当下一轮输入。
> - **不只是编辑**：文生图时在采样中途就介入；后面那个「大模型」是冻结的文生图基座，不是专门的编辑模型。

> [!question]- A1 对人物编辑还有效吗？适用边界在哪？
> **原文证据**：人物只有 GEdit v1 的 Hum 一列（Table F），CaP 约等于 Nano-Banana、明显低于专门微调的编辑模型；Figure 9 的「把人换成蜘蛛侠」是成功例子。
>
> **按「代码说不说得清」推断**（个人分析）：
>
> | 人物编辑 | 预期 | 原因 |
> | :--- | :---: | :--- |
> | 衣服或手举牌子上写字 | ✅ | 文字是离散约束；掩码外的人脸不动 |
> | 删路人、换背景、整个人替换 | ✅ | 位置明确，掩码好划（Figure 9） |
> | 改衣服颜色、按位置加眼镜 | 🟡 | 颜色位置代码能表达，贴合要靠模型 |
> | 改表情、姿态、发型、年龄 | ❌ | 代码画不出，退化成 SDEdit |
> | 保持人脸身份 | ⚠️ | 掩码盖到脸上时会重新去噪，长相可能变 |
>
> **一句话**：约束能精确写下来的交给代码，靠感觉判断对不对的代码帮不上。

> [!question]- A2 什么时候介入 Python？是不是快到尾部、结构图出来后让 VLM 检查作业？
> **我的理解**：先 DiT 生成，快到尾部（已经能出结构图）时用 VLM 检查作业，改得多、超过阈值的地方接着 DiT 生成。
>
> **对照原文**：✅ 「先生成、中途让 VLM 检查」是对的。有三处要说准：
> - **介入点是候选集，不固定在尾部**：在一条不改动的采样轨迹上，50 步模型于第 15 / 25 / 34 / 42 步（约 30%–84% 进度）、6 步的 MiniMax-H3 于第 2–5 步，各用 $\hat x_0=x_k-\sigma_k v_\theta$ 一步估出干净图给 agent 看；**从哪个 $\sigma_k$ 重新进入由 agent 自己定**，文生图最多两轮代码修改（App. B.1）。
> - **太早太晚各有代价**：太早预览糊、看不准；太晚剩下的去噪步太少，改动融不进去，看起来像贴上去的（Table 2 的 $\sigma$ 扫描就是在权衡这件事）。
> - **阈值不是「改得多的地方」**：$2/255$ 只用来判断「这个像素有没有被代码动过」，凡是动过的（膨胀 8 px 后）都进掩码重新加噪、去噪；没动过的保持原轨迹。重新进入时一律用 $\lambda=0$（SDEdit），看起来已经正确的预览直接提前停止、不改。

> [!question]- A3 效率怎么样？定量、定性结果如何？
> **效率（论文没给耗时和花费）**：
> - 只给了轮数：编辑平均 1.72–2.63 轮；强基座 MiniMax-H3 约一半第 1 轮就停（App. G.1、Table J）。每轮 = 一次 GPT-6.2 Sol（medium 推理）调用 + 跑 Python + 一段局部去噪。
> - 冲榜的 test-time scaling 版（1134.1 Elo）还要再叠 3 条轨迹 + 双 VLM 互验 + 两轮自我批判（best-of-4），开销成倍增加（App. F、Table I）。
> - 作者自己把延迟列为第一条局限，降本只提了「提前停」和「把轨迹蒸馏回 VLM」两个方向。
>
> **定量**：
> - 文生图七项平均：Qwen-Image 69.9 → 79.9（+10.0），LongCat +10.8，FLUX.1-dev +19.3，MiniMax-H3 +13.6；GPT-Image-2 为 81.3。涨得最多的是计数和空间（GenEval 2）、世界知识（WISE）、文字（CVTG-2K）。
> - 编辑：GEditBench v2 1109.6 Elo（TTS 后 1134.1，与 Nano-Banana-3 的 1133.6 持平）；RISEBench++ 42.0%；多轮 LME-Bench 第 10 轮成功率 96–98%。
>
> **定性**：倒计时 00:24 减 20 秒、油比水重会沉底、牛奶加醋结块、搅拌机打碎水果、把人换成蜘蛛侠、蝌蚪长大后去掉尾巴（Figures 3、6、9）。共同点：**先用代码算出「对的结果」，再让模型画「像的结果」**。

> [!question]- A4 最依赖什么？LLM agent 还是 VLM 能力？
> **原文结论**：最依赖 **VLM 的视觉理解**和**基座的渲染能力**，不是写代码能力。
> - **写代码不是瓶颈**：生成的程序都是短的裁剪、遮罩、写字、合成脚本；把 GPT-6.2 Sol 换成 Claude Fable 5.2，GEditBench v2 总分 1119.9 vs 1117.1，几乎不变，只是风格不同（Fable 改得更激进、指令遵循 +61 Elo；GPT 更保守、一致性 +59 Elo）（App. G.2、Table K）。
> - **VLM 的视觉理解是上限**：作者原话，编辑质量主要随「物体定位、状态推理、瑕疵检测」提升；局限里也写了「杂乱场景下精度取决于 agent 的视觉定位」。提前停得准不准，同样靠它的判断。
> - **基座决定画得像不像**：同一个 agent，换基座差别很大：FLUX.1-dev 1030.4 → MiniMax-H3 1109.6 Elo。弱基座重试时 58% 在改代码，强基座多在调超参和修细节。
>
> **补一句**：说是 training-free，但闭环依赖闭源的 GPT-6.2 Sol，成本和可复现性都押在外部 VLM 上。
>
> **追问：用的是什么 VLM？是不是任何 MLLM 都行？**
> - 主实验只用了 **GPT-6.2 Sol**（默认 medium 推理），它同时看图、写 Python、调超参、判断要不要停；消融里换过 **Claude Fable 5.2**（extra high）。Qwen2.5-VL-72B 只在 GEditBench v2 里**当评委**，没当 agent。
> - 原理上只要满足三点的 MLLM 都能接：① 能看图并定位（给坐标、画掩码）；② 能写出可运行的 PIL / OpenCV 脚本；③ 能对比前后两张图、判断接缝和是否达标。
> - 但论文**没测开源 MLLM 当 agent**。「写代码不是瓶颈」的结论只在两个顶级闭源模型之间成立；开源模型的视觉定位如果不够准，正好卡在作者说的上限上，效果会掉多少是未知数。

> [!question]- A5 中途改图会不会打断推理的连贯性（训推不一致）？
> **原文的设计（掩码外不会断）**：
> - 预览时同时估出 $\hat\epsilon=x_k+(1-\sigma_k)v_\theta$，满足 $(1-\sigma_k)\hat x_0+\sigma_k\hat\epsilon=x_k$，所以用它重新加噪能**精确回到暂停时的状态**（Eq. 1）。掩码外每一步都重置回这条原轨迹（Eq. 4），最后再用羽化掩码贴回，没改的像素一个不变。
> - 掩码内：代码草稿经 VAE 编码后，用**同一份噪声**加噪到 $\sigma_k$，落在训练时见过的线性路径 $x_\sigma=(1-\sigma)x_0+\sigma\epsilon$ 上。对模型来说，这和 SDEdit 的起点一样，是「合法输入」。
>
> **个人分析（论文没有单独量化）**：不一致确实存在，主要在三处。
> 1. **草稿本身不在图像流形上**：代码画的是平面、贴纸感的东西。$\sigma_k$ 太低修不回来（纯代码 Hum 只有 3.31），太高又会冲掉代码写对的结构。这就是 Table 2 要扫 $\sigma$、要由 agent 按图选的原因。
> 2. **掩码边界**：每步把掩码外强行重置，内外两边每一步并不是模型自己联合预测出来的，接缝处可能不协调。所以要膨胀掩码（生成 8 px、编辑 16 px）、最后羽化合成，agent 每轮也专门检查接缝。
> 3. **蒸馏模型更敏感**：6 步蒸馏的 MiniMax-H3 只能固定 $\lambda=0$，原因是它的源速度「没校准过，不能拿来做相减」（App. B.1）。这是论文里唯一明说的训推不一致证据。
>
> **追问：要补 SDEdit 的原理吗？是不是只关心噪声，不关心 $x_t\to x_{t-1}$ 途中 $x_t$ 被改？**
> - **要补，这条路线的合法性就建立在 SDEdit 上**：给一张「不像真图」的引导图（笔画、拼贴）加噪到 $t_0$，加噪后它和真图加噪后的分布会越来越接近（噪声越大越接近，最终都是 $\mathcal N(0,I)$），所以模型把它当成合法的 $x_{t_0}$ 去噪，得到既像引导图、又像真图的结果。代价是 $t_0$ 越大越真实、越不忠于引导图。
> - **模型没有记忆**：$v_\theta(x_t,t,c)$ 每一步只看「当前的 $x_t$ 和 $t$」，不知道 $x_t$ 是从上一步走过来的还是被人改过的。所以中途改 $x_t$ 本身**不会打断什么**，「连贯性」不是问题。
> - **真正要关心的是：改完的 $x_t$ 在这个噪声水平下像不像训练时见过的样本**，即像不像 $(1-\sigma)x_0+\sigma\epsilon$。这包括两件事，不只是噪声：
>   1. **噪声对不对**：直接把干净的代码草稿贴进带噪的 latent，模型会把它当成「这个噪声水平下的样本」，彻底出错。CaP 用**同一份 $\epsilon$** 把草稿加噪到 $\sigma_k$（Eq. 3），所以噪声的强度和统计都对，而且和掩码外的原轨迹接得上。
>   2. **内容像不像**：高 $\sigma$ 时贴纸感被噪声盖住，没问题；低 $\sigma$ 时内容清晰可见，模型就修不动了。
> - **还有一处是真不一致**：掩码外每步强行重置（Eq. 4），内外各自都合法，但拼起来的那一个 $x_t$ 不是模型联合预测出来的，接缝可能不协调（RePaint 用「跳回去重采样」专门处理这个问题；CaP 靠膨胀加羽化，再加 agent 检查）。
> - **少步蒸馏模型更挑输入**：它只在固定的几个时间点、沿老师的轨迹训练过，偏离轨迹的 $x_t$ 更容易出界，这也是 MiniMax-H3 只能固定 $\lambda=0$ 的背景。

### ⏳ 待深挖

1. $\lambda$ 统一 SDEdit 和 FlowEdit 的速度公式，直觉是什么？为什么 MiniMax-H3 只能用 $\lambda=0$？
2. 中途预览为什么选那几步？太早太糊、太晚改不动，怎么权衡？
3. 掩码外「每步重置回加噪源图」为什么能保证未编辑像素完全不变？
4. 和 [[image-foundation/2026-12-07-z-image|Z-Image]] 对比：文字渲染靠数据和训练，还是推理时用代码补？成本和天花板各在哪？
5. 这算不算图像生成上的 test-time compute？和 LLM 的推理时扩展有何异同？

---

## 6. 关联概念与个人收获

- 关联笔记：[[image-foundation/2026-12-07-z-image|Z-Image]] · [[diffusion-math/index|扩散数学]]
- 符号提醒：本文 $\sigma=1$ 为纯噪声、$v=\epsilon-x_0$，与 Rectified Flow / SD3 同向，和 Lipman Flow Matching 相反（见扩散数学的符号对照表）。
- 个人收获：*(Stage 2 结束后补)*
