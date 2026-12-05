---
name: claude-tmux-runner
description: Claude Code 具有 tmux 后端的并行任务管理器。用于同时运行多个 Claude Code 任务、监控进度和管理后台作业。当用户提到：Claude Code、后台任务、并行、tmux 时激活。
description_en: "Claude Code Parallel task manager with tmux backend. Used to run multiple Claude Code tasks at the same time, monitor progress and manage background jobs. Activate when user mentions: Claude Code, background tasks, parallel, tmux."
description_ar: "Claude مدير المهام الموازي للرمز مع الواجهة الخلفية tmux. يُستخدم لتشغيل مهام التعليمات البرمجية المتعددة Claude في نفس الوقت ومراقبة التقدم وإدارة وظائف الخلفية. يتم التنشيط عندما يذكر المستخدم: Claude الكود، مهام الخلفية، الموازي، tmux."
description_ms: "Pengurus tugas selari Claude Code dengan backend tmux. Digunakan untuk menjalankan berbilang tugas Claude Code serentak, memantau kemajuan dan mengurus tugas latar belakang. Aktif apabila pengguna menyebut: Claude Code, tugas latar belakang, selari, tmux."
description_vi: "Claude Code Trình quản lý tác vụ song song với backend tmux. Dùng để chạy đồng thời nhiều tác vụ Claude Code, theo dõi tiến độ và quản lý công việc nền. Kích hoạt khi người dùng nhắc đến: Claude Code, tác vụ nền, song song, tmux."
tools: Bash, Read, Write
---

# Claude Code tmux Runner

## Overview

Run multiple Claude Code tasks in parallel using tmux sessions. Non-blocking, background execution with status monitoring.

## Usage

### Start a Task

```bash
~/.openclaw/scripts/claude-tmux.sh start "Your task description" [task-name]
```

Examples:
```bash
~/.openclaw/scripts/claude-tmux.sh start "Write a Python auth module" auth
~/.openclaw/scripts/claude-tmux.sh start "Build a React component" ui
~/.openclaw/scripts/claude-tmux.sh start "Create a Go microservice" api
```

### List All Tasks

```bash
~/.openclaw/scripts/claude-tmux.sh list
```

### Check Task Status

```bash
~/.openclaw/scripts/claude-tmux.sh status <task-id>
```

### View Generated Files

```bash
~/.openclaw/scripts/claude-tmux.sh files
```

### Stop Tasks

```bash
~/.openclaw/scripts/claude-tmux.sh stop <task-id>
~/.openclaw/scripts/claude-tmux.sh stop-all
```

## Workflow

1. User says "use Claude Code xxx" → Optimize prompt → Show for approval
2. User confirms → Start background task → Return immediately
3. User can continue chatting → Non-blocking
4. User asks "how is Claude doing" → Check status → Return progress

## Industrial Code Standards

Generated code must include:

1. Complete error handling (try-catch, boundary checks)
2. Type annotations (TypeScript, Python type hints)
3. Documentation (JSDoc, docstring)
4. Unit tests (pytest, jest)
5. Performance considerations (time/space complexity)
6. Security best practices (input validation)
7. Maintainability (clear naming, modular)

## File Locations

- Script: `~/.openclaw/scripts/claude-tmux.sh`
- Logs: `~/.openclaw/logs/claude/`
- Files: `~/.openclaw/workspace/`
- State: `~/.openclaw/state/claude/`
