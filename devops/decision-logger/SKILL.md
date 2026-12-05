---
name: "decision-logger"
description: |
  用于董事会会议决策的两层内存架构。管理原始成绩单（第 1 层）和批准的决策（第 2 层）。在董事会会议后记录决策、使用 /cs:decisions 审查过去的决策或使用 /cs:review 检查逾期的行动项目时使用。在第 5 阶段创始人批准后，由董事会会议技能自动调用。
description_en: "Two-layer memory architecture for board meeting decisions. Manages raw transcripts (Layer 1) and approved decisions (Layer 2). Use when recording decisions after a board meeting, reviewing past decisions with /cs:decisions, or checking overdue action items with /cs:review. Automatically invoked by the Board Meeting Skill after Phase 5 founder approval."
description_ar: "بنية ذاكرة من طبقتين لقرارات اجتماعات مجلس الإدارة. تدير النصوص الخام (الطبقة 1) والقرارات المعتمدة (الطبقة 2). استخدمها لتسجيل القرارات بعد اجتماع مجلس الإدارة أو مراجعة القرارات السابقة عبر /cs:decisions أو فحص عناصر العمل المتأخرة عبر /cs:review. يستدعيها تلقائيًا مهارة اجتماع مجلس الإدارة بعد موافقة المؤسس في المرحلة 5."
description_ms: "Seni bina memori dua lapis untuk keputusan mesyuarat lembaga pengarah. Mengurus transkrip mentah (Lapis 1) dan keputusan yang diluluskan (Lapis 2). Digunakan semasa merekod keputusan selepas mesyuarat lembaga, menyemak keputusan lalu dengan /cs:decisions atau menyemak item tindakan tertunggak dengan /cs:review. Dipanggil secara automatik oleh mesyuarat lembaga Kemahiran selepas kelulusan pengasas dalam Fasa 5."
description_vi: "Kiến trúc bộ nhớ hai tầng cho quyết định cuộc họp hội đồng quản trị. Quản lý bảng điểm gốc (tầng 1) và các quyết định đã phê duyệt (tầng 2). Sử dụng khi ghi lại quyết định sau cuộc họp hội đồng, xem lại các quyết định trước đây bằng /cs:decisions hoặc kiểm tra các mục hành động quá hạn bằng /cs:review. Được gọi tự động bởi cuộc họp hội đồng Kỹ năng sau khi người sáng lập phê duyệt ở giai đoạn 5."
license: MIT
metadata:
  version: 1.0.0
  author: Alireza Rezvani
  category: c-level
  domain: decision-memory
  updated: 2026-03-05
  python-tools: scripts/decision_tracker.py
---

# Decision Logger

Two-layer memory system. Layer 1 stores everything. Layer 2 stores only what the founder approved. Future meetings read Layer 2 only — this prevents hallucinated consensus from past debates bleeding into new deliberations.

## Keywords
decision log, memory, approved decisions, action items, board minutes, /cs:decisions, /cs:review, conflict detection, DO_NOT_RESURFACE

## Quick Start

```bash
python scripts/decision_tracker.py --demo             # See sample output
python scripts/decision_tracker.py --summary          # Overview + overdue
python scripts/decision_tracker.py --overdue          # Past-deadline actions
python scripts/decision_tracker.py --conflicts        # Contradiction detection
python scripts/decision_tracker.py --owner "CTO"      # Filter by owner
python scripts/decision_tracker.py --search "pricing" # Search decisions
```

---

## Commands

| Command | Effect |
|---------|--------|
| `/cs:decisions` | Last 10 approved decisions |
| `/cs:decisions --all` | Full history |
| `/cs:decisions --owner CMO` | Filter by owner |
| `/cs:decisions --topic pricing` | Search by keyword |
| `/cs:review` | Action items due within 7 days |
| `/cs:review --overdue` | Items past deadline |

---

## Two-Layer Architecture

### Layer 1 — Raw Transcripts
**Location:** `memory/board-meetings/YYYY-MM-DD-raw.md`
- Full Phase 2 agent contributions, Phase 3 critique, Phase 4 synthesis
- All debates, including rejected arguments
- **NEVER auto-loaded.** Only on explicit founder request.
- Archive after 90 days → `memory/board-meetings/archive/YYYY/`

### Layer 2 — Approved Decisions
**Location:** `memory/board-meetings/decisions.md`
- ONLY founder-approved decisions, action items, user corrections
- **Loaded automatically in Phase 1 of every board meeting**
- Append-only. Decisions are never deleted — only superseded.
- Managed by Chief of Staff after Phase 5. Never written by agents directly.

---

## Decision Entry Format

```markdown
## [YYYY-MM-DD] — [AGENDA ITEM TITLE]

**Decision:** [One clear statement of what was decided.]
**Owner:** [One person or role — accountable for execution.]
**Deadline:** [YYYY-MM-DD]
**Review:** [YYYY-MM-DD]
**Rationale:** [Why this over alternatives. 1-2 sentences.]

**User Override:** [If founder changed agent recommendation — what and why. Blank if not applicable.]

**Rejected:**
- [Proposal] — [reason] [DO_NOT_RESURFACE]

**Action Items:**
- [ ] [Action] — Owner: [name] — Due: [YYYY-MM-DD] — Review: [YYYY-MM-DD]

**Supersedes:** [DATE of previous decision on same topic, if any]
**Superseded by:** [Filled in retroactively if overridden later]
**Raw transcript:** memory/board-meetings/[DATE]-raw.md
```

---

## Conflict Detection

Before logging, Chief of Staff checks for:
1. **DO_NOT_RESURFACE violations** — new decision matches a rejected proposal
2. **Topic contradictions** — two active decisions on same topic with different conclusions
3. **Owner conflicts** — same action assigned to different people in different decisions

When a conflict is found:
```
⚠️ DECISION CONFLICT
New: [text]
Conflicts with: [DATE] — [existing text]

Options: (1) Supersede old  (2) Merge  (3) Defer to founder
```

**DO_NOT_RESURFACE enforcement:**
```
🚫 BLOCKED: "[Proposal]" was rejected on [DATE]. Reason: [reason].
To reopen: founder must explicitly say "reopen [topic] from [DATE]".
```

---

## Logging Workflow (Post Phase 5)

1. Founder approves synthesis
2. Write Layer 1 raw transcript → `YYYY-MM-DD-raw.md`
3. Check conflicts against `decisions.md`
4. Surface conflicts → wait for founder resolution
5. Append approved entries to `decisions.md`
6. Confirm: decisions logged, actions tracked, DO_NOT_RESURFACE flags added

---

## Marking Actions Complete

```markdown
- [x] [Action] — Owner: [name] — Completed: [DATE] — Result: [one sentence]
```

Never delete completed items. The history is the record.

---

## File Structure

```
memory/board-meetings/
├── decisions.md       # Layer 2: append-only, founder-approved
├── YYYY-MM-DD-raw.md  # Layer 1: full transcript per meeting
└── archive/YYYY/      # Raw files after 90 days
```

---

## References
- `templates/decision-entry.md` — single entry template with field rules
- `scripts/decision_tracker.py` — CLI parser, overdue tracker, conflict detector
