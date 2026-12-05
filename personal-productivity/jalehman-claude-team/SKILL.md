---
name: claude-team
description: 使用 claude-team MCP 服务器通过 iTerm2 协调多个 Claude Code 工作人员。使用 git 工作树生成工作人员、分配珠子问题、监控进度并协调并行开发工作。
description_en: "Use the claude-team MCP server to coordinate multiple Claude Code workers via iTerm2. Use the git work tree to generate workers, assign bead issues, monitor progress, and coordinate parallel development efforts."
description_ar: "استخدم خادم claude-team MCP لتنسيق عدة عمال كود Claude عبر iTerm2. استخدم شجرة عمل git لتوليد العمال، وتعيين مشكلات الخرزات، ومراقبة التقدم، وتنسيق جهود التطوير الموازية."
description_ms: "Gunakan pelayan claude-team MCP untuk menyelaraskan berbilang pekerja Claude Code melalui iTerm2. Hasilkan pekerja menggunakan worktree git, berikan isu manik, pantau kemajuan dan selaraskan usaha pembangunan selari."
description_vi: "Sử dụng máy chủ claude-team MCP để điều phối nhiều nhân viên Claude Code qua iTerm2. Tạo nhân viên bằng git worktree, giao vấn đề bead, giám sát tiến độ và điều phối công việc phát triển song song."
homepage: https://github.com/Martian-Engineering/claude-team
metadata: {"clawdbot":{"emoji":"👥","os":["darwin"],"requires":{"bins":["mcporter"]}}}
---

# Claude Team

Claude-team is an MCP server that lets you spawn and manage teams of Claude Code sessions via iTerm2. Each worker gets their own terminal pane, optional git worktree, and can be assigned beads issues.

## Why Use Claude Team?

- **Parallelism**: Fan out work to multiple agents working simultaneously
- **Context isolation**: Each worker has fresh context, keeps coordinator context clean
- **Visibility**: Real Claude Code sessions you can watch, interrupt, or take over
- **Git worktrees**: Each worker can have an isolated branch for their work

## ⚠️ Important Rule

**NEVER make code changes directly.** Always spawn workers for code changes. This keeps your context clean and provides proper git workflow with worktrees.

## Prerequisites

- macOS with iTerm2 (Python API enabled: Preferences → General → Magic → Enable Python API)
- claude-team MCP server configured in `~/.claude.json`

## Using via mcporter

All tools are called through `mcporter call claude-team.<tool>`:

```bash
mcporter call claude-team.list_workers
mcporter call claude-team.spawn_workers workers='[{"project_path":"/path/to/repo","bead":"cp-123"}]'
```

## Core Tools

### spawn_workers

Create new Claude Code worker sessions.

```bash
mcporter call claude-team.spawn_workers \
  workers='[{
    "project_path": "/path/to/repo",
    "bead": "cp-123",
    "annotation": "Fix auth bug",
    "use_worktree": true,
    "skip_permissions": true
  }]' \
  layout="auto"
```

**Worker config fields:**
- `project_path`: Required. Path to repo or "auto" (uses CLAUDE_TEAM_PROJECT_DIR)
- `bead`: Optional beads issue ID — worker will follow beads workflow
- `annotation`: Task description (shown on badge, used in branch name)
- `prompt`: Additional instructions (if no bead, this is their assignment)
- `use_worktree`: Create isolated git worktree (default: true)
- `skip_permissions`: Start with --dangerously-skip-permissions (default: false)
- `name`: Optional worker name override (auto-picks from themed sets otherwise)

**Layout options:**
- `"auto"`: Reuse existing claude-team windows, split into available space
- `"new"`: Always create fresh window (1-4 workers in grid layout)

### list_workers

See all managed workers:

```bash
mcporter call claude-team.list_workers
mcporter call claude-team.list_workers status_filter="ready"
```

Status values: `spawning`, `ready`, `busy`, `closed`

### message_workers

Send messages to one or more workers:

```bash
mcporter call claude-team.message_workers \
  session_ids='["Groucho"]' \
  message="Please also add unit tests" \
  wait_mode="none"
```

**wait_mode options:**
- `"none"`: Fire and forget (default)
- `"any"`: Return when any worker is idle
- `"all"`: Return when all workers are idle

### check_idle_workers / wait_idle_workers

Check or wait for workers to finish:

```bash
# Quick poll
mcporter call claude-team.check_idle_workers session_ids='["Groucho","Harpo"]'

# Blocking wait
mcporter call claude-team.wait_idle_workers \
  session_ids='["Groucho","Harpo"]' \
  mode="all" \
  timeout=600
```

### read_worker_logs

Get conversation history:

```bash
mcporter call claude-team.read_worker_logs \
  session_id="Groucho" \
  pages=2
```

### examine_worker

Get detailed status including conversation stats:

```bash
mcporter call claude-team.examine_worker session_id="Groucho"
```

### close_workers

Terminate workers when done:

```bash
mcporter call claude-team.close_workers session_ids='["Groucho","Harpo"]'
```

⚠️ **Worktree cleanup**: Workers with worktrees commit to ephemeral branches. After closing:
1. Review commits on the worker's branch
2. Merge or cherry-pick to a persistent branch
3. Delete the branch: `git branch -D <branch-name>`

### bd_help

Quick reference for beads commands:

```bash
mcporter call claude-team.bd_help
```

## Worker Identification

Workers can be referenced by any of:
- **Internal ID**: Short hex string (e.g., `3962c5c4`)
- **Terminal ID**: `iterm:UUID` format
- **Worker name**: Human-friendly name (e.g., `Groucho`, `Aragorn`)

## Workflow: Assigning a Beads Issue

```bash
# 1. Spawn worker with a bead assignment
mcporter call claude-team.spawn_workers \
  workers='[{
    "project_path": "/Users/phaedrus/Projects/myrepo",
    "bead": "proj-abc",
    "annotation": "Implement config schemas",
    "use_worktree": true,
    "skip_permissions": true
  }]'

# 2. Worker automatically:
#    - Creates worktree with branch named after bead
#    - Runs `bd show proj-abc` to understand the task
#    - Marks issue in_progress
#    - Implements the work
#    - Closes the issue
#    - Commits with issue reference

# 3. Monitor progress
mcporter call claude-team.check_idle_workers session_ids='["Groucho"]'
mcporter call claude-team.read_worker_logs session_id="Groucho"

# 4. When done, close and merge
mcporter call claude-team.close_workers session_ids='["Groucho"]'
# Then: git merge or cherry-pick from worker's branch
```

## Workflow: Parallel Fan-Out

```bash
# Spawn multiple workers for parallel tasks
mcporter call claude-team.spawn_workers \
  workers='[
    {"project_path": "auto", "bead": "cp-123", "annotation": "Auth module"},
    {"project_path": "auto", "bead": "cp-124", "annotation": "API routes"},
    {"project_path": "auto", "bead": "cp-125", "annotation": "Unit tests"}
  ]' \
  layout="new"

# Wait for all to complete
mcporter call claude-team.wait_idle_workers \
  session_ids='["Groucho","Harpo","Chico"]' \
  mode="all"

# Review and close
mcporter call claude-team.close_workers \
  session_ids='["Groucho","Harpo","Chico"]'
```

## Best Practices

1. **Use beads**: Assign `bead` IDs so workers follow proper issue workflow
2. **Use worktrees**: Keeps work isolated, enables parallel commits
3. **Skip permissions**: Workers need `skip_permissions: true` to write files
4. **Monitor, don't micromanage**: Let workers complete, then review
5. **Merge carefully**: Review worker branches before merging to main
6. **Close workers**: Always close when done to clean up worktrees

## HTTP Mode (Streamable HTTP Transport)

For persistent server operation, claude-team can run as an HTTP server. This keeps the MCP server running continuously with persistent state, avoiding cold starts.

### Starting the HTTP Server

Run the claude-team HTTP server directly:

```bash
# From the claude-team directory
uv run python -m claude_team_mcp --http --port 8766

# Or specify the directory explicitly
uv run --directory /path/to/claude-team python -m claude_team_mcp --http --port 8766
```

For automatic startup on login, use launchd (see the "launchd Auto-Start" section below).

### mcporter.json Configuration

Once the HTTP server is running, configure mcporter to connect to it. Create `~/.mcporter/mcporter.json`:

```json
{
  "mcpServers": {
    "claude-team": {
      "transport": "streamable-http",
      "url": "http://127.0.0.1:8766/mcp",
      "lifecycle": "keep-alive"
    }
  }
}
```

### Benefits of HTTP Mode

- **Persistent state**: Worker registry survives across CLI invocations
- **Faster responses**: No Python environment startup on each call
- **External access**: Can be accessed by cron jobs, scripts, or other tools
- **Session recovery**: Server tracks sessions even if coordinator disconnects

### Connecting from Claude Code

Update your `.mcp.json` to use HTTP transport:

```json
{
  "mcpServers": {
    "claude-team": {
      "transport": "streamable-http",
      "url": "http://127.0.0.1:8766/mcp"
    }
  }
}
```

## launchd Auto-Start

To automatically start the claude-team server on login, use the bundled setup script.

### Quick Setup

Run the setup script from the skill's assets directory:

```bash
# From the skill directory
./assets/setup.sh

# Or specify a custom claude-team location
CLAUDE_TEAM_DIR=/path/to/claude-team ./assets/setup.sh
```

### What the Setup Does

The setup script:
1. Detects your `uv` installation path
2. Creates the log directory at `~/.claude-team/logs/`
3. Generates a launchd plist from `assets/com.claude-team.plist.template`
4. Installs it to `~/Library/LaunchAgents/com.claude-team.plist`
5. Loads the service to start immediately

The plist template uses `uv run` to start the HTTP server on port 8766, configured for iTerm2 Python API access (Aqua session type).

### Managing the Service

```bash
# Stop the service
launchctl unload ~/Library/LaunchAgents/com.claude-team.plist

# Restart (re-run setup)
./assets/setup.sh

# Check if running
launchctl list | grep claude-team

# View logs
tail -f ~/.claude-team/logs/stdout.log
tail -f ~/.claude-team/logs/stderr.log
```

### Troubleshooting launchd

```bash
# Check for load errors
launchctl print gui/$UID/com.claude-team

# Force restart
launchctl kickstart -k gui/$UID/com.claude-team

# Remove and reload (if plist changed)
launchctl bootout gui/$UID/com.claude-team
launchctl bootstrap gui/$UID ~/Library/LaunchAgents/com.claude-team.plist
```

## Cron Integration

For background monitoring and notifications, claude-team supports cron-based worker tracking.

### Worker Tracking File

Claude-team writes worker state to `~/.claude-team/memory/worker-tracking.json`:

```json
{
  "workers": {
    "Groucho": {
      "session_id": "3962c5c4",
      "bead": "cp-123",
      "annotation": "Fix auth bug",
      "status": "busy",
      "project_path": "/Users/phaedrus/Projects/myrepo",
      "started_at": "2025-01-05T10:30:00Z",
      "last_activity": "2025-01-05T11:45:00Z"
    },
    "Harpo": {
      "session_id": "a1b2c3d4",
      "bead": "cp-124",
      "annotation": "Add API routes",
      "status": "idle",
      "project_path": "/Users/phaedrus/Projects/myrepo",
      "started_at": "2025-01-05T10:30:00Z",
      "last_activity": "2025-01-05T11:50:00Z",
      "completed_at": "2025-01-05T11:50:00Z"
    }
  },
  "last_updated": "2025-01-05T11:50:00Z"
}
```

### Cron Job for Monitoring Completions

Create a monitoring script at `~/.claude-team/scripts/check-workers.sh`:

```bash
#!/bin/bash
# Check for completed workers and send notifications

TRACKING_FILE="$HOME/.claude-team/memory/worker-tracking.json"
NOTIFIED_FILE="$HOME/.claude-team/memory/notified-workers.json"
TELEGRAM_BOT_TOKEN="${TELEGRAM_BOT_TOKEN}"
TELEGRAM_CHAT_ID="${TELEGRAM_CHAT_ID}"

# Exit if tracking file doesn't exist
[ -f "$TRACKING_FILE" ] || exit 0

# Initialize notified file if needed
[ -f "$NOTIFIED_FILE" ] || echo '{"notified":[]}' > "$NOTIFIED_FILE"

# Find idle workers that haven't been notified
IDLE_WORKERS=$(jq -r '
  .workers | to_entries[] |
  select(.value.status == "idle") |
  .key
' "$TRACKING_FILE")

for worker in $IDLE_WORKERS; do
  # Check if already notified
  ALREADY_NOTIFIED=$(jq -r --arg w "$worker" '.notified | index($w) != null' "$NOTIFIED_FILE")

  if [ "$ALREADY_NOTIFIED" = "false" ]; then
    # Get worker details
    BEAD=$(jq -r --arg w "$worker" '.workers[$w].bead // "no-bead"' "$TRACKING_FILE")
    ANNOTATION=$(jq -r --arg w "$worker" '.workers[$w].annotation // "no annotation"' "$TRACKING_FILE")

    # Send Telegram notification
    MESSAGE="🤖 Worker *${worker}* completed
📋 Bead: \`${BEAD}\`
📝 ${ANNOTATION}"

    curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
      -d chat_id="$TELEGRAM_CHAT_ID" \
      -d text="$MESSAGE" \
      -d parse_mode="Markdown" > /dev/null

    # Mark as notified
    jq --arg w "$worker" '.notified += [$w]' "$NOTIFIED_FILE" > "${NOTIFIED_FILE}.tmp"
    mv "${NOTIFIED_FILE}.tmp" "$NOTIFIED_FILE"
  fi
done
```

Make it executable:

```bash
chmod +x ~/.claude-team/scripts/check-workers.sh
```

### Crontab Entry

Add to crontab (`crontab -e`):

```cron
# Check claude-team workers every 2 minutes
*/2 * * * * TELEGRAM_BOT_TOKEN="your-bot-token" TELEGRAM_CHAT_ID="your-chat-id" ~/.claude-team/scripts/check-workers.sh
```

### Environment Setup

Set Telegram credentials in your shell profile (`~/.zshrc`):

```bash
export TELEGRAM_BOT_TOKEN="123456789:ABCdefGHIjklMNOpqrsTUVwxyz"
export TELEGRAM_CHAT_ID="-1001234567890"
```

### Alternative: Using clawdbot for Notifications

If you have clawdbot configured, you can send notifications through it instead:

```bash
# In check-workers.sh, replace the curl command with:
clawdbot send --to "$TELEGRAM_CHAT_ID" --message "$MESSAGE" --provider telegram
```

### Clearing Notification State

When starting a fresh batch of workers, clear the notified list:

```bash
echo '{"notified":[]}' > ~/.claude-team/memory/notified-workers.json
```

---

## 中文说明

# Claude Team

Claude-team 是一个 MCP 服务器，让你通过 iTerm2 生成和管理多个 Claude Code 会话团队。每个工作者都拥有自己的终端窗格、可选的 git worktree，并可被分配 beads 问题。

## 为什么使用 Claude Team？

- **并行性**：将工作分散给多个同时工作的代理
- **上下文隔离**：每个工作者都有全新的上下文，保持协调者上下文干净
- **可见性**：真实的 Claude Code 会话，你可以观看、打断或接管
- **Git worktrees**：每个工作者都可以为其工作拥有一个隔离的分支

## ⚠️ 重要规则

**绝不直接修改代码。** 始终为代码更改生成工作者。这能保持你的上下文干净，并通过 worktrees 提供恰当的 git 工作流。

## 前提条件

- 安装了 iTerm2 的 macOS（启用 Python API：Preferences → General → Magic → Enable Python API）
- 在 `~/.claude.json` 中配置 claude-team MCP 服务器

## 通过 mcporter 使用

所有工具都通过 `mcporter call claude-team.<tool>` 调用：

```bash
mcporter call claude-team.list_workers
mcporter call claude-team.spawn_workers workers='[{"project_path":"/path/to/repo","bead":"cp-123"}]'
```

## 核心工具

### spawn_workers

创建新的 Claude Code 工作者会话。

```bash
mcporter call claude-team.spawn_workers \
  workers='[{
    "project_path": "/path/to/repo",
    "bead": "cp-123",
    "annotation": "Fix auth bug",
    "use_worktree": true,
    "skip_permissions": true
  }]' \
  layout="auto"
```

**工作者配置字段：**
- `project_path`：必填。仓库路径或 "auto"（使用 CLAUDE_TEAM_PROJECT_DIR）
- `bead`：可选的 beads 问题 ID——工作者将遵循 beads 工作流
- `annotation`：任务描述（显示在徽章上，用于分支名）
- `prompt`：附加指令（如无 bead，这就是其任务分配）
- `use_worktree`：创建隔离的 git worktree（默认：true）
- `skip_permissions`：以 --dangerously-skip-permissions 启动（默认：false）
- `name`：可选的工作者名称覆盖（否则从主题集自动选取）

**布局选项：**
- `"auto"`：复用现有的 claude-team 窗口，分割到可用空间
- `"new"`：始终创建全新窗口（网格布局中 1-4 个工作者）

### list_workers

查看所有受管的工作者：

```bash
mcporter call claude-team.list_workers
mcporter call claude-team.list_workers status_filter="ready"
```

状态值：`spawning`、`ready`、`busy`、`closed`

### message_workers

向一个或多个工作者发送消息：

```bash
mcporter call claude-team.message_workers \
  session_ids='["Groucho"]' \
  message="Please also add unit tests" \
  wait_mode="none"
```

**wait_mode 选项：**
- `"none"`：发送后不等待（默认）
- `"any"`：任一工作者空闲时返回
- `"all"`：所有工作者空闲时返回

### check_idle_workers / wait_idle_workers

检查或等待工作者完成：

```bash
# Quick poll
mcporter call claude-team.check_idle_workers session_ids='["Groucho","Harpo"]'

# Blocking wait
mcporter call claude-team.wait_idle_workers \
  session_ids='["Groucho","Harpo"]' \
  mode="all" \
  timeout=600
```

### read_worker_logs

获取对话历史：

```bash
mcporter call claude-team.read_worker_logs \
  session_id="Groucho" \
  pages=2
```

### examine_worker

获取包含对话统计的详细状态：

```bash
mcporter call claude-team.examine_worker session_id="Groucho"
```

### close_workers

完成后终止工作者：

```bash
mcporter call claude-team.close_workers session_ids='["Groucho","Harpo"]'
```

⚠️ **Worktree 清理**：带有 worktree 的工作者会提交到临时分支。关闭后：
1. 审查工作者分支上的提交
2. 合并或 cherry-pick 到持久分支
3. 删除分支：`git branch -D <branch-name>`

### bd_help

beads 命令的快速参考：

```bash
mcporter call claude-team.bd_help
```

## 工作者标识

工作者可以通过以下任一方式引用：
- **内部 ID**：短十六进制字符串（如 `3962c5c4`）
- **终端 ID**：`iterm:UUID` 格式
- **工作者名称**：人类友好的名称（如 `Groucho`、`Aragorn`）

## 工作流：分配 Beads 问题

```bash
# 1. Spawn worker with a bead assignment
mcporter call claude-team.spawn_workers \
  workers='[{
    "project_path": "/Users/phaedrus/Projects/myrepo",
    "bead": "proj-abc",
    "annotation": "Implement config schemas",
    "use_worktree": true,
    "skip_permissions": true
  }]'

# 2. Worker automatically:
#    - Creates worktree with branch named after bead
#    - Runs `bd show proj-abc` to understand the task
#    - Marks issue in_progress
#    - Implements the work
#    - Closes the issue
#    - Commits with issue reference

# 3. Monitor progress
mcporter call claude-team.check_idle_workers session_ids='["Groucho"]'
mcporter call claude-team.read_worker_logs session_id="Groucho"

# 4. When done, close and merge
mcporter call claude-team.close_workers session_ids='["Groucho"]'
# Then: git merge or cherry-pick from worker's branch
```

## 工作流：并行扇出

```bash
# Spawn multiple workers for parallel tasks
mcporter call claude-team.spawn_workers \
  workers='[
    {"project_path": "auto", "bead": "cp-123", "annotation": "Auth module"},
    {"project_path": "auto", "bead": "cp-124", "annotation": "API routes"},
    {"project_path": "auto", "bead": "cp-125", "annotation": "Unit tests"}
  ]' \
  layout="new"

# Wait for all to complete
mcporter call claude-team.wait_idle_workers \
  session_ids='["Groucho","Harpo","Chico"]' \
  mode="all"

# Review and close
mcporter call claude-team.close_workers \
  session_ids='["Groucho","Harpo","Chico"]'
```

## 最佳实践

1. **使用 beads**：分配 `bead` ID，使工作者遵循恰当的问题工作流
2. **使用 worktrees**：保持工作隔离，启用并行提交
3. **跳过权限**：工作者需要 `skip_permissions: true` 才能写文件
4. **监控，而非微管理**：让工作者完成，然后审查
5. **谨慎合并**：合并到 main 之前审查工作者分支
6. **关闭工作者**：完成后始终关闭以清理 worktrees

## HTTP 模式（可流式 HTTP 传输）

对于持久化的服务器运行，claude-team 可以作为 HTTP 服务器运行。这能让 MCP 服务器持续运行并保持持久状态，避免冷启动。

### 启动 HTTP 服务器

直接运行 claude-team HTTP 服务器：

```bash
# From the claude-team directory
uv run python -m claude_team_mcp --http --port 8766

# Or specify the directory explicitly
uv run --directory /path/to/claude-team python -m claude_team_mcp --http --port 8766
```

要在登录时自动启动，请使用 launchd（参见下方"launchd 自动启动"部分）。

### mcporter.json 配置

HTTP 服务器运行后，配置 mcporter 连接到它。创建 `~/.mcporter/mcporter.json`：

```json
{
  "mcpServers": {
    "claude-team": {
      "transport": "streamable-http",
      "url": "http://127.0.0.1:8766/mcp",
      "lifecycle": "keep-alive"
    }
  }
}
```

### HTTP 模式的好处

- **持久状态**：工作者注册表在 CLI 调用之间存活
- **更快响应**：每次调用无需启动 Python 环境
- **外部访问**：可被 cron 任务、脚本或其他工具访问
- **会话恢复**：即使协调者断开连接，服务器仍跟踪会话

### 从 Claude Code 连接

更新你的 `.mcp.json` 以使用 HTTP 传输：

```json
{
  "mcpServers": {
    "claude-team": {
      "transport": "streamable-http",
      "url": "http://127.0.0.1:8766/mcp"
    }
  }
}
```

## launchd 自动启动

要在登录时自动启动 claude-team 服务器，请使用捆绑的设置脚本。

### 快速设置

从技能的 assets 目录运行设置脚本：

```bash
# From the skill directory
./assets/setup.sh

# Or specify a custom claude-team location
CLAUDE_TEAM_DIR=/path/to/claude-team ./assets/setup.sh
```

### 设置脚本的作用

设置脚本：
1. 检测你的 `uv` 安装路径
2. 在 `~/.claude-team/logs/` 创建日志目录
3. 从 `assets/com.claude-team.plist.template` 生成 launchd plist
4. 将其安装到 `~/Library/LaunchAgents/com.claude-team.plist`
5. 加载服务以立即启动

plist 模板使用 `uv run` 在端口 8766 上启动 HTTP 服务器，配置为可访问 iTerm2 Python API（Aqua 会话类型）。

### 管理服务

```bash
# Stop the service
launchctl unload ~/Library/LaunchAgents/com.claude-team.plist

# Restart (re-run setup)
./assets/setup.sh

# Check if running
launchctl list | grep claude-team

# View logs
tail -f ~/.claude-team/logs/stdout.log
tail -f ~/.claude-team/logs/stderr.log
```

### launchd 故障排查

```bash
# Check for load errors
launchctl print gui/$UID/com.claude-team

# Force restart
launchctl kickstart -k gui/$UID/com.claude-team

# Remove and reload (if plist changed)
launchctl bootout gui/$UID/com.claude-team
launchctl bootstrap gui/$UID ~/Library/LaunchAgents/com.claude-team.plist
```

## Cron 集成

对于后台监控和通知，claude-team 支持基于 cron 的工作者跟踪。

### 工作者跟踪文件

Claude-team 将工作者状态写入 `~/.claude-team/memory/worker-tracking.json`：

```json
{
  "workers": {
    "Groucho": {
      "session_id": "3962c5c4",
      "bead": "cp-123",
      "annotation": "Fix auth bug",
      "status": "busy",
      "project_path": "/Users/phaedrus/Projects/myrepo",
      "started_at": "2025-01-05T10:30:00Z",
      "last_activity": "2025-01-05T11:45:00Z"
    },
    "Harpo": {
      "session_id": "a1b2c3d4",
      "bead": "cp-124",
      "annotation": "Add API routes",
      "status": "idle",
      "project_path": "/Users/phaedrus/Projects/myrepo",
      "started_at": "2025-01-05T10:30:00Z",
      "last_activity": "2025-01-05T11:50:00Z",
      "completed_at": "2025-01-05T11:50:00Z"
    }
  },
  "last_updated": "2025-01-05T11:50:00Z"
}
```

### 监控完成情况的 Cron 任务

在 `~/.claude-team/scripts/check-workers.sh` 创建监控脚本：

```bash
#!/bin/bash
# Check for completed workers and send notifications

TRACKING_FILE="$HOME/.claude-team/memory/worker-tracking.json"
NOTIFIED_FILE="$HOME/.claude-team/memory/notified-workers.json"
TELEGRAM_BOT_TOKEN="${TELEGRAM_BOT_TOKEN}"
TELEGRAM_CHAT_ID="${TELEGRAM_CHAT_ID}"

# Exit if tracking file doesn't exist
[ -f "$TRACKING_FILE" ] || exit 0

# Initialize notified file if needed
[ -f "$NOTIFIED_FILE" ] || echo '{"notified":[]}' > "$NOTIFIED_FILE"

# Find idle workers that haven't been notified
IDLE_WORKERS=$(jq -r '
  .workers | to_entries[] |
  select(.value.status == "idle") |
  .key
' "$TRACKING_FILE")

for worker in $IDLE_WORKERS; do
  # Check if already notified
  ALREADY_NOTIFIED=$(jq -r --arg w "$worker" '.notified | index($w) != null' "$NOTIFIED_FILE")

  if [ "$ALREADY_NOTIFIED" = "false" ]; then
    # Get worker details
    BEAD=$(jq -r --arg w "$worker" '.workers[$w].bead // "no-bead"' "$TRACKING_FILE")
    ANNOTATION=$(jq -r --arg w "$worker" '.workers[$w].annotation // "no annotation"' "$TRACKING_FILE")

    # Send Telegram notification
    MESSAGE="🤖 Worker *${worker}* completed
📋 Bead: \`${BEAD}\`
📝 ${ANNOTATION}"

    curl -s -X POST "https://api.telegram.org/bot${TELEGRAM_BOT_TOKEN}/sendMessage" \
      -d chat_id="$TELEGRAM_CHAT_ID" \
      -d text="$MESSAGE" \
      -d parse_mode="Markdown" > /dev/null

    # Mark as notified
    jq --arg w "$worker" '.notified += [$w]' "$NOTIFIED_FILE" > "${NOTIFIED_FILE}.tmp"
    mv "${NOTIFIED_FILE}.tmp" "$NOTIFIED_FILE"
  fi
done
```

使其可执行：

```bash
chmod +x ~/.claude-team/scripts/check-workers.sh
```

### Crontab 条目

添加到 crontab（`crontab -e`）：

```cron
# Check claude-team workers every 2 minutes
*/2 * * * * TELEGRAM_BOT_TOKEN="your-bot-token" TELEGRAM_CHAT_ID="your-chat-id" ~/.claude-team/scripts/check-workers.sh
```

### 环境设置

在你的 shell 配置文件（`~/.zshrc`）中设置 Telegram 凭据：

```bash
export TELEGRAM_BOT_TOKEN="123456789:ABCdefGHIjklMNOpqrsTUVwxyz"
export TELEGRAM_CHAT_ID="-1001234567890"
```

### 替代方案：使用 clawdbot 发送通知

如果你已配置 clawdbot，可以改用它发送通知：

```bash
# In check-workers.sh, replace the curl command with:
clawdbot send --to "$TELEGRAM_CHAT_ID" --message "$MESSAGE" --provider telegram
```

### 清除通知状态

启动一批新工作者时，清除已通知列表：

```bash
echo '{"notified":[]}' > ~/.claude-team/memory/notified-workers.json
```
