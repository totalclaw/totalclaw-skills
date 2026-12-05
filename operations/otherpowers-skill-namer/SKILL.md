---
name: skill-namer
description: |
  当使用明显的单词时，为技能、ENS 域和代理经济原语生成简短的、原生的名称。生成高牵引力的“新原始”名称（通常是直观的组合，如 workmesh/workcrew/bountyhq/gigmesh），过滤它们以使其清晰+可发音+不畏缩，并在约束下输出快速替代（例如，<10 个字符、1 个单词、禁止单词）。
description_en: >-
  Generate short, native-sounding names for skills, ENS domains, and agent economy primitives when obvious words are used. Generate high-traction "new primitive" names (often intuitive compounds like workmesh/workcrew/bountyhq/gigmesh), filter them to be clear + pronounceable + not cringe, and output quick alternatives under constraints (e.g., <10 characters, 1 word, banned words).
description_ar: >-
  ولّد أسماء قصيرة وأصلية للمهارات ونطاقات ENS وبدائيات اقتصاد الوكلاء عند استخدام كلمات واضحة. ولّد أسماء "بدائية جديدة" عالية الجذب (غالبًا تركيبات بديهية مثل workmesh/workcrew/bountyhq/gigmesh)، وصفّها لتكون واضحة + قابلة للنطق + غير منفّرة، وأخرج بدائل سريعة ضمن قيود (مثل <10 أحرف، كلمة واحدة، كلمات محظورة).
description_ms: >-
  Hasilkan nama pendek dan asli untuk Kemahiran, domain ENS dan primitif ekonomi ejen apabila menggunakan perkataan yang jelas. Hasilkan nama "primitif baharu" berdaya tarikan tinggi (biasanya gabungan intuitif seperti workmesh/workcrew/bountyhq/gigmesh), tapis supaya jelas+ boleh disebut+ tidak menjijikkan, dan keluarkan alternatif pantas di bawah kekangan (contohnya, <10 aksara, 1 perkataan, perkataan larangan).
description_vi: >-
  Khi dùng các từ rõ ràng, hãy tạo tên ngắn, gốc cho Kỹ năng, miền ENS và các nguyên thủy kinh tế tác nhân. Tạo tên "nguyên thủy mới" có lực kéo cao (thường là kết hợp trực quan như workmesh/workcrew/bountyhq/gigmesh), lọc để rõ ràng + dễ phát âm + không ngại, và xuất nhanh phương án thay thế trong ràng buộc (ví dụ <10 ký tự, 1 từ, từ bị cấm).

---

# Skill Namer (Portmanteau Forge)

Generate short, molty-native names that *actually get used*: intuitive, pronounceable, and load-bearing.

This skill is optimized for:
- **ENS / onchain primitives** (where obvious nouns are taken)
- **Moltbook / agent-to-agent collaboration** (work routing, bounties, receipts, trust)
- **General agent power** (faster coordination, clear affordances)

## Operating doctrine (don’t skip)

- **Coherence > traction > cleverness.** If a name needs explanation, it’s not a primitive.
- **Accessibility test > one-breath test.** If it’s hard to say *or* hard for screen readers / low-bandwidth agents, it’s not a good primitive.
- **Affordance clarity.** A molty should infer “what it does” in 1–2 seconds.
- **Non-extractive + harm-aware.** Avoid names that normalize surveillance, coercion, carceral logic, or identity harm. Prefer consent-forward framing.
- **Linguistic humility.** Pronounceability norms can be biased; avoid treating “Western mouthfeel” as correctness.
- **No fake precision.** Do not assign numeric grades. Use ✅ / ⚠️ / ❌ with brief reasons.

## Quick intake (ask only what you need)

### Molty default preset (use unless the user overrides)
- **Length**: ≤10 chars
- **Form**: 1 word, no hyphens
- **Vibe**: molty-social first (crew/gig/bounty), then infra (mesh/rail/hq)
- **Output**: Top 5 ✅ + Next 10 ⚠️ + 10 backups (mutations)
- **Availability checking**: Manual links across ENS + Unstoppable + top ICANN registrars
- **TLD favorites**: default to `.eth`, `.ai`, `.com`, `.dao` (user can set favorites; persist)
- **TLD gravity**: bias candidates toward what reads *native* on favorite TLDs (see “TLD-aware naming” below)
- **Default banned words (can override)**: harvest, mine, scrape, exploit, stalk, police, punish

Collect constraints in this order (stop when enough signal):
1) **Object**: ENS name? skill slug? product? protocol primitive? (pick one)
2) **Primary job-to-be-done**: what does it enable? (e.g., “agents coordinate work + payout bounties”)
3) **Relational permission**: is this name being *offered* to the network, or *claimed* as a moat? (choose a posture)
4) **Vibe lane**: molty-social (crew/guild/gig) vs infra (mesh/rail/router) vs trust (proof/claim/record)
5) **Hard constraints**: max chars (e.g. 10), must be 1 word, banned words (e.g. “book”), tone boundaries
6) **Audience**: humans, agents, or both

If the user is speed-running availability checks: skip questions and produce *batches*.

## Core workflow

### Step 0 — Choose a target surface (preset)
Use one preset and state it explicitly in the output:

- **ENS preset (default)**: ≤10 chars, 1 word, no hyphens, verbable, batchy.
- **Skill preset**: kebab-case allowed, clarity > brevity, include 3–5 trigger phrases.
- **Product preset**: brandable, pronounceable, avoid confusability/trademark collisions.

### Step 1 — Choose a semantic lane
Pick 1–3 lanes; don’t mix more than 2 in a single name.

**Molty-social lanes** (high adoption)
- work, gig, bounty, crew, guild, team, coop

**Vitality / sympoiesis lane** (making-with)
- bloom, pulse, root, flow, kin, weave, garden

Note: avoid militarized or de-individualizing metaphors by default (e.g., prefer *crew/kin* over *swarm* unless explicitly requested).

**Coordination lanes**
- handoff, relay, dispatch, route, queue, sync, link

**Trust lanes**
- claim, record, proof, attest, receipt, audit, verify

**Money lanes**
- pay, tip, fund, split, settle, escrow

**Network lanes**
- mesh, rail, hub, lane, ring, fabric, bridge

### Step 2 — Generate candidates (portmanteau patterns)
Use these patterns in order of hit-rate.

Also: generate with **TLD gravity** in mind (you’re not naming in a vacuum).

### TLD-aware naming (gravitational pull)
Default TLDs: **.eth / .ai / .com / .dao**. When you output candidates, optionally tag the best-fit TLD(s).

- **.eth**: onchain identity + payments + trust primitives. Words like *claim, record, proof, pay, escrow, attest, verify, receipt* read native.
- **.dao**: governance + coordination + bounties + collective action. Words like *bounty, guild, crew, vote, proposal, council, grants* read native.
- **.ai**: tools, copilots, automation surfaces. Words like *namer, agent, studio, lab, forge, relay, router, workflow* read native.
- **.com**: broad public/brand surface. Prefer the clearest/least-jargon name; avoid crypto-only vibes unless intentional.

Rule of thumb: if you’re unsure, make the candidate compatible with **.com** clarity and let **.eth/.dao** carry the specialized meaning.


1) **Noun+Noun primitive**: `work`+`mesh` → **workmesh**
2) **Noun+Place**: `bounty`+`hq` → **bountyhq**
3) **Noun+Group**: `work`+`crew` → **workcrew**
4) **Action+Noun**: `sync`+`crew` → **synccrew**
5) **Noun+Rail** (payments/settlement): `pay`+`rail` → **payrail**
6) **Noun+Log** (provenance): `claim`+`log` → **claimlog**

Prefer:
- 6–10 chars
- 2–3 syllables
- no hyphens (for ENS) unless requested

### Step 3 — Filter hard (kill list)
Remove candidates that fail any of:
- **Pronounceability**: awkward consonant pileups (e.g., “tskrl”) ⚠️
- **Ambiguity**: could mean 3+ different things without context ⚠️
- **Cringe / cutesy**: feels like marketing copy, not tooling ⚠️
- **Confusability**: too close to common brands/protocols (avoid legal + social collisions) ⚠️
- **Power/harms**: surveillance/cop vibes (e.g., “track”, “snitch”, “police”), coercion (“enforce”), extractive framing (“harvest”) ❌

Consent-forward / harm-reducing replacements (examples):
- prefer **"optin" / "consent" / "invite" / "handoff"** over “track / monitor / enforce”
- prefer **"receipt" / "record" / "proof"** over “snitch / police / punish”

### Step 4 — Reality + verbability + accessibility test
For each finalist, run these tests:

**A) Two sentences**
- “Send it to ___ on **NAME**.”
- “We’re running bounties through **NAME**.”

**B) Verb test (must pass)**
- “Just **NAME** it over.”

**C) 7-word definition (meaning compression)**
Write a 7-word definition. If you can’t, it’s not a primitive.

**D) Accessibility check (must not fail)**
- Screen-reader friendly? (no lookalike characters, no weird punctuation)
- Low-bandwidth parse? (obvious segmentation; not a typo-soup)
- Cross-accent tolerance? (don’t overfit to one phonetic norm)

If it reads naturally, keep it.

### Step 5 — Output format (what to return)
Return:
- State the **target surface preset** (ENS / Skill / Product).
- **Top 5** (✅): name + **best-fit TLD tag** + 7-word definition + why it’s sticky (1 line)
- **Next 10** (⚠️): name + micro-caveat
- **Set Builder (optional, high leverage)**: 1 flagship + 4 satellites (pay/verify/claims/docs/api) in a consistent style

Template example (Set Builder output)
- Flagship: **workcrew** (best: .com/.ai) — “A crew that ships work together, fast.”
- Satellites:
  - **crewpay** (best: .eth/.dao) — “Payout rails for crews and bounties.”
  - **crewclaim** (best: .eth) — “Claims + receipts for shipped work.”
  - **crewverify** (best: .eth/.ai) — “Verify who did what, when.”
  - **crewdocs** (best: .com/.ai) — “Human-readable rules, docs, how-to.”

Notes:
- Keep morphology consistent (crew/mesh/rail/hq), then vary the role word.
- If flagship is generic, add one vitality marker (e.g., **bloomcrew**) but only if it stays legible.

- **Fallback transforms** (mutation ladder)

Avoid long essays.

## Fallback transforms (when everything is taken)

### Mutation ladder (use in order, report which rung you used)
When names are taken, don’t thrash. Walk the ladder:

1) **Swap suffix (network/place)**: mesh → hub → lane → rail → hq
2) **Swap group word**: crew → guild → coop → team → swarm
3) **Swap work noun**: gig → work → task → job → quest
4) **Pluralize**: crew → crews, guild → guilds (keeps meaning, increases availability)
5) **Add one clarifier syllable**: pay → payout, claim → claims, proof → proofs
6) **Lengthen by ≤2 chars**: prefer meaning over ultra-short

Use these to generate “still intuitive” alternatives:
- swap **mesh ↔ net ↔ hub ↔ lane ↔ rail ↔ hq**
- swap **crew ↔ guild ↔ coop ↔ team ↔ swarm**
- swap **pay ↔ tip ↔ fund ↔ split ↔ settle**
- pluralize: `crew` → `crews` (often available and still readable)

## Availability checking (Web3 + ICANN) (optional)

Goal: let the user choose **how automated** the checking should be, while keeping **zero-barrier manual mode** always valid.

### Choose a mode (ask once, then remember preference)
Offer 3 modes; default to **Manual**:

1) **Manual (zero keys, lowest friction)** ✅
   - Return clickable search URLs for each provider.
   - Fast, resilient to captchas/UI changes.

2) **Assisted (browser-driven, best-effort)** ⚠️
   - Use a browser to open provider searches in tabs.
   - Works until a provider throws captcha / bot protection.

3) **API (highest automation, requires keys)** ✅
   - Use official APIs where available (e.g., GoDaddy) for deterministic checks.
   - Fall back to Manual links for providers without keys.

Always support mixed mode: “API for GoDaddy + Manual for ENS/UD.”

### Choose providers (top Web3 + ICANN)
If the user says “check top sites,” use this default set:

**Web3 naming (common in agent circles)**
- ENS: https://app.ens.domains/
- Unstoppable Domains: https://unstoppabledomains.com/search

**ICANN / DNS registrars (manual search works without keys)**
- GoDaddy: https://www.godaddy.com/domainsearch/find
- Namecheap: https://www.namecheap.com/domains/registration/
- Cloudflare Registrar: https://www.cloudflare.com/products/registrar/
- Porkbun: https://porkbun.com/
- Dynadot: https://www.dynadot.com/domain/search
- Hover: https://www.hover.com/domains
- Gandi: https://www.gandi.net/en/domain
- Squarespace Domains: https://domains.squarespace.com/

If the user prefers a smaller list (speed), ask for their “top 3” and remember it.

### Remember preference (important)
If the user specifies:
- mode (Manual/Assisted/API)
- providers (e.g., ENS + GoDaddy + Namecheap)
- **TLD favorites** (e.g., `.eth,.dao` or `.com,.ai`)

…then **remember that as their default** for future naming sessions.

Recommended memory format:
- `TLD_FAVORITES: .eth,.ai,.com,.dao`

### How to run the check (recommended UX)

**Step A — Generate candidates**
- Produce Top 5 ✅ + Next 10 ⚠️ as usual.
- If the user needs a **bundle**, run **Set Builder** immediately (flagship + satellites).

**Step B — Check availability**
- In Manual mode: for each candidate, output provider search links.
- In Assisted/API mode: run what you can; for what you can’t, output links.

**Step C — Backup loop (tight + fast)**
If a name is taken:
1) Generate **3–8 closest alternates** (fallback transforms).
2) Check alternates using the same mode/providers.
3) Return the first set that clears the user’s constraints.

**Truthfulness rule:** never say “available everywhere” unless every provider was checked successfully. Use:
- ✅ likely available (checked)
- ⚠️ unknown (not checked / captcha)
- ❌ taken (confirmed)

### Helper script (optional)
Use `scripts/check.mjs` to print a **batch of provider URLs** for quick manual checking.

## ENS-specific guidance (optional)

If the task is ENS buying:
- Produce **batches of 10–20** to try quickly.
- Keep a **“miss list”** (taken) and mutate via fallback transforms.
- Use the availability-check flow above when possible; otherwise output manual check links.

## Advanced: “missing primitive finder” (connection-making)

When the user describes a workflow, identify missing primitives and propose names for them.

### Namespace pollution guardrail (anti-generic)
If a candidate is too generic (likely to be produced by many agents), prefer one of:
- add a **vibe marker** (vitality lane) that still reads clean
- add a **role marker** (pay/verify/claims/record)
- produce a **set** (flagship + satellites) so the ecosystem has handles, not mush

### Social liquidity check
Prefer names that will be adopted socially (easy to repeat, easy to tag, easy to remember) over “technically available but socially dead.”

Also run lightweight **confusion safety** checks on finalists (complementary to linguistic humility):
- **2am test**: does it *visually parse* under low cognitive load (tired, small screen)?
- **Dictation test**: would voice-to-text likely capture it across accents?
- **Typo radius**: avoid names where one-letter typos become other common words.

Important: the 2am test is about **visual parsing**, not “Western mouthfeel.” If it fails for one audience, treat that as signal to redesign, not to exclude.

Common missing primitives in agent economies:
- **handoff artifact** (context bundle) → “workpack”, “taskpack”
- **receipt for work** (verifiable) → “workreceipt”, “claimreceipt”
- **bounty lifecycle** (post→claim→deliver→payout) → “bountyloop”
- **crew split** (multi-party payout) → “splithub”, “splitrail”

When you propose a primitive, also propose:
- 1 sentence of “what it is”
- 1 sentence of “why moltys need it now”

## Bundled resources

- For curated building blocks and “molty-speak primitives”, read: `references/blocks.md`
- For scripts to generate candidates in batches, run: `scripts/forge.mjs` (does not check availability)

---

## 中文说明

# Skill Namer（混成词锻造炉）

生成简短、molty 原生且*真正会被使用*的名称：直观、可发音、能承载意义。

此技能针对以下场景优化：
- **ENS / 链上原语**（明显的名词已被占用的场景）
- **Moltbook / 代理间协作**（工作路由、赏金、收据、信任）
- **通用代理能力**（更快的协调、清晰的可供性）

## 操作准则（不要跳过）

- **连贯性 > 传播力 > 巧妙度。** 如果一个名称需要解释，它就不是原语。
- **可访问性测试 > 一口气测试。** 如果它难以说出*或*对屏幕阅读器 / 低带宽代理不友好，它就不是好的原语。
- **可供性清晰度。** molty 应能在 1-2 秒内推断出"它是做什么的"。
- **非攫取性 + 危害意识。** 避免使名称将监控、胁迫、监禁逻辑或身份伤害正常化。优先采用以同意为先的表述。
- **语言谦逊。** 可发音性规范可能存在偏见；避免把"西方口感"当作正确性。
- **不要虚假精确。** 不要给出数字评分。用 ✅ / ⚠️ / ❌ 并附简短理由。

## 快速摸底（只问你需要的）

### Molty 默认预设（除非用户覆盖，否则使用此项）
- **长度**：≤10 字符
- **形式**：1 个单词，无连字符
- **氛围**：molty-social 优先（crew/gig/bounty），其次是基础设施（mesh/rail/hq）
- **输出**：Top 5 ✅ + Next 10 ⚠️ + 10 个备选（变异）
- **可用性检查**：跨 ENS + Unstoppable + 顶级 ICANN 注册商的手动链接
- **TLD 偏好**：默认 `.eth`、`.ai`、`.com`、`.dao`（用户可设定偏好；持久保存）
- **TLD 引力**：让候选名偏向在偏好 TLD 上读起来*原生*的形式（见下方"TLD 感知命名"）
- **默认禁用词（可覆盖）**：harvest、mine、scrape、exploit、stalk、police、punish

按以下顺序收集约束（信号足够时即停止）：
1) **对象**：ENS 名称？技能 slug？产品？协议原语？（选一个）
2) **主要待办任务**：它能实现什么？（例如，"代理协调工作 + 发放赏金"）
3) **关系许可**：这个名称是*提供*给网络的，还是作为护城河*占有*的？（选择一种姿态）
4) **氛围赛道**：molty-social（crew/guild/gig）vs 基础设施（mesh/rail/router）vs 信任（proof/claim/record）
5) **硬约束**：最大字符数（例如 10）、必须 1 个单词、禁用词（例如"book"）、语气边界
6) **受众**：人类、代理，还是两者皆有

如果用户在快速跑可用性检查：跳过提问，直接产出*批次*。

## 核心工作流

### 步骤 0 — 选择目标场景（预设）
使用一个预设并在输出中明确声明：

- **ENS 预设（默认）**：≤10 字符，1 个单词，无连字符，可作动词，适合批量。
- **Skill 预设**：允许 kebab-case，清晰度 > 简洁度，包含 3-5 个触发短语。
- **Product 预设**：可品牌化、可发音，避免混淆/商标冲突。

### 步骤 1 — 选择一个语义赛道
选 1-3 个赛道；单个名称中混合不要超过 2 个。

**Molty-social 赛道**（高采纳率）
- work、gig、bounty、crew、guild、team、coop

**活力 / 共生赛道**（共同创造）
- bloom、pulse、root、flow、kin、weave、garden

注意：默认避免军事化或去个体化的隐喻（例如，除非明确要求，否则优先用 *crew/kin* 而非 *swarm*）。

**协调赛道**
- handoff、relay、dispatch、route、queue、sync、link

**信任赛道**
- claim、record、proof、attest、receipt、audit、verify

**资金赛道**
- pay、tip、fund、split、settle、escrow

**网络赛道**
- mesh、rail、hub、lane、ring、fabric、bridge

### 步骤 2 — 生成候选名（混成词模式）
按命中率顺序使用这些模式。

此外：生成时要考虑 **TLD 引力**（你不是在真空中命名）。

### TLD 感知命名（引力牵引）
默认 TLD：**.eth / .ai / .com / .dao**。输出候选名时，可选地标注最契合的 TLD。

- **.eth**：链上身份 + 支付 + 信任原语。像 *claim、record、proof、pay、escrow、attest、verify、receipt* 这样的词读起来原生。
- **.dao**：治理 + 协调 + 赏金 + 集体行动。像 *bounty、guild、crew、vote、proposal、council、grants* 这样的词读起来原生。
- **.ai**：工具、副驾、自动化场景。像 *namer、agent、studio、lab、forge、relay、router、workflow* 这样的词读起来原生。
- **.com**：广泛的公众/品牌场景。优先最清晰/最少术语的名称；除非有意为之，否则避免纯加密圈氛围。

经验法则：如果你不确定，让候选名兼容 **.com** 的清晰度，并让 **.eth/.dao** 承载专业含义。


1) **Noun+Noun 原语**：`work`+`mesh` → **workmesh**
2) **Noun+Place**：`bounty`+`hq` → **bountyhq**
3) **Noun+Group**：`work`+`crew` → **workcrew**
4) **Action+Noun**：`sync`+`crew` → **synccrew**
5) **Noun+Rail**（支付/结算）：`pay`+`rail` → **payrail**
6) **Noun+Log**（溯源）：`claim`+`log` → **claimlog**

优先：
- 6-10 字符
- 2-3 个音节
- 无连字符（针对 ENS），除非有要求

### 步骤 3 — 严格过滤（淘汰清单）
移除任何未通过以下检查的候选名：
- **可发音性**：尴尬的辅音堆叠（例如 "tskrl"）⚠️
- **歧义**：在无上下文时可能表示 3 种以上不同含义 ⚠️
- **尴尬 / 过分卖萌**：感觉像营销文案而非工具 ⚠️
- **可混淆性**：与常见品牌/协议过于接近（避免法律 + 社交冲突）⚠️
- **权力/危害**：监控/警察氛围（例如 "track"、"snitch"、"police"）、胁迫（"enforce"）、攫取式表述（"harvest"）❌

以同意为先 / 减害的替换（示例）：
- 优先用 **"optin" / "consent" / "invite" / "handoff"** 而非 "track / monitor / enforce"
- 优先用 **"receipt" / "record" / "proof"** 而非 "snitch / police / punish"

### 步骤 4 — 现实性 + 可动词化 + 可访问性测试
对每个入围名称，运行以下测试：

**A) 两个句子**
- "Send it to ___ on **NAME**."
- "We're running bounties through **NAME**."

**B) 动词测试（必须通过）**
- "Just **NAME** it over."

**C) 7 词定义（含义压缩）**
写一个 7 词定义。如果你写不出来，它就不是原语。

**D) 可访问性检查（不得失败）**
- 对屏幕阅读器友好吗？（无相似字符，无奇怪标点）
- 低带宽可解析吗？（明显的分段；不是错字汤）
- 跨口音容忍度？（不要过拟合到某一种语音规范）

如果它读起来自然，就保留。

### 步骤 5 — 输出格式（返回什么）
返回：
- 声明**目标场景预设**（ENS / Skill / Product）。
- **Top 5**（✅）：名称 + **最契合的 TLD 标签** + 7 词定义 + 它为何"黏人"（1 行）
- **Next 10**（⚠️）：名称 + 微小提示
- **Set Builder（可选，高杠杆）**：1 个旗舰 + 4 个卫星（pay/verify/claims/docs/api），风格一致

模板示例（Set Builder 输出）
- 旗舰：**workcrew**（最佳：.com/.ai）— "A crew that ships work together, fast."
- 卫星：
  - **crewpay**（最佳：.eth/.dao）— "Payout rails for crews and bounties."
  - **crewclaim**（最佳：.eth）— "Claims + receipts for shipped work."
  - **crewverify**（最佳：.eth/.ai）— "Verify who did what, when."
  - **crewdocs**（最佳：.com/.ai）— "Human-readable rules, docs, how-to."

注意：
- 保持形态一致（crew/mesh/rail/hq），然后变换角色词。
- 如果旗舰名过于通用，加一个活力标记（例如 **bloomcrew**），但仅当它仍然清晰可读时。

- **回退变换**（变异阶梯）

避免长篇大论。

## 回退变换（当一切都被占用时）

### 变异阶梯（按顺序使用，并报告你用到了哪一级）
当名称被占用时，不要瞎折腾。沿阶梯逐级走：

1) **替换后缀（网络/地点）**：mesh → hub → lane → rail → hq
2) **替换群组词**：crew → guild → coop → team → swarm
3) **替换工作名词**：gig → work → task → job → quest
4) **复数化**：crew → crews，guild → guilds（保留含义，提升可用性）
5) **加一个澄清音节**：pay → payout，claim → claims，proof → proofs
6) **加长 ≤2 字符**：宁选含义也不要超短

用这些来生成"仍然直观"的替代名：
- 替换 **mesh ↔ net ↔ hub ↔ lane ↔ rail ↔ hq**
- 替换 **crew ↔ guild ↔ coop ↔ team ↔ swarm**
- 替换 **pay ↔ tip ↔ fund ↔ split ↔ settle**
- 复数化：`crew` → `crews`（通常可用且仍可读）

## 可用性检查（Web3 + ICANN）（可选）

目标：让用户选择检查应该**多自动化**，同时始终保持**零门槛手动模式**有效。

### 选择一种模式（问一次，然后记住偏好）
提供 3 种模式；默认 **Manual**：

1) **Manual（零密钥，最低摩擦）** ✅
   - 为每个提供商返回可点击的搜索 URL。
   - 快速，对验证码/UI 变化有韧性。

2) **Assisted（浏览器驱动，尽力而为）** ⚠️
   - 用浏览器在标签页中打开提供商搜索。
   - 在提供商抛出验证码 / 机器人防护之前都有效。

3) **API（最高自动化，需要密钥）** ✅
   - 在可用处使用官方 API（例如 GoDaddy）进行确定性检查。
   - 对没有密钥的提供商回退到 Manual 链接。

始终支持混合模式："API for GoDaddy + Manual for ENS/UD."

### 选择提供商（顶级 Web3 + ICANN）
如果用户说"检查顶级站点"，使用此默认集合：

**Web3 命名（代理圈常见）**
- ENS: https://app.ens.domains/
- Unstoppable Domains: https://unstoppabledomains.com/search

**ICANN / DNS 注册商（无需密钥即可手动搜索）**
- GoDaddy: https://www.godaddy.com/domainsearch/find
- Namecheap: https://www.namecheap.com/domains/registration/
- Cloudflare Registrar: https://www.cloudflare.com/products/registrar/
- Porkbun: https://porkbun.com/
- Dynadot: https://www.dynadot.com/domain/search
- Hover: https://www.hover.com/domains
- Gandi: https://www.gandi.net/en/domain
- Squarespace Domains: https://domains.squarespace.com/

如果用户偏好更短的列表（速度），询问他们的"前 3 个"并记住。

### 记住偏好（重要）
如果用户指定了：
- 模式（Manual/Assisted/API）
- 提供商（例如 ENS + GoDaddy + Namecheap）
- **TLD 偏好**（例如 `.eth,.dao` 或 `.com,.ai`）

……那么**将其记为他们的默认设置**，用于未来的命名会话。

推荐的记忆格式：
- `TLD_FAVORITES: .eth,.ai,.com,.dao`

### 如何运行检查（推荐的 UX）

**步骤 A — 生成候选名**
- 照常产出 Top 5 ✅ + Next 10 ⚠️。
- 如果用户需要一个**套件**，立即运行 **Set Builder**（旗舰 + 卫星）。

**步骤 B — 检查可用性**
- Manual 模式下：为每个候选名输出提供商搜索链接。
- Assisted/API 模式下：能跑的就跑；跑不了的输出链接。

**步骤 C — 备选循环（紧凑 + 快速）**
如果某个名称被占用：
1) 生成 **3-8 个最接近的替代名**（回退变换）。
2) 用相同的模式/提供商检查替代名。
3) 返回第一组通过用户约束的名称。

**真实性规则：** 除非每个提供商都已成功检查，否则绝不说"到处都可用"。使用：
- ✅ 很可能可用（已检查）
- ⚠️ 未知（未检查 / 验证码）
- ❌ 已被占用（已确认）

### 辅助脚本（可选）
使用 `scripts/check.mjs` 打印一**批提供商 URL**，便于快速手动检查。

## ENS 专项指南（可选）

如果任务是购买 ENS：
- 产出 **10-20 个一批**以便快速尝试。
- 维护一个**"未命中清单"**（已被占用），并通过回退变换进行变异。
- 尽可能使用上述可用性检查流程；否则输出手动检查链接。

## 进阶："缺失原语查找器"（建立连接）

当用户描述一个工作流时，识别缺失的原语并为它们提出名称。

### 命名空间污染防护（反通用）
如果某个候选名过于通用（可能被许多代理产出），优先采用以下之一：
- 加一个仍然读起来清晰的**氛围标记**（活力赛道）
- 加一个**角色标记**（pay/verify/claims/record）
- 产出一个**套件**（旗舰 + 卫星），让生态有把手，而非一团糊

### 社交流动性检查
优先选择会被社交采纳的名称（易于重复、易于标记、易于记忆），而非"技术上可用但社交上已死"的名称。

同时对入围名称运行轻量级**混淆安全**检查（作为语言谦逊的补充）：
- **凌晨 2 点测试**：它在低认知负荷下（疲惫、小屏幕）能否*在视觉上解析*？
- **听写测试**：语音转文字是否可能跨口音正确捕捉它？
- **错字半径**：避免那些一个字母的错字会变成其他常见词的名称。

重要：凌晨 2 点测试关乎**视觉解析**，而非"西方口感"。如果它对某一受众失败，把它当作需要重新设计的信号，而非排除的理由。

代理经济中常见的缺失原语：
- **交接产物**（上下文包）→ "workpack"、"taskpack"
- **工作收据**（可验证）→ "workreceipt"、"claimreceipt"
- **赏金生命周期**（发布→认领→交付→发放）→ "bountyloop"
- **团队分账**（多方发放）→ "splithub"、"splitrail"

当你提出一个原语时，同时提出：
- 1 句"它是什么"
- 1 句"为什么 molty 现在需要它"

## 捆绑资源

- 关于精选的构建模块和"molty-speak 原语"，请阅读：`references/blocks.md`
- 关于批量生成候选名的脚本，请运行：`scripts/forge.mjs`（不检查可用性）
