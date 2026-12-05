---
name: primitives-dsl
description: |
  具有六个原语（LOOP、TILEGRID、CONTROLBLOCK、POOL、EVENT、DISPATCHER）的通用游戏架构 DSL。在以下情况下使用：(1) 设计便携式游戏/模拟循环，(2) 在架构之间进行转换（68K ↔ Cell ↔ CUDA ↔ ECS），(3) 向 AI 代理解释引擎结构，(4) 将混乱重构为明确的状态 + 流程。调用产生：原始映射、数据流草图、工作示例、可移植性注释。
description_en: "A universal game architecture DSL with six primitives (LOOP, TILEGRID, CONTROLBLOCK, POOL, EVENT, DISPATCHER). Use when: (1) designing portable game/simulation loops, (2) converting between architectures (68K ↔ Cell ↔ CUDA ↔ ECS), (3) explaining engine structure to AI agents, (4) refactoring chaos into explicit state + flow. Invocation produces: primitive mapping, data flow sketch, working example, portability notes."
description_ar: "لغة DSL عامة لبنية الألعاب بستة عناصر أولية (LOOP، TILEGRID، CONTROLBLOCK، POOL، EVENT، DISPATCHER). استخدمها في الحالات التالية: (1) تصميم حلقات ألعاب/محاكاة محمولة، (2) التحويل بين البنى (68K ↔ Cell ↔ CUDA ↔ ECS)، (3) شرح بنية المحرك لوكلاء الذكاء الاصطناعي، (4) إعادة هيكلة الفوضى إلى حالة + تدفق واضحين. ينتج الاستدعاء: تعيين العناصر الأولية، ومخطط تدفق البيانات، وأمثلة عملية، وملاحظات قابلية النقل."
description_ms: "DSL seni bina permainan generik dengan enam primitif (LOOP, TILEGRID, CONTROLBLOCK, POOL, EVENT, DISPATCHER). Gunakan apabila: (1) mereka bentuk gelung permainan/simulasi mudah alih, (2) menukar antara seni bina (68K ↔ Cell ↔ CUDA ↔ ECS), (3) menerangkan struktur Enjin kepada ejen AI, (4) menyusun semula kekacauan kepada keadaan + aliran yang jelas. Panggilan menghasilkan: pemetaan primitif, lakaran aliran data, contoh berfungsi, nota kemudahalihan."
description_vi: "DSL kiến trúc trò chơi phổ dụng với sáu nguyên thủy (LOOP, TILEGRID, CONTROLBLOCK, POOL, EVENT, DISPATCHER). Dùng khi: (1) thiết kế vòng lặp trò chơi/mô phỏng di động, (2) chuyển đổi giữa các kiến trúc (68K ↔ Cell ↔ CUDA ↔ ECS), (3) giải thích cấu trúc Công cụ cho tác nhân AI, (4) tái cấu trúc hỗn loạn thành trạng thái + luồng rõ ràng. Lệnh gọi tạo ra: ánh xạ nguyên thủy, phác thảo luồng dữ liệu, ví dụ hoạt động, ghi chú di động."

---

# primitives-dsl — Universal Game Architecture Patterns

## What this skill does

Provides a small, portable DSL of **six universal primitives** that appear across 68K-era loops, Cell/PPU+SPU orchestration, CUDA/GPU kernels, and modern ECS engines.

Primitives: **LOOP** · **TILEGRID** · **CONTROLBLOCK** · **POOL** · **EVENT** · **DISPATCHER**

Use this skill to:
- Design a game/sim loop that ports cleanly across platforms
- Translate between architectures (68K ↔ Cell ↔ CUDA ↔ ECS)
- Explain engine structure to AI agents with minimal ambiguity
- Produce "worked examples" using the same primitive vocabulary every time

## When to use it

- Starting a new subsystem and want a portable mental model
- Refactoring chaos into explicit state + flow
- Mapping legacy code to modern patterns
- Designing constrained-device / edge / "shareware for the future" loops

## When NOT to use it

- Don't invent new primitives (keep the vocabulary stable)
- Don't debate engine religion (Unity vs Unreal vs custom). Translate, don't preach.
- Don't skip the concrete artifact: **every use must end in a diagram, table, or pseudocode**

## The DSL (definitions)

**LOOP**
A repeated update cycle with explicit phases. Owns time slicing and ordering.

**TILEGRID**
A spatial index with stable adjacency rules (2D/3D grids, nav tiles, zone cells, chunk maps).

**CONTROLBLOCK**
A compact, authoritative state record (flags, counters, handles, timers) used to coordinate behavior and enforce constraints.

**POOL**
A bounded allocator for frequently-created things (entities, bullets, particles, jobs). No unbounded `new` in hot paths.

**EVENT**
A structured message representing "something happened" with minimal payload and explicit routing metadata.

**DISPATCHER**
Routes work and events to handlers (CPU threads, SPUs, GPU kernels, ECS systems). Also where scheduling policy lives.

## Output contract (what you must produce)

When invoked, produce:

1. **Primitive Map** — Identify which parts of the system correspond to each primitive
2. **Dataflow Sketch** — Text diagram or table describing movement of state/events
3. **One Worked Example** — Or cite an existing example file
4. **Portability Notes** — How this maps to 68K / Cell / CUDA / ECS

## Invocation patterns (copy/paste prompts)

```
"Apply primitives-dsl to design a loop for ___ . Provide a Primitive Map + Dataflow + Portability."

"Translate this architecture into LOOP/TILEGRID/CONTROLBLOCK/POOL/EVENT/DISPATCHER."

"Given these constraints (___), propose a primitives-dsl design and a worked example."
```

## Guardrails / style rules

- Use primitive names in **ALL CAPS**
- Prefer **tables** over paragraphs for mappings
- Use **tight pseudocode** (no full implementations)
- Always name the CONTROLBLOCK fields explicitly
- Always specify POOL bounds (even if guessed)
- EVENTS must have a routing key or channel
- DISPATCHER must declare policy: FIFO, priority, fixed-step, budgeted, etc.

## References

- **Quick Card**: [`assets/quick_card.md`](assets/quick_card.md) — One-page reference
- **Architecture Mapping**: [`references/architecture_mapping.md`](references/architecture_mapping.md) — Platform translation table + full code examples
- **Worked Examples**:
  - [`references/example_shooter.md`](references/example_shooter.md) — Classic shooter loop
  - [`references/example_mall_tick.md`](references/example_mall_tick.md) — GLITCHDEXMALL zone sim
  - [`references/example_npc_step.md`](references/example_npc_step.md) — NPC state machine step

## External Resources

- [Anthropic Skills Repository](https://github.com/anthropics/skills) — Skill creation patterns
- [Alien Bash II](https://github.com/) — 68K source extraction (Glenn Cumming, open domain)
- NVIDIA CUDA Programming Guide — Modern GPU primitive patterns
- Cell Broadband Engine Programming Handbook — SPE work distribution
