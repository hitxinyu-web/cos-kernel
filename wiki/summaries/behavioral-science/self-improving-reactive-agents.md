---
title: "Self-Improving Reactive Agents (Refined)"
type: "summary"
tier: "L2"
origin: re-ingest | raw/papers/1992/01/01/self-improving-reactive-agents-based-on-reinforcement-learning-planning-and-teaching.pdf
---

# 📖 RL: Experience Replay (原子化提纯)

## 🎯 核心预测原子 (Predictive Atoms)
1. **经验回放 (Experience Replay)**：记忆不应是“一次性”的。通过存储并重复利用历史轨迹，可以极大地缓解数据的稀缺性。
2. **逆序信用分配 (Backward Credit Assignment)**：从目标（Goal）向起始点（Start）逆序回放经验，是传播“因果信用”最快的方式。
3. **动作模型规划 (Action Modeling)**：建立一个内部的世界模型（预测 `next_state`），允许系统在“离线”状态下进行零风险的策略演练。

## ⚙️ Wiki 认知映射
- **Backward Replay** -> 对应 Wiki 的 **`[[wiki-lint]]` (自愈)**：当一个高层合成（L3）出现矛盾时，系统应逆向审计所有支撑该合成的 L2 原子和 Raw 源。
- **Action Modeling** -> 对应 Wiki 的 **架构预演**：在修改 `GEMINI.md` 等核心指令前，先在对话模拟中测试该修改对现有逻辑的兼容性。

## 🧬 突触连接
- **[experience-replay](../../concepts/behavioral-science/experience-replay.md)** | **[hippocampal-replay](../../concepts/philosophy-epistemology/hippocampal-replay.md)** | **[predictive-modeling](../../concepts/philosophy-epistemology/predictive-modeling.md)**

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴突触)
> * [experience-replay](../../concepts/behavioral-science/experience-replay.md) | [hippocampal-replay](../../concepts/philosophy-epistemology/hippocampal-replay.md) | [predictive-modeling](../../concepts/philosophy-epistemology/predictive-modeling.md) | [wiki-lint](../../entities/projects/wiki-lint.md)

> [!SUMMARY] 📈 Tiers (纵轴导航)
> * 暂无关联纵轴导航。