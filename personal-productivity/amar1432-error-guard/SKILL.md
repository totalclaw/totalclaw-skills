---
name: error-guard
description: |
  系统安全和控制平面技能可防止代理死锁和冻结。
  提供非 LLM 控制命令来检查任务状态、刷新消息队列、
  取消长时间运行的工作，无需重新启动容器即可安全恢复。
  在实施或操作长时间运行的任务、子代理、基准测试时使用
  后台监控（例如 Moltbook、PNR 检查），或者当系统变得
  反应迟钝，需要立即恢复控制。
description_en: "System safety and control-plane skill that prevents agent deadlocks and freezes. Provides non-LLM control commands to check task status, flush message queues, and cancel long-running work, enabling safe recovery without restarting the container. Use when implementing or operating long-running tasks, sub-agents, benchmark background monitoring (e.g. Moltbook, PNR checks), or when the system becomes unresponsive and needs immediate control recovery."
description_ar: "مهارة أمان النظام ومستوى التحكم تمنع تجمّد الوكلاء وتعليقهم. توفّر أوامر تحكم غير تابعة لنماذج اللغة لفحص حالة المهام، وتحديث قوائم انتظار الرسائل، وإلغاء الأعمال طويلة التشغيل، والاستعادة الآمنة دون إعادة تشغيل الحاوية. تُستخدم عند تنفيذ أو تشغيل مهام طويلة التشغيل أو وكلاء فرعيين أو اختبارات معيارية مع مراقبة خلفية (مثل Moltbook وفحوصات PNR)، أو عندما يصبح النظام غير مستجيب ويحتاج إلى استعادة السيطرة فورًا."
description_ms: "Kemahiran keselamatan dan satah kawalan sistem boleh menghalang agen daripada terperangkap dan membeku. Menyediakan arahan kawalan bukan LLM untuk menyemak status tugas, menyegarkan baris gilir mesej, membatalkan kerja yang berjalan lama, dan pulih dengan selamat tanpa memulakan semula kontena. Digunakan semasa melaksanakan atau mengendalikan tugas berjalan lama, sub-agen, penanda aras dengan pemantauan latar belakang (contohnya Moltbook, semakan PNR), atau apabila sistem menjadi tidak responsif dan kawalan perlu dipulihkan segera."
description_vi: "Mặt phẳng kiểm soát và an toàn hệ thống Kỹ năng ngăn ngừa tác nhân bị khóa cứng và đóng băng. Cung cấp lệnh điều khiển không dùng LLM để kiểm tra trạng thái tác vụ, làm mới hàng đợi tin nhắn, hủy công việc chạy lâu, khôi phục an toàn mà không cần khởi động lại container. Dùng khi triển khai hoặc vận hành tác vụ chạy lâu, tác nhân con, giám sát nền kiểm thử chuẩn (ví dụ Moltbook, kiểm tra PNR), hoặc khi hệ thống trở nên phản hồi chậm và cần khôi phục kiểm soát ngay lập tức."

---

# error-guard

⚠️ **System‑level skill (Advanced users)**

This skill defines the **control‑plane safety primitives** for OpenClaw.
It is intentionally minimal, non‑blocking, and designed to prevent agent freezes, deadlocks, and unrecoverable states when running long‑lived or high‑risk workloads.

## Design Principles

> **Warning:** This skill operates at the agent control‑plane level.
> It should be installed only by users who understand OpenClaw’s execution model and are running workloads that can block, hang, or run for extended periods.

- **Main agent never blocks**: no long exec, no external I/O, no LLM calls.
- **Event-driven**: workers emit events; the control plane listens.
- **Fail-safe first**: recovery commands must always respond.
- **Minimal state**: track only task metadata (never payloads).

## Command Surface (Phase 1)

### /status

Report current system health and task registry state.

Returns:
- Active tasks (taskId, type, state)
- Start time and last heartbeat
- Flags for stalled or overdue tasks

Constraints:
- Must run in constant time
- Must not call any model or external API

### /flush

Emergency stop.

Immediately:
- Cancel all active tasks
- Kill active exec/process sessions
- Clear pending message queue
- Reset in-memory task registry

Constraints:
- Must always respond
- No waiting on workers
- No model calls

### /recover

Safe recovery sequence.

Steps:
1. Execute `/flush`
2. Reset control-plane state
3. Optionally reload skills/state (no container restart)

## Future Extensions (Not Implemented Yet)

- Sub-agent runner helper (event-driven)
- Task watchdogs with TTL and silence detection
- Structured event protocol (task.started, task.heartbeat, task.completed, ...)
- Back-pressure and task classes (interactive / batch / background)

## Security & Privacy

- This skill **does not** store payloads, prompts, messages, or model outputs
- Only minimal task metadata is persisted (taskId, timestamps, state)
- No API keys, credentials, or user data are read or written
- Safe to publish and share publicly

## Non-Goals

- No business logic
- No background polling loops
- No user-facing features
- No LLM reasoning paths

This skill is the **last line of defense**. Keep it small, fast, and reliable.
