---
name: claude-code-pro
description: |
  令牌高效的克劳德代码工作流程。其他技能每 30 秒燃烧一次轮询 tmux 的代币 — 
  这个使用完成回调并且仅在收到通知时进行检查。可观察的 tmux 会话，
  智能调度规则（知道何时不生成 Claude 代码）和结构化 JSON 监控。
  与基于轮询的方法相比，节省 80% 以上的监管代币。
  使用时机：需要后台执行的多文件编码任务。
  不适合：简单的单文件修复（只需直接读取+编辑 - 这就是重点）。
  需要：tmux、claude CLI。
description_en: "Token-efficient Claude Code workflow. Other skills burn tokens polling tmux every 30 seconds - this one uses completion callbacks and only checks when notified. Observable tmux sessions, smart scheduling rules (knows when not to spawn Claude code), and structured JSON monitoring. Saves 80%+ of supervision tokens compared to polling-based approaches. When to use: multi-file coding tasks that need background execution. Not suitable for: simple single-file fixes (just read+edit directly - that's the point). Requires: tmux, claude CLI."
description_ar: "سير عمل Claude Code عالي الكفاءة في الرموز. المهارات الأخرى تحرق الرموز بالاستقصاء عبر tmux كل 30 ثانية — هذه تستخدم ردود نداء الإكمال وتتحقق فقط عند تلقي إشعار. جلسات tmux قابلة للمراقبة وقواعد جدولة ذكية (تعرف متى لا تولّد Claude code) ومراقبة JSON منظمة. توفر أكثر من 80% من رموز الإشراف مقارنة بأساليب الاستقصاء. متى تُستخدم: مهام ترميز متعددة الملفات تتطلب تنفيذًا في الخلفية. غير مناسبة: إصلاحات بسيطة لملف واحد (فقط اقرأ+حرّر مباشرة — هذا هو المقصود). تتطلب: tmux، claude CLI."
description_ms: "Kod Claude cekap token Aliran Kerja. Lain-lain Kemahiran membakar token tinjauan tmux setiap 30 saat — ini menggunakan panggilan balik selesai dan hanya menyemak apabila menerima pemberitahuan. tmux Sesi boleh diperhati, peraturan penjadualan pintar (tahu bila tidak menjana kod Claude) dan pemantauan JSON berstruktur. Menjimatkan lebih 80% token penyeliaan berbanding kaedah berasaskan tinjauan. Bila digunakan: tugas pengekodan berbilang fail yang perlu dilaksanakan di latar belakang. Tidak sesuai: pembaikan fail tunggal yang mudah (hanya baca+edit terus - itulah intinya). Perlu: tmux, claude CLI."
description_vi: "Quy trình Claude Code tiết kiệm token Quy trình. Các Kỹ năng khác đốt token thăm dò tmux mỗi 30 giây — cái này dùng callback hoàn thành và chỉ kiểm tra khi nhận thông báo. Giám sát tmux Phiên có thể quan sát, quy tắc lập lịch thông minh (biết khi nào không sinh mã Claude) và giám sát JSON có cấu trúc. Tiết kiệm hơn 80% token giám sát so với phương pháp thăm dò. Khi dùng: tác vụ mã hóa nhiều tệp cần thực thi nền. Không phù hợp: sửa một tệp đơn giản (chỉ cần đọc+sửa trực tiếp - đó chính là điểm mấu chốt). Cần: tmux, claude CLI."
metadata:
  {
    "openclaw":
      {
        "emoji": "⚡",
        "os": ["darwin", "linux"],
        "requires": { "bins": ["tmux", "bash"], "anyBins": ["claude"] },
      },
  }
---

# Claude Code Pro ⚡

Production-grade Claude Code workflow that doesn't waste your tokens.

## The Problem with Other Skills

Most Claude Code tmux skills work like this:
```
Start task → Poll every 30s → Poll → Poll → Poll → Done
                 🔥 tokens      🔥       🔥       🔥
```

Each poll reads 100-200 lines of terminal output, feeds it to your agent, and burns tokens deciding "is it done yet?" A 20-minute task = 40 polls = thousands of wasted tokens.

## How This Skill Works

```
Start task (with callback) → Wait → 📩 Notification → Read result (50 lines)
                               😴 zero tokens          ⚡ one read
```

**The task itself tells you when it's done.** Your agent sleeps until notified. One lightweight check confirms the result. That's it.

### Token Savings Breakdown

| Approach | 20-min task | Tokens burned |
|----------|-------------|---------------|
| Poll every 30s | 40 reads × ~500 tokens | **~20,000** |
| Poll every 60s | 20 reads × ~500 tokens | **~10,000** |
| **This skill** | 1 notification + 1 read | **~500** |

**80-97% token savings** on supervision alone.

## Smart Dispatch: Know When NOT to Start

Before spawning Claude Code, ask:

| Situation | Action |
|-----------|--------|
| < 3 files involved | **Don't start CC.** Just read + edit directly. |
| Single bug fix | **Don't start CC.** Faster to fix inline. |
| Need extensive context exploration | ✅ Start CC |
| Multi-file refactor | ✅ Start CC |
| New feature (5+ files) | ✅ Start CC |

The fastest token savings come from not spawning a session at all.

## Quick Start

```bash
# Start a task — note the callback at the end
bash {baseDir}/scripts/start.sh --label auth-refactor --workdir ~/project --task "Refactor auth module to use JWT.

When completely finished, run: openclaw system event --text \"Done: JWT auth refactor complete\" --mode now"
```

That's the key line: `openclaw system event --text "Done: ..." --mode now`. The task notifies your agent on completion. No polling needed.

### Task from file (complex requirements)

```bash
bash {baseDir}/scripts/start.sh --label my-feature --workdir ~/project \
  --task-file /path/to/requirements.md --mode auto
```

Write detailed requirements once upfront → fewer mid-task corrections → fewer tokens.

## Monitor (Only When Needed)

```bash
# Lightweight check — 50 lines, minimal tokens
bash {baseDir}/scripts/monitor.sh --session my-task --lines 50

# JSON mode — structured, even fewer tokens for agent parsing
bash {baseDir}/scripts/monitor.sh --session my-task --json

# Send follow-up (use sparingly — write requirements upfront instead)
bash {baseDir}/scripts/send.sh --session my-task --text "Also add unit tests"

# Compact context when running long
bash {baseDir}/scripts/send.sh --session my-task --compact
```

## Manage Sessions

```bash
# List all active sessions
bash {baseDir}/scripts/list.sh          # human-readable
bash {baseDir}/scripts/list.sh --json   # structured

# Stop sessions
bash {baseDir}/scripts/stop.sh --session my-task
bash {baseDir}/scripts/stop.sh --all
```

## Attach (Human SSH Access)

```bash
tmux -L cc attach -t cc-<label>
```

## Agent Workflow

```
1. DECIDE — Is this a 3+ file task? No → just edit. Yes → continue.
2. START — start.sh with detailed task + completion callback
3. WAIT — Do other work. Zero tokens spent watching.
4. NOTIFIED — Receive "Done: ..." event
5. CHECK — monitor.sh --lines 50 to confirm result
6. CLEANUP — stop.sh to end session
```

**Fallback:** If no notification after 15 minutes, one lightweight poll with `--json`.

## Completion Callback Template

Always append to your task prompt:

```
When completely finished, run this command to notify:
openclaw system event --text "Done: [brief description]" --mode now
```

This is what makes the whole approach work. The task signals completion; your agent doesn't need to guess.

## Modes

| Mode | Flag | Behavior |
|------|------|----------|
| auto | `--mode auto` | Full permissions, runs freely (default) |

## Design Choices

- **Isolated tmux socket** (`-L cc`) — doesn't interfere with your tmux sessions
- **`cc-` prefix** on all sessions — easy to list/filter
- **Bracketed paste** for multi-line prompts — no escaping issues
- **JSON output** from list/monitor — agent-friendly, fewer tokens to parse

## Files

| Script | Purpose |
|--------|---------|
| `scripts/start.sh` | Launch CC in tmux with task |
| `scripts/monitor.sh` | Lightweight output capture |
| `scripts/send.sh` | Send prompts / compact / approve |
| `scripts/list.sh` | List active sessions |
| `scripts/stop.sh` | Kill sessions |
