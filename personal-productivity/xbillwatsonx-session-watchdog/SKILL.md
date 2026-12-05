---
name: session-watchdog
description: "监视会话上下文级别并在压缩之前主动保存检查点。在以下情况下使用：(1) 会话上下文超过容量的 80%，(2) 用户询问会话状态或内存，(3) 在每个新会话开始时检查上下文，或 (4) 在可能使上下文超过阈值的长任务之前。"
description_en: "Monitors the Session context level and proactively saves checkpoints before compaction. Use when: (1) the Session context exceeds 80% of capacity, (2) the user interrogates Session status or memory, (3) the context is checked at the beginning of each new Session, or (4) before a long task that may push the context beyond the threshold."
description_ar: "مراقبة مستوى سياق الجلسة وحفظ نقاط التفتيش بشكل استباقي قبل الضغط. يُستخدم عندما: (1) يتجاوز سياق الجلسة 80% من السعة، (2) يستفسر المستخدم عن حالة الجلسة أو الذاكرة، (3) يتم فحص السياق في بداية كل جلسة جديدة، أو (4) قبل مهمة طويلة قد تدفع السياق إلى ما بعد العتبة."
description_ms: "Pantau tahap konteks Sesi dan simpan pusat pemeriksaan secara proaktif sebelum pemampatan. Gunakan apabila: (1) konteks Sesi melebihi 80% kapasiti, (2) pengguna bertanya tentang status atau memori Sesi, (3) semak konteks pada permulaan setiap Sesi baharu, atau (4) sebelum tugas panjang yang mungkin melebihi ambang konteks."
description_vi: "Theo dõi mức ngữ cảnh Phiên và chủ động lưu điểm kiểm tra trước khi nén. Dùng trong các trường hợp: (1) ngữ cảnh Phiên vượt quá 80% dung lượng, (2) người dùng hỏi về trạng thái hoặc bộ nhớ Phiên, (3) kiểm tra ngữ cảnh khi bắt đầu mỗi Phiên mới hoặc (4) trước các tác vụ dài có thể khiến ngữ cảnh vượt ngưỡng."

---

# Session Watchdog

Monitors context levels, warns before compaction, and saves checkpoints to preserve important information.

## Context Thresholds

| Level | Tokens | Action |
|-------|--------|--------|
| Safe | 0-140k | Normal operation |
| **Warning** | 140k-160k | Warn user, save checkpoint |
| Critical | 160k-197k | Warn + stop unless urgent |
| Full | 197k+ | Compaction imminent |

## Check Context

Before each session and periodically during long conversations:

```
session_status
```

Check the `contextTokens` field from the response.

## Checkpoint Protocol

When approaching 80% (160k tokens):

1. **Save checkpoint to memory file:**
   - Read current memory/YYYY-MM-DD.md
   - Add key context: decisions, pending tasks, important details
   - Write back to memory file

2. **Alert user:**
   Say: "⚠️ Approaching context limit (~160k tokens). Saving checkpoint to memory before continuing."

3. **Ask user:**
   - Continue and accept compaction?
   - Summarize and restart fresh?
   - Pause until ready?

## What to Save

Essential information that must survive compaction:

- **Decisions made** in this conversation
- **Pending tasks** not yet completed
- **Important context** (project state, configurations, preferences)
- **Files modified** and their paths
- **Unresolved issues** requiring follow-up

## When to Trigger

- At session start
- After every 30k tokens of conversation
- Before initiating large tasks (file edits, multiple operations)
- When user asks "how much context do we have left?"

## Memory File Format

```
# YYYY-MM-DD

## Session Checkpoint (at X% context)

### Decisions
- Decision 1
- Decision 2

### Pending
- [ ] Task 1
- [ ] Task 2

### Important Context
- Project state: ...
- Last file modified: ...

### Unresolved
- Issue needing follow-up
```
