---
name: ralstp-consultant
description: 使用 RALSTP（递归代理和地标战略战术规划）分析问题。基于 Dorian Buksz (RALSTP) 的博士论文。识别代理、计算难度并建议分解。
description_en: "Analyze the problem using RALSTP (Recursive Agents and Landmark Strategic Tactical Planning). Based on the PhD thesis of Dorian Buksz (RALSTP). Identify agents, calculate difficulty, and suggest decompositions."
description_ar: "قم بتحليل المشكلة باستخدام RALSTP (الوكلاء المتكررون والتخطيط التكتيكي الاستراتيجي التاريخي). بناءً على أطروحة الدكتوراه لدوريان بوكس ​​(RALSTP). تحديد العوامل، وحساب الصعوبة، واقتراح التحليلات."
description_ms: "Analisis masalah menggunakan RALSTP (Perancangan Strategik dan Taktikal Rekursif Ejen dan Mercu Tanda). Berdasarkan tesis PhD Dorian Buksz (RALSTP). Kenal pasti ejen, kira kesukaran dan cadangkan penguraian."
description_vi: "Phân tích vấn đề bằng RALSTP (Lập kế hoạch chiến lược-chiến thuật đệ quy cho tác nhân và mốc). Dựa trên luận án tiến sĩ của Dorian Buksz (RALSTP). Xác định tác nhân, tính độ khó và đề xuất phân rã."

---

# RALSTP Consultant

Based on **"Recursive Agents and Landmarks Strategic-Tactical Planning (RALSTP)"** by Dorian Buksz, King's College London, 2024.

## Core Concepts (from the thesis)

### 1. Agents Identification

**Definition:** Agents are objects with **dynamic types** that are active during goal state search.

**How to identify:**
- Dynamic type = appears as first argument of a predicate in any action's **effects**
- Static type = never appears in action effects
- Example: In Driverlog, `truck` and `driver` are dynamic (they're in `drive` action effects), but `location` is static

**Real PDDL Example (RTAM Domain):**
```pddl
(:types  
   ambulance police_car tow_truck fire_brigade - vehicle
   acc_victim vehicle car - subject
   ...
)
```
- **Agents:** ambulance, police_car, tow_truck, fire_brigade (appear in action effects like `at`, `available`, `busy`)
- **Passive:** acc_victim, car (acted upon but don't act)

### 2. Passive Objects

Objects that are NOT agents — things being acted upon but don't act themselves.
- Packages, cargo, data, files, victims in RTAM

### 3. Agent Dependencies

**Definition:** Relationships between agents based on what preconditions they satisfy for other agents.

**Types:**
- **Independent** — agents that don't depend on each other
- **Dependent** — agents that need other agents' preconditions satisfied
- **Conflicting** — agents that interfere with each other

### 4. Entanglement

**Definition:** When agents fight for shared resources (time, space, locations, etc.)

**Measurement:**
- Count of shared predicates
- Conflict frequency in goal states

**Real PDDL Example (RTAM - Road Traffic Accident):**
```pddl
(:durative-action confirm_accident
   :parameters (?V - police_car ?P - subject ?A - accident_location)
   :condition (and (at start (at ?V ?A)) (at start (at ?P ?A)) ...)
   :effect (and (at end (certified ?P)) ...)
)

(:durative-action untrap
   :parameters (?V - fire_brigade ?P - acc_victim ?A - accident_location)
   :condition (and (at start (certified ?P)) (at start (available ?V)) ...)
)
```
- **Entanglement:** `police_car` must certify BEFORE `fire_brigade` can untrap
- **Resource conflict:** Both need to be at same `accident_location`
- **Availability:** `fire_brigade` busy during untrap → others must wait

### 5. Landmarks

**Definition:** Facts that **must be true** in any valid plan (from goals back to initial state).

**Types:**
- **Fact landmarks** — propositions that must hold
- **Action landmarks** — actions that must be executed
- **Relaxed landmarks** — landmarks considering only positive effects (ignoring deletes)

**Real PDDL Example (RTAM - sequential dependencies):**
```
Goal: (delivered victim1) ∧ (delivered car1)

Required sequence of fact landmarks:
1. (certified victim1)     ← police must confirm
2. (untrapped victim1)     ← fire must free them
3. (aided victim1)         ← ambulance must treat
4. (loaded victim1 ambulance) ← ambulance must load
5. (at victim1 hospital)   ← deliver to hospital
6. (delivered victim1)     ← FINAL

Action landmarks:
- confirm_accident → untrap → first_aid → load_victim → unload_victim → deliver_victim
```

### 6. Strategic vs Tactical

- **Strategic:** Abstract planning level. Solve "what needs to happen first" ignoring details.
- **Tactical:** Detailed execution level. Solve "exactly how to do it".

### 7. Difficulty Metrics

From the thesis, difficulty increases with:
- More agents in goal state
- More entangled agents (conflicting dependencies)
- More inactive dynamic objects not in goal

**Buksz Complexity Score ≈ Agent Count × Entanglement Factor**

## Implementation Note (Natural Language vs PDDL)

This skill operates in two modes:

1.  **Conceptual Mode (Default):** Uses the LLM to apply RALSTP methodology to **natural language** problems (e.g., "Plan a marketing launch"). No PDDL files are required. The agent identifies Agents/Landmarks conceptually.
2.  **Formal Mode (Optional):** If you provide PDDL domain/problem files, the included `scripts/analyze.py` can be run to mathematically extract agents and landmarks.

*The instructions below apply to both modes, but "Real PDDL Examples" are provided for technical context.*

## Usage

For any complex problem, just describe it and I'll apply RALSTP:

```
RALSTP analyze: I need to migrate 1000 VMs from datacentre A to B with minimal downtime
```

## Output Format

```
## RALSTP Analysis

### Agents Identified
- [list agents and their types]

### Passive Objects  
- [list objects being acted upon]

### Dependency Graph
- [which agents depend on which]

### Difficulty Assessment
- Agent Count: X
- Entanglement: Low/Medium/High
- Estimated Complexity: [score]

### Strategic Phase
- [high-level plan ignoring details]

### Tactical Phase
- [detailed execution]

### Decomposition Suggestion
- Split by: [agent type / landmark / location]
- Parallelize: [what can run concurrently]
- Risks: [potential conflicts/entanglements]
```

## When to Use

**USE for:**
- Multi-step workflows with multiple actors
- Migration/tasks with dependencies
- Resource contention problems
- Complex orchestrations

**SKIP for:**
- Simple Q&A
- Single-task problems

## Reference

PhD Thesis: "Recursive Agents and Landmarks Strategic-Tactical Planning (RALSTP)" — Dorian Buksz, King's College London, 2024.

## Example: RTAM Domain (IPC-2014)

**Domain:** Road Traffic Accident Management

**Source:** https://github.com/potassco/pddl-instances/tree/master/ipc-2014/domains/road-traffic-accident-management-temporal-satisficing

### Full Analysis

**Agents (4):**
- `ambulance` — transports victims to hospital
- `police_car` — certifies accident/victims
- `tow_truck` — recovers vehicles
- `fire_brigade` — untraps victims, extinguishes fires

**Passive Objects:**
- `acc_victim` — people needing help
- `car` — vehicles involved in accident
- `accident_location`, `hospital`, `garage`

**Dependencies (Critical Path):**
```
police_car → fire_brigade → ambulance → hospital
     ↓            ↓           ↓
  certify      untrap       deliver
```

**Landmarks Chain (must execute in order):**
1. `confirm_accident` (police at scene)
2. `untrap` (fire frees victim)
3. `first_aid` (ambulance treats)
4. `load_victim` → `unload_victim` → `deliver_victim`
5. `load_car` → `unload_car` → `deliver_vehicle`

**Entanglement:**
- Multiple vehicles must be at same location (accident scene)
- Vehicles have limited availability (busy during actions)
- Sequence constraints: can't deliver before certify

**Difficulty:** High — 4 agents, tight dependencies, shared locations

---

## 中文说明

# RALSTP Consultant

基于 Dorian Buksz（伦敦国王学院，2024 年）的 **"Recursive Agents and Landmarks Strategic-Tactical Planning (RALSTP)"**（递归代理与地标战略-战术规划）。

## 核心概念（出自论文）

### 1. 代理识别

**定义：** 代理是具有**动态类型**的对象，在目标状态搜索期间处于活动状态。

**如何识别：**
- 动态类型 = 在任何动作的**效果（effects）**中作为某个谓词的第一个参数出现
- 静态类型 = 从不在动作效果中出现
- 示例：在 Driverlog 中，`truck` 和 `driver` 是动态的（它们出现在 `drive` 动作的效果中），而 `location` 是静态的

**真实 PDDL 示例（RTAM 域）：**
```pddl
(:types  
   ambulance police_car tow_truck fire_brigade - vehicle
   acc_victim vehicle car - subject
   ...
)
```
- **代理：** ambulance、police_car、tow_truck、fire_brigade（出现在 `at`、`available`、`busy` 等动作效果中）
- **被动对象：** acc_victim、car（被作用，但不主动行动）

### 2. 被动对象

不是代理的对象——被作用但自身不行动的事物。
- RTAM 中的包裹、货物、数据、文件、受害者

### 3. 代理依赖关系

**定义：** 基于一个代理为其他代理满足哪些前置条件而形成的代理之间的关系。

**类型：**
- **独立（Independent）** — 彼此不依赖的代理
- **依赖（Dependent）** — 需要其他代理满足其前置条件的代理
- **冲突（Conflicting）** — 彼此干扰的代理

### 4. 纠缠（Entanglement）

**定义：** 当代理争夺共享资源（时间、空间、位置等）时发生。

**度量方式：**
- 共享谓词的数量
- 目标状态中的冲突频率

**真实 PDDL 示例（RTAM - 道路交通事故）：**
```pddl
(:durative-action confirm_accident
   :parameters (?V - police_car ?P - subject ?A - accident_location)
   :condition (and (at start (at ?V ?A)) (at start (at ?P ?A)) ...)
   :effect (and (at end (certified ?P)) ...)
)

(:durative-action untrap
   :parameters (?V - fire_brigade ?P - acc_victim ?A - accident_location)
   :condition (and (at start (certified ?P)) (at start (available ?V)) ...)
)
```
- **纠缠：** `police_car` 必须先认证，`fire_brigade` 才能进行 untrap（解救）
- **资源冲突：** 两者都需要位于同一个 `accident_location`
- **可用性：** `fire_brigade` 在 untrap 期间处于忙碌状态 → 其他代理必须等待

### 5. 地标（Landmarks）

**定义：** 在任何有效计划中**必须为真**的事实（从目标回溯到初始状态）。

**类型：**
- **事实地标（Fact landmarks）** — 必须成立的命题
- **动作地标（Action landmarks）** — 必须执行的动作
- **松弛地标（Relaxed landmarks）** — 仅考虑正向效果（忽略删除效果）的地标

**真实 PDDL 示例（RTAM - 顺序依赖关系）：**
```
Goal: (delivered victim1) ∧ (delivered car1)

Required sequence of fact landmarks:
1. (certified victim1)     ← police must confirm
2. (untrapped victim1)     ← fire must free them
3. (aided victim1)         ← ambulance must treat
4. (loaded victim1 ambulance) ← ambulance must load
5. (at victim1 hospital)   ← deliver to hospital
6. (delivered victim1)     ← FINAL

Action landmarks:
- confirm_accident → untrap → first_aid → load_victim → unload_victim → deliver_victim
```

### 6. 战略 vs 战术

- **战略（Strategic）：** 抽象规划层面。忽略细节，解决"需要先发生什么"。
- **战术（Tactical）：** 详细执行层面。解决"具体如何去做"。

### 7. 难度指标

根据论文，难度随以下因素增加：
- 目标状态中代理数量更多
- 纠缠的代理更多（依赖关系相互冲突）
- 不在目标中的非活动动态对象更多

**Buksz 复杂度评分 ≈ 代理数量 × 纠缠因子**

## 实现说明（自然语言 vs PDDL）

此技能以两种模式运行：

1.  **概念模式（默认）：** 使用 LLM 将 RALSTP 方法论应用于**自然语言**问题（例如"规划一次营销发布"）。无需 PDDL 文件。代理在概念层面识别代理/地标。
2.  **形式化模式（可选）：** 如果你提供 PDDL 域/问题文件，可以运行随附的 `scripts/analyze.py` 来以数学方式提取代理和地标。

*以下说明适用于这两种模式，但提供"真实 PDDL 示例"是为了技术上下文。*

## 用法

对于任何复杂问题，只需描述它，我就会应用 RALSTP：

```
RALSTP analyze: I need to migrate 1000 VMs from datacentre A to B with minimal downtime
```

## 输出格式

```
## RALSTP Analysis

### Agents Identified
- [list agents and their types]

### Passive Objects  
- [list objects being acted upon]

### Dependency Graph
- [which agents depend on which]

### Difficulty Assessment
- Agent Count: X
- Entanglement: Low/Medium/High
- Estimated Complexity: [score]

### Strategic Phase
- [high-level plan ignoring details]

### Tactical Phase
- [detailed execution]

### Decomposition Suggestion
- Split by: [agent type / landmark / location]
- Parallelize: [what can run concurrently]
- Risks: [potential conflicts/entanglements]
```

## 何时使用

**适用于：**
- 涉及多个参与者的多步骤工作流
- 带有依赖关系的迁移/任务
- 资源争用问题
- 复杂的编排

**不适用于：**
- 简单问答
- 单任务问题

## 参考文献

博士论文："Recursive Agents and Landmarks Strategic-Tactical Planning (RALSTP)" — Dorian Buksz, King's College London, 2024.

## 示例：RTAM 域（IPC-2014）

**域：** 道路交通事故管理（Road Traffic Accident Management）

**来源：** https://github.com/potassco/pddl-instances/tree/master/ipc-2014/domains/road-traffic-accident-management-temporal-satisficing

### 完整分析

**代理（4 个）：**
- `ambulance` — 将受害者运送到医院
- `police_car` — 对事故/受害者进行认证
- `tow_truck` — 回收车辆
- `fire_brigade` — 解救受害者、扑灭火灾

**被动对象：**
- `acc_victim` — 需要救助的人员
- `car` — 涉事车辆
- `accident_location`、`hospital`、`garage`

**依赖关系（关键路径）：**
```
police_car → fire_brigade → ambulance → hospital
     ↓            ↓           ↓
  certify      untrap       deliver
```

**地标链（必须按顺序执行）：**
1. `confirm_accident`（警察到达现场）
2. `untrap`（消防解救受害者）
3. `first_aid`（救护车救治）
4. `load_victim` → `unload_victim` → `deliver_victim`
5. `load_car` → `unload_car` → `deliver_vehicle`

**纠缠：**
- 多辆车必须位于同一位置（事故现场）
- 车辆可用性有限（执行动作期间处于忙碌状态）
- 顺序约束：未认证前不能运送

**难度：** 高 — 4 个代理、紧密的依赖关系、共享位置
