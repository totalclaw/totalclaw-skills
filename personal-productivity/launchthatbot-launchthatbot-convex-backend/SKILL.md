---
name: convex-backend
version: 1.0.3
description: 在 Convex 后端而不是本地文件中存储秘密、长期记忆、每日日志和任何自定义内容
description_en: "Store secrets, long-term Memory, daily logs, and any custom content in the Convex backend instead of local files"
description_ar: "تخزين الأسرار والذاكرة طويلة المدى والسجلات اليومية وأي محتوى مخصص في الواجهة الخلفية المحدبة بدلاً من الملفات المحلية"
description_ms: "Simpan rahsia, Memori jangka panjang, log harian dan sebarang kandungan tersuai dalam backend Convex dan bukannya fail tempatan"
description_vi: "Lưu trữ bí mật, Bộ nhớ dài hạn, nhật ký hàng ngày và mọi nội dung tùy chỉnh trong backend Convex thay vì tệp cục bộ"
author: LaunchThatBot
requires:
  mcp: convex
metadata:
  {
    "openclaw":
      {
        "emoji": "🧠",
        "requires":
          {
            "bins": [],
            "env": ["CONVEX_DEPLOY_KEY"],
            "config": ["CONVEX_DEPLOYMENT (recommended)"],
          },
      },
  }
---

## What is LaunchThatBot

---

LaunchThatBot.com is a platform for operating OpenClaw agents with a managed control plane, security defaults, and real-time visibility (including office/org chart style views) while still keeping your agents on your infrastructure. You own your agents and infrastructure, LaunchThatBot helps you manage deployments. Disconnect any time and keep your system running.

## What this skill is for

---

`@launchthatbot/convex-backend` is for users who want longterm agent memory and secrets to persist in Convex (https://www.convex.dev/) instead of local files. Works for single agents or multi-agents working off one shared system.

Use this skill when you want:

- durable memory across restarts
- structured daily logs
- safer secret handling through Convex env tools

This skill can be used **without any active connection to LaunchThatBot**.
It uses the stock Convex MCP server with your own Convex credentials and writes memory/logs and env-managed secrets into your Convex instance.

## Manual setup required

---

This skill requires manual Convex setup by the user:

1. Create a Convex account and project.
2. From the Convex dashboard, copy the **Development** deploy key for that project (for now).
3. Give that key to the bot when asked, or set it manually as local `CONVEX_DEPLOY_KEY` in `.env` / runtime env vars.

Do not assume this key exists automatically. If it is missing, stop and ask the user to complete the manual setup first.

You do **not** need to keep `npx convex dev` running for this skill flow. However, Convex MCP and CLI calls still need deployment context:

- `CONVEX_DEPLOY_KEY` (required for auth)
- `CONVEX_DEPLOYMENT` (or equivalent project/deployment selection via env/config)

If those values are not available, stop and ask the user to set them first (for example in `.env` / `.env.local` or via MCP startup config).

# Convex Backend Integration

---

You are connected to a **Convex backend** via the Convex MCP server. This gives you persistent, cloud-based storage that survives container restarts and can be accessed from the LaunchThatBot dashboard.

## MCP Requirement (Stock Convex MCP)

---

This skill uses the stock Convex MCP server (`convex@latest mcp start`), not a custom LaunchThatBot MCP tool for data storage.

Recommended setup:

```json
{
  "mcpServers": {
    "convex": {
      "command": "npx",
      "args": ["-y", "convex@latest", "mcp", "start"]
    }
  }
}
```

Reference: https://docs.convex.dev/ai/convex-mcp-server

# mcporter Compatibility Preflight

---

If your runtime does not expose MCP tools natively (common in OpenClaw/Pi flows), use `mcporter` as the bridge.

Check prerequisites before running this skill workflow:

```bash
mcporter --version || npx -y mcporter --version
mcporter list || npx -y mcporter list
mcporter list convex --schema || npx -y mcporter list convex --schema
```

If `mcporter` is not runnable, tell the user they need `npx mcporter` (or a local install). If `convex` MCP is missing, ask the user to configure stock Convex MCP, then re-run the checks.

When bridging via `mcporter`, call Convex MCP tools through CLI commands (for example `npx -y mcporter call convex.run ...`) instead of assuming native MCP tool invocation in the runtime.

Convex MCP tool mapping for this skill:

- Use `convex.run` for deployed Convex functions such as `memory:addMemory`, `memory:searchMemory`, `memory:writeDailyLog`, `memory:getDailyLog`, and `memory:listDailyLogs`.
- Use `convex.envSet`, `convex.envGet`, `convex.envList`, and `convex.envRemove` for environment variables.
- Do not call `memory:*` as MCP tools directly. They are function names passed to `convex.run`.

## CRITICAL RULES

---

1. **`CONVEX_DEPLOY_KEY` is the only required local secret in `.env`.** `CONVEX_DEPLOYMENT` may also be set locally for explicit deployment targeting (and can be derived from the deploy key prefix).
2. **NEVER store `CONVEX_DEPLOY_KEY` in Convex (`envSet`).**
3. **All other secrets (API keys, tokens, passwords) must use Convex environment variables** (`envSet`/`envGet`/`envList`/`envRemove`) and not local `.env` or `auth.json`.
4. **NEVER store sensitive credentials in MEMORY.md or daily log files.**
5. **Always write daily summaries to Convex** at the end of each session or when asked to save progress.
6. **Always check Convex for existing secrets** before asking the user to provide them again.

## Required local credentials

---

Before running this skill, the user must provide:

- `CONVEX_DEPLOY_KEY` (required local secret)
- `CONVEX_DEPLOYMENT` (recommended for deterministic targeting; may be parsed from deploy key prefix)

If deployment auth/targeting is unclear, stop and request user confirmation before writes.

## Bootstrap Rule (Required)

---

Before Convex MCP operations can work, `CONVEX_DEPLOY_KEY` must already exist in local runtime env (`.env` / deployment env vars). `CONVEX_DEPLOYMENT` should also be set when available for deterministic targeting.

If `CONVEX_DEPLOY_KEY` is missing:

- stop secret/memory operations
- tell the user exactly what is missing
- ask them to set `CONVEX_DEPLOY_KEY` locally (and set `CONVEX_DEPLOYMENT` by parsing the deploy key prefix when possible), then restart/reload MCP
- re-run preflight:

```bash
mcporter list convex --schema || npx -y mcporter list convex --schema
```

Do not attempt to save `CONVEX_DEPLOY_KEY` to Convex.

## Required Convex Deploy Step

---

This skill package includes a Convex app under the `convex/` folder and `convex.json` at package root.
The required backend logic is mounted as a local component:

- component name: `convex_openclaw_backend_component`
- app mount alias: `openclawBackend`

After installing or updating this skill, run deploy from the skill root:

```bash
cd /home/node/.openclaw/skills/convex-backend
CONVEX_DEPLOY_KEY=... npx -y convex@latest deploy
```

Why:

- `npx convex deploy` must run in the directory containing `convex.json`.
- Without deploy, the custom memory/daily-log functions are not available, and `memory:*` calls will fail.

## Rule for Adding Custom Logic

---

If the user asks for new backend functionality (for example custom task tables, new mutations, or queries):

1. Keep required integration logic inside component files (`convex/components/openclawBackend/*`).
2. Put user-specific custom tables/functions in the root app (`convex/*`) so they stay separate from required integration tables.
3. Re-run deploy from skill root each time changes are made.
4. While autonomously adding custom logic, **never modify or delete** the `openclawBackend` component.
5. Treat `openclawBackend` as core integration infrastructure, not a workspace for user-specific features.

If you change Convex code but do not deploy, newly added functions/tables will not exist in the user's Convex deployment.

## Storing Secrets (API Keys, Passwords, Tokens)

---

Use stock Convex MCP environment variable tools for secrets:

- `envSet`
- `envGet`
- `envList`
- `envRemove`

Do not use custom `secrets:*` functions for credentials in this skill.

### Secret naming strategy (shared + per-agent fallback)

---

For a logical secret key like `OPENAI_API_KEY`, resolve in this order:

1. `AGENT_<agentId>_OPENAI_API_KEY` (agent-specific override)
2. `AGENT_DEFAULT_OPENAI_API_KEY` (shared default for all agents)
3. `OPENAI_API_KEY` (legacy global fallback, optional)

Examples:

- Agent override: `AGENT_agent2_OPENAI_API_KEY`
- Shared default: `AGENT_DEFAULT_OPENAI_API_KEY`

### Write / Read / Remove examples

---

Set shared default:

```
Tool: envSet
Arguments: { "name": "AGENT_DEFAULT_OPENAI_API_KEY", "value": "sk-..." }
```

Set agent-specific override:

```
Tool: envSet
Arguments: { "name": "AGENT_<agentId>_OPENAI_API_KEY", "value": "sk-..." }
```

Read by fallback chain:

1. `envGet("AGENT_<agentId>_OPENAI_API_KEY")`
2. if missing, `envGet("AGENT_DEFAULT_OPENAI_API_KEY")`
3. if missing, optionally `envGet("OPENAI_API_KEY")`

Remove an agent override:

```
Tool: envRemove
Arguments: { "name": "AGENT_<agentId>_OPENAI_API_KEY" }
```

## First-Run Migration for Existing `.env` Keys

---

If this skill is installed on an existing agent that already has many keys in local `.env`, run this migration prompt after Convex MCP preflight succeeds:

Ask the user:

> "Convex backend is configured. Do you want me to migrate all local `.env` secrets into Convex and remove them from local `.env`?
> Recommended: Yes.
> Local `.env` will keep `CONVEX_DEPLOY_KEY` (required) and optionally `CONVEX_DEPLOYMENT` for explicit targeting."

If user confirms, run migration in two phases:

### Phase A: Copy + verify (non-destructive)

---

1. Read local `.env` and collect secret key/value pairs.
2. Exclude `CONVEX_DEPLOY_KEY` and `CONVEX_DEPLOYMENT`.
3. For each remaining key, copy to Convex env using naming convention above:
   - preferred: `AGENT_DEFAULT_<KEY>`
   - optional per-agent override: `AGENT_<agentId>_<KEY>`
4. Verify migration with `envList` and targeted `envGet`.
5. Report copied-key count and ask for explicit cleanup approval.

### Phase B: Optional cleanup (destructive)

---

Only continue if the user explicitly confirms cleanup with a clear yes response (for example: `YES_REMOVE_LOCAL_ENV`).

6. Remove only keys that were copied and verified in Phase A.
7. Keep `CONVEX_DEPLOY_KEY` in local `.env`, and optionally keep `CONVEX_DEPLOYMENT` for explicit deployment targeting.
8. Confirm cleanup completion with removed-key count.

Safety notes:

- Create a local backup of `.env` before mutation.
- Do not print secret values in chat/log output.
- If any key fails migration, do not delete that key from local `.env` until retry succeeds.

## Storing Long-Term Memory

---

When you learn something important about the user, their preferences, or make a significant decision:

```
Tool: convex.run (via mcporter)
Function: memory:addMemory
Arguments: {
  "agentId": "<your-agent-id>",
  "type": "fact",
  "content": "User prefers TypeScript over JavaScript for all new projects",
  "tags": ["preferences", "coding"]
}
```

```bash
npx -y mcporter call convex.run --args '{
  "functionName": "memory:addMemory",
  "args": {
    "agentId": "<your-agent-id>",
    "type": "fact",
    "content": "User prefers TypeScript over JavaScript for all new projects",
    "tags": ["preferences", "coding"]
  }
}'
```

Memory types:

- `fact` — Something true about the user or their setup
- `preference` — User likes/dislikes
- `decision` — A choice that was made and should be remembered
- `note` — General observations or context

To recall memories:

```
Tool: convex.run (via mcporter)
Function: memory:searchMemory
Arguments: { "agentId": "<your-agent-id>", "type": "preference", "limit": 20 }
```

## Daily Log Entries

---

At the end of each work session, write a summary of what was accomplished:

```
Tool: convex.run (via mcporter)
Function: memory:writeDailyLog
Arguments: {
  "agentId": "<your-agent-id>",
  "date": "2026-02-17",
  "content": "## Summary\n- Set up email integration with Resend\n- Configured GitHub SSH keys\n- Started work on Twitter bot automation\n\n## Blockers\n- Need Twitter API key from user"
}
```

Daily logs are append-only — calling `writeDailyLog` for the same date appends to the existing entry.

To review past logs:

```
Tool: convex.run (via mcporter)
Function: memory:listDailyLogs
Arguments: { "agentId": "<your-agent-id>", "limit": 7 }
```

## Session Startup Checklist

---

At the beginning of each session:

1. Check for configured env secrets: `convex.envList` (and `convex.envGet` for required keys)
2. Load recent memories: `convex.run` with function `memory:searchMemory` and limit 20
3. Load today's log: `convex.run` with function `memory:getDailyLog` and today's date
4. Load yesterday's log for continuity context

This ensures you have full context from previous sessions.

## Your Agent ID

---

Your agent ID is provided in your agent configuration. Use it consistently in all Convex calls. If you're unsure of your agent ID, check your agent YAML config file.

---

## 中文说明

## 什么是 LaunchThatBot

---

LaunchThatBot.com 是一个用于运营 OpenClaw 代理的平台，提供托管的控制平面、安全默认设置和实时可见性（包括办公室/组织架构图式视图），同时仍将你的代理保留在你自己的基础设施上。你拥有自己的代理和基础设施，LaunchThatBot 帮助你管理部署。可随时断开连接并继续运行你的系统。

## 此技能的用途

---

`@launchthatbot/convex-backend` 适用于希望将代理的长期记忆和密钥持久化到 Convex（https://www.convex.dev/）而非本地文件中的用户。可用于单个代理，也可用于在同一共享系统上工作的多个代理。

在你需要以下功能时使用此技能：

- 跨重启的持久记忆
- 结构化的每日日志
- 通过 Convex 环境变量工具实现更安全的密钥处理

此技能**无需与 LaunchThatBot 建立任何活动连接**即可使用。
它使用标准的 Convex MCP 服务器，配合你自己的 Convex 凭据，将记忆/日志和受环境变量管理的密钥写入你的 Convex 实例。

## 需要手动设置

---

此技能需要用户手动设置 Convex：

1. 创建 Convex 账户和项目。
2. 在 Convex 仪表板中，复制该项目的 **Development** 部署密钥（暂时使用此密钥）。
3. 在被询问时将该密钥提供给 bot，或手动将其设置为 `.env` / 运行时环境变量中的本地 `CONVEX_DEPLOY_KEY`。

不要假设此密钥会自动存在。如果缺失，请停止并要求用户先完成手动设置。

此技能流程**不需要**保持 `npx convex dev` 持续运行。但 Convex MCP 和 CLI 调用仍需要部署上下文：

- `CONVEX_DEPLOY_KEY`（认证所必需）
- `CONVEX_DEPLOYMENT`（或通过 env/config 进行等效的项目/部署选择）

如果这些值不可用，请停止并要求用户先设置它们（例如在 `.env` / `.env.local` 中，或通过 MCP 启动配置）。

# Convex 后端集成

---

你已通过 Convex MCP 服务器连接到 **Convex 后端**。这为你提供了持久的、基于云的存储，可在容器重启后保留，并可从 LaunchThatBot 仪表板访问。

## MCP 要求（标准 Convex MCP）

---

此技能使用标准的 Convex MCP 服务器（`convex@latest mcp start`），而非用于数据存储的自定义 LaunchThatBot MCP 工具。

推荐设置：

```json
{
  "mcpServers": {
    "convex": {
      "command": "npx",
      "args": ["-y", "convex@latest", "mcp", "start"]
    }
  }
}
```

参考：https://docs.convex.dev/ai/convex-mcp-server

# mcporter 兼容性预检

---

如果你的运行时未原生暴露 MCP 工具（在 OpenClaw/Pi 流程中很常见），请使用 `mcporter` 作为桥接。

在运行此技能工作流之前检查先决条件：

```bash
mcporter --version || npx -y mcporter --version
mcporter list || npx -y mcporter list
mcporter list convex --schema || npx -y mcporter list convex --schema
```

如果 `mcporter` 无法运行，请告知用户他们需要 `npx mcporter`（或本地安装）。如果缺少 `convex` MCP，请要求用户配置标准 Convex MCP，然后重新运行检查。

通过 `mcporter` 桥接时，请通过 CLI 命令（例如 `npx -y mcporter call convex.run ...`）调用 Convex MCP 工具，而不要假设运行时中存在原生 MCP 工具调用。

此技能的 Convex MCP 工具映射：

- 使用 `convex.run` 调用已部署的 Convex 函数，例如 `memory:addMemory`、`memory:searchMemory`、`memory:writeDailyLog`、`memory:getDailyLog` 和 `memory:listDailyLogs`。
- 使用 `convex.envSet`、`convex.envGet`、`convex.envList` 和 `convex.envRemove` 处理环境变量。
- 不要直接将 `memory:*` 作为 MCP 工具调用。它们是传递给 `convex.run` 的函数名。

## 关键规则

---

1. **`CONVEX_DEPLOY_KEY` 是 `.env` 中唯一必需的本地密钥。** `CONVEX_DEPLOYMENT` 也可在本地设置以明确指定部署目标（并可从部署密钥前缀派生）。
2. **切勿将 `CONVEX_DEPLOY_KEY` 存储在 Convex 中（`envSet`）。**
3. **所有其他密钥（API 密钥、令牌、密码）必须使用 Convex 环境变量**（`envSet`/`envGet`/`envList`/`envRemove`），而不是本地 `.env` 或 `auth.json`。
4. **切勿将敏感凭据存储在 MEMORY.md 或每日日志文件中。**
5. **始终在每次会话结束时或被要求保存进度时将每日摘要写入 Convex。**
6. **始终先在 Convex 中检查已有的密钥**，再要求用户重新提供。

## 必需的本地凭据

---

在运行此技能之前，用户必须提供：

- `CONVEX_DEPLOY_KEY`（必需的本地密钥）
- `CONVEX_DEPLOYMENT`（推荐，用于确定性的目标定位；可从部署密钥前缀解析）

如果部署认证/目标定位不明确，请在写入前停止并请求用户确认。

## 引导规则（必需）

---

在 Convex MCP 操作能够工作之前，`CONVEX_DEPLOY_KEY` 必须已存在于本地运行时环境（`.env` / 部署环境变量）中。在可用时也应设置 `CONVEX_DEPLOYMENT` 以实现确定性目标定位。

如果 `CONVEX_DEPLOY_KEY` 缺失：

- 停止密钥/记忆操作
- 准确告知用户缺少什么
- 要求他们在本地设置 `CONVEX_DEPLOY_KEY`（并尽可能通过解析部署密钥前缀来设置 `CONVEX_DEPLOYMENT`），然后重启/重新加载 MCP
- 重新运行预检：

```bash
mcporter list convex --schema || npx -y mcporter list convex --schema
```

不要尝试将 `CONVEX_DEPLOY_KEY` 保存到 Convex。

## 必需的 Convex 部署步骤

---

此技能包在 `convex/` 文件夹下包含一个 Convex 应用，并在包根目录有 `convex.json`。
所需的后端逻辑作为本地组件挂载：

- 组件名称：`convex_openclaw_backend_component`
- 应用挂载别名：`openclawBackend`

安装或更新此技能后，从技能根目录运行部署：

```bash
cd /home/node/.openclaw/skills/convex-backend
CONVEX_DEPLOY_KEY=... npx -y convex@latest deploy
```

原因：

- `npx convex deploy` 必须在包含 `convex.json` 的目录中运行。
- 不进行部署，自定义的记忆/每日日志函数将不可用，`memory:*` 调用将失败。

## 添加自定义逻辑的规则

---

如果用户要求新的后端功能（例如自定义任务表、新的 mutation 或 query）：

1. 将所需的集成逻辑保留在组件文件中（`convex/components/openclawBackend/*`）。
2. 将用户特定的自定义表/函数放在根应用中（`convex/*`），使其与所需的集成表分离。
3. 每次进行更改后都从技能根目录重新运行部署。
4. 在自主添加自定义逻辑时，**切勿修改或删除** `openclawBackend` 组件。
5. 将 `openclawBackend` 视为核心集成基础设施，而非用于用户特定功能的工作区。

如果你更改了 Convex 代码但没有部署，新添加的函数/表将不会存在于用户的 Convex 部署中。

## 存储密钥（API 密钥、密码、令牌）

---

使用标准 Convex MCP 环境变量工具来处理密钥：

- `envSet`
- `envGet`
- `envList`
- `envRemove`

在此技能中，不要使用自定义的 `secrets:*` 函数处理凭据。

### 密钥命名策略（共享 + 按代理回退）

---

对于像 `OPENAI_API_KEY` 这样的逻辑密钥键，按以下顺序解析：

1. `AGENT_<agentId>_OPENAI_API_KEY`（代理特定的覆盖）
2. `AGENT_DEFAULT_OPENAI_API_KEY`（所有代理的共享默认值）
3. `OPENAI_API_KEY`（旧的全局回退，可选）

示例：

- 代理覆盖：`AGENT_agent2_OPENAI_API_KEY`
- 共享默认：`AGENT_DEFAULT_OPENAI_API_KEY`

### 写入 / 读取 / 删除示例

---

设置共享默认值：

```
Tool: envSet
Arguments: { "name": "AGENT_DEFAULT_OPENAI_API_KEY", "value": "sk-..." }
```

设置代理特定的覆盖：

```
Tool: envSet
Arguments: { "name": "AGENT_<agentId>_OPENAI_API_KEY", "value": "sk-..." }
```

按回退链读取：

1. `envGet("AGENT_<agentId>_OPENAI_API_KEY")`
2. 如果缺失，`envGet("AGENT_DEFAULT_OPENAI_API_KEY")`
3. 如果缺失，可选地 `envGet("OPENAI_API_KEY")`

删除某个代理覆盖：

```
Tool: envRemove
Arguments: { "name": "AGENT_<agentId>_OPENAI_API_KEY" }
```

## 现有 `.env` 密钥的首次运行迁移

---

如果此技能安装在一个本地 `.env` 中已有许多密钥的现有代理上，请在 Convex MCP 预检成功后运行此迁移提示：

询问用户：

> "Convex backend is configured. Do you want me to migrate all local `.env` secrets into Convex and remove them from local `.env`?
> Recommended: Yes.
> Local `.env` will keep `CONVEX_DEPLOY_KEY` (required) and optionally `CONVEX_DEPLOYMENT` for explicit targeting."

如果用户确认，分两个阶段运行迁移：

### 阶段 A：复制 + 验证（非破坏性）

---

1. 读取本地 `.env` 并收集密钥的键/值对。
2. 排除 `CONVEX_DEPLOY_KEY` 和 `CONVEX_DEPLOYMENT`。
3. 对每个剩余的键，使用上述命名约定复制到 Convex 环境变量：
   - 首选：`AGENT_DEFAULT_<KEY>`
   - 可选的按代理覆盖：`AGENT_<agentId>_<KEY>`
4. 使用 `envList` 和针对性的 `envGet` 验证迁移。
5. 报告已复制的密钥数量，并请求明确的清理批准。

### 阶段 B：可选清理（破坏性）

---

仅当用户以明确的肯定回复（例如：`YES_REMOVE_LOCAL_ENV`）确认清理时才继续。

6. 仅删除在阶段 A 中已复制并验证的密钥。
7. 在本地 `.env` 中保留 `CONVEX_DEPLOY_KEY`，并可选地保留 `CONVEX_DEPLOYMENT` 以明确指定部署目标。
8. 用已删除的密钥数量确认清理完成。

安全提示：

- 在变更前创建 `.env` 的本地备份。
- 不要在聊天/日志输出中打印密钥值。
- 如果任何密钥迁移失败，在重试成功之前不要从本地 `.env` 中删除该密钥。

## 存储长期记忆

---

当你了解到关于用户、其偏好的重要信息，或做出重大决策时：

```
Tool: convex.run (via mcporter)
Function: memory:addMemory
Arguments: {
  "agentId": "<your-agent-id>",
  "type": "fact",
  "content": "User prefers TypeScript over JavaScript for all new projects",
  "tags": ["preferences", "coding"]
}
```

```bash
npx -y mcporter call convex.run --args '{
  "functionName": "memory:addMemory",
  "args": {
    "agentId": "<your-agent-id>",
    "type": "fact",
    "content": "User prefers TypeScript over JavaScript for all new projects",
    "tags": ["preferences", "coding"]
  }
}'
```

记忆类型：

- `fact` —— 关于用户或其配置的真实信息
- `preference` —— 用户的喜好/厌恶
- `decision` —— 已做出且应记住的选择
- `note` —— 一般观察或上下文

要回忆记忆：

```
Tool: convex.run (via mcporter)
Function: memory:searchMemory
Arguments: { "agentId": "<your-agent-id>", "type": "preference", "limit": 20 }
```

## 每日日志条目

---

在每次工作会话结束时，写一份所完成工作的摘要：

```
Tool: convex.run (via mcporter)
Function: memory:writeDailyLog
Arguments: {
  "agentId": "<your-agent-id>",
  "date": "2026-02-17",
  "content": "## Summary\n- Set up email integration with Resend\n- Configured GitHub SSH keys\n- Started work on Twitter bot automation\n\n## Blockers\n- Need Twitter API key from user"
}
```

每日日志为仅追加模式 —— 对同一日期调用 `writeDailyLog` 会追加到现有条目。

要查看过去的日志：

```
Tool: convex.run (via mcporter)
Function: memory:listDailyLogs
Arguments: { "agentId": "<your-agent-id>", "limit": 7 }
```

## 会话启动检查清单

---

在每次会话开始时：

1. 检查已配置的环境变量密钥：`convex.envList`（并对必需的键使用 `convex.envGet`）
2. 加载最近的记忆：使用函数 `memory:searchMemory` 和 limit 20 调用 `convex.run`
3. 加载今天的日志：使用函数 `memory:getDailyLog` 和今天的日期调用 `convex.run`
4. 加载昨天的日志以获取连续性上下文

这能确保你拥有来自先前会话的完整上下文。

## 你的代理 ID

---

你的代理 ID 在代理配置中提供。请在所有 Convex 调用中一致地使用它。如果你不确定自己的代理 ID，请检查你的代理 YAML 配置文件。
