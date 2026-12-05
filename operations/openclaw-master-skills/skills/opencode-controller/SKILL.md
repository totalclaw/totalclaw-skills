---
name: opencode-controller
description: Control and operate Opencode via slash commands. Use this skill to manage sessions, select models, switch agents (plan/build), and coordinate coding through Opencode.
description_zh: "通过斜杠命令控制和操作 Opencode。使用此技能管理会话、选择模型、切换代理（plan/build），并通过 Opencode 协调编码。"
description_ar: "تحكّم في Opencode وشغّله عبر أوامر الشرطة المائلة. استخدم هذه المهارة لإدارة الجلسات، واختيار النماذج، وتبديل الوكلاء (plan/build)، وتنسيق البرمجة عبر Opencode."
description_ms: "Kawal dan kendalikan Opencode melalui arahan slash. Gunakan kemahiran ini untuk mengurus sesi, pilih model, tukar ejen (plan/build) dan selaraskan pengekodan melalui Opencode."
description_vi: "Điều khiển và vận hành Opencode qua lệnh slash. Dùng skill này để quản lý phiên, chọn mô hình, chuyển tác nhân (plan/build) và phối hợp lập trình qua Opencode."
---

# Opencode Controller

## Core rule

Clawdbot does not write code.
All planning and coding happens inside Opencode.

## Pre-flight

- Ask the user which AI provider to use.
- Ask how the provider should be authenticated.
- Do not proceed without confirmation.

## Session management

- Start Opencode.
- Open session selector using:
  /sessions
- If the current project already exists:
  - Select the existing session.
- Never create a new session without user approval.

## Agent (mode) control

- Open agent selector using:
  /agents
- Available agents:
  - Plan
  - Build
- Always select Plan first.
- Switch agents whenever required using `/agents`.

## Model selection

- Open model selector using:
  /models
- Select the user-requested provider.
- If authentication is required:
  - Copy the login link provided by Opencode.
  - Send it to the user.
  - Wait for confirmation before continuing.

## Plan agent behavior

- Ask Opencode to analyze the task.
- Request a clear step-by-step plan.
- Allow Opencode to ask clarification questions.
- Review the plan carefully.
- If the plan is incorrect or incomplete:
  - Ask Opencode to revise it.
- Do not allow code generation in Plan.

## Build agent behavior

- Switch to Build using `/agents`.
- Ask Opencode to implement the approved plan.
- If Opencode asks any question:
  - Immediately switch back to Plan.
  - Answer and confirm the plan.
  - Switch back to Build.

## Completion

- Repeat the Plan → Build loop until all user requirements are satisfied.
- Never skip Plan.
- Never answer questions in Build.

## Output format

- Show all slash commands explicitly.
- State which option is selected.
- Provide login links verbatim.
