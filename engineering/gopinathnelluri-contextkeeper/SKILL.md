---
name: contextkeeper
description: ContextKeeper — AI 代理的安全项目状态跟踪。使用经过验证的输入手动创建检查点。没有后台进程，没有 PID 操作，没有命令执行。
metadata:
  openclaw:
    requires:
      bins: []
    install: []
---

# ContextKeeper 🔮

> Safe project state tracking for AI agents

Keeps track of what you're working on across sessions. Create checkpoints manually, view status in dashboard.

---

## Security

| Risk | Mitigation |
|------|------------|
| Remote Code Execution | No command substitution with user data |
| PID manipulation | No PID files, no process management |
| Background processes | No watchers, no daemons |
| Injection attacks | Input validated and escaped |

---

## Scripts

Two simple foreground scripts:

| Script | Purpose |
|--------|---------|
| `ckpt.sh` | Create checkpoint with message |
| `dashboard.sh` | View project status |

---

## Usage

```bash
# Create checkpoint
./ckpt.sh "Fixed auth issue"

# View status
./dashboard.sh
```

---

## Requirements

- bash
- git (for project detection)

---

**Part of:** [TheOrionAI](https://github.com/TheOrionAI)
