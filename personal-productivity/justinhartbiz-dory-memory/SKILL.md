---
name: dory-memory
description: |
  基于文件的记忆系统，适用于在会话之间忘记的人工智能代理。实现“Dory-Proof”模式，以确保上下文重置之间的连续性。在设置代理内存、构建工作区结构、实施任务跟踪或防止上下文丢失错误时使用。在“记忆系统”、“会话之间记住”、“多莉模式”、“代理连续性”或“工作空间设置”上触发。
description_en: >-
  File-based memory system for AI agents that forget between sessions. Implements the "Dory-Proof" pattern to ensure continuity across context resets. Use when setting up agent memory, building workspace structure, implementing task tracking, or preventing context loss errors. Triggers on "memory system", "remember between sessions", "Dory mode", "agent continuity", or "workspace setup".
description_ar: >-
  نظام ذاكرة قائم على الملفات لوكلاء الذكاء الاصطناعي الذين ينسون بين الجلسات. يطبّق نمط "Dory-Proof" لضمان الاستمرارية بين عمليات إعادة تعيين السياق. يُستخدم عند إعداد ذاكرة الوكيل، أو بناء هيكل مساحة العمل، أو تنفيذ تتبع المهام، أو منع أخطاء فقدان السياق. يُفعّل عند "نظام الذاكرة" أو "التذكر بين الجلسات" أو "نمط دوري" أو "استمرارية الوكيل" أو "إعداد مساحة العمل".
description_ms: >-
  Sistem Memori berasaskan fail, sesuai untuk ejen AI yang terlupa antara Sesi. Laksanakan mod "Dory-Proof" untuk memastikan kesinambungan antara set semula konteks. Gunakan semasa Tetapan memori ejen, membina struktur Ruang Kerja, melaksanakan penjejakan tugas atau mencegah ralat kehilangan konteks. Dicetuskan pada "sistem Memori", "ingat antara Sesi", "mod Dory", "kesinambungan ejen" atau "Tetapan ruang kerja".
description_vi: >-
  Hệ thống Bộ nhớ dựa trên tệp, dành cho tác nhân AI bị quên giữa các Phiên. Triển khai chế độ "Dory-Proof" để đảm bảo tính liên tục giữa các lần đặt lại ngữ cảnh. Dùng khi lưu bộ nhớ tác nhân Cài đặt, xây dựng cấu trúc Không gian làm việc, triển khai theo dõi nhiệm vụ hoặc ngăn lỗi mất ngữ cảnh. Kích hoạt trên "hệ thống Bộ nhớ", "ghi nhớ giữa các Phiên", "chế độ Dory", "tính liên tục của tác nhân" hoặc "Cài đặt không gian làm việc".

---

# Dory-Proof Memory System

AI agents forget everything between sessions. This skill implements a file-based memory system that survives context resets.

## Core Principle

**Text > Brain.** Write everything down. Files are memory. The agent only "remembers" what's on disk.

## The Dory-Proof Pattern (Critical)

When the user gives a task:
1. **IMMEDIATELY** write their EXACT WORDS to `state/ACTIVE.md`
2. Then interpret what it means
3. Then do the work
4. Mark complete when done

**Why:** Paraphrasing introduces drift. Exact words preserve intent across context flushes.

## Workspace Structure

```
workspace/
├── AGENTS.md        # Operating rules (system file, don't rename)
├── SOUL.md          # Identity + personality
├── USER.md          # About the human
├── MEMORY.md        # Curated long-term memory (<10KB)
├── LESSONS.md       # "Never again" safety rules
├── TOOLS.md         # Tool-specific notes
│
├── state/           # Active state (check every session)
│   ├── ACTIVE.md    # Current task (exact user words)
│   ├── HOLD.md      # Blocked items (check before acting!)
│   ├── STAGING.md   # Drafts awaiting approval
│   └── DECISIONS.md # Recent choices with timestamps
│
├── memory/          # Historical
│   ├── YYYY-MM-DD.md
│   ├── recent-work.md
│   └── archive/
│
└── ops/             # Operational
    └── WORKSPACE-INDEX.md
```

## Boot Sequence (Every Session)

1. Read `state/HOLD.md` — what's BLOCKED
2. Read `state/ACTIVE.md` — current task
3. Read `state/DECISIONS.md` — recent choices
4. Read `memory/recent-work.md` — last 48 hours
5. Read `MEMORY.md` — long-term (main session only)

Output status line after boot:
```
📋 Boot: ACTIVE=[task] | HOLD=[n] items | STAGING=[n] drafts
```

## State File Formats

### state/ACTIVE.md
```markdown
## Current Instruction
**User said:** "[exact quote]"
**Interpretation:** [what you think it means]
**Status:**
- [ ] Step 1
- [ ] Step 2
```

### state/HOLD.md
```markdown
[YYYY-MM-DD HH:MM | session] Item — reason blocked
```
**ALL agents must check before acting on anything that looks ready.**

### state/DECISIONS.md
```markdown
[YYYY-MM-DD HH:MM | session] Decision made
```

## Conflict Resolution

When files conflict, priority (highest first):
1. **state/HOLD.md** — blocks override all
2. **state/ACTIVE.md** — current instruction
3. **state/DECISIONS.md** — recent choices
4. **AGENTS.md** — general rules

## Memory Scoring (Before Saving to MEMORY.md)

Score on 4 axes (0–3 each):

| Axis | 0 | 1 | 2 | 3 |
|------|---|---|---|---|
| Longevity | Gone tomorrow | Weeks | Months | Years+ |
| Reuse | One-off | Occasional | Frequent | Every session |
| Impact | Trivial | Nice to know | Changes outputs | Changes decisions |
| Uniqueness | Obvious | Slightly helpful | Hard to rederive | Impossible without |

**Save if:** Total ≥ 8, OR any axis = 3 AND total ≥ 6.

## Quick Setup

Copy template files from `assets/templates/` to your workspace:
```bash
cp -r skills/dory-memory/assets/templates/* ~/.openclaw/workspace/
```

Then customize SOUL.md and USER.md for your agent.

## References

- `references/IMPLEMENTATION-GUIDE.md` — Full setup walkthrough
- `references/ANTI-PATTERNS.md` — Common mistakes to avoid
