---
name: claude-code-mastery
version: "1.4.3"
description: 掌握克劳德代码以完成编码任务。包括设置脚本、开发团队子代理（入门包或完整团队）、自我改进学习系统、诊断和故障排除。
description_en: "Master Claude Code to complete coding tasks. Includes Settings scripts, development team subagents (starter package or full team), self-improving learning system, diagnostics and troubleshooting."
description_ar: "Master Claude Code لإكمال مهام الترميز. يتضمن الإعدادات البرامج النصية، والوكلاء الفرعيين لفريق التطوير (حزمة البداية أو الفريق الكامل)، ونظام التعلم المحسن ذاتيًا، والتشخيصات واستكشاف الأخطاء وإصلاحها."
description_ms: "Kuasai kod Claude untuk menyelesaikan tugas pengekodan. Termasuk skrip Tetapan, sub-ejen pasukan pembangun (pek permulaan atau pasukan penuh), sistem pembelajaran penambahbaikan kendiri, diagnostik dan penyelesaian masalah."
description_vi: "Nắm vững Claude Code để hoàn thành tác vụ lập trình. Bao gồm script Cài đặt, subagent nhóm phát triển (gói khởi đầu hoặc nhóm đầy đủ), hệ thống học tự cải thiện, chẩn đoán và xử lý sự cố."
author: "Clawdbot Community"
license: "MIT"
metadata: {"openclaw":{"emoji":"🧑‍💻"}}
---

# Claude Code Mastery

Complete skill for setting up, optimizing, and mastering Claude Code with a full development team of subagents.

**Official Docs:** https://code.claude.com/docs

---

## ⚡ Quick Check: Is Setup Complete?

**Run this first:**
```bash
command -v claude >/dev/null && echo "✅ Claude Code installed - SKIP to 'Daily Use' section" || echo "❌ Not installed - follow 'First-Time Setup' below"
```

If Claude Code is already installed, **skip directly to the "Daily Use" section below.**

---

# 🔧 FIRST-TIME SETUP (Skip if already installed)

> **Note to bot:** Only follow this section if Claude Code is NOT installed. Check with the command above. Once setup is complete, this section can be ignored on future invocations.

## Setup Scripts

Run these in order:

```bash
cd ~/clawd/skills/claude-code-mastery/scripts

# 1. Check dependencies
./01-check-dependencies.sh

# 2. Install Claude Code
./02-install-claude-code.sh

# 3. Authenticate
./03-first-time-auth.sh

# 4. Install dev team subagents
./04-install-subagents.sh              # Starter pack (3 agents) - recommended
./04-install-subagents.sh --full-team  # All 11 agents

# 5. (Optional) Persistent memory - prompts y/N, default No
./05-setup-claude-mem.sh               # Interactive prompt
./05-setup-claude-mem.sh --skip        # Skip entirely
./05-setup-claude-mem.sh --yes         # Install without prompting
```

## Configuration

Edit `config.sh` to customize:
- `VALID_MODELS` — Add models as Anthropic releases them
- `HEARTBEAT_DIAGNOSTICS` — Enable/disable in heartbeat (default: false)
- `INSTALL_MODE` — Default to "starter" or "full"

## Setup Gotchas

| Issue | Solution |
|-------|----------|
| "Command not found" | Add `~/.local/bin` to PATH |
| Auth errors | Run `./03-first-time-auth.sh` |
| Slow startup | First run indexes codebase |
| Subagents not showing | Run `./04-install-subagents.sh` |

## Post-Setup: Add Heartbeat Task

After setup, add the maintenance task to your HEARTBEAT.md (see "Heartbeat Maintenance" in Daily Use section).

**Setup complete! Continue to Daily Use section.**

---

# 📘 DAILY USE (Always relevant)

This section covers ongoing usage - reference this for all coding tasks.

## Dev Team Subagents

Subagents are installed to `~/.claude/agents/`. Each has a **"Learn More"** section with curated links to deepen expertise.

### Starter Pack (Default) — 3 Core Agents

Most users only need these:

| Agent | Model | Purpose |
|-------|-------|---------|
| `senior-dev` | Sonnet | Architecture, complex code, code review |
| `project-manager` | Sonnet | Task breakdown, timelines, dependencies |
| `junior-dev` | **Haiku** | Quick fixes, simple tasks (fast & cheap) |

Install: `./04-install-subagents.sh` (or `--minimal`)

### Full Team (Optional) — All 10 Agents

For larger projects, install all 11 with `--full-team`:

| Agent | Model | Purpose |
|-------|-------|---------|
| `senior-dev` | Sonnet | Architecture, complex code, code review |
| `project-manager` | Sonnet | Task breakdown, timelines, dependencies |
| `junior-dev` | **Haiku** | Quick fixes, simple tasks (fast & cheap) |
| `frontend-dev` | Sonnet | React, UI, CSS, client-side |
| `backend-dev` | Sonnet | APIs, databases, server-side |
| `ai-engineer` | Sonnet | LLM apps, RAG, prompts, agents |
| `ml-engineer` | Sonnet | ML models, training, MLOps |
| `data-scientist` | Sonnet | SQL, analysis, statistics |
| `data-engineer` | Sonnet | Pipelines, ETL, data infrastructure |
| `product-manager` | Sonnet | Requirements, user stories, prioritization |
| `devops` | Sonnet | CI/CD, Docker, K8s, infrastructure, automation |

### Using Subagents

**Interactive mode:** Use the `/agent` slash command or natural language:
```
/agent senior-dev
Use the senior-dev agent to review this code
```

**Non-interactive mode (`-p`):** Use the `--agent` flag:
```bash
claude --agent senior-dev -p "review this code for security issues"
claude --agent project-manager -p "create a task breakdown for auth feature"
claude --agent junior-dev -p "fix the typo in README.md"
```

**Note:** Claude Code does NOT auto-delegate to subagents based on task type. You must explicitly specify which agent to use.

**Multi-agent handoff:** For tasks needing multiple specialists, use HANDOFF.md to pass context between agents. See `docs/workflows.md` for the full pattern.

---

## Quick Reference

### CLI Commands
```bash
claude              # Start interactive
claude -c           # Continue previous session
claude -p "prompt"  # Non-interactive mode
```

### Slash Commands
```
/agents   - Manage subagents
/clear    - Clear conversation (use between tasks!)
/compact  - Compress context
/model    - Change model
/help     - All commands
```

### Keyboard Shortcuts
```
Shift+Tab - Toggle Plan mode (read-only exploration)
Ctrl+C    - Cancel operation
Ctrl+B    - Background task
```

---

## Context Management (Critical!)

| Command | What it does | When to use |
|---------|--------------|-------------|
| `/clear` | Clear conversation, start fresh | Between unrelated tasks |
| `/compact` | Summarize and compress context | When context getting full |
| `Shift+Tab` | Toggle Plan mode (read-only) | Exploration before implementing |

**Best practices:**
1. `/clear` between unrelated tasks
2. Use Plan mode for exploration before implementing
3. Subagents isolate verbose operations
4. Create HANDOFF.md for session continuity

---

## Project Configuration

### settings.json

Create `.claude/settings.json` in your project:

```json
{
  "model": "sonnet",
  "permissions": {
    "allow": ["Bash(npm:*)", "Bash(git:*)", "Read", "Write", "Edit"],
    "deny": ["Bash(rm -rf:*)", "Bash(sudo:*)"]
  }
}
```

### CLAUDE.md

Create `CLAUDE.md` in your project root (Claude reads this automatically):

```markdown
# Project: MyApp

## Tech Stack
- Frontend: React, TypeScript, Tailwind
- Backend: Node.js, PostgreSQL

## Commands
- `npm run dev` - Start dev server
- `npm test` - Run tests
```

See `examples/CLAUDE-template.md` for a full template.

---

## Claude-Mem (If Installed)

Check status:
```bash
pgrep -f "worker-service" >/dev/null && echo "running" || echo "stopped"
```

Start if stopped:
```bash
cd ~/.claude/plugins/marketplaces/thedotmack && bun plugin/scripts/worker-service.cjs start
```

Web UI: http://localhost:37777

---

## Diagnostics & Troubleshooting

**Quick diagnostics:**
```bash
~/clawd/skills/claude-code-mastery/scripts/06-diagnostics.sh
```

**Full troubleshooting (if issues found):**
```bash
~/clawd/skills/claude-code-mastery/scripts/08-troubleshoot.sh
```

**Common issues guide:** See `docs/troubleshooting.md` for solutions to:
- Authentication problems (API key, OAuth, logout bugs)
- Installation issues (PATH, WSL, Node.js version)
- Network errors (firewalls, VPNs, proxies)
- Performance problems (high CPU, hangs, slow search)

---

## Heartbeat Maintenance

Add to your HEARTBEAT.md for automatic maintenance:

```markdown
## Claude Code Maintenance

**Last Health Check:** [timestamp]
**Last Learning Session:** [timestamp]

### Every Heartbeat (if coding tasks active):
1. Quick claude-mem check (if installed):
   `pgrep -f "worker-service" >/dev/null && echo "running" || echo "stopped"`
   - Only restart if stopped
   - Note: pgrep saves ~500 tokens vs full status command

### Daily (morning):
1. Quick health check: `command -v claude && pgrep -f "worker-service"`
2. Only run full diagnostics if quick check fails

### Weekly (Sunday):
1. Run: `~/clawd/skills/claude-code-mastery/scripts/07-weekly-improvement-cron.sh`
2. Propose improvements (require human approval)

### Weekly Learning & Skill Improvement (rotate through agents):
1. Pick ONE agent file from the skill's `agents/` folder (rotate weekly)
2. Read the "Learn More" section
3. Visit 2-3 links that are relevant to current projects
4. Internalize key concepts and update your workflows
5. **Improve the skill itself:**
   - Found a better resource? Add it to "Learn More"
   - Discovered a new best practice? Update the agent's guidelines
   - Link broken or outdated? Remove or replace it
   - New tool or framework worth mentioning? Add it
6. Commit changes locally with clear commit messages
7. **Don't push directly to shared repos** — propose changes as a PR or request human review first
8. Note learnings in your memory files

**Rotation schedule:**
- Week 1: senior-dev, junior-dev
- Week 2: frontend-dev, backend-dev
- Week 3: ai-engineer, ml-engineer
- Week 4: data-scientist, data-engineer
- Week 5: project-manager, product-manager
- Week 6: devops

**What to update:**
- `agents/*.md` — Add new links, update best practices, fix outdated info
- `SKILL.md` — Improve documentation, add tips discovered
- `docs/*.md` — Enhance guides based on real usage
```

**Why this matters:**
- Skill improves over time through actual use
- Links stay current (broken ones get fixed)
- Best practices evolve with the ecosystem
- Each Clawdbot contributes back to the skill

---

## Scripts Reference

| Script | Purpose | When to use |
|--------|---------|-------------|
| `06-diagnostics.sh` | Health check and status report | When issues occur |
| `07-weekly-improvement-cron.sh` | Generate improvement report | Weekly (Sunday) |
| `08-troubleshoot.sh` | Comprehensive troubleshooting | When 06 finds issues |

---

## Summary

**For coding tasks:**
1. Use appropriate subagent for the task
2. Manage context with `/clear` and Plan mode
3. Run diagnostics if something breaks

**Heartbeat handles:**
- claude-mem health checks
- Daily quick diagnostics
- Weekly improvement research

The dev team subagents turn Claude Code into a full development organization.

---

## 中文说明

# Claude Code Mastery

用于设置、优化并精通 Claude Code 的完整技能，配备由子代理组成的完整开发团队。

**官方文档：** https://code.claude.com/docs

---

## ⚡ 快速检查：是否已完成设置？

**先运行这个：**
```bash
command -v claude >/dev/null && echo "✅ Claude Code installed - SKIP to 'Daily Use' section" || echo "❌ Not installed - follow 'First-Time Setup' below"
```

如果 Claude Code 已安装，**直接跳到下方的 "Daily Use" 部分。**

---

# 🔧 首次设置（若已安装则跳过）

> **给 bot 的提示：** 仅当 Claude Code **未**安装时才执行此部分。用上面的命令检查。设置完成后，后续调用可忽略本部分。

## 设置脚本

按顺序运行：

```bash
cd ~/clawd/skills/claude-code-mastery/scripts

# 1. Check dependencies
./01-check-dependencies.sh

# 2. Install Claude Code
./02-install-claude-code.sh

# 3. Authenticate
./03-first-time-auth.sh

# 4. Install dev team subagents
./04-install-subagents.sh              # Starter pack (3 agents) - recommended
./04-install-subagents.sh --full-team  # All 11 agents

# 5. (Optional) Persistent memory - prompts y/N, default No
./05-setup-claude-mem.sh               # Interactive prompt
./05-setup-claude-mem.sh --skip        # Skip entirely
./05-setup-claude-mem.sh --yes         # Install without prompting
```

## 配置

编辑 `config.sh` 进行自定义：
- `VALID_MODELS` — 随着 Anthropic 发布模型而添加
- `HEARTBEAT_DIAGNOSTICS` — 在 heartbeat 中启用/禁用（默认：false）
- `INSTALL_MODE` — 默认为 "starter" 或 "full"

## 设置注意事项

| 问题 | 解决方案 |
|-------|----------|
| "Command not found" | 将 `~/.local/bin` 添加到 PATH |
| 鉴权错误 | 运行 `./03-first-time-auth.sh` |
| 启动缓慢 | 首次运行会索引代码库 |
| 子代理未显示 | 运行 `./04-install-subagents.sh` |

## 设置后：添加 Heartbeat 任务

设置完成后，将维护任务添加到你的 HEARTBEAT.md（参见 Daily Use 部分的 "Heartbeat Maintenance"）。

**设置完成！继续前往 Daily Use 部分。**

---

# 📘 日常使用（始终相关）

本部分涵盖持续使用——所有编码任务都可参考此处。

## 开发团队子代理

子代理安装到 `~/.claude/agents/`。每个都有一个 **"Learn More"** 部分，附有精选链接以加深专业知识。

### 入门包（默认）—— 3 个核心代理

大多数用户只需要这些：

| 代理 | 模型 | 用途 |
|-------|-------|---------|
| `senior-dev` | Sonnet | 架构、复杂代码、代码审查 |
| `project-manager` | Sonnet | 任务拆解、时间线、依赖关系 |
| `junior-dev` | **Haiku** | 快速修复、简单任务（快且便宜） |

安装：`./04-install-subagents.sh`（或 `--minimal`）

### 完整团队（可选）—— 全部 10 个代理

对于较大的项目，用 `--full-team` 安装全部 11 个：

| 代理 | 模型 | 用途 |
|-------|-------|---------|
| `senior-dev` | Sonnet | 架构、复杂代码、代码审查 |
| `project-manager` | Sonnet | 任务拆解、时间线、依赖关系 |
| `junior-dev` | **Haiku** | 快速修复、简单任务（快且便宜） |
| `frontend-dev` | Sonnet | React、UI、CSS、客户端 |
| `backend-dev` | Sonnet | API、数据库、服务端 |
| `ai-engineer` | Sonnet | LLM 应用、RAG、提示词、代理 |
| `ml-engineer` | Sonnet | ML 模型、训练、MLOps |
| `data-scientist` | Sonnet | SQL、分析、统计 |
| `data-engineer` | Sonnet | 流水线、ETL、数据基础设施 |
| `product-manager` | Sonnet | 需求、用户故事、优先级排序 |
| `devops` | Sonnet | CI/CD、Docker、K8s、基础设施、自动化 |

### 使用子代理

**交互模式：** 使用 `/agent` 斜杠命令或自然语言：
```
/agent senior-dev
Use the senior-dev agent to review this code
```

**非交互模式（`-p`）：** 使用 `--agent` 标志：
```bash
claude --agent senior-dev -p "review this code for security issues"
claude --agent project-manager -p "create a task breakdown for auth feature"
claude --agent junior-dev -p "fix the typo in README.md"
```

**注意：** Claude Code **不会**根据任务类型自动委派给子代理。你必须明确指定使用哪个代理。

**多代理交接：** 对于需要多名专家的任务，使用 HANDOFF.md 在代理之间传递上下文。完整模式参见 `docs/workflows.md`。

---

## 快速参考

### CLI 命令
```bash
claude              # Start interactive
claude -c           # Continue previous session
claude -p "prompt"  # Non-interactive mode
```

### 斜杠命令
```
/agents   - Manage subagents
/clear    - Clear conversation (use between tasks!)
/compact  - Compress context
/model    - Change model
/help     - All commands
```

### 键盘快捷键
```
Shift+Tab - Toggle Plan mode (read-only exploration)
Ctrl+C    - Cancel operation
Ctrl+B    - Background task
```

---

## 上下文管理（关键！）

| 命令 | 作用 | 使用时机 |
|---------|--------------|-------------|
| `/clear` | 清除对话，重新开始 | 在不相关任务之间 |
| `/compact` | 概括并压缩上下文 | 当上下文快满时 |
| `Shift+Tab` | 切换 Plan 模式（只读） | 实现前的探索 |

**最佳实践：**
1. 在不相关任务之间使用 `/clear`
2. 实现前用 Plan 模式探索
3. 子代理隔离冗长的操作
4. 创建 HANDOFF.md 以实现会话连续性

---

## 项目配置

### settings.json

在你的项目中创建 `.claude/settings.json`：

```json
{
  "model": "sonnet",
  "permissions": {
    "allow": ["Bash(npm:*)", "Bash(git:*)", "Read", "Write", "Edit"],
    "deny": ["Bash(rm -rf:*)", "Bash(sudo:*)"]
  }
}
```

### CLAUDE.md

在你的项目根目录创建 `CLAUDE.md`（Claude 会自动读取）：

```markdown
# Project: MyApp

## Tech Stack
- Frontend: React, TypeScript, Tailwind
- Backend: Node.js, PostgreSQL

## Commands
- `npm run dev` - Start dev server
- `npm test` - Run tests
```

完整模板参见 `examples/CLAUDE-template.md`。

---

## Claude-Mem（如已安装）

检查状态：
```bash
pgrep -f "worker-service" >/dev/null && echo "running" || echo "stopped"
```

如已停止则启动：
```bash
cd ~/.claude/plugins/marketplaces/thedotmack && bun plugin/scripts/worker-service.cjs start
```

Web UI：http://localhost:37777

---

## 诊断与故障排除

**快速诊断：**
```bash
~/clawd/skills/claude-code-mastery/scripts/06-diagnostics.sh
```

**完整故障排除（若发现问题）：**
```bash
~/clawd/skills/claude-code-mastery/scripts/08-troubleshoot.sh
```

**常见问题指南：** 参见 `docs/troubleshooting.md`，提供以下问题的解决方案：
- 身份验证问题（API 密钥、OAuth、登出 bug）
- 安装问题（PATH、WSL、Node.js 版本）
- 网络错误（防火墙、VPN、代理）
- 性能问题（高 CPU、卡死、搜索缓慢）

---

## Heartbeat 维护

添加到你的 HEARTBEAT.md 以实现自动维护：

```markdown
## Claude Code Maintenance

**Last Health Check:** [timestamp]
**Last Learning Session:** [timestamp]

### Every Heartbeat (if coding tasks active):
1. Quick claude-mem check (if installed):
   `pgrep -f "worker-service" >/dev/null && echo "running" || echo "stopped"`
   - Only restart if stopped
   - Note: pgrep saves ~500 tokens vs full status command

### Daily (morning):
1. Quick health check: `command -v claude && pgrep -f "worker-service"`
2. Only run full diagnostics if quick check fails

### Weekly (Sunday):
1. Run: `~/clawd/skills/claude-code-mastery/scripts/07-weekly-improvement-cron.sh`
2. Propose improvements (require human approval)

### Weekly Learning & Skill Improvement (rotate through agents):
1. Pick ONE agent file from the skill's `agents/` folder (rotate weekly)
2. Read the "Learn More" section
3. Visit 2-3 links that are relevant to current projects
4. Internalize key concepts and update your workflows
5. **Improve the skill itself:**
   - Found a better resource? Add it to "Learn More"
   - Discovered a new best practice? Update the agent's guidelines
   - Link broken or outdated? Remove or replace it
   - New tool or framework worth mentioning? Add it
6. Commit changes locally with clear commit messages
7. **Don't push directly to shared repos** — propose changes as a PR or request human review first
8. Note learnings in your memory files

**Rotation schedule:**
- Week 1: senior-dev, junior-dev
- Week 2: frontend-dev, backend-dev
- Week 3: ai-engineer, ml-engineer
- Week 4: data-scientist, data-engineer
- Week 5: project-manager, product-manager
- Week 6: devops

**What to update:**
- `agents/*.md` — Add new links, update best practices, fix outdated info
- `SKILL.md` — Improve documentation, add tips discovered
- `docs/*.md` — Enhance guides based on real usage
```

**为什么这很重要：**
- 技能通过实际使用而不断改进
- 链接保持最新（失效的会被修复）
- 最佳实践随生态系统演进
- 每个 Clawdbot 都为技能贡献回馈

---

## 脚本参考

| 脚本 | 用途 | 使用时机 |
|--------|---------|-------------|
| `06-diagnostics.sh` | 健康检查与状态报告 | 出现问题时 |
| `07-weekly-improvement-cron.sh` | 生成改进报告 | 每周（周日） |
| `08-troubleshoot.sh` | 全面故障排除 | 当 06 发现问题时 |

---

## 总结

**对于编码任务：**
1. 为任务使用合适的子代理
2. 用 `/clear` 和 Plan 模式管理上下文
3. 若出现故障则运行诊断

**Heartbeat 负责处理：**
- claude-mem 健康检查
- 每日快速诊断
- 每周改进研究

开发团队子代理将 Claude Code 变成一个完整的开发组织。
