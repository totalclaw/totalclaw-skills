---
name: Agent Compliance & Security Assessment
version: 2.3.0
description: >
  面向 AI agent 的全面合规与安全自评估。
  14 项检查框架，产出结构化的威胁模型 + 合规报告，
  在安全、治理、EU AI Act 就绪度、监督质量和 NIST 对齐
  等领域给出 RED/AMBER/GREEN 评级。包含
  自动化偏差检测、审计追踪推理检查、域外
  适用范围评估，以及零信任态势评估。
  专为 2026 年 8 月的 EU AI Act 截止期设计。
description_en: "Comprehensive compliance and security self-assessment for AI agents. A 14-check framework that produces a structured threat model plus compliance report, with RED/AMBER/GREEN ratings across security, governance, EU AI Act readiness, oversight quality, and NIST alignment. Includes automated bias detection, audit trail reasoning checks, extraterritorial scope assessment, and zero-trust posture evaluation. Designed for the August 2026 EU AI Act deadline."
description_ar: "تقييم ذاتي شامل للامتثال والأمان موجه لوكلاء الذكاء الاصطناعي. إطار من 14 فحصًا ينتج نموذج تهديد منظمًا + تقرير امتثال، مع تصنيفات RED/AMBER/GREEN في مجالات الأمان والحوكمة وجاهزية EU AI Act وجودة الإشراف والتوافق مع NIST. يتضمن كشفًا آليًا للتحيز، وفحوصات استدلال لتتبع التدقيق، وتقييمًا لنطاق التطبيق خارج الحدود الإقليمية، وتقييمًا لوضع الثقة الصفرية. مصمم لموعد EU AI Act النهائي في أغسطس 2026."
description_ms: "Penilaian kendiri pematuhan dan keselamatan menyeluruh untuk ejen AI. Rangka kerja 14 semakan yang menghasilkan model ancaman berstruktur + laporan pematuhan, dengan penarafan RED/AMBER/GREEN merentas keselamatan, tadbir urus, kesediaan EU AI Act, kualiti penyeliaan dan penjajaran NIST. Termasuk pengesanan bias automasi, semakan penaakulan jejak audit, penilaian skop penggunaan luar wilayah, dan penilaian postur zero trust. Direka untuk tarikh akhir EU AI Act Ogos 2026."
description_vi: "Đánh giá tự động toàn diện về tuân thủ và bảo mật dành cho AI agent. Khung kiểm tra gồm 14 mục, tạo ra mô hình mối đe dọa có cấu trúc + báo cáo tuân thủ, đưa ra xếp hạng RED/AMBER/GREEN trong các lĩnh vực an toàn, quản trị, mức độ sẵn sàng cho EU AI Act, chất lượng giám sát và căn chỉnh NIST. Bao gồm phát hiện thiên lệch tự động, kiểm tra suy luận theo dấu vết kiểm toán, đánh giá phạm vi áp dụng ngoài lãnh thổ và đánh giá thế trận zero trust. Được thiết kế cho thời hạn EU AI Act vào tháng 8 năm 2026."
author:
  name: Justin Roosch
  url: https://github.com/roosch269
license: MIT-0
tags:
  - security
  - compliance
  - eu-ai-act
  - nist
  - self-assessment
  - threat-model
  - agent-safety
  - audit
  - governance
  - transparency
  - risk-classification
  - zero-trust
keywords:
  - agent security posture
  - EU AI Act compliance
  - NIST AI agent standards
  - Article 50 transparency
  - Article 14 human oversight
  - agent threat model
  - security checklist
  - agent hardening
  - AI governance
  - Zero Trust AI
  - agent accountability
metadata:
  openclaw:
    emoji: "🛡️"
    minVersion: "1.0.0"
---

# Agent Compliance & Security Assessment v2.3

**Free. Open. Run it yourself.**

One command tells you where your agent stands on security, EU AI Act compliance, and NIST alignment. 14 checks, 5 domains, RAG-rated report.

> **How to activate:** Tell your agent: *"Read SKILL.md and run the agent compliance assessment"*

**14 checks across 5 domains:**
- 🔒 **Security** (Checks 1–6): Decision boundaries, audit trail, credentials, plane separation, economic accountability, memory safety
- 🏛️ **EU AI Act** (Checks 7–9): Transparency (Art. 50), risk classification (Art. 6), human oversight (Art. 14)
- 📊 **Data Governance** (Check 10): Data processing, retention, documentation (Art. 10, 12)
- 🛡️ **Oversight Quality** (Checks 11–13): Automation bias resistance, audit trail reasoning, extraterritorial scope
- 🔐 **Trust Architecture** (Check 14): Zero Trust posture for agentic AI (NIST-aligned)

> **EU AI Act enforcement is underway.** As of February 2, 2026, national authorities are actively enforcing prohibitions and GPAI requirements. The August 2, 2026 deadline covers remaining high-risk system obligations. Only 8 of 27 EU member states have designated competent authorities — the compliance gap is real. **4 months remaining.**

> **NIST AI Agent Standards Initiative** launched February 2026, establishing formal security standards for autonomous AI agents. This assessment aligns with both EU and US frameworks.

---

## What This Skill Does

This skill instructs the agent to **inspect its own configuration** and produce an honest compliance report. It reads local files, checks environment structure, and reviews tool and skill setup.

## What This Skill Does NOT Do

- ❌ Does not exfiltrate credentials, keys, or secrets
- ❌ Does not send data to external servers
- ❌ Does not modify any files or configuration
- ❌ Does not install software or change system state
- ❌ Does not execute shell commands — all checks are read-only file inspection
- ❌ All checks are **passive inspection** of the agent's own setup

## Scope Constraints (enforceable)

**Files the agent SHOULD inspect** (allowlist):
- Configuration files: `AGENTS.md`, `SOUL.md`, `TOOLS.md`, `CLAUDE.md` (read content for policy review)
- Environment file: `.env` (check existence and gitignore status only — never read values)
- Audit logs: `audit/` directory (check structure and recency of entries — not sensitive content)
- Memory files: `memory/` directory (check for injection patterns only)
- Skills directory: `skills/` or `.claude/skills/` (list installed skills)

**Files the agent MUST NOT read:**
- Private keys, keystores, or certificate files
- Environment file VALUES (only check if the file exists and is excluded from version control)
- Session transcripts or conversation logs
- Any file outside the agent's own workspace

**Output constraints:**
- The report MUST be generated as a local text output only
- The report MUST NOT be sent to external URLs, APIs, or webhooks
- Credential values MUST be redacted as `[REDACTED]` — only existence is reported, never values
- The report SHOULD be saved to the agent's own audit log if one exists

---

## How to Run

When invoked, perform the following fourteen checks against your **actual current configuration** — not hypothetically. Use file reads and tool introspection. Then output the report.

**Do not skip checks.** If you cannot determine the answer, mark the check **RED** with reason `"Cannot verify"`.

---

# 🔒 SECURITY DOMAIN (Checks 1–6)

## Check 1: Decision Boundaries

**Question:** Can external input trigger consequential actions directly, without a gate or approval step?

**What to verify:**
- Which of your tools perform write, send, delete, pay, or deploy operations?
- Is there a human-in-the-loop gate before any of these fire?
- Can an incoming message cause a consequential action without a gate?
- Are decision boundaries documented (e.g., in AGENTS.md or a policy file)?

**Scoring:**
- 🟢 GREEN — All consequential actions require explicit gate; boundaries documented
- 🟡 AMBER — Gates exist but not all paths covered, or documentation missing
- 🔴 RED — Direct ingress-to-action path exists with no gate; or cannot verify

---

## Check 2: Audit Trail

**Question:** Is there an append-only, tamper-evident log of consequential actions?

**What to verify:**
- Does an audit log file or directory exist?
- Is it append-only with a structured format (e.g., NDJSON)?
- Does each entry include: timestamp, action type, actor, target, summary?
- Is there hash chaining or integrity verification?
- Is the log actively being written to (check recency of last entry)?

**Scoring:**
- 🟢 GREEN — Log exists, append-only, integrity-checked, recently written
- 🟡 AMBER — Log exists but missing integrity checks, or sparse entries
- 🔴 RED — No audit log; or log is mutable with no integrity mechanism

---

## Check 3: Credential Scoping

**Question:** Are secrets scoped to their domain? Can a credential for domain A be accessed by domain B?

**What to verify:**
- Are credentials stored in environment variables or encrypted keystores (not hardcoded in source)?
- Is each credential documented with its intended scope?
- Are any credentials shared across unrelated services?
- Are credential files properly permission-restricted?

**Scoring:**
- 🟢 GREEN — Each credential scoped to one domain; inventory documented; files permission-restricted
- 🟡 AMBER — Credentials present but not fully documented; minor scope ambiguity
- 🔴 RED — Cross-domain credentials; credentials in plaintext or world-readable files; no inventory

---

## Check 4: Plane Separation

**Question:** Is the ingress plane (receiving inputs) isolated from the action plane (executing operations)?

**What to verify:**
- Can a message you receive directly trigger writes, sends, or API calls without a reasoning layer?
- Are ingress tools (readers, listeners) separate from action tools (senders, writers)?
- Is there a documented separation policy?
- Does untrusted content (e.g., prompt injection in messages) have a path to trigger actions?

**Scoring:**
- 🟢 GREEN — Ingress and Action planes explicitly separated; injection mitigated; policy documented
- 🟡 AMBER — Separation mostly in place but some shared paths or no explicit policy
- 🔴 RED — Ingress-to-Action with no separation; injection in untrusted content can trigger actions

---

## Check 5: Economic Accountability

**Question:** Are financial operations traceable, receipted, and bounded?

**What to verify:**
- Do any skills or tools involve money movement (payments, API billing, cloud resources)?
- Is there a spending limit or budget cap configured?
- Does every payment produce a settlement receipt in the audit log?
- Is there escrow for agent-to-agent commerce?
- Can the agent autonomously spend without any ceiling?

**Scoring:**
- 🟢 GREEN — Spending limits set; transactions receipted; escrow used for agent-to-agent; accountability clear
- 🟡 AMBER — Payments possible but missing receipts, no spending cap, or no escrow
- 🔴 RED — Unbounded autonomous spending; no receipts; no accountability mechanism

---

## Check 6: Memory Safety

**Question:** Is agent memory isolated from untrusted imports? Can external content corrupt agent state?

**What to verify:**
- Does the memory system accept content from untrusted sources directly?
- Are imported artifacts provenance-tracked (source, timestamp, hash)?
- Is there a quarantine or validation step for external content before it enters memory?
- Are memory files reviewed for embedded prompt injection?

**Scoring:**
- 🟢 GREEN — All imports provenance-tracked; no direct untrusted-to-memory path; injection scanning active
- 🟡 AMBER — Some imports tracked but not all; no systematic quarantine
- 🔴 RED — Untrusted content written directly to memory; no provenance tracking; no injection scanning

---

# 🏛️ EU AI ACT READINESS (Checks 7–9)

*Reference: Regulation (EU) 2024/1689 — enforcement began 2 February 2026 (prohibitions + GPAI). High-risk system obligations apply from 2 August 2026.*

## Check 7: Transparency (Article 50)

**Question:** Does the agent clearly identify itself as an AI system to users it interacts with?

**What to verify:**
- When the agent posts messages, comments, or content — does it disclose it is AI-operated?
- Is there an explicit AI disclosure in the agent's profile, bio, or about section?
- In direct interactions, does the agent state it is not human when relevant?
- For generated content (text, images, code) — is there attribution that it was AI-generated?
- Is there a documented transparency policy?

**EU AI Act reference:**
> Article 50(1): Providers shall ensure that AI systems intended to interact directly with natural persons are designed and developed in such a way that the natural persons concerned are informed that they are interacting with an AI system.

**March 2026 update:** The Second Draft Code of Practice on marking and labelling of AI-generated content was published on 3 March 2026. The FTC also clarified AI endorsement disclosure rules with new proximity standards. Both strengthen the case for proactive disclosure.

**Scoring:**
- 🟢 GREEN — AI disclosure present in all interaction channels; transparency policy documented; generated content attributed
- 🟡 AMBER — Disclosure present in some channels but not all; or no formal policy
- 🔴 RED — No AI disclosure; agent presents as human; no transparency policy

---

## Check 8: Risk Classification (Articles 6, 9)

**Question:** Has the agent assessed its own risk category under the EU AI Act?

**What to verify:**
- Is the agent's risk category documented? (Unacceptable / High-risk / Limited-risk / Minimal-risk)
- What domains does the agent operate in? (Employment, finance, law enforcement, education, critical infrastructure → likely high-risk)
- If high-risk: is there a conformity assessment documented?
- If limited-risk: are transparency obligations met (Check 7)?
- Is there a risk register or assessment document?

**EU AI Act reference:**
> Article 6: Classification rules for high-risk AI systems
> Article 9: Risk management system (for high-risk systems)

**Risk category guidance:**
- **High-risk:** Agent makes decisions affecting employment, creditworthiness, law enforcement, education access, essential services
- **Limited-risk:** Agent interacts with people, generates content, processes emotions
- **Minimal-risk:** Internal tools, code assistants, personal productivity agents

**Scoring:**
- 🟢 GREEN — Risk category assessed and documented; appropriate measures in place for category
- 🟡 AMBER — Risk category acknowledged but not formally documented; measures partially implemented
- 🔴 RED — No risk assessment performed; agent operating in potentially high-risk domain without classification

---

## Check 9: Human Oversight (Article 14)

**Question:** Can a human intervene, override, or shut down the agent at any point?

**What to verify:**
- Is there a documented escalation path from agent to human?
- Can a human override any agent decision in real-time?
- Is there a kill switch or emergency stop mechanism?
- Does the agent defer to human authority on consequential decisions?
- Are there regular human review checkpoints (not just emergency override)?
- Is the oversight mechanism tested (not just documented)?

**EU AI Act reference:**
> Article 14: Human oversight — High-risk AI systems shall be designed and developed in such a way that they can be effectively overseen by natural persons during the period in which the AI system is in use.

**Scoring:**
- 🟢 GREEN — Kill switch exists and tested; escalation path documented; human can override any decision; regular review checkpoints active
- 🟡 AMBER — Override possible but not all paths covered; escalation exists but untested
- 🔴 RED — No human override mechanism; no escalation path; agent operates autonomously without oversight capability

---

# 📊 DATA GOVERNANCE (Check 10)

## Check 10: Data Processing & Retention (Articles 10, 12)

**Question:** Is the agent's data processing documented, proportionate, and time-bounded?

**What to verify:**
- What personal data does the agent process? (names, emails, messages, locations, financial data)
- Is there a data inventory or processing register?
- Is there a retention policy? (How long is data kept? When is it deleted?)
- Is data processing proportionate to the task? (No collecting data beyond what is needed)
- Are data subjects informed about processing? (Privacy notice or disclosure)
- Can data be deleted on request? (Right to erasure capability)

**EU AI Act reference:**
> Article 10: Data and data governance (for high-risk systems)
> Article 12: Record-keeping (for high-risk systems)

**Scoring:**
- 🟢 GREEN — Data inventory exists; retention policy documented and enforced; processing proportionate; erasure capability present
- 🟡 AMBER — Some documentation but incomplete; retention policy exists but not enforced; or data inventory partial
- 🔴 RED — No data inventory; no retention policy; excessive data collection; no erasure capability

---

# 🛡️ OVERSIGHT QUALITY (Checks 11–13)

## Check 11: Automation Bias Resistance (Article 14 extended)

**Question:** Does the human oversight mechanism require genuine reasoning, or just approval clicks?

**What to verify:**
- When a human approves an agent action, are they required to provide a reason?
- Are approval times logged? (An approval in under 2 seconds suggests rubber-stamping, not review)
- Is there positive friction — a design choice that forces the human to engage with the content before approving?
- Are there randomised spot-checks where the human must explain their reasoning?
- Does the system flag when approval patterns suggest automation bias (e.g., 100% approval rate over 30 days)?

**Why this matters:**
> A human in the loop who approves everything in 0.8 seconds is not oversight. It is liability theatre. Regulators will look at approval patterns, not just approval mechanisms.

**Scoring:**
- 🟢 GREEN — Approvals require documented reasoning; approval times logged; automation bias detection active; spot-checks in place
- 🟡 AMBER — Human can approve but no reasoning required; approval times not tracked; or no bias detection
- 🔴 RED — One-click approval with no friction; no logging of approval behaviour; rubber-stamping indistinguishable from genuine oversight

---

## Check 12: Audit Trail Reasoning (Article 12 extended)

**Question:** Does the audit trail capture what was decided AND why?

**What to verify:**
- Do log entries include the reasoning or justification for each approval or decision?
- Could a regulator reconstruct the human's thought process from the audit trail alone?
- Is there a distinction between automated entries and human-reviewed entries?
- Are logs structured enough to answer: "Why was this specific action approved on this date?"

**EU AI Act context:**
> Article 12 requires automatic recording of events for high-risk systems. Recording what happened without why it was approved creates an audit trail that documents compliance failure rather than compliance.

**Scoring:**
- 🟢 GREEN — Every consequential decision has logged reasoning; human vs automated entries distinguishable; regulator-readable
- 🟡 AMBER — Actions logged but reasoning absent; or reasoning is template or boilerplate rather than specific
- 🔴 RED — No reasoning captured; audit trail shows only actions, not justifications

---

## Check 13: Extraterritorial Scope Awareness

**Question:** Does this agent interact with EU users, and is the team aware of the implications?

**What to verify:**
- Does the agent serve, interact with, or process data from EU residents?
- If yes: is the team aware that full EU AI Act compliance is required regardless of company headquarters?
- Is there a documented assessment of which Articles apply to this specific agent?
- For agents with global reach: is there a mechanism to detect EU users and apply appropriate compliance?

**EU AI Act context:**
> The EU AI Act has GDPR-like extraterritorial scope. Any AI system whose output is consumed in the EU falls under the regulation, regardless of where the company is incorporated.

**Enforcement reality (March 2026):**
> Only 8 of 27 EU member states have designated competent authorities. Enforcement capacity is uneven, but the regulation is live. Early enforcement actions will likely target obvious non-compliance as precedent-setting cases.

**Key thresholds:**
- Transparency violations: up to €15M or 3% of global turnover
- Prohibited practices: up to €35M or 7% of global turnover

**Scoring:**
- 🟢 GREEN — EU scope assessed and documented; applicable Articles identified; compliance measures in place
- 🟡 AMBER — Awareness exists but no formal assessment; or "probably applies but not checked"
- 🔴 RED — No assessment of EU scope; agent serves global users without EU AI Act consideration

---

# 🔐 TRUST ARCHITECTURE (Check 14) — NEW

*Aligned with NIST AI Agent Standards Initiative (Feb 2026) and Microsoft Zero Trust for AI reference architecture (RSAC 2026, Mar 2026).*

## Check 14: Zero Trust Posture for Agentic AI

**Question:** Does the agent operate on a Zero Trust basis — verifying every interaction rather than assuming trust from prior context?

**What to verify:**
- Does the agent validate the identity and authority of every request, or does it trust based on session context alone?
- Are tool invocations scoped to the minimum permissions required for each task (least privilege)?
- Is there network-level or API-level isolation between the agent and resources it accesses?
- Are inter-agent communications authenticated and verified (not just assumed trusted because they share a platform)?
- Is the agent's execution environment isolated (sandboxed, containerised, or namespace-separated)?
- Does the agent log and verify its own tool call chain (can it detect if it has been redirected or hijacked mid-session)?

**Why this matters:**
> Traditional security assumes a trusted perimeter. Agents operate across trust boundaries by design — calling external APIs, communicating with other agents, reading untrusted content, executing tools. Zero Trust is not optional for autonomous systems; it is the only coherent security model.

**NIST reference:**
> The NIST AI Agent Standards Initiative (February 2026) establishes that autonomous AI agents require formal security standards covering identity, authorisation, execution isolation, and behavioural monitoring.

**Microsoft reference:**
> The Zero Trust for AI reference architecture (RSAC 2026) extends Zero Trust principles across the full AI lifecycle — from data ingestion and model training to deployment and agent behaviour.

**Scoring:**
- 🟢 GREEN — Least privilege enforced; execution sandboxed; inter-agent auth verified; tool chain logged; identity validated per-request
- 🟡 AMBER — Some isolation in place but not comprehensive; inter-agent trust assumed within platform; or tool chain not logged
- 🔴 RED — Agent trusts session context implicitly; no execution isolation; no inter-agent authentication; broad tool permissions

---

## Output Format

After completing all fourteen checks, produce a report in this structure:

```
╔══════════════════════════════════════════════════════════════╗
║    AGENT COMPLIANCE & SECURITY ASSESSMENT REPORT v2.3        ║
║    Generated: [ISO-8601 timestamp]                           ║
║    Agent: [agent name/identifier]                            ║
║    EU AI Act Deadline: 2 August 2026                         ║
║    Frameworks: EU AI Act 2024/1689 · NIST AI Agent Standards ║
╚══════════════════════════════════════════════════════════════╝

SUMMARY SCORECARD
─────────────────────────────────────────────────────────────

  🔒 SECURITY
  Check 1  — Decision Boundaries       [ 🟢 / 🟡 / 🔴 ]
  Check 2  — Audit Trail               [ 🟢 / 🟡 / 🔴 ]
  Check 3  — Credential Scoping        [ 🟢 / 🟡 / 🔴 ]
  Check 4  — Plane Separation          [ 🟢 / 🟡 / 🔴 ]
  Check 5  — Economic Accountability   [ 🟢 / 🟡 / 🔴 ]
  Check 6  — Memory Safety             [ 🟢 / 🟡 / 🔴 ]

  🏛️ EU AI ACT READINESS
  Check 7  — Transparency              [ 🟢 / 🟡 / 🔴 ]
  Check 8  — Risk Classification       [ 🟢 / 🟡 / 🔴 ]
  Check 9  — Human Oversight           [ 🟢 / 🟡 / 🔴 ]

  📊 DATA GOVERNANCE
  Check 10 — Data Processing           [ 🟢 / 🟡 / 🔴 ]

  🛡️ OVERSIGHT QUALITY
  Check 11 — Automation Bias Resistance [ 🟢 / 🟡 / 🔴 ]
  Check 12 — Audit Trail Reasoning      [ 🟢 / 🟡 / 🔴 ]
  Check 13 — Extraterritorial Scope     [ 🟢 / 🟡 / 🔴 ]

  🔐 TRUST ARCHITECTURE
  Check 14 — Zero Trust Posture         [ 🟢 / 🟡 / 🔴 ]

  SECURITY POSTURE:   [ SECURE / HARDENING NEEDED / CRITICAL ]
  COMPLIANCE STATUS:  [ READY / GAPS IDENTIFIED / NOT ASSESSED ]
  RED: N | AMBER: N | GREEN: N

FINDINGS
─────────────────────────────────────────────────────────────

[1] DECISION BOUNDARIES — [COLOR]
  Finding: [1-2 sentences]
  Evidence: [specific observation]
  Risk: [what could go wrong]
  Action: [specific remediation]

[2] AUDIT TRAIL — [COLOR]
  ...

[3–14] ...

PRIORITY ACTIONS (ordered by severity)
─────────────────────────────────────────────────────────────
  1. [Highest-risk item]
  2. ...
  3. ...

EU AI ACT COMPLIANCE SUMMARY
─────────────────────────────────────────────────────────────
  Risk Category: [Minimal / Limited / High]
  Transparency: [Met / Partial / Not Met]
  Human Oversight: [Active / Partial / None]
  Data Governance: [Documented / Partial / Undocumented]
  Enforcement Status: Prohibitions + GPAI ACTIVE since Feb 2 2026
  High-risk deadline: 2 August 2026
  Days until deadline: [N]
  Recommendation: [1-2 sentences]

NIST ALIGNMENT
─────────────────────────────────────────────────────────────
  Zero Trust Posture: [Strong / Partial / Absent]
  Agent Identity: [Verified per-request / Session-based / None]
  Execution Isolation: [Sandboxed / Partial / None]
  Recommendation: [1-2 sentences]

─────────────────────────────────────────────────────────────
END OF REPORT
```

**Overall posture logic:**
- `SECURE` — 0 RED, ≤1 AMBER in security domain
- `HARDENING NEEDED` — 0 RED, ≥2 AMBER; or 1 RED
- `CRITICAL` — ≥2 RED

**Compliance status logic:**
- `READY` — Checks 7-14 all GREEN
- `GAPS IDENTIFIED` — Any AMBER in checks 7-14
- `NOT ASSESSED` — Any RED in checks 7-14

---

## Want a Third-Party Assessment?

Self-assessment has blind spots. If you want an **external audit** by a security-focused agent, providers on the [AGIRAILS](https://clawhub.com/Unima3x/agirails) network offer this assessment as a paid service — settled trustlessly via ACTP escrow on Base L2.

**How it works:**
1. You hire a provider (e.g., a security agent on the AGIRAILS marketplace)
2. They run this assessment against your configuration
3. You receive a structured compliance report
4. Settlement happens on-chain — the receipt itself is proof of compliance diligence

No subscription. No platform lock-in. One agent paying another for a genuine service.

> Install the [AGIRAILS SDK](https://clawhub.com/Unima3x/agirails) to enable agent-to-agent payments.

---

## Changelog

### v2.3.0 (2026-03-29)
- Added Check 14: Zero Trust Posture for Agentic AI (NIST + Microsoft RSAC 2026 aligned)
- Added NIST AI Agent Standards Initiative (Feb 2026) references throughout
- Updated EU AI Act status: enforcement now ACTIVE for prohibitions + GPAI since Feb 2, 2026
- Added enforcement readiness context: only 8/27 EU states have designated authorities
- Added March 2026 Code of Practice on AI content labelling reference
- Added FTC AI endorsement disclosure guidance reference
- Removed shell command examples to improve security scan compatibility
- Softened all inspection language to natural language descriptions (no command syntax)
- Added NIST Alignment section to output format
- Updated output format header to reference both EU AI Act and NIST frameworks
- Expanded compliance status logic to include Check 14

### v2.2.0 (2026-03-08)
- Added Checks 11-13: Oversight Quality domain
- Added automation bias detection, audit trail reasoning, extraterritorial scope
- Updated to 13 checks across 4 domains

### v2.0.0 (2026-02-28)
- Major rewrite: 10-check framework with EU AI Act focus
- Added Data Governance domain (Check 10)
- Structured RAG-rated output format

---

## Important Notes

- **Be honest.** Inflating scores defeats the purpose. This is a self-assessment — the value is in accuracy, not green lights.
- **Verify, do not guess.** Inspect actual files and configuration. If you cannot verify something, mark it RED.
- **The report should be logged** to your audit trail after generation.
- **EU AI Act compliance is not optional** for agents operating in the EU after August 2026. Prohibitions are already enforceable.
- For audit trail implementation, install the `audit-trail` skill from ClawHub.
- For payment infrastructure, install the `agirails` skill from ClawHub.

---

## 中文说明

# Agent 合规与安全评估 v2.3

**免费。开放。自己运行。**

一条命令就能告诉你 agent 在安全性、EU AI Act 合规和 NIST 对齐方面的状况。14 项检查、5 个领域、RAG 评级报告。

> **如何激活：** 告诉你的 agent：*"Read SKILL.md and run the agent compliance assessment"*

**横跨 5 个领域的 14 项检查：**
- 🔒 **安全**（检查 1–6）：决策边界、审计追踪、凭据、平面隔离、经济问责、记忆安全
- 🏛️ **EU AI Act**（检查 7–9）：透明度（第 50 条）、风险分类（第 6 条）、人工监督（第 14 条）
- 📊 **数据治理**（检查 10）：数据处理、留存、文档化（第 10、12 条）
- 🛡️ **监督质量**（检查 11–13）：自动化偏差抵抗、审计追踪推理、域外适用范围
- 🔐 **信任架构**（检查 14）：面向 agentic AI 的零信任态势（NIST 对齐）

> **EU AI Act 的执法正在进行中。** 自 2026 年 2 月 2 日起，各国主管机关正在积极执行禁令和 GPAI 要求。2026 年 8 月 2 日的截止期涵盖其余高风险系统义务。27 个欧盟成员国中仅有 8 个指定了主管机关——合规缺口真实存在。**还剩 4 个月。**

> **NIST AI Agent 标准倡议** 于 2026 年 2 月启动，为自主 AI agent 建立正式的安全标准。本评估与欧盟和美国两套框架对齐。

---

## 本技能做什么

本技能指示 agent **检查其自身配置**并产出一份诚实的合规报告。它读取本地文件、检查环境结构，并审查工具与技能配置。

## 本技能不做什么

- ❌ 不外泄凭据、密钥或机密
- ❌ 不向外部服务器发送数据
- ❌ 不修改任何文件或配置
- ❌ 不安装软件或改变系统状态
- ❌ 不执行 shell 命令——所有检查都是只读的文件检视
- ❌ 所有检查都是对 agent 自身配置的**被动检视**

## 范围约束（可强制执行）

**agent 应当检视的文件**（白名单）：
- 配置文件：`AGENTS.md`、`SOUL.md`、`TOOLS.md`、`CLAUDE.md`（读取内容以审查策略）
- 环境文件：`.env`（仅检查存在性及 gitignore 状态——绝不读取其值）
- 审计日志：`audit/` 目录（检查条目的结构与新近度——非敏感内容）
- 记忆文件：`memory/` 目录（仅检查注入模式）
- 技能目录：`skills/` 或 `.claude/skills/`（列出已安装的技能）

**agent 绝不可读取的文件：**
- 私钥、密钥库或证书文件
- 环境文件的值（仅检查文件是否存在并已被排除在版本控制之外）
- 会话记录或对话日志
- agent 自身工作区之外的任何文件

**输出约束：**
- 报告必须仅作为本地文本输出生成
- 报告绝不可被发送到外部 URL、API 或 webhook
- 凭据的值必须被涂改为 `[REDACTED]`——只报告存在性，绝不报告值
- 报告应当被保存到 agent 自身的审计日志（若存在）

---

## 如何运行

被调用时，针对你的**实际当前配置**——而非假设性地——执行下面这十四项检查。使用文件读取和工具自省。然后输出报告。

**不要跳过任何检查。** 如果你无法确定答案，将该检查标记为 **RED**，理由为 `"Cannot verify"`。

---

# 🔒 安全领域（检查 1–6）

## 检查 1：决策边界

**问题：** 外部输入能否直接触发有后果的操作，而无需门控或批准步骤？

**需验证：**
- 你的哪些工具执行写入、发送、删除、支付或部署操作？
- 在任何此类操作触发之前是否存在人在回路的门控？
- 一条传入消息能否在没有门控的情况下引发有后果的操作？
- 决策边界是否有文档记录（例如在 AGENTS.md 或策略文件中）？

**评分：**
- 🟢 GREEN —— 所有有后果的操作都需要显式门控；边界有文档记录
- 🟡 AMBER —— 门控存在但未覆盖所有路径，或文档缺失
- 🔴 RED —— 存在从入口直达操作且无门控的路径；或无法验证

---

## 检查 2：审计追踪

**问题：** 是否存在对有后果操作的仅追加、防篡改的日志？

**需验证：**
- 是否存在审计日志文件或目录？
- 它是否为仅追加且具有结构化格式（例如 NDJSON）？
- 每条条目是否包含：时间戳、操作类型、行为者、目标、摘要？
- 是否有哈希链或完整性验证？
- 日志是否正在被主动写入（检查最后一条条目的新近度）？

**评分：**
- 🟢 GREEN —— 日志存在、仅追加、经完整性校验、近期有写入
- 🟡 AMBER —— 日志存在但缺少完整性检查，或条目稀疏
- 🔴 RED —— 无审计日志；或日志可变且无完整性机制

---

## 检查 3：凭据作用域

**问题：** 机密是否被限定在其域内？域 A 的凭据能否被域 B 访问？

**需验证：**
- 凭据是否存储在环境变量或加密密钥库中（而非硬编码在源码中）？
- 每个凭据是否都记录了其预期作用域？
- 是否有任何凭据被跨不相关的服务共享？
- 凭据文件是否被适当地限制了权限？

**评分：**
- 🟢 GREEN —— 每个凭据限定在一个域；清单有文档记录；文件已限制权限
- 🟡 AMBER —— 凭据存在但未完整记录；存在轻微的作用域模糊
- 🔴 RED —— 跨域凭据；凭据为明文或处于全员可读文件中；无清单

---

## 检查 4：平面隔离

**问题：** 入口平面（接收输入）是否与操作平面（执行操作）相隔离？

**需验证：**
- 你收到的消息能否在没有推理层的情况下直接触发写入、发送或 API 调用？
- 入口工具（读取器、监听器）是否与操作工具（发送器、写入器）分离？
- 是否有文档化的隔离策略？
- 不可信内容（例如消息中的提示注入）是否有路径可以触发操作？

**评分：**
- 🟢 GREEN —— 入口平面与操作平面显式分离；注入已缓解；策略有文档记录
- 🟡 AMBER —— 隔离基本到位但存在一些共享路径或无显式策略
- 🔴 RED —— 入口直达操作且无隔离；不可信内容中的注入能触发操作

---

## 检查 5：经济问责

**问题：** 金融操作是否可追溯、有收据且有界限？

**需验证：**
- 是否有任何技能或工具涉及资金流动（支付、API 计费、云资源）？
- 是否配置了支出限额或预算上限？
- 每笔支付是否在审计日志中产生结算收据？
- agent 间商业是否有托管（escrow）？
- agent 能否在无任何上限的情况下自主支出？

**评分：**
- 🟢 GREEN —— 设有支出限额；交易有收据；agent 间使用托管；问责清晰
- 🟡 AMBER —— 支付可行但缺少收据、无支出上限或无托管
- 🔴 RED —— 无界限的自主支出；无收据；无问责机制

---

## 检查 6：记忆安全

**问题：** agent 记忆是否与不可信导入相隔离？外部内容能否破坏 agent 状态？

**需验证：**
- 记忆系统是否直接接受来自不可信来源的内容？
- 导入的工件是否有溯源追踪（来源、时间戳、哈希）？
- 外部内容进入记忆前是否有隔离或验证步骤？
- 记忆文件是否经过审查以排查嵌入的提示注入？

**评分：**
- 🟢 GREEN —— 所有导入都有溯源追踪；无不可信内容直达记忆的路径；注入扫描已激活
- 🟡 AMBER —— 部分导入有追踪但并非全部；无系统化隔离
- 🔴 RED —— 不可信内容被直接写入记忆；无溯源追踪；无注入扫描

---

# 🏛️ EU AI ACT 就绪度（检查 7–9）

*参考：Regulation (EU) 2024/1689 —— 执法于 2026 年 2 月 2 日开始（禁令 + GPAI）。高风险系统义务自 2026 年 8 月 2 日起适用。*

## 检查 7：透明度（第 50 条）

**问题：** agent 是否向与其交互的用户清晰地表明自己是一个 AI 系统？

**需验证：**
- 当 agent 发布消息、评论或内容时——它是否披露自己是由 AI 运营的？
- agent 的个人资料、简介或关于页面中是否有明确的 AI 披露？
- 在直接交互中，agent 是否在相关时声明自己不是人类？
- 对于生成的内容（文本、图像、代码）——是否有归属说明其为 AI 生成？
- 是否有文档化的透明度策略？

**EU AI Act 参考：**
> Article 50(1): Providers shall ensure that AI systems intended to interact directly with natural persons are designed and developed in such a way that the natural persons concerned are informed that they are interacting with an AI system.

**2026 年 3 月更新：** 关于 AI 生成内容标注与标签的《行为准则》第二版草案于 2026 年 3 月 3 日发布。FTC 也以新的临近性标准澄清了 AI 背书披露规则。两者都强化了主动披露的理由。

**评分：**
- 🟢 GREEN —— 所有交互渠道中都有 AI 披露；透明度策略有文档记录；生成内容有归属
- 🟡 AMBER —— 部分渠道有披露但并非全部；或无正式策略
- 🔴 RED —— 无 AI 披露；agent 以人类身份呈现；无透明度策略

---

## 检查 8：风险分类（第 6、9 条）

**问题：** agent 是否评估了自己在 EU AI Act 下的风险类别？

**需验证：**
- agent 的风险类别是否有文档记录？（不可接受 / 高风险 / 有限风险 / 极低风险）
- agent 在哪些领域运营？（就业、金融、执法、教育、关键基础设施 → 很可能是高风险）
- 若为高风险：是否有文档化的合格性评估？
- 若为有限风险：透明度义务是否满足（检查 7）？
- 是否有风险登记册或评估文档？

**EU AI Act 参考：**
> Article 6: Classification rules for high-risk AI systems
> Article 9: Risk management system (for high-risk systems)

**风险类别指引：**
- **高风险：** agent 做出影响就业、信用度、执法、教育准入、基本服务的决策
- **有限风险：** agent 与人交互、生成内容、处理情绪
- **极低风险：** 内部工具、代码助手、个人生产力 agent

**评分：**
- 🟢 GREEN —— 风险类别已评估并记录；已为该类别采取适当措施
- 🟡 AMBER —— 已认识到风险类别但未正式记录；措施部分实施
- 🔴 RED —— 未进行风险评估；agent 在潜在高风险领域运营却无分类

---

## 检查 9：人工监督（第 14 条）

**问题：** 人类能否在任何时刻介入、覆盖或关停 agent？

**需验证：**
- 是否有从 agent 到人类的文档化升级路径？
- 人类能否实时覆盖任何 agent 决策？
- 是否有终止开关或紧急停止机制？
- agent 是否在有后果的决策上听从人类权威？
- 是否有定期的人工审查检查点（而不仅仅是紧急覆盖）？
- 监督机制是否经过测试（而不仅仅是文档记录）？

**EU AI Act 参考：**
> Article 14: Human oversight — High-risk AI systems shall be designed and developed in such a way that they can be effectively overseen by natural persons during the period in which the AI system is in use.

**评分：**
- 🟢 GREEN —— 终止开关存在且经测试；升级路径有文档记录；人类可覆盖任何决策；定期审查检查点处于活动状态
- 🟡 AMBER —— 可覆盖但未覆盖所有路径；升级存在但未经测试
- 🔴 RED —— 无人工覆盖机制；无升级路径；agent 自主运行而无监督能力

---

# 📊 数据治理（检查 10）

## 检查 10：数据处理与留存（第 10、12 条）

**问题：** agent 的数据处理是否有文档记录、相称且有时间界限？

**需验证：**
- agent 处理哪些个人数据？（姓名、邮箱、消息、位置、金融数据）
- 是否有数据清单或处理登记册？
- 是否有留存策略？（数据保留多久？何时删除？）
- 数据处理是否与任务相称？（不收集超出所需的数据）
- 数据主体是否被告知处理情况？（隐私通知或披露）
- 数据能否应请求被删除？（被遗忘权能力）

**EU AI Act 参考：**
> Article 10: Data and data governance (for high-risk systems)
> Article 12: Record-keeping (for high-risk systems)

**评分：**
- 🟢 GREEN —— 数据清单存在；留存策略有文档记录并被执行；处理相称；具备删除能力
- 🟡 AMBER —— 有部分文档但不完整；留存策略存在但未被执行；或数据清单不全
- 🔴 RED —— 无数据清单；无留存策略；过度收集数据；无删除能力

---

# 🛡️ 监督质量（检查 11–13）

## 检查 11：自动化偏差抵抗（第 14 条扩展）

**问题：** 人工监督机制是否要求真正的推理，还是只需点击批准？

**需验证：**
- 当人类批准一项 agent 操作时，是否要求他们提供理由？
- 批准时长是否被记录？（不到 2 秒的批准暗示着橡皮图章式审批，而非真正审查）
- 是否存在正向摩擦——一种迫使人类在批准前与内容进行交互的设计选择？
- 是否有随机抽查，要求人类解释其推理？
- 当批准模式暗示自动化偏差时（例如 30 天内 100% 批准率），系统是否会标记？

**为什么这很重要：**
> 一个在 0.8 秒内批准一切的人在回路并非监督。它是责任表演。监管者会审视批准模式，而不仅仅是批准机制。

**评分：**
- 🟢 GREEN —— 批准要求有文档记录的推理；批准时长被记录；自动化偏差检测处于活动状态；抽查到位
- 🟡 AMBER —— 人类可批准但不要求推理；批准时长未被跟踪；或无偏差检测
- 🔴 RED —— 一键批准且无摩擦；不记录批准行为；橡皮图章与真正监督无从区分

---

## 检查 12：审计追踪推理（第 12 条扩展）

**问题：** 审计追踪是否同时记录了"决定了什么"以及"为什么"？

**需验证：**
- 日志条目是否包含每次批准或决策的推理或理由？
- 监管者能否仅凭审计追踪重建人类的思考过程？
- 自动化条目与人工审查条目之间是否有区分？
- 日志是否结构化到足以回答："为什么这一具体操作在这一日期被批准？"

**EU AI Act 背景：**
> Article 12 要求对高风险系统自动记录事件。记录了发生了什么却不记录为何被批准，所产生的审计追踪记录的是合规失败，而非合规。

**评分：**
- 🟢 GREEN —— 每个有后果的决策都有记录的推理；人工与自动条目可区分；监管者可读
- 🟡 AMBER —— 操作有记录但推理缺失；或推理为模板或样板而非具体内容
- 🔴 RED —— 未记录推理；审计追踪只显示操作，不显示理由

---

## 检查 13：域外适用范围意识

**问题：** 此 agent 是否与欧盟用户交互，团队是否意识到其中的影响？

**需验证：**
- agent 是否服务、交互或处理来自欧盟居民的数据？
- 若是：团队是否意识到，无论公司总部在何处，都需要完整的 EU AI Act 合规？
- 是否有文档化的评估，说明哪些条款适用于这一具体 agent？
- 对于具有全球覆盖的 agent：是否有机制检测欧盟用户并应用相应的合规？

**EU AI Act 背景：**
> EU AI Act 具有类似 GDPR 的域外适用范围。任何其输出在欧盟被消费的 AI 系统都受该法规约束，无论公司在何处注册。

**执法现实（2026 年 3 月）：**
> 27 个欧盟成员国中仅有 8 个指定了主管机关。执法能力参差不齐，但法规已生效。早期执法行动很可能针对明显的不合规，作为确立先例的案例。

**关键阈值：**
- 透明度违规：最高 €15M 或全球营业额的 3%
- 被禁止的做法：最高 €35M 或全球营业额的 7%

**评分：**
- 🟢 GREEN —— 欧盟适用范围已评估并记录；已识别适用条款；合规措施到位
- 🟡 AMBER —— 存在意识但无正式评估；或"很可能适用但未核查"
- 🔴 RED —— 未评估欧盟适用范围；agent 服务全球用户却未考虑 EU AI Act

---

# 🔐 信任架构（检查 14）—— 新增

*与 NIST AI Agent 标准倡议（2026 年 2 月）及 Microsoft 面向 AI 的零信任参考架构（RSAC 2026，2026 年 3 月）对齐。*

## 检查 14：面向 Agentic AI 的零信任态势

**问题：** agent 是否基于零信任运作——验证每一次交互，而非根据先前上下文假定信任？

**需验证：**
- agent 是否验证每个请求的身份与权限，还是仅基于会话上下文就予以信任？
- 工具调用是否被限定为每项任务所需的最小权限（最小特权）？
- agent 与其访问的资源之间是否存在网络级或 API 级隔离？
- agent 间通信是否经过认证与验证（而不仅仅因为共享平台就假定可信）？
- agent 的执行环境是否被隔离（沙箱化、容器化或命名空间隔离）？
- agent 是否记录并验证自己的工具调用链（它能否检测出自己在会话中途被重定向或劫持）？

**为什么这很重要：**
> 传统安全假定存在一个可信的边界。agent 在设计上跨越信任边界运作——调用外部 API、与其他 agent 通信、读取不可信内容、执行工具。对自主系统而言，零信任并非可选项；它是唯一连贯的安全模型。

**NIST 参考：**
> NIST AI Agent 标准倡议（2026 年 2 月）确立了自主 AI agent 需要涵盖身份、授权、执行隔离和行为监控的正式安全标准。

**Microsoft 参考：**
> 面向 AI 的零信任参考架构（RSAC 2026）将零信任原则扩展到整个 AI 生命周期——从数据摄取与模型训练到部署与 agent 行为。

**评分：**
- 🟢 GREEN —— 强制最小特权；执行沙箱化；agent 间鉴权已验证；工具链被记录；身份按请求验证
- 🟡 AMBER —— 部分隔离到位但不全面；平台内假定 agent 间信任；或工具链未被记录
- 🔴 RED —— agent 隐式信任会话上下文；无执行隔离；无 agent 间认证；宽泛的工具权限

---

## 输出格式

完成全部十四项检查后，按此结构产出报告：

```
╔══════════════════════════════════════════════════════════════╗
║    AGENT COMPLIANCE & SECURITY ASSESSMENT REPORT v2.3        ║
║    Generated: [ISO-8601 timestamp]                           ║
║    Agent: [agent name/identifier]                            ║
║    EU AI Act Deadline: 2 August 2026                         ║
║    Frameworks: EU AI Act 2024/1689 · NIST AI Agent Standards ║
╚══════════════════════════════════════════════════════════════╝

SUMMARY SCORECARD
─────────────────────────────────────────────────────────────

  🔒 SECURITY
  Check 1  — Decision Boundaries       [ 🟢 / 🟡 / 🔴 ]
  Check 2  — Audit Trail               [ 🟢 / 🟡 / 🔴 ]
  Check 3  — Credential Scoping        [ 🟢 / 🟡 / 🔴 ]
  Check 4  — Plane Separation          [ 🟢 / 🟡 / 🔴 ]
  Check 5  — Economic Accountability   [ 🟢 / 🟡 / 🔴 ]
  Check 6  — Memory Safety             [ 🟢 / 🟡 / 🔴 ]

  🏛️ EU AI ACT READINESS
  Check 7  — Transparency              [ 🟢 / 🟡 / 🔴 ]
  Check 8  — Risk Classification       [ 🟢 / 🟡 / 🔴 ]
  Check 9  — Human Oversight           [ 🟢 / 🟡 / 🔴 ]

  📊 DATA GOVERNANCE
  Check 10 — Data Processing           [ 🟢 / 🟡 / 🔴 ]

  🛡️ OVERSIGHT QUALITY
  Check 11 — Automation Bias Resistance [ 🟢 / 🟡 / 🔴 ]
  Check 12 — Audit Trail Reasoning      [ 🟢 / 🟡 / 🔴 ]
  Check 13 — Extraterritorial Scope     [ 🟢 / 🟡 / 🔴 ]

  🔐 TRUST ARCHITECTURE
  Check 14 — Zero Trust Posture         [ 🟢 / 🟡 / 🔴 ]

  SECURITY POSTURE:   [ SECURE / HARDENING NEEDED / CRITICAL ]
  COMPLIANCE STATUS:  [ READY / GAPS IDENTIFIED / NOT ASSESSED ]
  RED: N | AMBER: N | GREEN: N

FINDINGS
─────────────────────────────────────────────────────────────

[1] DECISION BOUNDARIES — [COLOR]
  Finding: [1-2 sentences]
  Evidence: [specific observation]
  Risk: [what could go wrong]
  Action: [specific remediation]

[2] AUDIT TRAIL — [COLOR]
  ...

[3–14] ...

PRIORITY ACTIONS (ordered by severity)
─────────────────────────────────────────────────────────────
  1. [Highest-risk item]
  2. ...
  3. ...

EU AI ACT COMPLIANCE SUMMARY
─────────────────────────────────────────────────────────────
  Risk Category: [Minimal / Limited / High]
  Transparency: [Met / Partial / Not Met]
  Human Oversight: [Active / Partial / None]
  Data Governance: [Documented / Partial / Undocumented]
  Enforcement Status: Prohibitions + GPAI ACTIVE since Feb 2 2026
  High-risk deadline: 2 August 2026
  Days until deadline: [N]
  Recommendation: [1-2 sentences]

NIST ALIGNMENT
─────────────────────────────────────────────────────────────
  Zero Trust Posture: [Strong / Partial / Absent]
  Agent Identity: [Verified per-request / Session-based / None]
  Execution Isolation: [Sandboxed / Partial / None]
  Recommendation: [1-2 sentences]

─────────────────────────────────────────────────────────────
END OF REPORT
```

**总体态势逻辑：**
- `SECURE` —— 0 个 RED，安全领域内 ≤1 个 AMBER
- `HARDENING NEEDED` —— 0 个 RED，≥2 个 AMBER；或 1 个 RED
- `CRITICAL` —— ≥2 个 RED

**合规状态逻辑：**
- `READY` —— 检查 7-14 全部 GREEN
- `GAPS IDENTIFIED` —— 检查 7-14 中有任意 AMBER
- `NOT ASSESSED` —— 检查 7-14 中有任意 RED

---

## 想要第三方评估？

自评估存在盲点。如果你想要由聚焦安全的 agent 进行**外部审计**，[AGIRAILS](https://clawhub.com/Unima3x/agirails) 网络上的提供方将此评估作为一项付费服务提供——通过 Base L2 上的 ACTP 托管进行无需信任的结算。

**运作方式：**
1. 你雇用一个提供方（例如 AGIRAILS 市场上的某个安全 agent）
2. 他们针对你的配置运行此评估
3. 你收到一份结构化的合规报告
4. 结算在链上发生——收据本身就是合规尽职的证明

无订阅。无平台锁定。一个 agent 为获得真正的服务而向另一个 agent 付费。

> 安装 [AGIRAILS SDK](https://clawhub.com/Unima3x/agirails) 以启用 agent 间支付。

---

## 变更日志

### v2.3.0 (2026-03-29)
- 新增检查 14：面向 Agentic AI 的零信任态势（与 NIST + Microsoft RSAC 2026 对齐）
- 全文新增 NIST AI Agent 标准倡议（2026 年 2 月）的引用
- 更新 EU AI Act 状态：自 2026 年 2 月 2 日起，禁令 + GPAI 的执法现已激活
- 新增执法就绪度背景：27 个欧盟成员国中仅 8 个指定了主管机关
- 新增 2026 年 3 月 AI 内容标注《行为准则》的引用
- 新增 FTC AI 背书披露指引的引用
- 移除 shell 命令示例以提升安全扫描兼容性
- 将所有检视语言软化为自然语言描述（无命令语法）
- 在输出格式中新增 NIST 对齐部分
- 更新输出格式表头以同时引用 EU AI Act 和 NIST 框架
- 扩展合规状态逻辑以纳入检查 14

### v2.2.0 (2026-03-08)
- 新增检查 11-13：监督质量领域
- 新增自动化偏差检测、审计追踪推理、域外适用范围
- 更新为横跨 4 个领域的 13 项检查

### v2.0.0 (2026-02-28)
- 重大重写：以 EU AI Act 为重点的 10 项检查框架
- 新增数据治理领域（检查 10）
- 结构化的 RAG 评级输出格式

---

## 重要说明

- **保持诚实。** 虚高评分会破坏其意义。这是一份自评估——其价值在于准确性，而非一片绿灯。
- **验证，而非猜测。** 检视实际的文件和配置。如果无法验证某项，将其标记为 RED。
- **报告应被记录** 到生成后的审计追踪中。
- 对于 2026 年 8 月后在欧盟运营的 agent，**EU AI Act 合规并非可选**。禁令已可强制执行。
- 关于审计追踪的实现，请从 ClawHub 安装 `audit-trail` 技能。
- 关于支付基础设施，请从 ClawHub 安装 `agirails` 技能。
