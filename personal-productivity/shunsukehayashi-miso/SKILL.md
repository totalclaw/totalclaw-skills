---
name: "shunsukehayashi-miso"
description: "MISO is a Telegram-native mission control for OpenClaw multi-agent workflows. It standardizes visibility for parallel work so operators can track progress from the chat list."
description_zh: "MISO 是面向 TotalClaw 多代理工作流的 Telegram 原生任务控制中心。它统一了并行工作的可见性，使操作员可以从聊天列表中跟踪进度。"
description_ar: "MISO هو مركز تحكم للمهام أصيل على Telegram لسير عمل TotalClaw متعدد الوكلاء. يوحّد الرؤية للعمل المتوازي حتى يتمكن المشغلون من تتبع التقدم من قائمة الدردشة."
description_ms: "MISO ialah pusat kawalan misi asli Telegram untuk aliran kerja berbilang ejen TotalClaw. Ia menyeragamkan keterlihatan untuk kerja selari supaya pengendali boleh menjejak kemajuan daripada senarai sembang."
description_vi: "MISO là trung tâm điều khiển nhiệm vụ gốc Telegram dành cho các quy trình đa tác nhân của TotalClaw. Nó chuẩn hóa khả năng hiển thị cho công việc song song để người vận hành có thể theo dõi tiến độ từ danh sách trò chuyện."
---

# Mission Control - MISO

## Overview
**MISO** is a Telegram-native mission control for OpenClaw multi-agent workflows.
It standardizes visibility for parallel work so operators can track progress from the chat list.

## State model
`INIT` → `RUNNING` → `PARTIAL` → `AWAITING APPROVAL` → `COMPLETE` (+ `ERROR`)

State reactions:
- `🔥` : INIT / RUNNING / PARTIAL
- `👀` : AWAITING APPROVAL
- `🎉` : COMPLETE
- `❌` : ERROR

## Message format (required)
Use plain text, no code blocks.

- Left aligned
- Keep this frame:
  - `🤖 MISSION CONTROL`
  - `——————————————`
  - `🌸 powered by miyabi`

Template:

🤖 MISSION CONTROL
——————————————
📋 {mission}
⏱ {elapsed} ∣ 🧩 {done}/{total} agents ∣ {state}
- Issue: #{issue-number}
- Owner: SHUNSUKE AI
- Goal: {goal}

↳ {agent-a}: {status-a}
↳ {agent-b}: {status-b}
↳ {agent-c}: {status-c}

- Next: {next action}
——————————————
🌸 powered by miyabi

## Commands
Comment on Issue with:
- `/agent analyze`
- `/agent execute`
- `/agent review`
- `/agent status`
- `/task-start`
- `/task-plan`
- `/task-close`

## /task-start
/task-start
- Owner: SHUNSUKE AI
- Issue/Context: #<issue-number>
- Goal: <one-sentence objective>
- Scope: <files/areas>
- Completion Criteria: <what defines done>
- Risk: <none|low|medium|high>

## /task-plan
/task-plan
Execution plan:
- issue-analysis
- agent-execution (or agent-teams / ai-triad)
- git-workflow
- debugging-troubleshooting

## /task-close
/task-close
- Implemented: <summary>
- Validation: <tests/checks passed>
- Changes: <files changed>
- Risks / next steps: <follow-up>
- Notify: pushcut / telegram-buttons

## Reproducibility rules
1. Same header/footer for all missions.
2. Keep state and status updates deterministic.
3. Include `Issue`, `Goal`, `Status`, `Next action` every update.
4. For approvals, use explicit AWAITING state and user action.
5. On completion/error, close each mission with state summary and artifacts.
