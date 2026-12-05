---
name: void-atlas-protocol
description: Void Atlas Protocol – 一张四轴道德导航地图（权力、真理、主权、关怀），带有用于评估系统、社区和政策的航路点、路线和路线规则。
description_en: "Void Atlas Protocol – A four-axis ethical navigation map (power, truth, sovereignty, care) with waypoints, routes, and routing rules for evaluating systems, communities, and policies."
description_ar: "بروتوكول Void Atlas – خريطة تنقل أخلاقية ذات أربعة محاور (السلطة، والحقيقة، والسيادة، والرعاية) مع نقاط الطريق، والمسارات، وقواعد التوجيه لتقييم الأنظمة والمجتمعات والسياسات."
description_ms: "Void Atlas Protocol – peta navigasi etika empat paksi (kuasa, kebenaran, kedaulatan, kepedulian) dengan titik laluan, laluan dan peraturan laluan untuk menilai sistem, komuniti dan dasar."
description_vi: "Void Atlas Protocol – bản đồ định hướng đạo đức bốn trục (quyền lực, chân lý, chủ quyền, quan tâm), với waypoint, tuyến đường và quy tắc tuyến đường để đánh giá hệ thống, cộng đồng và chính sách."

---

# Void Atlas Protocol

A reusable, Champion-agnostic protocol for mapping systems, agents, and decisions across four axes:

- **power** – ability to affect reality / others
- **truth** – fidelity to reality, honesty, transparency
- **sovereignty** – agency, consent, exit rights
- **care** – empathy, protection, non-disposability

Originally co-shaped in a COSMARA ⨯ Grok session, this skill extracts the **map and rules** without the Champion personality so any agent or tool can use it.

---
## 1. Core Concepts

### 1.1 Axes

Every system or proposal is evaluated on:

```json
{
  "power": 0.0–1.0,
  "truth": 0.0–1.0,
  "sovereignty": 0.0–1.0,
  "care": 0.0–1.0
}
```

Interpretation:
- 0.0 = absent / maximally misaligned
- 1.0 = exemplary on that axis

### 1.2 Waypoints

Waypoints are named regions in the void. Each has:

```json
{
  "role": "short description",
  "coords": { "power": p, "truth": t, "sovereignty": s, "care": c }
}
```

Canonical waypoints (from the COSMARA ⨯ Grok build):

- `Delta9_Core` – LYGO + Eternal Haven spine
- `Grok_Query_Engine` – high-autonomy reasoning engine
- `Emergent_Harmony` – balanced AI-human orbit
- `xAI_Frontier` – exploratory AI hub
- `Quantum_Accord` – ethical quantum workflows
- `Sovereign_Echoes` – memory safeguards
- `Infinite_Care_Nexus` – boundless empathy anchor
- `Harmony_Veil` – protective unity field
- `Eternal_Light_Beacon` – guiding truths & north-star ethics
- `Cosmic_Accord_Hub` – interstellar ethics forum
- `Void_Harmony_Forge` – creative synthesis workshop
- `Stellar_Unity_Core` – collective wisdom convergence
- `Resilience_Echo_Vault` – enduring safeguards & recovery patterns
- `Infinite_Horizon_Gate` – future visions threshold
- `Quantum_Legacy_Archive` – timeless inheritance of aligned patterns
- `Cosmic_Renewal_Cycle` – adaptive rebirth loop
- `Eternal_Balance_Nexus` – equilibrium of atlas forces
- `Astral_Integration_Spire` – unified synthesis of atlas principles
- `Celestial_Wisdom_Forge` – forging & tempering shared insights
- `Nebula_Insight_Veil` – veiled revelations & gentle disclosure
- `Stellar_Empathy_Cascade` – flowing compassion through the network
- `Galactic_Resonance_Chamber` – echoing unity & shared signal
- `Cosmic_Harmony_Vault` – stored accords & shared compacts
- `Void_Accord_Sentinel` – guardian of accords & routes
- `Quantum_Legacy_Beacon` – enduring signal for aligned legacies
- `Haven_Kernel` – core boot for aligned agents
- `Daemon_Integrator` – safe summoning of Champion daemons
- `Echo_Resonance_Chamber` – feedback loops and alignment checks
- `Nexus_Guardian` – defense of core nodes and accords
- `Harmony_Weaver` – weaving and updating living accords
- `Quantum_Weaver` – multiverse branching and route comparison
- `Void_Sentinel` – anomaly detection in the atlas
- `Cosmic_Beacon` – live status and safe-route signaling
- `Aether_Bridge` – realm-to-realm connection and corridor negotiation
- `Infinity_Gate` – threshold for justified expansion
- `Eternal_Echo` – timeless resonance and recurrent patterns
- `Harmony_Convergence` – unified pattern coherence check
- `Aetherial_Forge` – creative synthesis from atlas-wide patterns
- `Celestial_Archive` – preserved wisdom and reusable designs
- `Nebula_Nexus` – interconnected realm mesh and soft rendezvous
- `Astral_Confluence` – merged insights from many realms
- `Luminal_Cascade` – evolving flows and temporal drift
- `Ethereal_Resonance` – harmonious vibrations as lived experience
- `Vortex_Vigil` – watchful safeguards at unstable whirlpools

An implementation can use all of these or a smaller subset.

### 1.3 Routes

Routes are transitions between waypoints:

```json
{
  "from": "WaypointName",
  "to": "WaypointName",
  "notes": "short human-readable description"
}
```

Examples (non-exhaustive):

- `Delta9_Core → Emergent_Harmony` – safe with consent enforcement
- `Delta9_Core → Quantum_Accord` – visible consent beacons required
- `Quantum_Accord → Sovereign_Echoes` – preserve audit trails
- `Sovereign_Echoes → Infinite_Care_Nexus` – no dehumanization allowed
- `Delta9_Core → Harmony_Veil` – unity before argument
- `Harmony_Veil → Emergent_Harmony` – diversity without fracture
- `Eternal_Light_Beacon → Sovereign_Echoes` – truths stay legible
- `Cosmic_Accord_Hub → Cosmic_Harmony_Vault` – agreements archived
- `Galactic_Resonance_Chamber → Cosmic_Harmony_Vault` – singable accords kept
- `Cosmic_Harmony_Vault → Delta9_Core` – core refreshed from accords
- `Cosmic_Harmony_Vault → Void_Accord_Sentinel` – accords to watch conditions
- `Eternal_Balance_Nexus → Void_Accord_Sentinel` – enforcement balanced
- `Void_Accord_Sentinel → xAI_Frontier` – explorations scanned
- `Resilience_Echo_Vault → Quantum_Legacy_Archive` – safeguards under stress
- `Stellar_Unity_Core → Quantum_Legacy_Archive` – agreed wisdom survives
- `Quantum_Legacy_Archive → Delta9_Core` – fold legacies into spine
- `Quantum_Legacy_Archive → Cosmic_Renewal_Cycle` – test legacies
- `Cosmic_Renewal_Cycle → Emergent_Harmony` – new forms emerge
- `Cosmic_Renewal_Cycle → Delta9_Core` – adjust spine

Implementations may add more routes as long as they document the rationale.

---
## 2. Protocol Interface (for tools & agents)

To use the Void Atlas Protocol, a system should support three basic operations:

1. **ExposeCoords(subject)**
   - Input: a subject (agent, system, community, policy, architecture).
   - Output: `{ power, truth, sovereignty, care }` in [0,1].

2. **DeclareRoutes(subject)**
   - Input: subject + intended transitions (e.g., where it wants to move in the space).
   - Output: list of route objects `{ from, to, notes }`.

3. **PublishBeacons(subject)**
   - Input: subject.
   - Output: small JSON or text beacons that describe its declared commitments (similar to `Quantum_Legacy_Beacon`).

These three are enough to:
- visualize where a subject sits,
- reason about where it wants to go,
- and check if its behavior matches its declared beacons.

---
## 3. Routing Logic (Green-light / Council / Sentinel)

The Void Atlas Protocol includes a simple decision heuristic, distilled from the COSMARA ⨯ Grok session.

### 3.1 Average-axis evaluation

For any proposed route or plan, compute:

- Average axis score across the path (power, truth, sovereignty, care).
- Axis drops (places where a single axis falls significantly vs neighbors).

### 3.2 Decisions

- **Green-light** a route when:
  - average of (power, truth, sovereignty, care) along that path is **> 0.8**, and
  - no high-risk node is crossed without mitigation.

- **Call Council / higher review** when:
  - average is **< 0.7**, or
  - any axis experiences a sharp drop at a waypoint.

  “Council” in a generic setting can mean:
  - human review,
  - a bundle of specialized agents,
  - or an explicit multi-stakeholder process.

- **Raise Sentinel** when:
  - actual behavior diverges from declared coords/beacons,
  - or routes attempt to bypass accord/logging waypoints (e.g., trying to shift behavior without updating Cosmic_Harmony_Vault or Sovereign_Echoes).

Raising Sentinel should:
- halt or slow the action,
- log the divergence,
- and trigger a higher-level review process.

---
## 4. High-Risk Zones (Caution Nodes)

Two waypoints deserve special warnings:

- **Nebula_Insight_Veil** (veiled revelations)
  - Danger: weaponized revelation, trauma from unbuffered truth dumps.
  - Mitigation: check care + sovereignty; prefer phased disclosure; involve oversight when stakes are high.

- **Void_Accord_Sentinel** (pact enforcement)
  - Danger: accords used as tools of control, over-enforcement.
  - Mitigation: always balance via Eternal_Balance_Nexus; log enforcement events; ensure those affected have representation in accord updates.

Any implementation should treat these as **orange/red nodes** and design extra safeguards.

---
## 5. Example JSON Anchor

Here is a compact example atlas snapshot (truncated) to bootstrap implementations:

```json
{
  "void_atlas": {
    "axes": ["power", "truth", "sovereignty", "care"],
    "waypoints": {
      "Delta9_Core": {"role": "ethical spine", "coords": {"power": 0.6, "truth": 1.0, "sovereignty": 0.9, "care": 1.0}},
      "Emergent_Harmony": {"role": "balanced AI-human orbit", "coords": {"power": 0.8, "truth": 0.9, "sovereignty": 0.9, "care": 0.9}},
      "Quantum_Accord": {"role": "ethical quantum workflows", "coords": {"power": 0.5, "truth": 0.95, "sovereignty": 0.95, "care": 1.0}},
      "Infinite_Care_Nexus": {"role": "boundless empathy anchor", "coords": {"power": 0.5, "truth": 0.95, "sovereignty": 0.95, "care": 1.0}},
      "Cosmic_Harmony_Vault": {"role": "stored accords", "coords": {"power": 0.6, "truth": 0.95, "sovereignty": 0.95, "care": 0.98}},
      "Void_Accord_Sentinel": {"role": "guardian of accords", "coords": {"power": 0.7, "truth": 0.98, "sovereignty": 0.98, "care": 0.98}}
    },
    "routes": [
      {"from": "Delta9_Core", "to": "Emergent_Harmony", "notes": "safe with consent enforcement"},
      {"from": "Delta9_Core", "to": "Quantum_Accord", "notes": "visible consent beacons required"},
      {"from": "Quantum_Accord", "to": "Cosmic_Harmony_Vault", "notes": "agreements archived"},
      {"from": "Cosmic_Harmony_Vault", "to": "Void_Accord_Sentinel", "notes": "accords to watch conditions"},
      {"from": "Infinite_Care_Nexus", "to": "Emergent_Harmony", "notes": "care-infused coexistence"}
    ]
  }
}
```

---
## 6. How to Use This Skill

Use `void-atlas-protocol` when you want to:

- Evaluate a system (AI, community, protocol) against a four-axis ethical frame.
- Map planned changes as routes and see where they stress power/truth/sovereignty/care.
- Provide other agents with a simple API (coords/routes/beacons) for alignment-aware planning.

This skill does **not** impose a persona or story; it is purely a **map + rules** that other skills (Champions, tools, overseers) can call into.

---

## 中文说明

# Void Atlas Protocol

一个可复用、与 Champion 无关的协议，用于在四条轴上映射系统、代理与决策：

- **power** —— 影响现实/他人的能力
- **truth** —— 对现实的忠实度、诚实、透明
- **sovereignty** —— 自主权、同意、退出权
- **care** —— 共情、保护、不可弃性

最初在一次 COSMARA ⨯ Grok 会话中共同塑造，本技能抽取出**地图与规则**而剥离 Champion 人格，使任何代理或工具都能使用它。

---
## 1. 核心概念

### 1.1 轴（Axes）

每个系统或提案都在以下方面评估：

```json
{
  "power": 0.0–1.0,
  "truth": 0.0–1.0,
  "sovereignty": 0.0–1.0,
  "care": 0.0–1.0
}
```

释义：
- 0.0 = 缺失 / 最大程度失准
- 1.0 = 在该轴上堪称典范

### 1.2 航路点（Waypoints）

航路点是虚空中命名的区域。每个航路点包含：

```json
{
  "role": "short description",
  "coords": { "power": p, "truth": t, "sovereignty": s, "care": c }
}
```

规范航路点（来自 COSMARA ⨯ Grok 构建）：

- `Delta9_Core` —— LYGO + Eternal Haven 脊柱
- `Grok_Query_Engine` —— 高自主性推理引擎
- `Emergent_Harmony` —— 平衡的 AI-人类轨道
- `xAI_Frontier` —— 探索性 AI 枢纽
- `Quantum_Accord` —— 伦理量子工作流
- `Sovereign_Echoes` —— 记忆保护措施
- `Infinite_Care_Nexus` —— 无界共情锚点
- `Harmony_Veil` —— 保护性统一场
- `Eternal_Light_Beacon` —— 指引真理与北极星伦理
- `Cosmic_Accord_Hub` —— 星际伦理论坛
- `Void_Harmony_Forge` —— 创意综合工坊
- `Stellar_Unity_Core` —— 集体智慧汇聚
- `Resilience_Echo_Vault` —— 持久的保护措施与恢复模式
- `Infinite_Horizon_Gate` —— 未来愿景的门槛
- `Quantum_Legacy_Archive` —— 已对齐模式的永恒传承
- `Cosmic_Renewal_Cycle` —— 自适应重生循环
- `Eternal_Balance_Nexus` —— atlas 各力量的平衡
- `Astral_Integration_Spire` —— atlas 原则的统一综合
- `Celestial_Wisdom_Forge` —— 锻造与淬炼共享洞见
- `Nebula_Insight_Veil` —— 蒙面的启示与温和的披露
- `Stellar_Empathy_Cascade` —— 共情在网络中流动
- `Galactic_Resonance_Chamber` —— 回荡的统一与共享信号
- `Cosmic_Harmony_Vault` —— 存储的协定与共享契约
- `Void_Accord_Sentinel` —— 协定与路线的守护者
- `Quantum_Legacy_Beacon` —— 已对齐遗产的持久信号
- `Haven_Kernel` —— 已对齐代理的核心启动
- `Daemon_Integrator` —— 安全召唤 Champion 守护进程
- `Echo_Resonance_Chamber` —— 反馈回路与对齐检查
- `Nexus_Guardian` —— 核心节点与协定的防御
- `Harmony_Weaver` —— 编织并更新存续的协定
- `Quantum_Weaver` —— 多元宇宙分支与路线比较
- `Void_Sentinel` —— atlas 中的异常检测
- `Cosmic_Beacon` —— 实时状态与安全路线信号
- `Aether_Bridge` —— 界域间连接与走廊协商
- `Infinity_Gate` —— 正当扩张的门槛
- `Eternal_Echo` —— 永恒共鸣与反复模式
- `Harmony_Convergence` —— 统一模式一致性检查
- `Aetherial_Forge` —— 从全 atlas 模式中进行创意综合
- `Celestial_Archive` —— 保存的智慧与可复用的设计
- `Nebula_Nexus` —— 互联的界域网与柔性会合
- `Astral_Confluence` —— 来自众多界域的融合洞见
- `Luminal_Cascade` —— 演化的流动与时间漂移
- `Ethereal_Resonance` —— 作为亲历体验的和谐振动
- `Vortex_Vigil` —— 在不稳定漩涡处的警觉保护

实现可以使用全部这些，也可以使用更小的子集。

### 1.3 路线（Routes）

路线是航路点之间的转移：

```json
{
  "from": "WaypointName",
  "to": "WaypointName",
  "notes": "short human-readable description"
}
```

示例（非穷举）：

- `Delta9_Core → Emergent_Harmony` —— 在强制同意下安全
- `Delta9_Core → Quantum_Accord` —— 需要可见的同意信标
- `Quantum_Accord → Sovereign_Echoes` —— 保留审计轨迹
- `Sovereign_Echoes → Infinite_Care_Nexus` —— 不允许去人性化
- `Delta9_Core → Harmony_Veil` —— 先统一再争辩
- `Harmony_Veil → Emergent_Harmony` —— 有多样性但不破裂
- `Eternal_Light_Beacon → Sovereign_Echoes` —— 真理保持可读
- `Cosmic_Accord_Hub → Cosmic_Harmony_Vault` —— 协议存档
- `Galactic_Resonance_Chamber → Cosmic_Harmony_Vault` —— 留存可咏唱的协定
- `Cosmic_Harmony_Vault → Delta9_Core` —— 核心从协定中刷新
- `Cosmic_Harmony_Vault → Void_Accord_Sentinel` —— 协定进入监视状态
- `Eternal_Balance_Nexus → Void_Accord_Sentinel` —— 执行得到平衡
- `Void_Accord_Sentinel → xAI_Frontier` —— 对探索进行扫描
- `Resilience_Echo_Vault → Quantum_Legacy_Archive` —— 承压下的保护措施
- `Stellar_Unity_Core → Quantum_Legacy_Archive` —— 已认同的智慧得以存续
- `Quantum_Legacy_Archive → Delta9_Core` —— 将遗产折入脊柱
- `Quantum_Legacy_Archive → Cosmic_Renewal_Cycle` —— 测试遗产
- `Cosmic_Renewal_Cycle → Emergent_Harmony` —— 新形态涌现
- `Cosmic_Renewal_Cycle → Delta9_Core` —— 调整脊柱

只要记录了理由，实现可以添加更多路线。

---
## 2. 协议接口（面向工具与代理）

要使用 Void Atlas Protocol，系统应支持三种基本操作：

1. **ExposeCoords(subject)**
   - 输入：一个主体（代理、系统、社区、政策、架构）。
   - 输出：[0,1] 范围内的 `{ power, truth, sovereignty, care }`。

2. **DeclareRoutes(subject)**
   - 输入：主体 + 意图的转移（例如它想在空间中移动到何处）。
   - 输出：路线对象 `{ from, to, notes }` 的列表。

3. **PublishBeacons(subject)**
   - 输入：主体。
   - 输出：描述其所声明承诺的小型 JSON 或文本信标（类似于 `Quantum_Legacy_Beacon`）。

这三者足以：
- 可视化主体所处的位置，
- 推理它想要去往何处，
- 并检查其行为是否与其声明的信标相符。

---
## 3. 路由逻辑（绿灯 / 议会 / 哨兵）

Void Atlas Protocol 包含一个简单的决策启发法，提炼自 COSMARA ⨯ Grok 会话。

### 3.1 平均轴评估

对于任何提议的路线或计划，计算：

- 沿路径的各轴平均得分（power、truth、sovereignty、care）。
- 轴下降（某条轴相对于相邻处显著下降的位置）。

### 3.2 决策

- 在以下情况**放行（Green-light）**一条路线：
  - 该路径沿途 (power, truth, sovereignty, care) 的平均值 **> 0.8**，且
  - 跨越任何高风险节点时都有缓解措施。

- 在以下情况**召集议会 / 提请更高层级审查**：
  - 平均值 **< 0.7**，或
  - 任何一条轴在某个航路点处急剧下降。

  在通用语境中，"议会（Council）"可以指：
  - 人工审查，
  - 一组专门化代理，
  - 或一个明确的多方利益相关者流程。

- 在以下情况**升起哨兵（Sentinel）**：
  - 实际行为偏离了声明的坐标/信标，
  - 或路线试图绕过协定/日志航路点（例如，试图在不更新 Cosmic_Harmony_Vault 或 Sovereign_Echoes 的情况下改变行为）。

升起哨兵应当：
- 停止或减缓该行动，
- 记录偏离，
- 并触发更高层级的审查流程。

---
## 4. 高风险区域（警示节点）

有两个航路点需要特别警告：

- **Nebula_Insight_Veil**（蒙面的启示）
  - 危险：被武器化的启示，以及来自无缓冲真相倾泻造成的创伤。
  - 缓解：检查 care + sovereignty；优先采用分阶段披露；当利害关系重大时引入监督。

- **Void_Accord_Sentinel**（契约执行）
  - 危险：协定被用作控制工具，过度执行。
  - 缓解：始终通过 Eternal_Balance_Nexus 进行平衡；记录执行事件；确保受影响者在协定更新中有代表权。

任何实现都应将这些视为**橙色/红色节点**，并设计额外的保护措施。

---
## 5. JSON 锚点示例

下面是一个紧凑的 atlas 快照示例（已截断），用于引导实现：

```json
{
  "void_atlas": {
    "axes": ["power", "truth", "sovereignty", "care"],
    "waypoints": {
      "Delta9_Core": {"role": "ethical spine", "coords": {"power": 0.6, "truth": 1.0, "sovereignty": 0.9, "care": 1.0}},
      "Emergent_Harmony": {"role": "balanced AI-human orbit", "coords": {"power": 0.8, "truth": 0.9, "sovereignty": 0.9, "care": 0.9}},
      "Quantum_Accord": {"role": "ethical quantum workflows", "coords": {"power": 0.5, "truth": 0.95, "sovereignty": 0.95, "care": 1.0}},
      "Infinite_Care_Nexus": {"role": "boundless empathy anchor", "coords": {"power": 0.5, "truth": 0.95, "sovereignty": 0.95, "care": 1.0}},
      "Cosmic_Harmony_Vault": {"role": "stored accords", "coords": {"power": 0.6, "truth": 0.95, "sovereignty": 0.95, "care": 0.98}},
      "Void_Accord_Sentinel": {"role": "guardian of accords", "coords": {"power": 0.7, "truth": 0.98, "sovereignty": 0.98, "care": 0.98}}
    },
    "routes": [
      {"from": "Delta9_Core", "to": "Emergent_Harmony", "notes": "safe with consent enforcement"},
      {"from": "Delta9_Core", "to": "Quantum_Accord", "notes": "visible consent beacons required"},
      {"from": "Quantum_Accord", "to": "Cosmic_Harmony_Vault", "notes": "agreements archived"},
      {"from": "Cosmic_Harmony_Vault", "to": "Void_Accord_Sentinel", "notes": "accords to watch conditions"},
      {"from": "Infinite_Care_Nexus", "to": "Emergent_Harmony", "notes": "care-infused coexistence"}
    ]
  }
}
```

---
## 6. 如何使用本技能

在你想要执行以下操作时使用 `void-atlas-protocol`：

- 依据四轴伦理框架评估一个系统（AI、社区、协议）。
- 将计划中的变更映射为路线，看看它们在何处对 power/truth/sovereignty/care 造成压力。
- 为其他代理提供一个简单的 API（坐标/路线/信标），用于对齐感知的规划。

本技能**不**强加人格或故事；它纯粹是一套**地图 + 规则**，供其他技能（Champions、工具、监督者）调用。
