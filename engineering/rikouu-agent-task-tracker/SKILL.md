---
name: task-tracker
description: 主动任务状态管理。用于每个任务开始、进度更新、完成或失败。跟踪所请求的内容、正在运行的内容（后台进程、SSH 会话）、已完成的内容以及接下来要做什么。会话重置后仍然存在。自动触发——而不是用户调用。
description_en: "Proactive task status management. Used for every task start, progress update, completion or failure. Keep track of what was requested, what's running (background processes, SSH Session), what's been completed, and what's next. Session persists after reset. Triggered automatically - not called by the user."
description_ar: "إدارة حالة المهمة الاستباقية. يستخدم لكل بداية مهمة، أو تحديث التقدم، أو إكمالها، أو فشلها. تتبع ما تم طلبه، وما يجري (العمليات الخلفية، SSH جلسة)، وما تم إكماله، وما هو التالي. يستمر جلسة بعد إعادة التعيين. يتم تشغيله تلقائيًا - ولا يتم استدعاؤه بواسطة المستخدم."
description_ms: "Pengurusan status tugas proaktif. Digunakan pada permulaan, kemas kini kemajuan, penyelesaian atau kegagalan setiap tugas. Jejak perkara yang diminta, yang sedang berjalan (proses latar belakang, SSH Sesi), yang telah selesai dan apa yang perlu dilakukan seterusnya. Kekal selepas set semula Sesi. Picu automatik — bukan panggilan pengguna."
description_vi: "Quản lý trạng thái tác vụ chủ động. Dùng cho mỗi tác vụ khi bắt đầu, cập nhật tiến độ, hoàn thành hoặc thất bại. Theo dõi nội dung được yêu cầu, nội dung đang chạy (tiến trình nền, SSH Phiên), nội dung đã hoàn thành và việc cần làm tiếp theo. Vẫn tồn tại sau khi Phiên đặt lại. Tự động kích hoạt — không phải do người dùng gọi."

---

# Task Tracker

Maintain a live task state file so context survives session resets/compaction.

## State File

`memory/tasks.md` — single source of truth.

## When to Write

1. **Task received** → add entry with status `🔄 进行中`
2. **Background process started** → record session ID, PID, server, command
3. **Progress update** → update status/notes
4. **Task completed** → mark `✅ 完成`, record results/links
5. **Task failed** → mark `❌ 失败`, record error
6. **Session start** → read `memory/tasks.md` to resume awareness

## Format

```markdown
# Active Tasks

## [task-id] Short description
- **Status**: 🔄 进行中 | ✅ 完成 | ❌ 失败 | ⏸️ 暂停
- **Requested**: YYYY-MM-DD HH:MM
- **Updated**: YYYY-MM-DD HH:MM
- **Background**: session-id (PID) on server-name — `command`
- **Notes**: progress details, partial results
- **Result**: final output, links, summary

# Completed (recent)
<!-- Move completed tasks here, keep last 10, prune older -->
```

## Rules

- Update the file BEFORE reporting to user (write-first)
- Include enough detail to resume without prior conversation context
- For background processes: always record session ID + what server + what command
- For multi-step tasks: update after each step
- Keep it concise — this isn't a log, it's a state snapshot
- **Size limit: keep under 50 lines / 2KB** — this file is read every session start
- Completed tasks: collapse to one-line summary, reference daily notes for details
- Prune completed tasks older than 3 days
- If Active is empty, write （无） to make it obvious
