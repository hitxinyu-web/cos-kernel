---
title: "Free-Energy Principle & Predictive Coding"
type: "concept"
tier: "L1"
origin: "ingest | raw/papers/2007/12/01/friston-stephan-2007-free-energy-and-the-brain.md"
aliases: ["Predictive Coding", "Active Inference", "Variational Free Energy"]
updated_at: "2026-12-05"
tags:
  - "cognitive-neuroscience"
  - "free-energy-principle"
  - "predictive-coding"
  - "bayesian-brain"
---
# 自由能原理与预测编码（Free-Energy Principle & Predictive Coding）

> [!NOTE]
> 由 Karl Friston 与 Klaas Stephan 系统化提出的大脑统一理论框架（[friston-stephan-2007-free-energy-and-the-brain](../../summaries/noetic-science/friston-stephan-2007-free-energy-and-the-brain.md)）：生物体通过最小化信息论意义上的**变分自由能 $F$**（感官条件惊讶 $-\ln p(\tilde{y}\mid\alpha, m)$ 的可计算上界）来维持远离热力学平衡的稳态。

## 核心计算与神经解剖机制
1. **双重最小化路径（感知服务于行动）**：$F = -\ln p(\tilde{y}\mid\alpha) + D_{\text{KL}}(q(\vartheta;\lambda)\,\|\,p(\vartheta\mid\tilde{y},\alpha))$。优化内部状态 $\lambda$（感知推理）仅用于收紧上界，使优化效应器 $\alpha$（主动采样/行动）得以改变环境输入以兑现生物体先验预期。
2. **皮层层级预测编码反转**：后向连接（深层锥体细胞，非线性调制）向下发送生成预测；前向连接（浅层锥体细胞，线性驱动、EEG 主来源）向上仅传递精度加权的**预测误差** $\tilde{\varepsilon}^{(i)}$。
3. **三层平均场时间尺度与“注意力即精度”**：毫秒级神经活动 $\mu_u$（状态推理）、秒级侧向连接与神经调质 $\mu_\gamma$（精度 $\Pi(\mu_\gamma)$ 增益调控＝**注意力**）、分钟至发育级长时突触可塑性 $\mu_\theta$（经验贝叶斯学习 / STDP），外加演化级模型选择（变分作用量 $A=\int F\,dt$）。
4. **近似边界**：该等价性依赖平均场、拉普拉斯高斯近似与类 EM 省略参数协方差，属受自然选择约束的启发式信息论原理而非热力学推导。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Concepts**: [cognitive-neuroscience](cognitive-neuroscience.md) | [predictive-modeling](../philosophy-epistemology/predictive-modeling.md) | [attention](attention.md) | [attentional-control](attentional-control.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L2 Summaries**: [friston-stephan-2007-free-energy-and-the-brain](../../summaries/noetic-science/friston-stephan-2007-free-energy-and-the-brain.md)
> - **L3 Syntheses**: [cognitive-psychology-neuroscience-os-mapping](../../syntheses/noetic-science/cognitive-psychology-neuroscience-os-mapping.md)