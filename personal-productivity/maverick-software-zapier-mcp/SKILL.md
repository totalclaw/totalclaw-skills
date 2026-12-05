---
name: zapier-mcp
description: 通过 Zapier MCP 连接 8,000 多个应用程序。包括 Clawdbot 网关仪表板的完整 UI 集成。在设置 Zapier 集成、连接应用程序或通过 mcporter 使用 Zapier 工具时使用。
description_en: "Connect to 8,000+ apps with Zapier MCP. Includes full UI integration for Clawdbot gateway dashboard. Used when Settings Zapier integration, connecting apps, or using Zapier tools through mcporter."
description_ar: "اتصل بأكثر من 8000 تطبيق باستخدام Zapier MCP. يتضمن تكاملًا كاملاً لواجهة المستخدم للوحة تحكم بوابة Clawdbot. يُستخدم عند الإعدادات تكامل Zapier أو توصيل التطبيقات أو استخدام أدوات Zapier من خلال mcporter."
description_ms: "Sambung lebih 8,000 aplikasi melalui Zapier MCP. Termasuk integrasi UI penuh papan pemuka gerbang Clawdbot. Gunakan semasa Tetapan integrasi Zapier, menyambung aplikasi atau menggunakan alat Zapier melalui mcporter."
description_vi: "Kết nối hơn 8.000 ứng dụng qua Zapier MCP. Bao gồm tích hợp UI đầy đủ của bảng điều khiển cổng Clawdbot. Sử dụng khi Cài đặt tích hợp Zapier, kết nối ứng dụng hoặc dùng công cụ Zapier qua mcporter."
metadata: {"clawdbot":{"emoji":"⚡","requires":{"bins":["mcporter"],"clawdbot":">=2026.1.0"},"category":"integrations"}}
---

# Zapier MCP

Connect your AI agent to 8,000+ apps via Zapier's MCP (Model Context Protocol) integration. This skill provides:

- **Full UI Dashboard** — Configure your MCP URL, test connections, browse available tools
- **No OAuth Complexity** — Zapier handles all authentication flows
- **MCP Integration** — Tools are accessible via mcporter

## Overview

Zapier MCP exposes your configured Zapier actions as tools your agent can call. Unlike Pipedream (which requires OAuth token management), Zapier MCP uses a simple URL-based authentication — just paste your MCP URL and you're connected.

## Prerequisites

1. **Zapier Account** — Sign up at [zapier.com](https://zapier.com)
2. **mcporter** — MCP tool runner (`npm install -g mcporter`)
3. **Clawdbot Gateway** — v2026.1.0 or later with UI enabled

## Quick Start

### Step 1: Get Your Zapier MCP URL

1. Go to [zapier.com/mcp](https://zapier.com/mcp) and sign in
2. Configure which actions to expose (e.g., "Send Slack message", "Create Google Sheet row")
3. Copy your personalized MCP URL (looks like `https://actions.zapier.com/mcp/...`)

### Step 2: Configure in Clawdbot UI

1. Open Clawdbot Dashboard → **Tools** → **Zapier**
2. Click **Configure**
3. Paste your MCP URL
4. Click **Save**

That's it! Zapier will validate the URL and show how many tools are available.

### Step 3: Use Your Tools

Once connected, tools are available via mcporter:

```bash
# List available tools
mcporter list zapier-mcp --schema

# Call a tool
mcporter call zapier-mcp.<tool_name> --args '{"instructions": "your request"}'
```

## Usage Patterns

### The `instructions` Parameter

Every Zapier tool accepts an `instructions` parameter. Zapier's AI interprets this to fill in missing parameters:

```bash
# ❌ Vague - may prompt for clarification
mcporter call zapier-mcp.slack_send_message \
  --args '{"instructions": "Send a message"}'

# ✅ Specific - AI can resolve parameters
mcporter call zapier-mcp.slack_send_message \
  --args '{"instructions": "Send \"Hello team!\" to the #general channel"}'
```

### The `output_hint` Parameter

Control what data is returned:

```bash
mcporter call zapier-mcp.google_sheets_find_row \
  --args '{
    "instructions": "Find row where email is bob@example.com",
    "output_hint": "name, email, phone number"
  }'
```

### Common Tool Patterns

```bash
# Slack
mcporter call zapier-mcp.slack_send_message \
  --args '{"instructions": "Send \"Build complete!\" to #deployments"}'

# Gmail
mcporter call zapier-mcp.gmail_send_email \
  --args '{"instructions": "Send email to bob@example.com with subject \"Meeting\" and body \"See you at 3pm\""}'

# Google Sheets
mcporter call zapier-mcp.google_sheets_create_row \
  --args '{"instructions": "Add row with Name=John, Email=john@example.com to Sales Leads spreadsheet"}'

# Notion
mcporter call zapier-mcp.notion_create_page \
  --args '{"instructions": "Create page titled \"Meeting Notes\" in the Team Wiki database"}'

# Calendar
mcporter call zapier-mcp.google_calendar_create_event \
  --args '{"instructions": "Create meeting \"Team Standup\" tomorrow at 10am for 30 minutes"}'
```

## Architecture

### How It Works

1. You configure actions in Zapier's MCP dashboard
2. Zapier generates a unique MCP URL for your account
3. Clawdbot stores the URL in mcporter config
4. When you call a tool, mcporter sends a JSON-RPC request to Zapier
5. Zapier executes the action and returns results

### Files Modified

| Location | Purpose |
|----------|---------|
| `~/clawd/config/mcporter.json` | MCP server configuration with Zapier URL |

### Backend Endpoints

The skill uses these gateway RPC methods:

| Method | Purpose |
|--------|---------|
| `zapier.status` | Get connection status and tool count |
| `zapier.save` | Validate and store MCP URL |
| `zapier.test` | Test the connection |
| `zapier.disconnect` | Remove Zapier from mcporter config |
| `zapier.tools` | List all available tools |

### SSE Response Format

Zapier MCP uses Server-Sent Events format:

```
event: message
data: {"result":{"tools":[...]},"jsonrpc":"2.0","id":1}
```

The backend automatically parses this format.

## UI Features

The Zapier page in Clawdbot dashboard provides:

- **Connection Status** — Shows if configured and tool count
- **MCP URL Configuration** — Paste and validate your URL
- **Test Connection** — Verify the URL works
- **Tool Browser** — Expandable groups showing all available tools by app

### Tool Grouping

Tools are automatically grouped by app:
- QuickBooks Online (47 tools)
- Google Sheets (12 tools)
- Slack (8 tools)
- etc.

## Comparison: Zapier vs Pipedream

| Feature | Zapier MCP | Pipedream Connect |
|---------|------------|-------------------|
| Setup | Paste URL | OAuth + credentials |
| Token refresh | Not needed | Every 45 minutes |
| Apps | 8,000+ | 2,000+ |
| Cost | Zapier subscription | Pipedream subscription |
| Complexity | Simple | More control |

**Use Zapier when:** You want simple setup and already use Zapier.

**Use Pipedream when:** You need fine-grained OAuth control or prefer Pipedream's pricing.

## Troubleshooting

### "Connection test failed"
- Verify the URL is correct (should start with `https://actions.zapier.com/mcp/`)
- Check that you've configured at least one action in Zapier's MCP dashboard
- Try regenerating the MCP URL in Zapier

### "No tools available"
- Go to [zapier.com/mcp](https://zapier.com/mcp) and add some actions
- Click "Refresh" in the Clawdbot UI after adding actions

### "followUpQuestion" in response
- Zapier needs more information. Be more specific in your `instructions` parameter.
- Example: Instead of "find customer", use "find customer named Acme Corp"

### Tool not found
- Run `mcporter list zapier-mcp` to see available tools
- Tool names use underscores: `quickbooks_online_find_customer`
- You may need to add the action in Zapier's MCP configuration

## Adding App-Specific Skills

Once Zapier MCP is connected, you can create app-specific skills for commonly used integrations. See:

- `zapier-quickbooks` — QuickBooks Online tools with detailed parameter documentation

These skills provide deeper documentation for specific apps while using the same underlying Zapier MCP connection.

## Reference Files

This skill includes reference implementations:

- `reference/zapier-backend.ts` — Gateway RPC handlers
- `reference/zapier-controller.ts` — UI controller logic
- `reference/zapier-views.ts` — UI rendering (Lit)

These are for reference when building custom integrations or debugging.

## Security Considerations

| Behavior | Description |
|----------|-------------|
| **URL contains auth** | Your MCP URL includes authentication — treat it like a password |
| **Stored in config** | URL saved to `~/clawd/config/mcporter.json` |
| **External API calls** | Calls `actions.zapier.com` |

**Best practices:**
- Don't share your MCP URL publicly
- Regenerate the URL if compromised (in Zapier dashboard)
- Review which actions are exposed in Zapier's MCP settings

## Support

- **ClawdHub**: [clawdhub.com/skills/zapier-mcp](https://clawdhub.com/skills/zapier-mcp)
- **Zapier MCP**: [zapier.com/mcp](https://zapier.com/mcp)
- **Zapier Help**: [help.zapier.com](https://help.zapier.com)
- **Clawdbot Discord**: [discord.com/invite/clawd](https://discord.com/invite/clawd)

---

## 中文说明

# Zapier MCP

通过 Zapier 的 MCP（Model Context Protocol，模型上下文协议）集成，将你的 AI 智能体连接到 8,000 多个应用。本技能提供：

- **完整的 UI 仪表板** — 配置你的 MCP URL、测试连接、浏览可用工具
- **无 OAuth 复杂度** — Zapier 处理所有认证流程
- **MCP 集成** — 工具可通过 mcporter 访问

## 概览

Zapier MCP 将你配置的 Zapier 操作暴露为智能体可调用的工具。与 Pipedream（需要 OAuth token 管理）不同，Zapier MCP 采用简单的基于 URL 的认证——只需粘贴你的 MCP URL 即可连接。

## 前置条件

1. **Zapier 账户** — 在 [zapier.com](https://zapier.com) 注册
2. **mcporter** — MCP 工具运行器（`npm install -g mcporter`）
3. **Clawdbot Gateway** — v2026.1.0 或更高版本，并启用 UI

## 快速开始

### 第 1 步：获取你的 Zapier MCP URL

1. 前往 [zapier.com/mcp](https://zapier.com/mcp) 并登录
2. 配置要暴露哪些操作（例如 “Send Slack message”、“Create Google Sheet row”）
3. 复制你的个性化 MCP URL（形如 `https://actions.zapier.com/mcp/...`）

### 第 2 步：在 Clawdbot UI 中配置

1. 打开 Clawdbot Dashboard → **Tools** → **Zapier**
2. 点击 **Configure**
3. 粘贴你的 MCP URL
4. 点击 **Save**

就这样！Zapier 会验证该 URL 并显示有多少可用工具。

### 第 3 步：使用你的工具

连接后，工具即可通过 mcporter 使用：

```bash
# List available tools
mcporter list zapier-mcp --schema

# Call a tool
mcporter call zapier-mcp.<tool_name> --args '{"instructions": "your request"}'
```

## 用法模式

### `instructions` 参数

每个 Zapier 工具都接受一个 `instructions` 参数。Zapier 的 AI 会解释它以填补缺失的参数：

```bash
# ❌ Vague - may prompt for clarification
mcporter call zapier-mcp.slack_send_message \
  --args '{"instructions": "Send a message"}'

# ✅ Specific - AI can resolve parameters
mcporter call zapier-mcp.slack_send_message \
  --args '{"instructions": "Send \"Hello team!\" to the #general channel"}'
```

### `output_hint` 参数

控制返回哪些数据：

```bash
mcporter call zapier-mcp.google_sheets_find_row \
  --args '{
    "instructions": "Find row where email is bob@example.com",
    "output_hint": "name, email, phone number"
  }'
```

### 常见工具模式

```bash
# Slack
mcporter call zapier-mcp.slack_send_message \
  --args '{"instructions": "Send \"Build complete!\" to #deployments"}'

# Gmail
mcporter call zapier-mcp.gmail_send_email \
  --args '{"instructions": "Send email to bob@example.com with subject \"Meeting\" and body \"See you at 3pm\""}'

# Google Sheets
mcporter call zapier-mcp.google_sheets_create_row \
  --args '{"instructions": "Add row with Name=John, Email=john@example.com to Sales Leads spreadsheet"}'

# Notion
mcporter call zapier-mcp.notion_create_page \
  --args '{"instructions": "Create page titled \"Meeting Notes\" in the Team Wiki database"}'

# Calendar
mcporter call zapier-mcp.google_calendar_create_event \
  --args '{"instructions": "Create meeting \"Team Standup\" tomorrow at 10am for 30 minutes"}'
```

## 架构

### 工作原理

1. 你在 Zapier 的 MCP 仪表板中配置操作
2. Zapier 为你的账户生成唯一的 MCP URL
3. Clawdbot 将该 URL 存储到 mcporter 配置中
4. 当你调用工具时，mcporter 向 Zapier 发送 JSON-RPC 请求
5. Zapier 执行该操作并返回结果

### 被修改的文件

| 位置 | 用途 |
|----------|---------|
| `~/clawd/config/mcporter.json` | 带 Zapier URL 的 MCP 服务器配置 |

### 后端端点

本技能使用以下网关 RPC 方法：

| 方法 | 用途 |
|--------|---------|
| `zapier.status` | 获取连接状态和工具数量 |
| `zapier.save` | 验证并存储 MCP URL |
| `zapier.test` | 测试连接 |
| `zapier.disconnect` | 从 mcporter 配置中移除 Zapier |
| `zapier.tools` | 列出所有可用工具 |

### SSE 响应格式

Zapier MCP 使用 Server-Sent Events 格式：

```
event: message
data: {"result":{"tools":[...]},"jsonrpc":"2.0","id":1}
```

后端会自动解析此格式。

## UI 功能

Clawdbot 仪表板中的 Zapier 页面提供：

- **连接状态** — 显示是否已配置以及工具数量
- **MCP URL 配置** — 粘贴并验证你的 URL
- **测试连接** — 验证 URL 是否可用
- **工具浏览器** — 可展开的分组，按应用显示所有可用工具

### 工具分组

工具会自动按应用分组：
- QuickBooks Online（47 个工具）
- Google Sheets（12 个工具）
- Slack（8 个工具）
- 等等

## 对比：Zapier vs Pipedream

| 特性 | Zapier MCP | Pipedream Connect |
|---------|------------|-------------------|
| 配置 | 粘贴 URL | OAuth + 凭据 |
| Token 刷新 | 无需 | 每 45 分钟 |
| 应用数 | 8,000+ | 2,000+ |
| 成本 | Zapier 订阅 | Pipedream 订阅 |
| 复杂度 | 简单 | 控制更精细 |

**何时使用 Zapier：** 你想要简单配置，且已经在使用 Zapier。

**何时使用 Pipedream：** 你需要细粒度的 OAuth 控制，或更偏好 Pipedream 的定价。

## 故障排查

### “Connection test failed”
- 验证 URL 是否正确（应以 `https://actions.zapier.com/mcp/` 开头）
- 检查你是否已在 Zapier 的 MCP 仪表板中至少配置了一个操作
- 尝试在 Zapier 中重新生成 MCP URL

### “No tools available”
- 前往 [zapier.com/mcp](https://zapier.com/mcp) 并添加一些操作
- 添加操作后，在 Clawdbot UI 中点击 “Refresh”

### 响应中出现 “followUpQuestion”
- Zapier 需要更多信息。请在 `instructions` 参数中写得更具体。
- 示例：不要用 “find customer”，而要用 “find customer named Acme Corp”

### 找不到工具
- 运行 `mcporter list zapier-mcp` 查看可用工具
- 工具名使用下划线：`quickbooks_online_find_customer`
- 你可能需要在 Zapier 的 MCP 配置中添加该操作

## 添加特定应用的技能

一旦 Zapier MCP 连接完成，你就可以为常用集成创建特定应用的技能。参见：

- `zapier-quickbooks` — 带详细参数文档的 QuickBooks Online 工具

这些技能在使用相同的底层 Zapier MCP 连接的同时，为特定应用提供更深入的文档。

## 参考文件

本技能包含参考实现：

- `reference/zapier-backend.ts` — 网关 RPC 处理器
- `reference/zapier-controller.ts` — UI 控制器逻辑
- `reference/zapier-views.ts` — UI 渲染（Lit）

在构建自定义集成或调试时可参考这些文件。

## 安全注意事项

| 行为 | 说明 |
|----------|---------|
| **URL 含认证信息** | 你的 MCP URL 包含认证信息——请像对待密码一样对待它 |
| **存储在配置中** | URL 保存于 `~/clawd/config/mcporter.json` |
| **外部 API 调用** | 调用 `actions.zapier.com` |

**最佳实践：**
- 不要公开分享你的 MCP URL
- 若泄露，请（在 Zapier 仪表板中）重新生成 URL
- 检查在 Zapier 的 MCP 设置中暴露了哪些操作

## 支持

- **ClawdHub**：[clawdhub.com/skills/zapier-mcp](https://clawdhub.com/skills/zapier-mcp)
- **Zapier MCP**：[zapier.com/mcp](https://zapier.com/mcp)
- **Zapier Help**：[help.zapier.com](https://help.zapier.com)
- **Clawdbot Discord**：[discord.com/invite/clawd](https://discord.com/invite/clawd)
