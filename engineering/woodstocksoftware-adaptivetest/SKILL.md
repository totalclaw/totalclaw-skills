---
name: adaptive-testing
description: |
  使用项目响应理论 (IRT) 设计和实现自适应测试系统。在处理计算机自适应测试 (CAT)、心理测量评估、能力估计、问题校准、测试设计或 IRT 模型 (1PL/2PL/3PL) 时使用。涵盖 K-12、认证、分班和诊断评估的测试算法、停止规则、项目选择策略和实际实施模式。
description_en: "Design and implement adaptive testing systems using item response theory (IRT). Use when working on computer adaptive testing (CAT), psychometric assessment, ability estimation, item calibration, test design, or IRT models (1PL/2PL/3PL). Covers test algorithms, stopping rules, item selection strategies, and practical implementation patterns for K-12, certification, placement, and diagnostic assessments."
description_ar: "صمّم ونفّذ أنظمة اختبار تكيفية باستخدام نظرية استجابة العنصر (IRT). استخدمها عند التعامل مع الاختبار التكيفي المحوسب (CAT)، أو التقييمات السيكومترية، أو تقدير القدرة، أو معايرة العناصر، أو تصميم الاختبارات، أو نماذج IRT (1PL/2PL/3PL). تغطي خوارزميات الاختبار، وقواعد الإيقاف، واستراتيجيات اختيار العناصر، وأنماط التنفيذ العملية لتقييمات K-12، والشهادات، والتنسيب، والتقييم التشخيصي."
description_ms: "Reka bentuk dan laksanakan sistem ujian adaptif menggunakan teori respons item (IRT). Gunakan semasa mengendalikan ujian adaptif komputer (CAT), penilaian psikometrik, anggaran keupayaan, penentukuran item, reka bentuk ujian atau model IRT (1PL/2PL/3PL). Meliputi algoritma ujian, peraturan berhenti, strategi pemilihan item dan corak pelaksanaan praktikal untuk K-12, pensijilan, penempatan dan penilaian diagnostik."
description_vi: "Thiết kế và triển khai hệ thống kiểm tra thích ứng bằng lý thuyết ứng đáp câu hỏi (IRT). Dùng khi xử lý kiểm tra thích ứng máy tính (CAT), đánh giá tâm trắc, ước lượng năng lực, hiệu chuẩn câu hỏi, thiết kế kiểm tra hoặc mô hình IRT (1PL/2PL/3PL). Bao gồm thuật toán kiểm tra, quy tắc dừng, chiến lược chọn câu hỏi và mẫu triển khai thực tế cho K-12, chứng nhận, phân loại và đánh giá chẩn đoán."

---

# Adaptive Testing with IRT

Design computerized adaptive tests that measure ability efficiently and accurately using Item Response Theory.

## Core Concept

Adaptive tests adjust difficulty in real-time based on student responses. A correct answer → harder question. Incorrect → easier question. The result: accurate ability estimates in ~50% fewer questions than fixed-length tests.

**Key advantage:** Traditional tests waste time on too-easy or too-hard questions. Adaptive tests spend time where measurement matters most — near the student's ability level.

## Quick Decision Tree

| You need to... | See |
|----------------|-----|
| Understand IRT models and parameters | [IRT Fundamentals](#irt-fundamentals) |
| Design a new adaptive test | [Test Design Workflow](#test-design-workflow) |
| Choose item selection algorithm | [Item Selection](#item-selection-strategies) |
| Decide when to stop the test | [Stopping Rules](#stopping-rules) |
| Calibrate new questions | `references/calibration.md` |
| Implement CAT algorithm | `references/implementation.md` |

---

## IRT Fundamentals

### The 3-Parameter Logistic (3PL) Model

Most adaptive tests use the 3PL model. Each question has three parameters:

- **a** (discrimination) — How well the question differentiates ability levels. Higher = steeper curve. Typical range: 0.5 to 2.5
- **b** (difficulty) — The ability level where P(correct) = 0.5. Range: -3 to +3 (standardized scale)
- **c** (guessing) — Probability of guessing correctly. Usually 0.2 to 0.25 for multiple choice

**Probability of correct response:**
```
P(correct | ability, a, b, c) = c + (1 - c) / (1 + e^(-a(ability - b)))
```

**Simpler models:**
- **2PL:** Set c = 0 (no guessing parameter)
- **1PL (Rasch):** Set c = 0 and a = 1 for all items (only difficulty varies)

Use 3PL for high-stakes tests. Use 2PL/1PL when sample size is small (<500 responses per item).

### Information and Standard Error

**Information** measures how precisely an item estimates ability at a given level. Peak information occurs when ability ≈ difficulty (b parameter).

**Standard Error (SE)** is the inverse of information:
```
SE = 1 / sqrt(Information)
```

**Goal of CAT:** Maximize information (minimize SE) at the student's true ability level.

---

## Test Design Workflow

### 1. Define Test Specifications

- **Purpose:** Placement, diagnostic, certification, progress monitoring?
- **Content domain:** Single skill or multidimensional?
- **Target population:** What ability range (-3 to +3)?
- **Constraints:** Time limit, minimum/maximum length, content balance

### 2. Build Item Bank

**Minimum bank size:** 10× the average test length. For a 20-item CAT, you need ≥200 calibrated items.

**Distribution targets:**
- Difficulty (b): Spread across expected ability range
- Discrimination (a): Target 1.0 to 2.0 (high discrimination)
- Exposure: No item used >20% of the time

**Content balancing:** If testing math, ensure geometry/algebra/etc. are proportionally represented.

### 3. Choose Algorithms

Pick one from each category:

**Item selection:** (see below)
- Maximum Information
- Randomesque (MFI + exposure control)
- Content balancing

**Ability estimation:**
- Maximum Likelihood Estimation (MLE)
- Expected A Posteriori (EAP) — better for extreme scores
- Weighted Likelihood (WLE)

**Stopping rule:** (see below)
- Fixed length
- Standard error threshold
- Information threshold

### 4. Simulate Performance

Before going live, simulate 1000+ test sessions with known abilities. Check:
- Average test length
- SE at different ability levels
- Item exposure rates
- Content balance adherence

Adjust if needed.

---

## Item Selection Strategies

### Maximum Fisher Information (MFI)

**Rule:** Select the item with highest information at current ability estimate.

**Pros:** Optimal precision, shortest tests
**Cons:** Overuses "best" items, poor security

**Use when:** Pilot testing, low-stakes practice

### Randomesque (MFI + Exposure Control)

**Rule:** Select from top N items by information (e.g., top 5), choose randomly from that set.

**Pros:** Balances precision and security
**Cons:** Slightly longer tests than pure MFI

**Use when:** Operational tests, default choice

### a-Stratified

**Rule:** Start with high-discrimination items (high a), use mid-discrimination later.

**Pros:** Fast initial ability estimate
**Cons:** Complex to implement

**Use when:** Very large item banks, research settings

### Content Balancing

**Rule:** Track content area usage, prioritize underrepresented areas when selecting next item.

**Implementation:** Weight information by content constraint satisfaction.

**Use when:** Blueprint requirements, multidimensional tests

---

## Stopping Rules

### Fixed Length

Stop after N items (e.g., 20 questions).

**Pros:** Predictable time, simple
**Cons:** May over/under-test some students

**Use when:** Time limits matter, simple implementation needed

### Standard Error Threshold

Stop when SE < target (e.g., SE < 0.3).

**Pros:** Consistent precision across ability levels
**Cons:** Variable test length (harder to schedule)

**Typical targets:**
- Low-stakes: SE < 0.4
- Medium-stakes: SE < 0.3
- High-stakes: SE < 0.25

**Use when:** Precision matters more than time

### Combined Rule

Stop when (SE < target) OR (length ≥ max) OR (length ≥ min AND ability estimate stable).

**Use when:** Production systems (safest approach)

---

## Practical Considerations

### Starting Ability Estimate

**Options:**
1. Population mean (θ = 0)
2. Prior information (e.g., grade level, previous test)
3. First question is medium difficulty, estimate from there

Never start at extremes (-3 or +3).

### Handling Extreme Response Patterns

**All correct or all incorrect:** MLE fails. Use EAP or Bayesian prior to regularize.

**Rapid changes:** If ability estimate jumps >1.0, consider response anomaly (cheating, guessing).

### Exposure Control

Track how often each item is used. Flag items used >20% of the time. Consider:
- Randomesque selection (above)
- Sympson-Hetter method (advanced)
- Periodic item bank refresh

### Multidimensional IRT (MIRT)

If testing multiple skills (e.g., algebra + geometry), use separate ability estimates per dimension. Select items to balance information across dimensions.

**Warning:** MIRT requires larger item banks and more complex calibration.

---

## Common Mistakes

❌ **Too few items in bank** → High exposure, security risk
✅ Aim for 10× average test length

❌ **Poorly distributed difficulties** → Accurate only in narrow ability range  
✅ Spread items across -2 to +2 difficulty

❌ **Ignoring content balance** → May skip important topics  
✅ Build content constraints into item selection

❌ **Using MLE for all incorrect** → Returns -∞  
✅ Use EAP or cap estimates at -3/+3

❌ **No exposure control** → Same items every test  
✅ Use randomesque or Sympson-Hetter

---

## When to Load References

| Need | File |
|------|------|
| Calibrate new items (collect data, estimate parameters) | `references/calibration.md` |
| Implement CAT algorithm (code patterns, libraries) | `references/implementation.md` |

---

## Real-World Example: K-12 Math Placement

**Setup:**
- Item bank: 300 questions, b from -2 (basic) to +2 (advanced)
- Target: SE < 0.35 or max 25 questions
- Content: 40% algebra, 30% geometry, 30% statistics
- Algorithm: Randomesque (top 5), EAP estimation

**Flow:**
1. Start at θ = 0 (grade-level average)
2. Select item: b ≈ 0, content area needed
3. Student answers → update ability estimate (EAP)
4. Select next: maximize information at new θ, respect content balance, randomesque from top 5
5. Stop when SE < 0.35 or 25 questions reached
6. Report: ability estimate + placement recommendation

**Result:** Average 18 questions, 95% of students placed within ±0.5 grade levels of true ability.

---

## Further Reading

- Lord, F. M. (1980). *Applications of Item Response Theory to Practical Testing Problems*
- Wainer, H. (2000). *Computerized Adaptive Testing: A Primer* (2nd ed.)
- van der Linden, W. J., & Glas, C. A. W. (2010). *Elements of Adaptive Testing*

IRT packages:
- Python: `mirt`, `girth`, `catsim`
- R: `mirt`, `TAM`, `catR`
- Production: Custom implementation or AdaptiveTest.io

---

## 中文说明

# 基于 IRT 的自适应测试

利用项目响应理论 (Item Response Theory) 设计计算机自适应测试，高效且精确地测量能力水平。

## 核心概念

自适应测试根据学生的作答情况实时调整难度。答对 → 出更难的题。答错 → 出更简单的题。结果是：相比固定长度的测试，用大约少 50% 的题目就能得到精确的能力估计。

**关键优势：** 传统测试在过于简单或过于困难的题目上浪费时间。自适应测试把时间花在测量最重要的地方——也就是学生能力水平附近。

## 快速决策树

| 你需要…… | 参见 |
|----------------|-----|
| 理解 IRT 模型和参数 | [IRT 基础](#irt-fundamentals) |
| 设计一个新的自适应测试 | [测试设计流程](#test-design-workflow) |
| 选择项目选择算法 | [项目选择](#item-selection-strategies) |
| 决定何时停止测试 | [停止规则](#stopping-rules) |
| 校准新题目 | `references/calibration.md` |
| 实现 CAT 算法 | `references/implementation.md` |

---

## IRT 基础

### 三参数逻辑斯蒂 (3PL) 模型

大多数自适应测试使用 3PL 模型。每道题有三个参数：

- **a**（区分度）—— 题目区分能力水平的好坏程度。值越高 = 曲线越陡。典型范围：0.5 到 2.5
- **b**（难度）—— P(答对) = 0.5 时对应的能力水平。范围：-3 到 +3（标准化量表）
- **c**（猜测）—— 猜对的概率。选择题通常为 0.2 到 0.25

**答对的概率：**
```
P(correct | ability, a, b, c) = c + (1 - c) / (1 + e^(-a(ability - b)))
```

**更简单的模型：**
- **2PL：** 设 c = 0（无猜测参数）
- **1PL (Rasch)：** 对所有项目设 c = 0 且 a = 1（仅难度变化）

高利害测试使用 3PL。当样本量较小时（每个项目 <500 次作答）使用 2PL/1PL。

### 信息量与标准误

**信息量**衡量某项目在给定能力水平上估计能力的精确程度。当能力 ≈ 难度（b 参数）时信息量达到峰值。

**标准误 (SE)** 是信息量的倒数：
```
SE = 1 / sqrt(Information)
```

**CAT 的目标：** 在学生真实能力水平处最大化信息量（最小化 SE）。

---

## 测试设计流程

### 1. 定义测试规格

- **目的：** 分班、诊断、认证、还是进度监控？
- **内容领域：** 单一技能还是多维？
- **目标人群：** 哪个能力范围（-3 到 +3）？
- **约束条件：** 时间限制、最小/最大长度、内容平衡

### 2. 构建题库

**最小题库规模：** 平均测试长度的 10 倍。对于 20 题的 CAT，你需要 ≥200 个已校准的项目。

**分布目标：**
- 难度 (b)：分散覆盖预期的能力范围
- 区分度 (a)：目标 1.0 到 2.0（高区分度）
- 曝光率：任何项目使用率不超过 20%

**内容平衡：** 如果测试数学，确保几何/代数等内容按比例呈现。

### 3. 选择算法

从每个类别中各选一个：

**项目选择：**（见下文）
- 最大信息量
- Randomesque（MFI + 曝光控制）
- 内容平衡

**能力估计：**
- 最大似然估计 (MLE)
- 期望后验 (EAP) —— 对极端分数更佳
- 加权似然 (WLE)

**停止规则：**（见下文）
- 固定长度
- 标准误阈值
- 信息量阈值

### 4. 模拟性能

在正式上线前，用已知能力模拟 1000 次以上的测试会话。检查：
- 平均测试长度
- 不同能力水平下的 SE
- 项目曝光率
- 内容平衡的遵守情况

如有需要进行调整。

---

## 项目选择策略

### 最大 Fisher 信息量 (MFI)

**规则：** 在当前能力估计处选择信息量最高的项目。

**优点：** 精度最优，测试最短
**缺点：** 过度使用"最佳"项目，安全性差

**适用场景：** 试测、低利害练习

### Randomesque（MFI + 曝光控制）

**规则：** 从信息量排名前 N 的项目（例如前 5）中随机选择一个。

**优点：** 平衡精度与安全性
**缺点：** 测试略长于纯 MFI

**适用场景：** 正式测试，默认选择

### a 分层

**规则：** 先用高区分度项目（高 a），之后再用中等区分度项目。

**优点：** 快速得到初始能力估计
**缺点：** 实现复杂

**适用场景：** 超大题库、研究场景

### 内容平衡

**规则：** 跟踪各内容领域的使用情况，选择下一项目时优先考虑代表性不足的领域。

**实现：** 用内容约束满足度对信息量加权。

**适用场景：** 蓝图要求、多维测试

---

## 停止规则

### 固定长度

在 N 个项目后停止（例如 20 题）。

**优点：** 时间可预测，简单
**缺点：** 可能对某些学生过度/不足测试

**适用场景：** 需要时间限制、需要简单实现时

### 标准误阈值

当 SE < 目标值时停止（例如 SE < 0.3）。

**优点：** 各能力水平精度一致
**缺点：** 测试长度可变（更难排期）

**典型目标值：**
- 低利害：SE < 0.4
- 中利害：SE < 0.3
- 高利害：SE < 0.25

**适用场景：** 精度比时间更重要时

### 组合规则

当 (SE < 目标值) 或 (长度 ≥ 最大值) 或 (长度 ≥ 最小值 且 能力估计稳定) 时停止。

**适用场景：** 生产系统（最稳妥的方法）

---

## 实际考量

### 起始能力估计

**选项：**
1. 总体均值 (θ = 0)
2. 先验信息（例如年级水平、之前的测试）
3. 第一题为中等难度，从此处开始估计

切勿从极端值（-3 或 +3）开始。

### 处理极端作答模式

**全对或全错：** MLE 失效。使用 EAP 或贝叶斯先验进行正则化。

**剧烈变化：** 如果能力估计跳变 >1.0，需考虑作答异常（作弊、猜测）。

### 曝光控制

跟踪每个项目的使用频率。标记使用率 >20% 的项目。可考虑：
- Randomesque 选择（见上文）
- Sympson-Hetter 方法（进阶）
- 定期刷新题库

### 多维 IRT (MIRT)

如果测试多项技能（例如代数 + 几何），为每个维度使用独立的能力估计。选择项目以在各维度间平衡信息量。

**警告：** MIRT 需要更大的题库和更复杂的校准。

---

## 常见错误

❌ **题库中项目太少** → 高曝光率、安全风险
✅ 目标为平均测试长度的 10 倍

❌ **难度分布不佳** → 仅在狭窄的能力范围内精确  
✅ 将项目分散在 -2 到 +2 的难度上

❌ **忽视内容平衡** → 可能跳过重要主题  
✅ 在项目选择中纳入内容约束

❌ **对全错使用 MLE** → 返回 -∞  
✅ 使用 EAP 或将估计值限制在 -3/+3

❌ **无曝光控制** → 每次测试都是同样的项目  
✅ 使用 randomesque 或 Sympson-Hetter

---

## 何时加载参考文件

| 需求 | 文件 |
|------|------|
| 校准新项目（收集数据、估计参数） | `references/calibration.md` |
| 实现 CAT 算法（代码模式、库） | `references/implementation.md` |

---

## 真实示例：K-12 数学分班

**设置：**
- 题库：300 道题，b 从 -2（基础）到 +2（高级）
- 目标：SE < 0.35 或最多 25 题
- 内容：40% 代数、30% 几何、30% 统计
- 算法：Randomesque（前 5）、EAP 估计

**流程：**
1. 从 θ = 0（年级平均水平）开始
2. 选择项目：b ≈ 0，符合所需的内容领域
3. 学生作答 → 更新能力估计 (EAP)
4. 选择下一项目：在新 θ 处最大化信息量，遵守内容平衡，从前 5 中 randomesque
5. 当 SE < 0.35 或达到 25 题时停止
6. 报告：能力估计 + 分班建议

**结果：** 平均 18 题，95% 的学生被分到距其真实能力 ±0.5 个年级水平的范围内。

---

## 延伸阅读

- Lord, F. M. (1980). *Applications of Item Response Theory to Practical Testing Problems*
- Wainer, H. (2000). *Computerized Adaptive Testing: A Primer* (2nd ed.)
- van der Linden, W. J., & Glas, C. A. W. (2010). *Elements of Adaptive Testing*

IRT 软件包：
- Python: `mirt`, `girth`, `catsim`
- R: `mirt`, `TAM`, `catR`
- 生产环境：自定义实现或 AdaptiveTest.io
