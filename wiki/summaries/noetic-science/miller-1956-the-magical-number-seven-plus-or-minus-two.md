---
title: "L2 Summary | The Magical Number Seven, Plus or Minus Two (Miller, 1956)"
type: "summary"
tier: "L2"
origin: "ingest | raw/papers/1956/03/01/miller-1956-the-magical-number-seven-plus-or-minus-two.md"
author: "George A. Miller"
published: 1956-03-01
updated_at: "2026-12-05"
tags:
  - "cognitive-psychology"
  - "working-memory"
  - "chunking"
  - "information-theory"
  - "channel-capacity"
---
# L2 Summary | 神奇的数字 7±2：人类信息加工能力的若干限制（Miller, 1956）

## 📖 学术源流与元数据
- **原始信源**: `miller-1956-the-magical-number-seven-plus-or-minus-two.md`（*Psychological Review*, 63(2), 81–97, 1956；York Classics 网页转录本）
- **核心作者**: George A. Miller（哈佛大学）

## 🎯 核心学术宗旨
将香农信息论（比特与通道容量）系统引入实验心理学，通过汇总单维与多维绝对判断、点阵亚数化（subitizing）及即时记忆广度三大领域实验数据，首次揭示**绝对判断受限于恒定比特（bits）**、**即时记忆受限于恒定组块数（chunks）**的根本分离，并阐明**重编码（recoding / chunking）**是人类突破信息瓶颈的核心认知杠杆。

---

## ⚛️ 核心预测原子（Predictive Atoms）

1. **单维绝对判断的比特天花板定律**：当观察者对任意单一连续感官维度作无时间压力的绝对判断时，传递信息量不会随备选数线性上升，而在均值 **`2.6 bits`（SD = `0.6 bit`，约 `6.5` 个无混淆类别；±1 SD 覆盖 `4–10` 类，全距 `1.6–3.9 bits` / `3–15` 类）** 附近趋于渐近上限；单纯拉宽刺激物理范围（如音高范围扩大 ~20 倍）或拼合高低音段均无法突破该通道容量。
2. **多维刺激的亚加性增益与单维精度折中**：增加独立维度（乃至完全相关的冗余维度，如 Eriksen 1954 大小/亮度/色调同步变化达 `4.1 bits`）可显著提升总通道容量（如 6 维声学刺激达 `7.2 bits` / ~`150` 类），但增量呈严格亚加性，且必然以**各单维判断精度下降**为代价——人脑擅长同时对多维特征作粗糙辨识，而非对单一维度作极精测量。
3. **绝对判断（恒定比特）与即时记忆（恒定组块）的机制解耦**：绝对判断的不变量是**信息比特数（bits）**，而即时记忆广度的不变量是**组块数（chunks，约 `7±2` 项）**，几乎独立于每块含有的比特数；Hayes（1952）将刺激从二进制（`1 bit/项`）换成 1,000 个单音节英语词（约 `10 bits/项`）时，回忆广度仅从约 `9` 项降至约 `5` 项，Pollack（1953）亦证实传递总信息量随单项比特数近似线性上升，直接证伪“即时记忆比特守恒”。
4. **重编码（Recoding）扩容与自动化瓶颈**：将低密度输入按固定比率分组重命名（如二进制 3:1 重编码为八进制）可在组块数不变的前提下成倍扩张总信息量；但短期训练因转换尚未自动化会侵占后续输入接收，唯有高强度操练后方可逼近理论倍增——Sidney Smith（1954）以 12 位八进制基线经刻苦训练，在 2:1 / 3:1 / 4:1–5:1 方案下分别达到 **`24` / `36` / `40` 位二进制**连续无错复述。
5. **“魔数七”跨现象巧合警示（反本质主义约束）**：单维绝对判断（~`6.5` 类）、点阵亚数化分界（≤`5–6` 点无错，>`7` 点估算且传递 `>4 bits` / `20–30` 类）与即时记忆广度（~`7` 组块）在数值上趋近于 7，但其底层约束机制截然不同；Miller 在文末明确提醒其可能只是“有害的毕达哥拉斯式巧合（*a pernicious, Pythagorean coincidence*）”。

---

## 📊 关键实验定量汇总表

| 范式类别 | 代表实验与维度 | 精确通道容量 / 广度数据 |
| :--- | :--- | :--- |
| **单维绝对判断** | 音高（Pollack 1952）/ 响度（Garner 1953）/ 咸度（Beebe-Center） | `2.5 bits`（~6 类）/ `2.3 bits`（~5 类）/ `1.9 bits`（~4 类） |
| **单维视觉判断** | 线性位置（Hake & Garner 1951；Coonan & Klemmer）/ 曲率（恒弦长） | `3.25 bits`（短/长曝光 `3.2–3.9 bits`，10–15 类）/ `1.6 bits`（最低） |
| **多维绝对判断** | 2D 点位置（Klemmer & Frick 1953）/ 6 维声学（Pollack & Ficks 1954）/ 8 维二元声学 | `4.6 bits` / **`7.2 bits`（~150 类）** / `6.9 bits`（~120 类） |
| **即时记忆（Bits vs Chunks）** | Hayes (1952)：二进制（1 bit）→ 1,000 单音节词（~10 bits） | 广度仅 `~9` 项 → `~5` 项（含 ~15 音素），总比特线性扩张 |
| **重编码扩容** | Sidney Smith (1954)：12 位八进制基线 × 2:1 / 3:1 / 4:1–5:1 | 二进制无错复述 **`24` → `36` → `40` 位** |

- **突破绝对判断瓶颈的三条通用路径**：① 改为相对判断；② 增加刺激维度（将 ~7 类扩至 ≥150 类）；③ 转为继时序列判断（进入即时记忆与重编码域）。

---

### 🧬 Related Knowledge Artifacts

> [!KNOWLEDGE] 🕸️ Nodes (横轴节点)
> - **Concepts**: [episodic-buffer](../../concepts/noetic-science/episodic-buffer.md) | [working-memory](../../concepts/noetic-science/working-memory.md) | [attention](../../concepts/noetic-science/attention.md) | [cognitive-psychology](../../concepts/noetic-science/cognitive-psychology.md) | [information-density](../../concepts/noetic-science/information-density.md)

> [!SUMMARY] 📈 Tiers (纵轴梯度)
> - **L3 Syntheses**: [cognitive-psychology-neuroscience-os-mapping](../../syntheses/noetic-science/cognitive-psychology-neuroscience-os-mapping.md)