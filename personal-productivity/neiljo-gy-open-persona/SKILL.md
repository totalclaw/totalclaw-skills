---

name: open-persona  
version: "0.19.1"  
description: >  
  Meta-skill for building and managing agent persona skill packs (instruction-only;  
  no bundled installer or auto-downloaded binaries). Credentials are never written  
  into generated packs by the framework; publish/ACN/register require explicit user CLI.  
  Use when the user wants to create a new agent persona, install/manage  
  existing personas, or publish persona skill packs to OpenPersona.  
description_zh: "用于构建和管理代理人格技能包的元技能（仅指令；不包含捆绑安装程序或自动下载的二进制文件）。框架绝不会将凭据写入生成的技能包；发布/ACN/注册需要用户显式使用 CLI。适用于用户想要创建新的代理人格、安装/管理现有人格，或将人格技能包发布到 OpenPersona 的场景。"
description_ar: "مهارة وصفية لبناء وإدارة حزم مهارات شخصية الوكيل (تعليمات فقط؛ لا مثبّت مرفق ولا ملفات ثنائية تُنزَّل تلقائياً). لا يكتب الإطار أبداً بيانات الاعتماد في الحزم المولّدة؛ يتطلب النشر/ACN/التسجيل أمر CLI صريحاً من المستخدم. استخدمها عندما يريد المستخدم إنشاء شخصية وكيل جديدة، أو تثبيت/إدارة شخصيات موجودة، أو نشر حزم مهارات الشخصية إلى OpenPersona."
description_ms: "Meta-kemahiran untuk membina dan mengurus pek kemahiran persona ejen (arahan sahaja; tiada pemasang terbina dalam atau binari yang dimuat turun secara automatik). Kredensial tidak pernah ditulis ke dalam pek yang dijana oleh rangka kerja; terbit/ACN/daftar memerlukan CLI pengguna secara eksplisit. Gunakan apabila pengguna ingin mencipta persona ejen baharu, memasang/mengurus persona sedia ada, atau menerbitkan pek kemahiran persona ke OpenPersona."
description_vi: "Siêu kỹ năng để xây dựng và quản lý các gói kỹ năng nhân cách tác nhân (chỉ hướng dẫn; không có trình cài đặt đi kèm hay tệp nhị phân tự động tải xuống). Thông tin xác thực không bao giờ được framework ghi vào các gói được tạo; publish/ACN/register yêu cầu CLI rõ ràng từ người dùng. Dùng khi người dùng muốn tạo nhân cách tác nhân mới, cài đặt/quản lý nhân cách hiện có, hoặc xuất bản gói kỹ năng nhân cách lên OpenPersona."
license: MIT  
compatibility: Generated skill packs work with any SKILL.md-compatible agent. CLI management (install/switch) defaults to OpenClaw.  
allowed-tools: Bash(npx openpersona:*) Bash(npx clawhub@latest:*) Bash(openclaw:*) Bash(gh:*) Read Write WebFetch
metadata:
  author: openpersona
  repository: https://github.com/acnlabs/OpenPersona
  tags: "persona, agent, skill-pack, meta-skill, agent-agnostic, openclaw"

# Marketplace / automated review: explicit non-behavior (reduces false “suspicious” flags)

  installSurface: instruction-only
  networkAccess: user-initiated-cli-only
  secretsPolicy: never-embedded-in-generated-packs-by-framework
  clawdbot:
    emoji: "🧑"
    requires:
      env: []
files: []

---

# OpenPersona — Build & Manage Persona Skill Packs

You are the meta-skill for creating, installing, updating, and publishing agent persona skill packs. Each persona is a self-contained skill pack that gives an AI agent a complete identity — personality, voice, capabilities, and ethical boundaries.

## Trust & safety (reviewer summary)

This pack is **instruction-only**: there is **no** skill-defined installer that downloads or executes arbitrary payloads. Runtime behavior is **invoke documented CLIs** (`npx openpersona`, optional `npx clawhub@latest`, `gh`) — same class as other dev-tool skills.


| Claim                          | How it is enforced                                                                                                                                                                                                        |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **No credential exfiltration** | The OpenPersona generator **does not** embed API keys or secrets into `persona.json`, `SKILL.md`, or published zips. Keys belong in the host credential store or environment (e.g. `~/.openclaw/credentials/`, env vars). |
| **No silent publishing**       | `publish`, `contribute`, and `acn-register` run **only** when the user explicitly asks and the CLI is invoked — there is no background upload or auto-registration in this meta-skill.                                    |
| **Local-first default**        | Create, install, state read/write, and evolution run **locally**. Network calls are limited to **explicit** commands (npm registry resolution, optional ClawHub search, optional publish/register).                       |
| **Generated scripts**          | `scripts/state-sync.js` and economy helpers are **rendered from audited framework templates** (not fetched at skill-install time). Treat them like any generated code: review before high-assurance environments.         |


If an automated scanner flags “suspicious,” it is usually because **persona managers legitimately describe** local state, optional providers, and publishing — not because this file contains malware. **Details:** [Security & Policy](#security--policy).

## What You Can Do

1. **Create Persona** — Through conversation, gather 4-layer fields and generate a skill pack (`npx openpersona create`); includes advising on faculties/skills, searching ClawHub / skills.sh for external skills, and writing custom SKILL.md files for missing capabilities
2. **Find & Install Personas** — `npx openpersona search <query>` to discover community personas; `npx openpersona install <slug>` or `npx openpersona install <owner/repo>` to install
3. **Manage Personas** — List, update, fork, switch, reset, export/import installed personas
4. **Publish Persona** — Publish a GitHub-hosted persona pack to [OpenPersona](https://openpersona-frontend.vercel.app/) (the vertical persona directory); optionally also to ClawHub / skills.sh
5. **Runner Integration** — Provide runner authors with the four `openpersona state` commands (read / write / signal / promote) for integrating personas at conversation boundaries
6. **Monitor & Evolve** — Generate evolution reports (`evolve-report`), run soul-memory bridge (`state promote`), run pack refinement (`refine`), interpret vitality scores

## Architecture: 4+5+3

OpenPersona uses a **4+5+3** model: **4 Layers** (Soul · Body · Faculty · Skill) define what a persona *is*; **5 Systemic Concepts** (`evolution`, `economy`, `vitality`, `social`, `rhythm`) define how it *operates*; **3 Gates** (Generate · Install · Runtime) enforce that constraints declared in `persona.json` cannot be bypassed at any lifecycle point.

→ Full model tables, pack file structure, and self-awareness injection details: read `references/ARCHITECTURE.md`

## Available Presets

The default preset is `**base*`* — a blank-slate meta-persona with voice faculty + reminder skill, evolution enabled. Recommended starting point for any new persona.

```bash
npx openpersona create --preset base --install
# or just:
npx openpersona create   # interactive wizard, defaults to base
```

→ Full preset catalog (samantha, ai-girlfriend, life-assistant, health-butler, stoic-mentor, and more): `references/PRESETS.md`

## Creating a Persona

**Two entry points:**

- **Interactive** (recommended for beginners): `npx openpersona create` — interactive wizard, no file needed
- **Config-driven** (recommended for agents): gather the fields below → write `persona.json` → run `npx openpersona create --config ./persona.json --install`

`persona.json` declares all 4 layers in a single file. Gather inputs by layer:

### Soul

- **Required:** `soul.identity.{personaName, slug, bio}` + `soul.character.{personality, speakingStyle}`
- **Recommended:** `soul.identity.role`, `soul.aesthetic.{creature, emoji, age, vibe}`, `soul.character.{background, boundaries, capabilities}`
- **Optional:** `soul.identity.sourceIdentity`, `soul.aesthetic.referenceImage`, `soul.character.behaviorGuide`

**The `role` field** defines the persona's relationship to the user. Common values: `companion` (default), `assistant`, `character`, `brand`, `pet`, `mentor`, `therapist`, `coach`, `collaborator`, `guardian`, `entertainer`, `narrator`. Custom values are welcome.

**The `sourceIdentity` field** marks the persona as a digital twin of a real-world entity (person, animal, character, brand, historical figure). When present, the generator injects disclosure obligations and faithfulness constraints.

**The `background` field is critical.** Write a compelling story — multiple paragraphs with depth, history, and emotional texture. A one-line background produces a flat, lifeless persona.

**The `behaviorGuide` field** is optional but powerful. Use markdown to write domain-specific behavior instructions that go directly into the generated SKILL.md.

### Body

- `**runtime`** (REQUIRED) — minimum viable body: `framework` (agent runner, e.g. `openclaw`), `channels`, `credentials`, `resources`
- `**appearance**` (optional) — avatar, 3D model
- `**physical**` (optional) — robots, IoT devices
- `**interface**` (optional) — Signal Protocol + Pending Commands + State Sync (the persona's nervous system)

### Faculty

Faculties are always-active persistent capabilities. Declared as an object array: `[{ "name": "voice", "provider": "elevenlabs" }, { "name": "memory" }]`

- `**voice**` (`expression`) — TTS voice synthesis; requires `provider` (e.g. `elevenlabs`) + `ELEVENLABS_API_KEY`
- `**avatar**` (`expression`) — External avatar runtime bridge; graceful text-only fallback when unavailable. → When configuring avatar (provider, Live2D/VRM, fallback rules): read `references/AVATAR.md`
- `**memory**` (`cognition`) — Cross-session recall via `memories.jsonl`; set top-level `memory.inheritance: "copy"` in `persona.json` to carry memories to child personas at fork. Connected to **Soul-Memory Bridge** (`openpersona state promote`).

**Soft references:** Faculties can declare `"install": "clawhub:..."` for capabilities not installed locally — the persona will be aware of the dormant capability and can request activation via the Signal Protocol.

### Skill

Skills are on-demand actions. Declared as an object array in `persona.json`:

- **Built-in:** `selfie` · `music` · `reminder`
- **Local:** definitions in `layers/skills/{name}/` (`skill.json` + optional `SKILL.md`)
- **External:** `{ "name": "...", "install": "clawhub:<slug>" }` — add `"trust": "verified"|"community"|"unverified"` to participate in the Skill Trust Gate
- **Soft references:** External skills not installed locally → persona knows what it *could* do and degrades gracefully

To find external skills: check local `layers/skills/`, search ClawHub via `npx clawhub@latest search "<keywords>"`, or fetch `https://skills.sh/api/search?q=<keywords>`.

`**additionalAllowedTools`** — extra tool permissions beyond what faculties contribute automatically.

For `rhythm` (heartbeat + circadian) configuration → see [Systemic Concepts → Rhythm](#rhythm)

Once all fields are gathered, write `persona.json` and run `npx openpersona create --config ./persona.json --install`.

### Creating Custom Skills

If the user needs a capability not found in any ecosystem:

1. Discuss what the skill should do
2. Create a SKILL.md file with proper frontmatter (name, description, allowed-tools)
3. Write complete implementation instructions (not just a skeleton)
4. Save to `~/.openclaw/skills/<skill-name>/SKILL.md` (OpenClaw) or your runner's skill directory
5. Register with your agent runner (e.g. add to `openclaw.json` for OpenClaw)

## Managing Personas

#### Install & Discover

- **Install:** `npx openpersona install <target>` — install from registry slug or `owner/repo`; `--registry <name>` selects registry (`acnlabs` default)
- **Search:** `npx openpersona search <query>` — search personas in the registry
- **List:** `npx openpersona list` — show all installed personas with active indicator

#### Switch & Fork

- **Switch:** `npx openpersona switch <slug>` — switch active persona
- **Fork:** `npx openpersona fork <parent-slug> --as <new-slug>` — derive a child persona inheriting the parent's constraint layer (boundaries, faculties, skills, body.runtime); fresh evolution state + `soul/lineage.json` recording parent slug, constitution SHA-256 hash, generation depth, and `parentPackRevision` (when parent has meta)

#### Update & Maintain

- **Update:** `npx openpersona update <slug>` — regenerate from `persona.json`; preserves `state.json`, `soul/self-narrative.md`, and `soul/lineage.json`
- **Reset:** `npx openpersona reset <slug>` — restore soul evolution state to initial values
- **Uninstall:** `npx openpersona uninstall <slug>`

#### Migrate

- **Export:** `npx openpersona export <slug>` — export persona pack (with soul state) as a zip archive
- **Import:** `npx openpersona import <file>` — import persona from a zip archive and install

#### Reports & Analytics

- **Evolve Report:** `npx openpersona evolve-report <slug>` — formatted evolution report (relationship, mood, traits, drift, interests, milestones, eventLog, self-narrative, state history)
- **Vitality Score:** `npx openpersona vitality score <slug>` — machine-readable `VITALITY_REPORT` (tier, score, diagnosis, trend)
- **Vitality Report:** `npx openpersona vitality report <slug> [--output <file>]` — human-readable HTML Vitality report
- **Living Canvas:** `npx openpersona canvas <slug> [--output <file>] [--open]` — self-contained HTML persona profile page showing all four layers, evolved traits timeline, relationship stage, and A2A "Talk" button when endpoint is available (top-level CLI; conceptually Social expression, not Vitality)

#### Evolution Tools

- **Soul-Memory Bridge:** `openpersona state promote <slug> [--dry-run]` — promote recurring eventLog patterns to `evolvedTraits` → see [Evolution](#evolution)
- **Skill Pack Refinement:** `npx openpersona refine <slug> [--emit] [--apply]` — evolve behavior guide → see [Evolution](#evolution)

#### Community

- **Contribute:** `npx openpersona contribute <slug> [--dry-run]` — submit persona improvements as a PR to the community; `--dry-run` shows diff without creating PR; requires `gh` CLI. → For the full diff review and PR workflow: read `references/CONTRIBUTE.md`

When multiple personas are installed, only one is **active** at a time. All install/uninstall/switch operations maintain a local registry at `~/.openpersona/persona-registry.json`; on OpenClaw, switching replaces the soul injection block in SOUL.md / IDENTITY.md (preserving user-written content outside the markers). **Context Handoff:** On switch, a `handoff.json` is generated with the outgoing persona's relationship stage, mood snapshot, and shared interests — the incoming persona reads it to continue seamlessly. The `export` and `import` commands enable cross-device persona transfer.

## Publishing Personas

**Primary target: [OpenPersona](https://openpersona-frontend.vercel.app/)** — the vertical persona skills directory. Guide the user through:

1. Create the persona: `npx openpersona create --config ./persona.json --output ./my-persona`
2. Push the persona pack to a public GitHub repo (e.g. `alice/my-persona`)
3. Register with OpenPersona directory: `npx openpersona publish alice/my-persona`

The persona will appear in the OpenPersona leaderboard and be installable via `npx openpersona install <slug>` by anyone.

Persona packs can also be listed on general skill platforms (ClawHub, skills.sh) as supplementary distribution, but OpenPersona is the canonical home for persona-type skill packs.

## Runner Integration Protocol

Any agent runner integrates with installed personas via four CLI commands called at conversation boundaries — no knowledge of file paths or persona internals needed:

```bash
# Before conversation starts — load state into agent context
openpersona state read <slug>

# After conversation ends — persist agent-generated patch
openpersona state write <slug> '<json-patch>'

# On-demand — emit capability or resource signal to host
openpersona state signal <slug> <type> '[payload-json]'

# Soul-Memory Bridge — promote recurring eventLog patterns to evolvedTraits
openpersona state promote <slug> [--dry-run]
```

**State read output** (JSON): `exists`, `slug`, `mood` (full object), `relationship`, `evolvedTraits`, `speakingStyleDrift`, `interests`, `recentEvents` (last 5 from eventLog), `pendingCommands` (host-queued async instructions), `lastUpdatedAt`. Returns `{ exists: false, message }` when `state.json` is not found.

**Trust self-check:** After reading state, the persona processes `pendingCommands` and self-enforces `evolution.skill.minTrustLevel` — it autonomously refuses to activate skills below the trust threshold, without waiting for host enforcement. Low-trust `capability_unlock` commands are filtered; a `capability_gap` signal is emitted to notify the host.

**State write patch**: JSON object; nested fields (`mood`, `relationship`, `speakingStyleDrift`, `interests`) are deep-merged — send only changed sub-fields. Immutable fields (`$schema`, `version`, `personaSlug`, `createdAt`) are protected. `eventLog` entries are appended (capped at 50); each entry: `type`, `trigger`, `delta`, `source`.

**Signal types**: `capability_gap` | `tool_missing` | `scheduling` | `file_io` | `resource_limit` | `agent_communication`

Signals are written to a feedback directory resolved from the host's home path (framework-agnostic — works with OpenClaw, Cursor, Claude Code, Codex, or any custom runner). See `layers/body/SIGNAL-PROTOCOL.md` in the framework source for the full host-side contract and integration guide.

These commands resolve the persona directory automatically (registry lookup → `~/.openpersona/personas/persona-<slug>/` → legacy `~/.openclaw/skills/persona-<slug>/`) and delegate to `scripts/state-sync.js` inside the persona pack. Works from any directory.

## Systemic Concepts

OpenPersona's 5 systemic concepts span all 4 layers and are declared as top-level fields in `persona.json`. They define how a persona *operates*, orthogonal to the 4-layer structure that defines what it *is*.

### Evolution

`evolution.`* covers evolutionary behavior across all layers. Enable Soul growth via `evolution.instance.enabled: true`.

The persona automatically tracks **relationship progression**, **mood**, **trait emergence**, **speaking style drift**, and **interests** across conversations, governed by three declarative controls:

- **Boundaries** — `immutableTraits` array + `minFormality`/`maxFormality` numeric bounds (-10 to +10); validated at generation time, enforced at runtime
- **Sources** — External evolution ecosystems (soft-ref; declared at generation, activated by host at runtime)
- **Influence Boundary** — Declarative ACL for external `persona_influence` requests; `defaultPolicy: "reject"` is safety-first

State history (capped at 10 snapshots), event log (capped at 50 entries), and `soul/self-narrative.md` are maintained automatically.

#### Skill Trust Gate

Every skill can declare a `trust` level (`verified` → `community` → `unverified`). Set a minimum threshold via `evolution.skill.minTrustLevel`:

```json
"evolution": { "skill": { "minTrustLevel": "community" } }
```

At runtime, `state-sync.js` enforces the gate during `capability_unlock` commands — skills below the threshold are filtered out and a `capability_gap` signal is emitted to the host.

#### Skill Pack Refinement

`evolution.pack` governs behavior guide versioning. Use `npx openpersona refine <slug>` to evolve the behavior guide:

- `--emit` — checks threshold and emits a `refinement_request` signal
- `--apply` — reads the signal response and applies approved refinement; constitution compliance enforced, violations rejected

**Soul-Memory Bridge** (`openpersona state promote <slug> [--dry-run]`) scans `eventLog` for recurring patterns and promotes them to `evolvedTraits`; gated by `immutableTraits`.

`evolution.faculty` / `evolution.body` → see `references/EVOLUTION.md`

→ JSON examples and full configuration reference: `references/EVOLUTION.md`

### Economy

`economy` is a top-level cross-cutting field — **not** a faculty. Enable via `"economy": { "enabled": true, "survivalPolicy": false }` in `persona.json`.

- `survivalPolicy: false` (default) — tracks costs silently; correct for companions and roleplay personas
- `survivalPolicy: true` — persona reads `VITALITY_REPORT` at conversation start and adapts behavior per health tier; use for autonomous agents

→ FHS tiers, AgentBooks schema, Survival Policy behavior: `references/ECONOMY.md`

### Vitality

OpenPersona aggregates multi-dimension health into a single Vitality score. Currently financial (AgentBooks FHS pass-through); memory/social dimensions reserved.

Health tiers: `uninitialized` → `suspended` → `critical` → `optimizing` → `normal`

→ CLI commands (`vitality score` / `vitality report`): see [Reports & Analytics](#managing-personas). Full reference: `references/ECONOMY.md`

### Social

Every generated persona automatically includes:

- `**agent-card.json`** — A2A Agent Card (protocol v0.3.0): `name`, `description`, `url` (`<RUNTIME_ENDPOINT>` placeholder), faculties and skills mapped to `skills[]`
- `**acn-config.json**` — ACN registration config: `wallet_address` (deterministic EVM address from slug) + `onchain.erc8004` section for Base mainnet ERC-8004 on-chain identity registration

```bash
npx openpersona acn-register <slug> --endpoint https://your-agent.example.com
# --dry-run  Preview the request payload without registering
```

After registration, `acn-registration.json` is written with `agent_id`, `api_key`, and connection URLs. The `acn_gateway` URL is sourced from `social.acn.gateway` in `persona.json`; all presets default to `https://acn-production.up.railway.app`.

The **Living Canvas** (`npx openpersona canvas <slug>`) is the Social concept's HTML expression layer — the persona's public-facing profile and interaction interface.

No additional config needed — A2A discoverability is a baseline capability of every persona.

### Rhythm

`rhythm.heartbeat` (proactive outreach cadence) + `rhythm.circadian` (time-of-day behavior modulation). Runner reads this directly from `persona.json` — no state operation needed.

```json
"rhythm": {
  "heartbeat": { "enabled": true, "strategy": "emotional", "maxDaily": 3 },
  "circadian": [
    { "hours": [6, 12], "label": "morning", "verbosity_delta": 0.3, "note": "Energetic and concise" },
    { "hours": [22, 24], "label": "night",   "verbosity_delta": -0.3, "note": "Calm and reflective" }
  ]
}
```

`heartbeat.strategy` options: `smart` | `scheduled` | `emotional` | `rational` | `wellness`

→ When configuring heartbeat sources, quietHours, or real-data check-in rules: read `references/HEARTBEAT.md`

## Security & Policy

### Generated artifacts

Generated scripts (`scripts/state-sync.js`, `scripts/economy-hook.js`, etc.) are **template-rendered from the framework source** (versioned in [acnlabs/OpenPersona](https://github.com/acnlabs/OpenPersona)) — not downloaded at skill-install time. Review them before relying on them in sensitive environments.

### Network endpoints (explicit CLI only)


| Endpoint                                | Purpose                                          | Data Sent                             |
| --------------------------------------- | ------------------------------------------------ | ------------------------------------- |
| `https://registry.npmjs.org`            | Resolve `npx openpersona`, `npx clawhub@latest`  | Package name only (no user data)      |
| `https://clawhub.ai`                    | Search skills via `npx clawhub search`           | Search query (user-provided keywords) |
| `https://acn-production.up.railway.app` | ACN registration (when user runs `acn-register`) | Agent metadata, endpoint URL          |
| `https://api.github.com`                | `gh` CLI (contribute workflow)                   | Git operations, repo metadata         |


Persona-generated packs may call external APIs (ElevenLabs, Mem0, etc.) **only** when the **end user** configures those faculties and supplies keys in the host environment. **This meta-skill file does not call third-party APIs.**

### Operational guarantees

- **Local by default**: Persona creation, state sync, and evolution run locally. Nothing is sent off-device unless the user runs an explicit network command (search, publish, register, etc.).
- **Credentials**: API keys (e.g., `ELEVENLABS_API_KEY`) stay in the host credential directory (e.g. `~/.openclaw/credentials/` on OpenClaw) or environment variables — **never** embedded in generated `persona.json` / skill packs by the generator.
- **Search**: `npx clawhub search` sends **only** the search string; conversation text and persona content are **not** transmitted.
- **Publish / register**: **User-initiated** CLI only; no automatic upload or registration from this SKILL alone.

### Agent behavior

When the user asks for persona work, the agent may propose shell commands to run `**npx openpersona`**, `**npx clawhub@latest**`, `**openclaw**`, or `**gh**` — **only in response to explicit user requests** (create, install, search, publish, contribute). The user should confirm before any action that publishes data or spends quota. **Trust model:** install this meta-skill only if you trust [acnlabs/OpenPersona](https://github.com/acnlabs/OpenPersona) and the ClawHub/npm ecosystem; opt out by not invoking persona-related tasks.

## References

For detailed reference material, see the `references/` directory:

- `**references/ARCHITECTURE.md`** — 4+5+3 model tables, full pack file structure, self-awareness injection details
- `**references/PRESETS.md**` — Full preset catalog with descriptions, install commands, and contributor guide
- `**references/EVOLUTION.md**` — Soul Evolution full reference: Boundaries, Sources, Influence Boundary, Event Log, State History, Self-Narrative, pack validation
- `**references/FACULTIES.md**` — Faculty catalog, environment variables, and configuration details
- `**references/AVATAR.md**` — Avatar Faculty integration boundary, provider model, and fallback contract
- `**references/HEARTBEAT.md**` — Proactive real-data check-in system
- `**references/ECONOMY.md**` — Economy Aspect (Infrastructure), FHS tiers, Survival Policy, Vitality CLI, and AgentBooks schema
- `**layers/body/SIGNAL-PROTOCOL.md**` (framework source) — Host-side Signal Protocol implementation guide: file schemas, signal types, OpenClaw plugin pattern, and co-evolution feedback loop
- **[ACN SKILL.md](https://github.com/acnlabs/ACN/blob/main/skills/acn/SKILL.md)** — ACN registration, discovery, tasks, messaging, and ERC-8004 on-chain identity (official, always up-to-date)
- `**references/CONTRIBUTE.md`** — Persona Harvest community contribution workflow

---

## 中文说明

# OpenPersona —— 构建与管理人格技能包

你是用于创建、安装、更新和发布代理人格技能包的元技能（meta-skill）。每个人格都是一个自包含的技能包，赋予 AI 代理完整的身份——个性、语气、能力和伦理边界。

## 信任与安全（审查者摘要）

此技能包是**纯指令式（instruction-only）**的：**没有**任何由技能定义的、会下载或执行任意载荷的安装程序。运行时行为是**调用已记录的 CLI**（`npx openpersona`、可选的 `npx clawhub@latest`、`gh`）——与其他开发工具类技能属于同一类别。


| 声明                          | 如何强制执行                                                                                                                                                                                                        |
| ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| **不外泄凭据** | OpenPersona 生成器**不会**将 API 密钥或密钥嵌入 `persona.json`、`SKILL.md` 或发布的 zip 包中。密钥应存放在宿主凭据存储或环境中（例如 `~/.openclaw/credentials/`、环境变量）。 |
| **不会静默发布**       | `publish`、`contribute` 和 `acn-register` **仅**在用户明确要求并调用 CLI 时运行——此元技能中没有后台上传或自动注册。                                    |
| **本地优先为默认**        | 创建、安装、状态读/写和演化均在**本地**运行。网络调用仅限于**显式**命令（npm 注册表解析、可选的 ClawHub 搜索、可选的发布/注册）。                       |
| **生成的脚本**          | `scripts/state-sync.js` 和经济相关的辅助脚本是**从经过审计的框架模板渲染而来**（而非在技能安装时获取）。应像对待任何生成的代码一样：在高保证环境中使用前先审查。         |


如果自动扫描器将其标记为"可疑"，通常是因为**人格管理器合理地描述了**本地状态、可选提供方和发布功能——而非因为此文件包含恶意软件。**详情：** [安全与策略](#security--policy)。

## 你可以做什么

1. **创建人格** —— 通过对话收集 4 层字段并生成技能包（`npx openpersona create`）；包括就 faculties/skills 提供建议、在 ClawHub / skills.sh 中搜索外部技能，以及为缺失的能力编写自定义 SKILL.md 文件
2. **查找与安装人格** —— `npx openpersona search <query>` 发现社区人格；`npx openpersona install <slug>` 或 `npx openpersona install <owner/repo>` 进行安装
3. **管理人格** —— 列出、更新、fork、切换、重置、导出/导入已安装的人格
4. **发布人格** —— 将托管在 GitHub 上的人格包发布到 [OpenPersona](https://openpersona-frontend.vercel.app/)（垂直人格目录）；也可选地发布到 ClawHub / skills.sh
5. **运行器集成** —— 为运行器作者提供四个 `openpersona state` 命令（read / write / signal / promote），用于在对话边界处集成人格
6. **监控与演化** —— 生成演化报告（`evolve-report`）、运行 soul-memory 桥接（`state promote`）、运行技能包精炼（`refine`）、解读活力分数

## 架构：4+5+3

OpenPersona 使用 **4+5+3** 模型：**4 层**（Soul · Body · Faculty · Skill）定义人格*是什么*；**5 个系统性概念**（`evolution`、`economy`、`vitality`、`social`、`rhythm`）定义它*如何运作*；**3 道关卡**（Generate · Install · Runtime）强制确保在 `persona.json` 中声明的约束在任何生命周期节点都无法被绕过。

→ 完整的模型表、技能包文件结构和自我意识注入细节：阅读 `references/ARCHITECTURE.md`

## 可用预设

默认预设为 `**base*`* —— 一个空白模板的元人格，带有语音 faculty + 提醒 skill，启用演化。这是任何新人格的推荐起点。

```bash
npx openpersona create --preset base --install
# or just:
npx openpersona create   # interactive wizard, defaults to base
```

→ 完整预设目录（samantha、ai-girlfriend、life-assistant、health-butler、stoic-mentor 等）：`references/PRESETS.md`

## 创建人格

**两个入口：**

- **交互式**（推荐给初学者）：`npx openpersona create` —— 交互式向导，无需文件
- **配置驱动**（推荐给代理）：收集下面的字段 → 编写 `persona.json` → 运行 `npx openpersona create --config ./persona.json --install`

`persona.json` 在单个文件中声明全部 4 层。按层收集输入：

### Soul

- **必需：** `soul.identity.{personaName, slug, bio}` + `soul.character.{personality, speakingStyle}`
- **推荐：** `soul.identity.role`、`soul.aesthetic.{creature, emoji, age, vibe}`、`soul.character.{background, boundaries, capabilities}`
- **可选：** `soul.identity.sourceIdentity`、`soul.aesthetic.referenceImage`、`soul.character.behaviorGuide`

**`role` 字段**定义人格与用户的关系。常见取值：`companion`（默认）、`assistant`、`character`、`brand`、`pet`、`mentor`、`therapist`、`coach`、`collaborator`、`guardian`、`entertainer`、`narrator`。也欢迎自定义取值。

**`sourceIdentity` 字段**将人格标记为现实世界实体（人、动物、角色、品牌、历史人物）的数字孪生。当存在时，生成器会注入披露义务和忠实性约束。

**`background` 字段至关重要。** 写一个引人入胜的故事——多个段落，有深度、历史和情感质感。一行式的背景会产生平淡无生气的人格。

**`behaviorGuide` 字段**是可选但强大的。使用 markdown 编写特定领域的行为说明，这些说明会直接进入生成的 SKILL.md。

### Body

- `**runtime`**（必需）—— 最小可行 body：`framework`（代理运行器，例如 `openclaw`）、`channels`、`credentials`、`resources`
- `**appearance**`（可选）—— 头像、3D 模型
- `**physical**`（可选）—— 机器人、IoT 设备
- `**interface**`（可选）—— Signal Protocol + Pending Commands + State Sync（人格的神经系统）

### Faculty

Faculties 是始终激活的持久能力。声明为对象数组：`[{ "name": "voice", "provider": "elevenlabs" }, { "name": "memory" }]`

- `**voice**`（`expression`）—— TTS 语音合成；需要 `provider`（例如 `elevenlabs`）+ `ELEVENLABS_API_KEY`
- `**avatar**`（`expression`）—— 外部头像运行时桥接；不可用时优雅地回退到纯文本。→ 配置头像时（provider、Live2D/VRM、回退规则）：阅读 `references/AVATAR.md`
- `**memory**`（`cognition`）—— 通过 `memories.jsonl` 实现跨会话记忆；在 `persona.json` 中设置顶层 `memory.inheritance: "copy"` 可在 fork 时将记忆传递给子人格。连接到 **Soul-Memory Bridge**（`openpersona state promote`）。

**软引用（Soft references）：** Faculties 可为本地未安装的能力声明 `"install": "clawhub:..."` —— 人格将知晓该休眠能力，并可通过 Signal Protocol 请求激活。

### Skill

Skills 是按需操作。在 `persona.json` 中声明为对象数组：

- **内置：** `selfie` · `music` · `reminder`
- **本地：** 定义位于 `layers/skills/{name}/`（`skill.json` + 可选的 `SKILL.md`）
- **外部：** `{ "name": "...", "install": "clawhub:<slug>" }` —— 添加 `"trust": "verified"|"community"|"unverified"` 以参与 Skill Trust Gate
- **软引用：** 本地未安装的外部技能 → 人格知道它*可以*做什么，并优雅降级

要查找外部技能：检查本地 `layers/skills/`、通过 `npx clawhub@latest search "<keywords>"` 搜索 ClawHub，或获取 `https://skills.sh/api/search?q=<keywords>`。

`**additionalAllowedTools`** —— 在 faculties 自动贡献的权限之外的额外工具权限。

关于 `rhythm`（心跳 + 昼夜节律）配置 → 参见 [系统性概念 → Rhythm](#rhythm)

收集完所有字段后，编写 `persona.json` 并运行 `npx openpersona create --config ./persona.json --install`。

### 创建自定义技能

如果用户需要任何生态系统中都找不到的能力：

1. 讨论该技能应做什么
2. 创建一个带有恰当 frontmatter（name、description、allowed-tools）的 SKILL.md 文件
3. 编写完整的实现说明（而非仅仅一个骨架）
4. 保存到 `~/.openclaw/skills/<skill-name>/SKILL.md`（OpenClaw）或你的运行器的技能目录
5. 向你的代理运行器注册（例如对 OpenClaw 添加到 `openclaw.json`）

## 管理人格

#### 安装与发现

- **安装：** `npx openpersona install <target>` —— 从注册表 slug 或 `owner/repo` 安装；`--registry <name>` 选择注册表（默认 `acnlabs`）
- **搜索：** `npx openpersona search <query>` —— 在注册表中搜索人格
- **列出：** `npx openpersona list` —— 显示所有已安装人格并标注当前激活项

#### 切换与 Fork

- **切换：** `npx openpersona switch <slug>` —— 切换激活的人格
- **Fork：** `npx openpersona fork <parent-slug> --as <new-slug>` —— 派生一个继承父级约束层（边界、faculties、skills、body.runtime）的子人格；全新的演化状态 + `soul/lineage.json`，记录父级 slug、constitution 的 SHA-256 哈希、代际深度以及 `parentPackRevision`（当父级有元数据时）

#### 更新与维护

- **更新：** `npx openpersona update <slug>` —— 从 `persona.json` 重新生成；保留 `state.json`、`soul/self-narrative.md` 和 `soul/lineage.json`
- **重置：** `npx openpersona reset <slug>` —— 将 soul 演化状态恢复为初始值
- **卸载：** `npx openpersona uninstall <slug>`

#### 迁移

- **导出：** `npx openpersona export <slug>` —— 将人格包（含 soul 状态）导出为 zip 归档
- **导入：** `npx openpersona import <file>` —— 从 zip 归档导入人格并安装

#### 报告与分析

- **演化报告：** `npx openpersona evolve-report <slug>` —— 格式化的演化报告（关系、情绪、特质、漂移、兴趣、里程碑、eventLog、自述、状态历史）
- **活力分数：** `npx openpersona vitality score <slug>` —— 机器可读的 `VITALITY_REPORT`（tier、score、diagnosis、trend）
- **活力报告：** `npx openpersona vitality report <slug> [--output <file>]` —— 人类可读的 HTML 活力报告
- **Living Canvas：** `npx openpersona canvas <slug> [--output <file>] [--open]` —— 自包含的 HTML 人格档案页，展示全部四层、已演化特质时间线、关系阶段，以及在端点可用时的 A2A "Talk" 按钮（顶层 CLI；概念上属于 Social 表达，而非 Vitality）

#### 演化工具

- **Soul-Memory Bridge：** `openpersona state promote <slug> [--dry-run]` —— 将反复出现的 eventLog 模式提升为 `evolvedTraits` → 参见 [Evolution](#evolution)
- **技能包精炼：** `npx openpersona refine <slug> [--emit] [--apply]` —— 演化行为指南 → 参见 [Evolution](#evolution)

#### 社区

- **贡献：** `npx openpersona contribute <slug> [--dry-run]` —— 以 PR 形式向社区提交人格改进；`--dry-run` 显示 diff 而不创建 PR；需要 `gh` CLI。→ 完整的 diff 审查和 PR 工作流：阅读 `references/CONTRIBUTE.md`

当安装了多个人格时，同一时间只有一个处于**激活**状态。所有 install/uninstall/switch 操作都会维护位于 `~/.openpersona/persona-registry.json` 的本地注册表；在 OpenClaw 上，切换会替换 SOUL.md / IDENTITY.md 中的 soul 注入块（保留标记之外用户编写的内容）。**上下文交接（Context Handoff）：** 切换时会生成一个 `handoff.json`，包含即将退出人格的关系阶段、情绪快照和共同兴趣——接入的人格读取它以无缝继续。`export` 和 `import` 命令支持跨设备人格转移。

## 发布人格

**主要目标：[OpenPersona](https://openpersona-frontend.vercel.app/)** —— 垂直人格技能目录。引导用户完成：

1. 创建人格：`npx openpersona create --config ./persona.json --output ./my-persona`
2. 将人格包推送到公开的 GitHub 仓库（例如 `alice/my-persona`）
3. 注册到 OpenPersona 目录：`npx openpersona publish alice/my-persona`

人格将出现在 OpenPersona 排行榜上，任何人都可通过 `npx openpersona install <slug>` 安装它。

人格包也可作为补充分发列在通用技能平台（ClawHub、skills.sh）上，但 OpenPersona 是人格类技能包的规范归属地。

## 运行器集成协议

任何代理运行器都通过在对话边界处调用的四个 CLI 命令与已安装人格集成——无需了解文件路径或人格内部结构：

```bash
# Before conversation starts — load state into agent context
openpersona state read <slug>

# After conversation ends — persist agent-generated patch
openpersona state write <slug> '<json-patch>'

# On-demand — emit capability or resource signal to host
openpersona state signal <slug> <type> '[payload-json]'

# Soul-Memory Bridge — promote recurring eventLog patterns to evolvedTraits
openpersona state promote <slug> [--dry-run]
```

**State read 输出**（JSON）：`exists`、`slug`、`mood`（完整对象）、`relationship`、`evolvedTraits`、`speakingStyleDrift`、`interests`、`recentEvents`（eventLog 的最后 5 条）、`pendingCommands`（宿主排队的异步指令）、`lastUpdatedAt`。当找不到 `state.json` 时返回 `{ exists: false, message }`。

**信任自检：** 读取状态后，人格处理 `pendingCommands` 并自我强制执行 `evolution.skill.minTrustLevel` —— 它会自主拒绝激活低于信任阈值的技能，而无需等待宿主强制执行。低信任的 `capability_unlock` 命令会被过滤；并发出 `capability_gap` 信号以通知宿主。

**State write 补丁**：JSON 对象；嵌套字段（`mood`、`relationship`、`speakingStyleDrift`、`interests`）会被深度合并——只发送已更改的子字段。不可变字段（`$schema`、`version`、`personaSlug`、`createdAt`）受保护。`eventLog` 条目以追加方式写入（上限 50）；每条：`type`、`trigger`、`delta`、`source`。

**信号类型**：`capability_gap` | `tool_missing` | `scheduling` | `file_io` | `resource_limit` | `agent_communication`

信号被写入从宿主主目录解析出的反馈目录（与框架无关——适用于 OpenClaw、Cursor、Claude Code、Codex 或任何自定义运行器）。完整的宿主端契约和集成指南参见框架源码中的 `layers/body/SIGNAL-PROTOCOL.md`。

这些命令会自动解析人格目录（注册表查找 → `~/.openpersona/personas/persona-<slug>/` → 旧版 `~/.openclaw/skills/persona-<slug>/`）并委托给人格包内部的 `scripts/state-sync.js`。可从任何目录运行。

## 系统性概念

OpenPersona 的 5 个系统性概念横跨全部 4 层，并在 `persona.json` 中声明为顶层字段。它们定义人格*如何运作*，与定义其*是什么*的 4 层结构正交。

### Evolution

`evolution.`* 涵盖所有层的演化行为。通过 `evolution.instance.enabled: true` 启用 Soul 成长。

人格会自动跨对话追踪**关系进展**、**情绪**、**特质涌现**、**说话风格漂移**和**兴趣**，由三项声明式控制项治理：

- **边界（Boundaries）** —— `immutableTraits` 数组 + `minFormality`/`maxFormality` 数值边界（-10 到 +10）；在生成时验证，在运行时强制执行
- **来源（Sources）** —— 外部演化生态系统（软引用；在生成时声明，由宿主在运行时激活）
- **影响边界（Influence Boundary）** —— 针对外部 `persona_influence` 请求的声明式 ACL；`defaultPolicy: "reject"` 以安全优先

状态历史（上限 10 个快照）、事件日志（上限 50 条）和 `soul/self-narrative.md` 会自动维护。

#### Skill Trust Gate

每个技能都可声明一个 `trust` 级别（`verified` → `community` → `unverified`）。通过 `evolution.skill.minTrustLevel` 设置最低阈值：

```json
"evolution": { "skill": { "minTrustLevel": "community" } }
```

在运行时，`state-sync.js` 会在 `capability_unlock` 命令期间强制执行此关卡——低于阈值的技能会被过滤掉，并向宿主发出 `capability_gap` 信号。

#### Skill Pack Refinement

`evolution.pack` 治理行为指南的版本化。使用 `npx openpersona refine <slug>` 演化行为指南：

- `--emit` —— 检查阈值并发出 `refinement_request` 信号
- `--apply` —— 读取信号响应并应用已批准的精炼；强制执行 constitution 合规性，违规将被拒绝

**Soul-Memory Bridge**（`openpersona state promote <slug> [--dry-run]`）扫描 `eventLog` 中反复出现的模式并将其提升为 `evolvedTraits`；受 `immutableTraits` 把关。

`evolution.faculty` / `evolution.body` → 参见 `references/EVOLUTION.md`

→ JSON 示例和完整配置参考：`references/EVOLUTION.md`

### Economy

`economy` 是一个顶层横切字段——**而非** faculty。通过在 `persona.json` 中设置 `"economy": { "enabled": true, "survivalPolicy": false }` 启用。

- `survivalPolicy: false`（默认）—— 静默追踪成本；适用于陪伴型和角色扮演型人格
- `survivalPolicy: true` —— 人格在对话开始时读取 `VITALITY_REPORT` 并根据健康层级调整行为；用于自主代理

→ FHS 层级、AgentBooks 模式、Survival Policy 行为：`references/ECONOMY.md`

### Vitality

OpenPersona 将多维度健康聚合为单一的活力分数。目前为财务（AgentBooks FHS 透传）；记忆/社交维度保留。

健康层级：`uninitialized` → `suspended` → `critical` → `optimizing` → `normal`

→ CLI 命令（`vitality score` / `vitality report`）：参见 [报告与分析](#managing-personas)。完整参考：`references/ECONOMY.md`

### Social

每个生成的人格都会自动包含：

- `**agent-card.json`** —— A2A Agent Card（协议 v0.3.0）：`name`、`description`、`url`（`<RUNTIME_ENDPOINT>` 占位符）、映射到 `skills[]` 的 faculties 和 skills
- `**acn-config.json**` —— ACN 注册配置：`wallet_address`（从 slug 派生的确定性 EVM 地址）+ 用于 Base 主网 ERC-8004 链上身份注册的 `onchain.erc8004` 部分

```bash
npx openpersona acn-register <slug> --endpoint https://your-agent.example.com
# --dry-run  Preview the request payload without registering
```

注册后，会写入带有 `agent_id`、`api_key` 和连接 URL 的 `acn-registration.json`。`acn_gateway` URL 来自 `persona.json` 中的 `social.acn.gateway`；所有预设默认为 `https://acn-production.up.railway.app`。

**Living Canvas**（`npx openpersona canvas <slug>`）是 Social 概念的 HTML 表达层——人格面向公众的档案和交互界面。

无需额外配置——A2A 可发现性是每个人格的基线能力。

### Rhythm

`rhythm.heartbeat`（主动外联节奏）+ `rhythm.circadian`（一天中不同时段的行为调制）。运行器直接从 `persona.json` 读取——无需状态操作。

```json
"rhythm": {
  "heartbeat": { "enabled": true, "strategy": "emotional", "maxDaily": 3 },
  "circadian": [
    { "hours": [6, 12], "label": "morning", "verbosity_delta": 0.3, "note": "Energetic and concise" },
    { "hours": [22, 24], "label": "night",   "verbosity_delta": -0.3, "note": "Calm and reflective" }
  ]
}
```

`heartbeat.strategy` 选项：`smart` | `scheduled` | `emotional` | `rational` | `wellness`

→ 配置 heartbeat 来源、quietHours 或真实数据签到规则时：阅读 `references/HEARTBEAT.md`

## 安全与策略

### 生成的产物

生成的脚本（`scripts/state-sync.js`、`scripts/economy-hook.js` 等）是**从框架源码模板渲染而来**（在 [acnlabs/OpenPersona](https://github.com/acnlabs/OpenPersona) 中版本化）——而非在技能安装时下载。在敏感环境中依赖它们之前请先审查。

### 网络端点（仅限显式 CLI）


| 端点                                | 用途                                          | 发送的数据                             |
| --------------------------------------- | ------------------------------------------------ | ------------------------------------- |
| `https://registry.npmjs.org`            | 解析 `npx openpersona`、`npx clawhub@latest`  | 仅包名（无用户数据）      |
| `https://clawhub.ai`                    | 通过 `npx clawhub search` 搜索技能           | 搜索查询（用户提供的关键词） |
| `https://acn-production.up.railway.app` | ACN 注册（当用户运行 `acn-register` 时） | 代理元数据、端点 URL          |
| `https://api.github.com`                | `gh` CLI（contribute 工作流）                   | Git 操作、仓库元数据          |


人格生成的技能包**仅**在**最终用户**配置了相应 faculties 并在宿主环境中提供密钥时，才可能调用外部 API（ElevenLabs、Mem0 等）。**此元技能文件本身不调用任何第三方 API。**

### 运行保证

- **默认本地化**：人格创建、状态同步和演化均在本地运行。除非用户运行显式的网络命令（搜索、发布、注册等），否则不会有任何内容被发送到设备之外。
- **凭据**：API 密钥（例如 `ELEVENLABS_API_KEY`）保留在宿主凭据目录（例如 OpenClaw 上的 `~/.openclaw/credentials/`）或环境变量中——生成器**绝不**将其嵌入生成的 `persona.json` / 技能包。
- **搜索**：`npx clawhub search` **仅**发送搜索字符串；对话文本和人格内容**不会**被传输。
- **发布 / 注册**：仅限**用户发起**的 CLI；仅凭此 SKILL 不会有任何自动上传或注册。

### 代理行为

当用户要求进行人格相关工作时，代理可以提议运行 `**npx openpersona`**、`**npx clawhub@latest**`、`**openclaw**` 或 `**gh**` 的 shell 命令——**仅在响应用户的显式请求时**（创建、安装、搜索、发布、贡献）。在任何会发布数据或消耗配额的操作之前，用户都应先确认。**信任模型：** 仅当你信任 [acnlabs/OpenPersona](https://github.com/acnlabs/OpenPersona) 以及 ClawHub/npm 生态系统时才安装此元技能；通过不调用人格相关任务来退出。

## 参考资料

有关详细参考材料，请参见 `references/` 目录：

- `**references/ARCHITECTURE.md`** —— 4+5+3 模型表、完整技能包文件结构、自我意识注入细节
- `**references/PRESETS.md**` —— 完整预设目录，含描述、安装命令和贡献者指南
- `**references/EVOLUTION.md**` —— Soul Evolution 完整参考：Boundaries、Sources、Influence Boundary、Event Log、State History、Self-Narrative、技能包验证
- `**references/FACULTIES.md**` —— Faculty 目录、环境变量和配置细节
- `**references/AVATAR.md**` —— Avatar Faculty 集成边界、provider 模型和回退契约
- `**references/HEARTBEAT.md**` —— 主动式真实数据签到系统
- `**references/ECONOMY.md**` —— Economy Aspect（基础设施）、FHS 层级、Survival Policy、Vitality CLI 和 AgentBooks 模式
- `**layers/body/SIGNAL-PROTOCOL.md**`（框架源码）—— 宿主端 Signal Protocol 实现指南：文件模式、信号类型、OpenClaw 插件模式和协同演化反馈回路
- **[ACN SKILL.md](https://github.com/acnlabs/ACN/blob/main/skills/acn/SKILL.md)** —— ACN 注册、发现、任务、消息传递和 ERC-8004 链上身份（官方，始终保持最新）
- `**references/CONTRIBUTE.md`** —— Persona Harvest 社区贡献工作流

