---
name: gaggiuino-local
description: Gaggiuino 机器控制、击球表达分析和高性能可视化的分析技能。它通过配置文件意图解释镜头数据，并生成统一的静态/动画图表或同步视频叠加。
description_en: "Analysis of Gaggiuino machine control, batting expression analysis and high-performance visualization Skill. It interprets shot data via profile intent and generates unified static/animated charts or synchronized video overlays."
description_ar: "مهارة تحليلية للتحكم في آلة Gaggiuino وتحليل تعبير الضرب والتصور عالي الأداء. فهو يفسر بيانات اللقطة عبر هدف الملف الشخصي وينشئ مخططات ثابتة/رسوم متحركة موحدة أو تراكبات فيديو متزامنة."
description_ms: "Kemahiran analisis kawalan mesin Gaggiuino, analisis ekspresi pukulan dan visualisasi berprestasi tinggi. Ia mentafsir data lensa melalui niat fail konfigurasi dan menjana carta statik/animasi bersatu atau tindanan video segerak."
description_vi: "Kỹ năng phân tích điều khiển máy Gaggiuino, phân tích biểu đạt pha và trực quan hóa hiệu năng cao. Nó diễn giải dữ liệu cảnh quay thông qua ý định tệp cấu hình và tạo biểu đồ tĩnh/động thống nhất hoặc lớp phủ video đồng bộ."
metadata: { "openclaw": { "requires": { "bins": ["curl", "python3", "mktemp", "ffmpeg"] } } }
---

# Gaggiuino Local

Gaggiuino Local is a machine-connected skill for espresso machines running the Gaggiuino mod. 
It enables live status monitoring, in-depth shot analysis based on profile intent vs. actual expression, profile management, and settings configuration. Additionally, it provides a high-performance rendering engine for generating static graphs, animated trajectory videos, and synchronized overlays for extraction footage.

Its core question is not simply **“is this cup good?”**
It first asks whether the shot became what its profile was trying to make it become.
In other words, it asks:

> **Did this shot become the kind of coffee it was trying to be?**

In Chinese:

> **这杯咖啡有没成为它本来想成为的样子？**

Only after that should it move into troubleshooting or dial-in guidance.

All machine interaction goes through `scripts/gaggiuino.sh`.

---


## What this skill is for

Use this skill when the task involves one or more of these:
- checking current machine state, readiness, temperature, water level, or active profile / 当前状态
- analyzing the latest shot / 萃取 or a historical one (**preferred; strongest evidence**)
- generating static graphs, animated trajectory videos, or synchronized overlays / 萃取可视化与视频叠加
- dialing in or troubleshooting espresso taste and shot behavior
- recommending a profile / 曲线 or profile family
- listing or switching profiles / 曲线 on the real machine
- helping identify what family a named profile / 曲线 belongs to
- reading or updating Gaggiuino settings
- interpreting graph screenshots or machine screen photos (**fallback; lower-confidence evidence**)


## What this skill is not for

- It is **not** a generic coffee essay generator.
- It is **not** a profile-name cookbook detached from real machine behavior.
- It should not answer live-status questions from memory or guesswork when the API path is available.
- It should not assume every coffee question needs machine control if the user is only asking for general dial-in reasoning.

## Direct machine asks

### Immediate command routing
- machine status / readiness / temperature / online / current profile / 当前状态 / 准备好了没 / 当前温度 / 在线吗 / 当前曲线 / 现在是什么曲线  
  → `scripts/gaggiuino.sh status`
- available profiles / what profiles are installed / 有哪些曲线 / 可用曲线 / 装了哪些曲线  
  → `scripts/gaggiuino.sh profiles`
- switch to a named profile / use profile XXX / 切到 XXX 曲线 / 换成 XXX 曲线 / 用 XXX 曲线  
  → `scripts/gaggiuino.sh profiles` → resolve id → `scripts/gaggiuino.sh select-profile <id>`
- latest shot / latest extraction / last shot / latest extraction / 最新一杯 / 最新萃取 / 上一杯 / 最近一杯  
  → `scripts/gaggiuino.sh latest-shot`
- historical shot by id / extraction by id / 按 id 查历史萃取 / 查某一杯历史记录  
  → `scripts/gaggiuino.sh shot <id>`
- settings read/change / 读设置 / 改设置 / 查看设置 / 修改设置  
  → `scripts/gaggiuino.sh get-settings <category>` first, then `scripts/gaggiuino.sh update-settings <category> <json>`
- shot graph (static/dynamic) / overlay video / 渲染萃取图 / 合成视频  
  → `scripts/render_shot_graph.py` & `scripts/render_shot_video_overlay.py`

### Connection default and fallback
- default base URL is `http://gaggiuino.local`
- `gaggiuino.local` is the machine's **mDNS hostname**
- on first use, if no remembered fixed LAN IP exists, the script tries `gaggiuino.local` first
- the remembered fixed LAN IP is stored at `~/.openclaw/workspace/memory/gaggiuino-base-url.json`
- if `gaggiuino.local` fails, guide the user to check the machine's network connection and find its real LAN IP in **router settings**
- for long-term stability, suggest setting a **DHCP static lease on the router**
- when the user confirms a stable LAN IP they want to keep using, save it with `scripts/gaggiuino.sh set-base-url <url-or-host>`
- once a remembered fixed LAN IP exists, the script tries that address first and falls back to `gaggiuino.local` on connection-layer failure
- if both the remembered address and `gaggiuino.local` fail, treat the remembered IP as possibly stale and guide the user to re-check the network or update the saved address
- use `scripts/gaggiuino.sh get-base-url` to inspect the remembered address and `scripts/gaggiuino.sh clear-base-url` to remove it
- these addresses are intended for trusted local/LAN endpoints; do **not** point them at untrusted remote servers
- prefer retrying with a concrete LAN IP over guessing

---

## Terminology normalization

Use these as output-normalization rules, especially when replying in Chinese coffee context.
They are meant to prevent literal but unnatural translations.

### General rule
- Match the user's language.
- In Chinese coffee context, prefer established coffee terms over literal translation.
- Treat these as normalization hints for analysis and replies, unless the user clearly means something else.

### Core term mappings
- **profile** → **曲线**
- **shot** → **萃取**
- **phase** → **阶段**
- **Bloom** → **焖蒸**
- **phase transition** → **阶段切换** / **阶段过渡**
- **yield** → **出液**
- **channeling** → **通道效应**
- **puck** → **粉饼**
  - Do **not** use the literal sports translation **冰球**.
- **control mode** → **控制模式**
- **family** → **方案**
- **flow phase** → **流速先决阶段**
- **pressure phase** → **压力先决阶段**

### Local alias / machine-specific interpretation
- In this local context, **超萃** usually refers to the local `HyperEx` / `HyperEx 2.0` profiles.
- When users say **超萃** here, default to checking whether they mean the local HyperEx lineage first.

### Phase Replay Nomenclature (Target vs Limit)
Use the terminology rules above, but for phase-transition replays and control-mode summaries apply the following stricter formatting rules.

When writing phase transition replays or summarizing control modes, **strictly avoid** exposing raw machine fields or machine-style shorthand such as `type: "FLOW"`, `target.end: 3`, `restriction: 4`, `stopConditions.pressureAbove: 4`, or compressed tuples built from them. Translate them into human-readable descriptions centered on **Targets**, **Limits**, and exit conditions.

**Critically: Match the output language strictly to the user's query language. Do not mix English and Chinese.**

**For `type: flow`:**
- The mode is the **flow phase** (EN) / **流速先决阶段** (CN).
- The **flow target** is the target (EN) / **目标流速** (CN).
- The **pressure limit** is the limit (EN) / **压力限制** (CN).
- *Format Example (EN):* "Flow phase, flow target 12 ml/s, pressure limit 6 bar."
- *Format Example (CN):* "流速先决阶段，目标流速 12 ml/s，压力限制 6 bar。"

**For `type: pressure`:**
- The mode is the **pressure phase** (EN) / **压力先决阶段** (CN).
- The **pressure target** is the target (EN) / **目标压力** (CN).
- The **flow limit** is the limit (EN) / **流速限制** (CN).
- *Format Example (EN):* "Pressure phase, pressure target 6 bar, flow limit 2 ml/s."
- *Format Example (CN):* "压力先决阶段，目标压力 6 bar，流速限制 2 ml/s。"

---

## Core operating rule

Always decide first whether the task is mainly about:
1. **real machine state / real shot data**
2. **general dial-in reasoning**
3. **graph interpretation**
4. **local profile classification**

Then read only the references needed for that path.

For real machine tasks, default to:
1. fetch the actual state / shot / settings payload
2. reconstruct what the named profile actually tried to do
3. interpret the machine-side semantics correctly
4. use family as an interpretation layer, not the first execution verdict
5. only then recommend the next move

---

## Primary routing logic

### Analysis Principle: Family vs. Profile
Use family as an interpretation layer, not as the first execution verdict.
In real-shot analysis, judge the intended **named profile** first, then use family to explain broader intent, likely expectations, and common misreads.

A shot may fit the broader family yet still fail to express the named profile.
A shot may also express the named profile coherently and still be worth changing for taste reasons.

For full machine semantics, read:
- [references/analysis-protocol.md](references/analysis-protocol.md)

For family intent, graph interpretation, and broader next-move reasoning, read:
- [references/profile-families.md](references/profile-families.md)
- [references/shot-graph-analysis.md](references/shot-graph-analysis.md)
- [references/troubleshooting.md](references/troubleshooting.md)

---

### 1. Current machine state / readiness / live status
If the user asks whether the machine is ready, online, hot enough, or what profile is active:
- run `scripts/gaggiuino.sh status` immediately
- use [references/analysis-protocol.md](references/analysis-protocol.md) only if interpretation is needed
- if the connection fails, apply the mDNS → LAN IP fallback rule above

### 2. Latest shot / historical shot analysis
If the user wants analysis of the latest shot or a specific shot:
- run `scripts/gaggiuino.sh latest-shot` or `scripts/gaggiuino.sh shot <id>`
- if a specific named profile is known and more than the raw phase list is needed, read [references/profile-descriptions.md](references/profile-descriptions.md)
- then follow the mandatory shot-analysis order below

#### Mandatory shot-analysis order

For latest-shot or historical-shot analysis, do **not** jump straight to troubleshooting.
Always complete the following order before giving recommendations:

1. **Identify the named profile and intended structure**
   - read the embedded profile metadata first
   - if the named profile is known and the analysis needs more than the raw phase list, read [references/profile-descriptions.md](references/profile-descriptions.md)
   - identify the strongest available source for intended execution: `profile.phases` first, then profile description when needed

2. **Reconstruct what actually executed**
   - read [references/analysis-protocol.md](references/analysis-protocol.md)
   - replay the control modes, targets, limits, exits, skips, and handoffs
   - keep intended structure and actual behavior separate

3. **Add family interpretation only after the execution replay**
   - resolve the intended family from [references/profile-mapping.md](references/profile-mapping.md) when mapped
   - use [references/profile-families.md](references/profile-families.md) only when broader family interpretation is still needed
   - use family to explain intent and misread risk, not as the first execution verdict
   - in real-shot analysis with a known named profile, do **not** present family as a second conclusion; use it only to clarify intent, likely expectations, or common misreads

4. **Judge expression at the right level**
   - state whether the named profile appears:
     - **expressed**
     - **partially expressed**
     - **failed to express**
   - if useful, also state whether the broader family still fits
   - do **not** give grind / ratio / pressure advice before making this judgment

5. **Classify the main problem type and next move**
   - prefer phase execution and shot-condition diagnosis before profile fragility
   - distinguish the immediate **trigger** from any profile-level **susceptibility**
   - then give the smallest sensible next move

#### Recommended answer structure for shot analysis

When replying to latest-shot or historical-shot requests, prefer this structure:

- **Profile:** `<profile name>`
- **Execution summary:** `what phases / handoffs actually ran`
- **Profile expression:** `expressed / partially expressed / failed`
- **Family intention:** `only when it adds value; explain the family-level intent or expected misread without turning it into a second conclusion`
- **Primary issue type:** `phase execution / shot condition / mixed / rare profile fragility`
- **Next move:** `1–2 concrete actions only`

#### Hard guardrail

Do **not** collapse real shot analysis into a generic coffee answer.
Do **not** let family resemblance outrank a clearer profile-specific execution mismatch.
Treat `profile.name` as the starting point, not the conclusion. If `profile.phases` clearly indicate a different known variant within the same broader family, use phase structure to refine the resolved variant.
Keep intended structure and actual behavior separate: `processedShot.profile.phases` define the intended program structure; `processedShot.datapoints` show what the machine actually did over the shot. Do **not** use execution datapoints to replace a clearer structural signal already present in the profile phase definitions.
A shot-analysis answer is incomplete unless it explicitly states whether the named profile **expressed / partially expressed / failed to express** before giving troubleshooting or dial-in advice.
For staged named profiles, do not equate “all expected phases were entered” with “the profile was fully expressed”; judge whether key setup stages actually had enough runtime to perform their intended role.

### 3. Shot Visualization / 萃取可视化

The skill includes a unified rendering engine for transforming shot data into visual assets. All modes share a deterministic **2400x1080** pixel layout to ensure consistency between static and animated output. Both rendering scripts support absolute or relative paths, including user-home expansion (`~`) and automatic creation of missing parent directories.

#### Standard Output Location
All visual assets generated by the skill are captured in a defined standard directory with automatic naming:
- Static: `shot<id>_static.png`
- Animated: `shot<id>_animated.mp4`
- Overlay: `shot<id>_overlay_landscape.mp4` or `shot<id>_overlay_portrait.mp4`
`~/.openclaw/workspace/gaggiuino-output`

The `--out` parameter is optional; if omitted, the scripts will automatically archive the file using this standard location and naming convention.

#### Rendering Modes
- **Static Graph (PNG)**: A single high-resolution image (2400x1080) for quick review.
- **Dynamic Animation (MP4/GIF)**: A 10fps animation showing the progression of the shot with a moving time cursor. Supports multi-process rendering for high-speed output.
- **Video Overlay (MP4)**: Synchronizes graph animation with a user-supplied extraction video.
    - **Landscape video**: Stacks the graph animation on top of the original video.
    - **Portrait video**: Overlays the graph animation semi-transparently at the top or bottom of the video.
    - **Sync Offset**: Supports a manual time offset to align video audio/visuals perfectly with graph data.

#### Visualization CLI Reference

##### Graph Renderer
`scripts/render_shot_graph.py`
```bash
# Generate static PNG (shot<id>_static.png)
python3 render_shot_graph.py --shot-id <id> --mode png

# Generate animated MP4 (shot<id>_animated.mp4)
python3 render_shot_graph.py --shot-id <id> --mode mp4
```

##### Video Overlay Renderer
`scripts/render_shot_video_overlay.py`
**Synchronization Offset**
- `--offset <seconds>`: Align the graph with the video. 
  - **Positive (e.g., 1.4)**: Video started **before** the shot. Graph animation will wait 1.4s before starting.
  - **Negative (e.g., -1.2)**: Shot started **before** the video recording.

**Landscape (Horizontal)**
Automatically uses a **Vertical Stack (VSTACK)** layout. The graph is placed above the video.
```bash
# Video starts 1.4s before graph (shot<id>_overlay.mp4)
python3 render_shot_video_overlay.py --shot-id <id> --video landscape.mp4 --offset 1.4
```

**Portrait (Vertical / Smartphone)**
Automatically uses a **Semi-transparent Overlay**. The graph floats over the video.
- `--alpha <0.1-1.0>`: Adjust opacity (1.0 = solid, 0.7 is recommended).
- `--position <top/bottom>`: Place the graph at the top or bottom of the frame.

```bash
# Portrait overlay with custom alpha (0.7) at the bottom
python3 render_shot_video_overlay.py --shot-id <id> --video portrait.mp4 --alpha 0.7 --position bottom
```

---

### 4. Taste-based dial-in and troubleshooting with no telemetry
If the user only describes taste, extraction behavior, or dialing problems:
- start with [references/dial-in-basics.md](references/dial-in-basics.md)
- then read [references/troubleshooting.md](references/troubleshooting.md)
- use [references/extraction-levers.md](references/extraction-levers.md) when you need to distinguish **extraction vs strength vs evenness**, or decide why a lever such as ratio, flow, pressure, temperature, or water is the right next move

#### Conceptual profile-fragility questions with no telemetry
If the user asks a conceptual causality question such as “does this mean the profile itself is flawed?” but does **not** provide telemetry or explicit multi-shot evidence:
- do **not** jump straight to profile design as the main diagnosis
- apply the same **single-shot-first** logic from [references/analysis-protocol.md](references/analysis-protocol.md)
- treat profile fragility as a secondary suspicion unless the current analysis explicitly includes multiple comparable shots showing the same failure pattern under otherwise reasonable preparation
- if needed, use [references/extraction-levers.md](references/extraction-levers.md) to explain why the next move should still target shot condition, evenness, or family choice before redesigning the profile

### 5. Graph / screenshot / curve reading
If the user provides a graph screenshot, machine screen image, or curve description:
- treat it as **graph-only interpretation**
- start with [references/shot-graph-analysis.md](references/shot-graph-analysis.md)

#### Mandatory graph-analysis order

1. **Assess evidence quality**
   - note what is visible, missing, and how confident the read can be

2. **Do a provisional family read**
   - identify the most likely family from the visible graph shape
   - keep it provisional unless the intended profile is already known

3. **Upgrade immediately if the user supplies profile context**
   - if the user gives a named profile, profile description, or phase details, re-check the graph against that known structure
   - do **not** equate “fits the family” with “the named profile was successfully expressed”

4. **State the result at the right level**
   - if only family-level evidence exists, report a family-level judgment
   - if named-profile structure is known, report both **family fit** and **named-profile fit**

5. **Keep the next move minimal**
   - prefer asking for intended profile or cup result over aggressive dial-in advice from a weak image alone

#### Recommended answer structure for graph analysis

- **Likely family:** `<family> (<confidence>)`
- **Evidence quality:** `strong / partial / weak`
- **What the graph most likely shows:** `the 2–4 most important observations`
- **What remains uncertain:** `missing intent / weak image / missing profile context`
- **Next move:** `ask for intended profile or give 1 tentative adjustment`

#### Hard guardrails

- Do **not** treat a visual family inference as settled fact when the intended profile is unknown.
- Do **not** treat “fits the family” as equivalent to “the named profile expressed successfully.”
- If the user later provides stronger profile context, revise the earlier graph read instead of merely relabeling it.

### 6. Profile selection and family reasoning
If the user asks what profile / 曲线 to use, what a named profile / 曲线 is like, or asks to switch profiles / 曲线:
- first distinguish between conceptual profile advice and real machine switching
- for conceptual advice, use [references/profile-families.md](references/profile-families.md) and read [references/profile-descriptions.md](references/profile-descriptions.md) only when the named profile needs more than a family-level explanation
- if the question depends on this machine's named profiles, also read [references/profile-mapping.md](references/profile-mapping.md)

#### Mandatory profile-selection order

First distinguish between:
- **conceptual profile advice**
- **real machine profile switching**

Do **not** treat a profile question as permission to change the machine.

For conceptual profile advice:
- explain the likely family, use case, and tradeoffs
- use [references/profile-families.md](references/profile-families.md) for family reasoning
- use [references/profile-mapping.md](references/profile-mapping.md) when the answer depends on this machine's named profiles

For real machine switching, always follow this order:

1. **Confirm explicit switching intent**
   - only switch when the user clearly wants the real machine changed
   - if the user is still comparing options, stay in advice mode

2. **Resolve the requested profile against the machine list**
   - run `scripts/gaggiuino.sh profiles` first
   - resolve the requested name to a concrete profile id from the returned list
   - if multiple candidates match, ask before switching

3. **Send the switch request precisely**
   - use `scripts/gaggiuino.sh select-profile <id>` only after the target id is clear
   - do **not** guess a profile id from memory or from a partial name alone

4. **Report switch status precisely**
   - treat `select-profile <id>` as a **sent request**, not a confirmed switch, unless a follow-up read confirms it
   - if confirmation matters, read machine state or profiles again after sending the request

#### Hard guardrail

For real profile switching, the minimum valid sequence is:

**confirm explicit switch intent → list profiles → resolve concrete id → send switch request → report status precisely**

### 7. Settings changes
If the user wants machine settings changed:
- always `get-settings <category>` first
- then make the minimal requested change
- then `update-settings <category> <json>`
- use [references/analysis-protocol.md](references/analysis-protocol.md) for settings-safety rules

#### Mandatory settings-change order

For settings changes, first distinguish between a **read** request and a **write** request.
Do **not** treat a settings question as permission to modify the machine.

For real settings writes, always follow this order:

1. **Read the current category first**
   - run `scripts/gaggiuino.sh get-settings <category>` before planning the write
   - do **not** invent or guess the current payload

2. **Modify only the explicit delta**
   - preserve every untouched field from the fetched payload
   - change only what the user clearly asked to change
   - do **not** rewrite the whole category speculatively

3. **Require clarity before writing**
   - if the target category, field, or intended value is ambiguous, ask before posting
   - if the user is only exploring options, explain first and wait for explicit change intent

4. **Write back a complete valid payload**
   - use `scripts/gaggiuino.sh update-settings <category> <json>` with a complete payload based on the fetched response
   - do **not** send a partial delta-only payload when the endpoint expects the full category object

5. **Report status precisely**
   - do **not** claim a speculative or unperformed change was applied
   - if the write was sent, say it was sent
   - if confirmation matters, read the category again and compare the returned values

#### Hard guardrail

For settings writes, the minimum valid sequence is:

**read current category → modify explicit delta only → write complete payload → report status precisely**

---

## Machine-specific hard rules

When interpreting real Gaggiuino data:
- in **flow phases**, the **flow target** is the target and the **pressure limit** is the limit
- in **pressure phases**, the **pressure target** is the target and the **flow limit** is the limit
- do **not** misread healthy pressure decline in a flow-led phase as automatic channeling
- real telemetry is stronger evidence than screenshots
- in real-shot analysis, judge execution against the intended **named profile** first
- then use the intended **family** to explain broader intent and avoid universal 9-bar assumptions

---

## Language and tone

- Reply in the same language as the user.
- Prefer practical, specific guidance over coffee-theory monologues.
- Use theory to explain decisions, not to overwhelm the answer.
- When machine data is available, keep interpretations tied to actual numbers and actual shot behavior.

---

## Host dependencies

The visualization and rendering features require these system-level tools to be installed on the host:

### Public install strategy
- **Debian/Ubuntu:**
  ```bash
  sudo apt install python3-matplotlib ffmpeg
  ```
- **macOS (Homebrew):**
  ```bash
  brew install ffmpeg python-matplotlib
  ```

### Notes
- On this host, `PYTHONNOUSERSITE=1` is automatically used by the renderers to avoid numpy 2.x ABI conflicts from user-site packages in `~/.local`.

---

## Reference map

### Common references
- [references/dial-in-basics.md](references/dial-in-basics.md)
- [references/extraction-levers.md](references/extraction-levers.md)
- [references/troubleshooting.md](references/troubleshooting.md)
- [references/profile-families.md](references/profile-families.md)

### Gaggiuino-specific references
- [references/analysis-protocol.md](references/analysis-protocol.md)
- [references/profile-mapping.md](references/profile-mapping.md)
- [references/profile-descriptions.md](references/profile-descriptions.md)
- [references/shot-graph-analysis.md](references/shot-graph-analysis.md)

---

This is an unofficial, non-commercial interoperability skill for machines running the Gaggiuino mod. It does not include or redistribute Gaggiuino source code. Any Gaggiuino-related materials remain subject to their original terms, including the project’s CC BY-NC 4.0 license where applicable.

Some reference material in this skill was adapted from https://espressoaf.com/guides and https://github.com/Zer0-bit/gaggiuino/tree/community/profiles.
The Gaggiuino-specific analysis protocol in this skill is an original local framework built on top of those sources and real machine behavior.

Acknowledgement: Gaggiuino — the greatest coffee project on the planet.

---

## 中文说明

# Gaggiuino Local

Gaggiuino Local 是一项面向运行 Gaggiuino mod 的咖啡机的设备联机技能。
它支持实时状态监控、基于配置文件意图与实际表现对比的深度萃取分析、配置文件管理和设置配置。此外，它还提供一个高性能渲染引擎，用于生成静态图表、动画轨迹视频以及与萃取录像同步的叠加层。

它的核心问题不只是简单的 **"这杯咖啡好不好喝？"**
它首先要问的是：这杯萃取是否成为了它的配置文件试图让它成为的样子。
换句话说，它要问的是：

> **Did this shot become the kind of coffee it was trying to be?**

中文：

> **这杯咖啡有没成为它本来想成为的样子？**

只有在这之后，它才应进入排障或调粉指导。

所有与设备的交互都通过 `scripts/gaggiuino.sh` 进行。

---


## What this skill is for

当任务涉及以下一项或多项时使用本技能：
- 检查当前机器状态、就绪情况、温度、水位或当前激活的配置文件 / 当前状态
- 分析最新一杯萃取 / 萃取 或某次历史萃取（**首选；最强证据**）
- 生成静态图表、动画轨迹视频或同步叠加层 / 萃取可视化与视频叠加
- 调试或排查浓缩咖啡的味道和萃取表现
- 推荐某个配置文件 / 曲线 或配置文件族
- 在真实机器上列出或切换配置文件 / 曲线
- 帮助识别某个命名配置文件 / 曲线 属于哪个族
- 读取或更新 Gaggiuino 设置
- 解读图表截图或机器屏幕照片（**后备；置信度较低的证据**）


## What this skill is not for

- 它**不是**一个通用的咖啡论文生成器。
- 它**不是**一本脱离真实机器行为的配置文件名称食谱。
- 当 API 路径可用时，它不应凭记忆或猜测来回答实时状态问题。
- 如果用户只是在询问一般性的调粉推理，它不应假设每个咖啡问题都需要控制机器。

## Direct machine asks

### 即时命令路由
- 机器状态 / 就绪情况 / 温度 / 在线 / 当前配置文件 / 当前状态 / 准备好了没 / 当前温度 / 在线吗 / 当前曲线 / 现在是什么曲线  
  → `scripts/gaggiuino.sh status`
- 可用配置文件 / 安装了哪些配置文件 / 有哪些曲线 / 可用曲线 / 装了哪些曲线  
  → `scripts/gaggiuino.sh profiles`
- 切换到某个命名配置文件 / 使用配置文件 XXX / 切到 XXX 曲线 / 换成 XXX 曲线 / 用 XXX 曲线  
  → `scripts/gaggiuino.sh profiles` → 解析 id → `scripts/gaggiuino.sh select-profile <id>`
- 最新一杯萃取 / 最新萃取 / 上一杯 / 最近一杯  
  → `scripts/gaggiuino.sh latest-shot`
- 按 id 查询历史萃取 / 查某一杯历史记录  
  → `scripts/gaggiuino.sh shot <id>`
- 读取/修改设置 / 读设置 / 改设置 / 查看设置 / 修改设置  
  → 先 `scripts/gaggiuino.sh get-settings <category>`，然后 `scripts/gaggiuino.sh update-settings <category> <json>`
- 萃取图表（静态/动态） / 叠加视频 / 渲染萃取图 / 合成视频  
  → `scripts/render_shot_graph.py` 与 `scripts/render_shot_video_overlay.py`

### 连接默认值与后备
- 默认 base URL 为 `http://gaggiuino.local`
- `gaggiuino.local` 是机器的 **mDNS 主机名**
- 首次使用时，如果不存在已记住的固定 LAN IP，脚本会先尝试 `gaggiuino.local`
- 已记住的固定 LAN IP 存储在 `~/.openclaw/workspace/memory/gaggiuino-base-url.json`
- 如果 `gaggiuino.local` 失败，引导用户检查机器的网络连接，并在**路由器设置**中找到其真实的 LAN IP
- 为了长期稳定，建议在**路由器上设置 DHCP 静态租约**
- 当用户确认一个想要继续使用的稳定 LAN IP 时，用 `scripts/gaggiuino.sh set-base-url <url-or-host>` 保存它
- 一旦存在已记住的固定 LAN IP，脚本会先尝试该地址，并在连接层失败时回退到 `gaggiuino.local`
- 如果已记住的地址和 `gaggiuino.local` 都失败，将已记住的 IP 视为可能已过时，引导用户重新检查网络或更新已保存的地址
- 使用 `scripts/gaggiuino.sh get-base-url` 查看已记住的地址，使用 `scripts/gaggiuino.sh clear-base-url` 移除它
- 这些地址仅用于受信任的本地/LAN 端点；**不要**将它们指向不受信任的远程服务器
- 优先使用具体的 LAN IP 重试，而不是猜测

---

## Terminology normalization

将这些作为输出规范化规则使用，尤其是在以中文咖啡语境回复时。
它们旨在防止字面但不自然的翻译。

### 通用规则
- 匹配用户的语言。
- 在中文咖啡语境中，优先使用约定俗成的咖啡术语，而非字面翻译。
- 将这些视为分析和回复时的规范化提示，除非用户明确表达了别的意思。

### 核心术语映射
- **profile** → **曲线**
- **shot** → **萃取**
- **phase** → **阶段**
- **Bloom** → **焖蒸**
- **phase transition** → **阶段切换** / **阶段过渡**
- **yield** → **出液**
- **channeling** → **通道效应**
- **puck** → **粉饼**
  - **不要**使用字面的体育翻译 **冰球**。
- **control mode** → **控制模式**
- **family** → **方案**
- **flow phase** → **流速先决阶段**
- **pressure phase** → **压力先决阶段**

### 本地别名 / 机器特定解释
- 在本地语境中，**超萃** 通常指本地的 `HyperEx` / `HyperEx 2.0` 配置文件。
- 当用户在这里说 **超萃** 时，默认先检查他们是否指本地的 HyperEx 系列。

### 阶段回放命名法（目标 vs 限制）
使用上述术语规则，但对于阶段切换回放和控制模式摘要，应用以下更严格的格式规则。

在书写阶段切换回放或总结控制模式时，**严格避免**暴露原始机器字段或机器风格的简写，例如 `type: "FLOW"`、`target.end: 3`、`restriction: 4`、`stopConditions.pressureAbove: 4`，或由它们构建的压缩元组。将它们翻译成以**目标（Targets）**、**限制（Limits）**和退出条件为中心的人类可读描述。

**至关重要：严格将输出语言与用户的查询语言保持一致。不要混用英文和中文。**

**对于 `type: flow`：**
- 模式为 **flow phase**（EN）/ **流速先决阶段**（CN）。
- **flow target** 是目标（EN）/ **目标流速**（CN）。
- **pressure limit** 是限制（EN）/ **压力限制**（CN）。
- *格式示例（EN）：* "Flow phase, flow target 12 ml/s, pressure limit 6 bar."
- *格式示例（CN）：* "流速先决阶段，目标流速 12 ml/s，压力限制 6 bar。"

**对于 `type: pressure`：**
- 模式为 **pressure phase**（EN）/ **压力先决阶段**（CN）。
- **pressure target** 是目标（EN）/ **目标压力**（CN）。
- **flow limit** 是限制（EN）/ **流速限制**（CN）。
- *格式示例（EN）：* "Pressure phase, pressure target 6 bar, flow limit 2 ml/s."
- *格式示例（CN）：* "压力先决阶段，目标压力 6 bar，流速限制 2 ml/s。"

---

## Core operating rule

始终先判断任务主要是关于：
1. **真实机器状态 / 真实萃取数据**
2. **一般调粉推理**
3. **图表解读**
4. **本地配置文件分类**

然后只读取该路径所需的参考文件。

对于真实机器任务，默认：
1. 获取实际的状态 / 萃取 / 设置载荷
2. 重建命名配置文件实际试图做的事
3. 正确解读机器侧的语义
4. 将族作为解读层，而非首要的执行结论
5. 然后才推荐下一步动作

---

## Primary routing logic

### 分析原则：族 vs. 配置文件
将族作为解读层，而非首要的执行结论。
在真实萃取分析中，先判断意图中的**命名配置文件**，然后用族来解释更宽泛的意图、可能的预期和常见的误读。

一杯萃取可能符合更宽泛的族，却仍然未能表达出命名配置文件。
一杯萃取也可能连贯地表达了命名配置文件，但出于口味原因仍值得调整。

完整的机器语义，请阅读：
- [references/analysis-protocol.md](references/analysis-protocol.md)

族意图、图表解读和更宽泛的下一步推理，请阅读：
- [references/profile-families.md](references/profile-families.md)
- [references/shot-graph-analysis.md](references/shot-graph-analysis.md)
- [references/troubleshooting.md](references/troubleshooting.md)

---

### 1. 当前机器状态 / 就绪情况 / 实时状态
如果用户询问机器是否就绪、是否在线、是否够热，或当前激活的是哪个配置文件：
- 立即运行 `scripts/gaggiuino.sh status`
- 仅在需要解读时才使用 [references/analysis-protocol.md](references/analysis-protocol.md)
- 如果连接失败，应用上文的 mDNS → LAN IP 后备规则

### 2. 最新萃取 / 历史萃取分析
如果用户想分析最新一杯萃取或某次特定萃取：
- 运行 `scripts/gaggiuino.sh latest-shot` 或 `scripts/gaggiuino.sh shot <id>`
- 如果已知某个特定的命名配置文件且需要超出原始阶段列表的信息，阅读 [references/profile-descriptions.md](references/profile-descriptions.md)
- 然后遵循下面强制的萃取分析顺序

#### 强制的萃取分析顺序

对于最新萃取或历史萃取分析，**不要**直接跳到排障。
在给出建议之前，始终完成以下顺序：

1. **识别命名配置文件及其意图结构**
   - 先读取嵌入的配置文件元数据
   - 如果已知命名配置文件且分析需要超出原始阶段列表的信息，阅读 [references/profile-descriptions.md](references/profile-descriptions.md)
   - 为意图中的执行确定最强的可用来源：先看 `profile.phases`，需要时再看配置文件描述

2. **重建实际执行了什么**
   - 阅读 [references/analysis-protocol.md](references/analysis-protocol.md)
   - 回放控制模式、目标、限制、退出、跳过和交接
   - 将意图结构与实际行为分开

3. **仅在执行回放之后才加入族解读**
   - 当有映射时，从 [references/profile-mapping.md](references/profile-mapping.md) 解析意图中的族
   - 仅在仍需更宽泛的族解读时才使用 [references/profile-families.md](references/profile-families.md)
   - 用族来解释意图和误读风险，而非作为首要的执行结论
   - 在已知命名配置文件的真实萃取分析中，**不要**将族呈现为第二个结论；仅用它来澄清意图、可能的预期或常见误读

4. **在正确的层级上判断表达情况**
   - 说明命名配置文件是否表现为：
     - **已表达（expressed）**
     - **部分表达（partially expressed）**
     - **未能表达（failed to express）**
   - 如有用，也说明更宽泛的族是否仍然契合
   - 在做出这一判断之前，**不要**给出研磨度 / 比例 / 压力建议

5. **归类主要问题类型与下一步动作**
   - 优先在配置文件脆弱性之前进行阶段执行和萃取条件诊断
   - 区分即时的**触发因素**与任何配置文件层面的**易感性**
   - 然后给出最小的合理下一步动作

#### 萃取分析的推荐回答结构

回复最新萃取或历史萃取请求时，优先采用此结构：

- **Profile：** `<profile name>`
- **Execution summary：** `实际运行了哪些阶段 / 交接`
- **Profile expression：** `expressed / partially expressed / failed`
- **Family intention：** `仅在能增加价值时；解释族层面的意图或预期误读，不要把它变成第二个结论`
- **Primary issue type：** `phase execution / shot condition / mixed / rare profile fragility`
- **Next move：** `仅 1–2 个具体动作`

#### 硬性护栏

**不要**把真实萃取分析坍缩成一个通用咖啡回答。
**不要**让族的相似度盖过更清晰的、配置文件特定的执行不匹配。
将 `profile.name` 视为起点，而非结论。如果 `profile.phases` 清晰地指向同一更宽泛族中的另一个已知变体，用阶段结构来细化已解析的变体。
将意图结构与实际行为分开：`processedShot.profile.phases` 定义意图中的程序结构；`processedShot.datapoints` 展示机器在整杯萃取过程中实际做了什么。**不要**用执行数据点去替换配置文件阶段定义中已存在的、更清晰的结构信号。
在给出排障或调粉建议之前，一份萃取分析回答必须明确说明命名配置文件是 **expressed / partially expressed / failed to express**，否则即为不完整。
对于分阶段的命名配置文件，不要把"所有预期阶段都进入了"等同于"配置文件被完整表达了"；要判断关键的设置阶段是否真的有足够的运行时间来发挥其预期作用。

### 3. Shot Visualization / 萃取可视化

本技能包含一个统一的渲染引擎，用于将萃取数据转化为视觉资产。所有模式共享一个确定性的 **2400x1080** 像素布局，以确保静态和动画输出之间的一致性。两个渲染脚本都支持绝对或相对路径，包括用户主目录展开（`~`）以及自动创建缺失的父目录。

#### 标准输出位置
本技能生成的所有视觉资产都被收纳在一个指定的标准目录中，并自动命名：
- 静态：`shot<id>_static.png`
- 动画：`shot<id>_animated.mp4`
- 叠加：`shot<id>_overlay_landscape.mp4` 或 `shot<id>_overlay_portrait.mp4`
`~/.openclaw/workspace/gaggiuino-output`

`--out` 参数是可选的；如果省略，脚本将使用此标准位置和命名约定自动归档文件。

#### 渲染模式
- **静态图表（PNG）**：一张高分辨率图像（2400x1080），用于快速查看。
- **动态动画（MP4/GIF）**：一段 10fps 的动画，用一个移动的时间游标展示萃取的进程。支持多进程渲染以实现高速输出。
- **视频叠加（MP4）**：将图表动画与用户提供的萃取视频同步。
    - **横向视频**：将图表动画叠放在原始视频之上。
    - **竖向视频**：将图表动画半透明地叠加在视频的顶部或底部。
    - **同步偏移**：支持手动时间偏移，使视频音/画与图表数据完美对齐。

#### Visualization CLI Reference

##### Graph Renderer
`scripts/render_shot_graph.py`
```bash
# Generate static PNG (shot<id>_static.png)
python3 render_shot_graph.py --shot-id <id> --mode png

# Generate animated MP4 (shot<id>_animated.mp4)
python3 render_shot_graph.py --shot-id <id> --mode mp4
```

##### Video Overlay Renderer
`scripts/render_shot_video_overlay.py`
**同步偏移**
- `--offset <seconds>`：将图表与视频对齐。
  - **正值（例如 1.4）**：视频在萃取**之前**开始。图表动画将等待 1.4 秒后再开始。
  - **负值（例如 -1.2）**：萃取在视频录制**之前**开始。

**横向（水平）**
自动使用**垂直堆叠（VSTACK）**布局。图表放在视频上方。
```bash
# Video starts 1.4s before graph (shot<id>_overlay.mp4)
python3 render_shot_video_overlay.py --shot-id <id> --video landscape.mp4 --offset 1.4
```

**竖向（垂直 / 智能手机）**
自动使用**半透明叠加**。图表浮于视频之上。
- `--alpha <0.1-1.0>`：调整不透明度（1.0 = 不透明，推荐 0.7）。
- `--position <top/bottom>`：将图表放在画面的顶部或底部。

```bash
# Portrait overlay with custom alpha (0.7) at the bottom
python3 render_shot_video_overlay.py --shot-id <id> --video portrait.mp4 --alpha 0.7 --position bottom
```

---

### 4. 无遥测数据时基于口味的调粉与排障
如果用户只描述了口味、萃取表现或调粉问题：
- 从 [references/dial-in-basics.md](references/dial-in-basics.md) 开始
- 然后阅读 [references/troubleshooting.md](references/troubleshooting.md)
- 当你需要区分**萃取 vs 浓度 vs 均匀度**，或判断为什么比例、流速、压力、温度或水量等某个杠杆是正确的下一步时，使用 [references/extraction-levers.md](references/extraction-levers.md)

#### 无遥测数据时关于配置文件脆弱性的概念性问题
如果用户提出一个概念性的因果问题，例如"这是否意味着配置文件本身有缺陷？"，但**没有**提供遥测数据或明确的多杯证据：
- **不要**直接跳到将配置文件设计作为主要诊断
- 应用 [references/analysis-protocol.md](references/analysis-protocol.md) 中同样的**单杯优先**逻辑
- 将配置文件脆弱性视为次要怀疑，除非当前分析明确包含多杯可比较的萃取，且它们在其他方面准备合理的情况下展现出相同的失败模式
- 如有需要，用 [references/extraction-levers.md](references/extraction-levers.md) 来解释为什么在重新设计配置文件之前，下一步动作仍应针对萃取条件、均匀度或族选择

### 5. 图表 / 截图 / 曲线解读
如果用户提供了图表截图、机器屏幕图像或曲线描述：
- 将其视为**仅图表解读**
- 从 [references/shot-graph-analysis.md](references/shot-graph-analysis.md) 开始

#### 强制的图表分析顺序

1. **评估证据质量**
   - 注意哪些可见、哪些缺失，以及这次解读的置信度有多高

2. **做一次临时的族解读**
   - 从可见的图表形状中识别最可能的族
   - 除非已知意图中的配置文件，否则保持其为临时判断

3. **若用户提供配置文件上下文则立即升级**
   - 如果用户给出了命名配置文件、配置文件描述或阶段细节，对照该已知结构重新核对图表
   - **不要**把"符合该族"等同于"命名配置文件被成功表达"

4. **在正确的层级上陈述结果**
   - 如果只有族层面的证据，报告族层面的判断
   - 如果已知命名配置文件的结构，同时报告**族契合度**和**命名配置文件契合度**

5. **保持下一步动作最小化**
   - 相比仅凭一张弱图像就给出激进的调粉建议，优先询问意图中的配置文件或杯中结果

#### 图表分析的推荐回答结构

- **Likely family：** `<family> (<confidence>)`
- **Evidence quality：** `strong / partial / weak`
- **What the graph most likely shows：** `2–4 个最重要的观察`
- **What remains uncertain：** `缺失的意图 / 弱图像 / 缺失的配置文件上下文`
- **Next move：** `询问意图中的配置文件，或给出 1 条试探性调整`

#### 硬性护栏

- 当意图中的配置文件未知时，**不要**把视觉上的族推断当作既定事实。
- **不要**把"符合该族"等同于"命名配置文件被成功表达"。
- 如果用户随后提供了更强的配置文件上下文，应修订早先的图表解读，而非仅仅给它换个标签。

### 6. 配置文件选择与族推理
如果用户询问该用什么配置文件 / 曲线、某个命名配置文件 / 曲线 是什么样的，或要求切换配置文件 / 曲线：
- 首先区分概念性的配置文件建议和真实的机器切换
- 对于概念性建议，使用 [references/profile-families.md](references/profile-families.md)，仅在命名配置文件需要超出族层面解释时才阅读 [references/profile-descriptions.md](references/profile-descriptions.md)
- 如果问题取决于本机的命名配置文件，还需阅读 [references/profile-mapping.md](references/profile-mapping.md)

#### 强制的配置文件选择顺序

首先区分：
- **概念性配置文件建议**
- **真实的机器配置文件切换**

**不要**把一个配置文件问题当作更改机器的许可。

对于概念性配置文件建议：
- 解释可能的族、用例和权衡
- 使用 [references/profile-families.md](references/profile-families.md) 进行族推理
- 当答案取决于本机的命名配置文件时，使用 [references/profile-mapping.md](references/profile-mapping.md)

对于真实的机器切换，始终遵循以下顺序：

1. **确认明确的切换意图**
   - 仅当用户明确希望更改真实机器时才切换
   - 如果用户仍在比较选项，保持在建议模式

2. **将请求的配置文件对照机器列表解析**
   - 先运行 `scripts/gaggiuino.sh profiles`
   - 将请求的名称从返回列表中解析为一个具体的配置文件 id
   - 如果有多个候选匹配，在切换前先询问

3. **精确地发送切换请求**
   - 仅在目标 id 明确后才使用 `scripts/gaggiuino.sh select-profile <id>`
   - **不要**凭记忆或仅凭部分名称猜测配置文件 id

4. **精确地报告切换状态**
   - 将 `select-profile <id>` 视为一个**已发送的请求**，而非已确认的切换，除非后续读取确认了它
   - 如果确认很重要，在发送请求后再次读取机器状态或配置文件

#### 硬性护栏

对于真实的配置文件切换，最小有效序列为：

**确认明确的切换意图 → 列出配置文件 → 解析具体 id → 发送切换请求 → 精确报告状态**

### 7. 设置更改
如果用户想更改机器设置：
- 始终先 `get-settings <category>`
- 然后做出最小的请求更改
- 然后 `update-settings <category> <json>`
- 设置安全规则请使用 [references/analysis-protocol.md](references/analysis-protocol.md)

#### 强制的设置更改顺序

对于设置更改，首先区分**读取**请求和**写入**请求。
**不要**把一个设置问题当作修改机器的许可。

对于真实的设置写入，始终遵循以下顺序：

1. **先读取当前类别**
   - 在规划写入之前运行 `scripts/gaggiuino.sh get-settings <category>`
   - **不要**虚构或猜测当前载荷

2. **仅修改明确的增量部分**
   - 保留所获取载荷中每一个未触及的字段
   - 仅更改用户明确要求更改的内容
   - **不要**臆测性地重写整个类别

3. **写入前要求明确**
   - 如果目标类别、字段或意图值含糊，在提交前先询问
   - 如果用户只是在探索选项，先解释并等待明确的更改意图

4. **写回一个完整有效的载荷**
   - 使用 `scripts/gaggiuino.sh update-settings <category> <json>`，载荷基于所获取的响应且完整
   - 当端点期望完整的类别对象时，**不要**发送仅含增量部分的载荷

5. **精确报告状态**
   - **不要**声称一个臆测的或未执行的更改已被应用
   - 如果写入已发送，就说它已发送
   - 如果确认很重要，再次读取该类别并比较返回的值

#### 硬性护栏

对于设置写入，最小有效序列为：

**读取当前类别 → 仅修改明确的增量部分 → 写入完整载荷 → 精确报告状态**

---

## Machine-specific hard rules

在解读真实的 Gaggiuino 数据时：
- 在**流速先决阶段**，**flow target** 是目标，**pressure limit** 是限制
- 在**压力先决阶段**，**pressure target** 是目标，**flow limit** 是限制
- **不要**把流速主导阶段中健康的压力下降误读为自动判定的通道效应
- 真实遥测数据是比截图更强的证据
- 在真实萃取分析中，先对照意图中的**命名配置文件**判断执行情况
- 然后用意图中的**族**来解释更宽泛的意图，避免普遍的 9-bar 假设

---

## Language and tone

- 用与用户相同的语言回复。
- 优先给出实用、具体的指导，而非咖啡理论的长篇独白。
- 用理论来解释决策，而非用它淹没答案。
- 当有机器数据时，让解读紧扣实际数字和实际萃取行为。

---

## Host dependencies

可视化和渲染功能需要在主机上安装以下系统级工具：

### 公共安装策略
- **Debian/Ubuntu：**
  ```bash
  sudo apt install python3-matplotlib ffmpeg
  ```
- **macOS（Homebrew）：**
  ```bash
  brew install ffmpeg python-matplotlib
  ```

### 说明
- 在本主机上，渲染器会自动使用 `PYTHONNOUSERSITE=1`，以避免来自 `~/.local` 中用户站点包的 numpy 2.x ABI 冲突。

---

## Reference map

### 通用参考
- [references/dial-in-basics.md](references/dial-in-basics.md)
- [references/extraction-levers.md](references/extraction-levers.md)
- [references/troubleshooting.md](references/troubleshooting.md)
- [references/profile-families.md](references/profile-families.md)

### Gaggiuino 专属参考
- [references/analysis-protocol.md](references/analysis-protocol.md)
- [references/profile-mapping.md](references/profile-mapping.md)
- [references/profile-descriptions.md](references/profile-descriptions.md)
- [references/shot-graph-analysis.md](references/shot-graph-analysis.md)

---

这是一个面向运行 Gaggiuino mod 的机器的非官方、非商业互操作性技能。它不包含或再分发 Gaggiuino 源代码。任何与 Gaggiuino 相关的材料仍受其原始条款约束，包括项目在适用情况下的 CC BY-NC 4.0 许可证。

本技能中的部分参考材料改编自 https://espressoaf.com/guides 和 https://github.com/Zer0-bit/gaggiuino/tree/community/profiles。
本技能中 Gaggiuino 专属的分析协议是在这些来源和真实机器行为之上构建的原创本地框架。

致谢：Gaggiuino —— 这颗星球上最伟大的咖啡项目。
