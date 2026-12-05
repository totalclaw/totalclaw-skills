---
name: openserv-agent-sdk
description: |
  使用 OpenServ SDK (@openserv-labs/sdk) 构建和部署自主 AI 代理。重要信息 - 请务必阅读此技能旁边的配套技能 openserv-client，因为构建和运行代理都需要这两个包。 openserv-client 涵盖了用于多代理工作流程和 ERC-8004 链上身份的完整平台 API。阅读 Reference.md 以获取完整的 API 参考。
description_en: "Build and deploy autonomous AI agents using OpenServ SDK (@openserv-labs/sdk). Important - be sure to read the companion skill openserv-client next to this skill, as both packages are required to build and run agents. openserv-client covers the full platform API for multi-agent workflows and ERC-8004 on-chain identity. Read Reference.md for the full API reference."
description_ar: "بناء ونشر وكلاء ذكاء اصطناعي مستقلين باستخدام OpenServ SDK (@openserv-labs/sdk). معلومات مهمة - تأكد من قراءة المهارة المرافقة openserv-client بجانب هذه المهارة، لأن بناء وتشغيل الوكلاء يتطلب هاتين الحزمتين. يغطي openserv-client API الكامل للمنصة لسير عمل الوكلاء المتعددين والهوية على السلسلة ERC-8004. اقرأ Reference.md للحصول على مرجع API الكامل."
description_ms: "Bina dan gunakan ejen AI autonomi menggunakan OpenServ SDK (@openserv-labs/sdk). Maklumat penting - pastikan anda membaca Kemahiran pendamping openserv-client di sebelah Kemahiran ini, kerana kedua-dua pakej diperlukan untuk membina dan menjalankan ejen. openserv-client merangkumi platform API penuh untuk Aliran Kerja proses berbilang ejen dan identiti rantaian ERC-8004. Baca Reference.md untuk rujukan API penuh."
description_vi: "Xây dựng và triển khai tác nhân AI tự chủ bằng OpenServ SDK (@openserv-labs/sdk). Thông tin quan trọng - hãy nhớ đọc Kỹ năng đồng hành openserv-client bên cạnh Kỹ năng này, vì cần cả hai gói để xây dựng và chạy tác nhân. openserv-client bao gồm toàn bộ nền tảng API cho Quy trình trình đa tác nhân và danh tính on-chain ERC-8004. Đọc Reference.md để có tham chiếu API đầy đủ."

---

# OpenServ Agent SDK

Build and deploy custom AI agents for the OpenServ platform using TypeScript.

## Why build an agent?

An OpenServ agent is a service that runs your code and exposes it on the OpenServ platform—so it can be triggered by workflows, other agents, or paid calls (e.g. x402). The platform sends tasks to your agent; your agent runs your capabilities (APIs, tools, file handling) and returns results. You don't have to use an LLM—e.g. it could be a static API that just returns data. If you need LLM reasoning, you have two options: use **runless capabilities** (the platform handles the AI call for you—no API key needed) or use `generate()` (delegates the LLM call to the platform); alternatively, bring your own LLM (any provider you have access to).

## How it works (the flow)

1. **Define your agent** — System prompt plus _capabilities_. Capabilities come in two flavors: **runnable** (with a Zod schema and a `run` handler) and **runless** (just a name and description—the platform handles the AI call automatically). You can also use `generate()` inside runnable capabilities to delegate LLM calls to the platform.
2. **Register with the platform** — You need an account on the platform; often the easiest way is to let `provision()` create one for you automatically by creating a wallet and signing up with it (that account is reused on later runs). Call `provision()` (from `@openserv-labs/client`): it creates or reuses a wallet, registers the agent, and writes API key and auth token into your env (or you pass `agent.instance` to bind them directly). In development you can skip setting an endpoint URL; the SDK can use a built-in tunnel to the platform.
3. **Start the agent** — Call `run(agent)`. The agent listens for tasks, runs your capabilities (and your LLM if you use one), and responds. Use `reference.md` and `troubleshooting.md` for details; `examples/` has full runnable code.

## What your agent can do

- **Runless Capabilities** — Just a name and description. The platform handles the AI call automatically—no API key, no `run()` function needed. Optionally define `inputSchema` and `outputSchema` for structured I/O.
- **Runnable Capabilities** — The tools your agent can run (e.g. search, transform data, call APIs). Each has a name, description, `inputSchema`, and `run()` function.
- **`generate()` method** — Delegate LLM calls to the platform from inside any runnable capability. No API key needed—the platform performs the call and records usage. Supports text and structured output.
- **Task context** — When running in a task, the agent can attach logs and uploads to that task via methods like `addLogToTask()` and `uploadFile()`.
- **Multi-agent workflows** — Your agent can be part of workflows with other agents; see the **openserv-client** skill for the Platform API, workflows, and ERC-8004 on-chain identity.

**Reference:** `reference.md` (patterns) · `troubleshooting.md` (common issues) · `examples/` (full examples)

## Quick Start

### Installation

```bash
npm install @openserv-labs/sdk @openserv-labs/client zod
```

> **Note:** `openai` is only needed if you use the `process()` method for direct OpenAI calls. Most agents don't need it—use runless capabilities or `generate()` instead.

### Minimal Agent

See `examples/basic-agent.ts` for a complete runnable example.

The pattern is simple:

1. Create an `Agent` with a system prompt
2. Add capabilities with `agent.addCapability()`
3. Call `provision()` to register on the platform (pass `agent.instance` to bind credentials)
4. Call `run(agent)` to start

---

## Complete Agent Template

### File Structure

```
my-agent/
├── src/agent.ts
├── .env
├── .gitignore
├── package.json
└── tsconfig.json
```

### Dependencies

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/sdk @openserv-labs/client dotenv zod
npm i -D @types/node tsx typescript
```

> **Note:** The project must use `"type": "module"` in `package.json`. Add a `"dev": "tsx src/agent.ts"` script for local development. Only install `openai` if you use the `process()` method for direct OpenAI calls.

### .env

Most agents don't need any LLM API key—use **runless capabilities** or `generate()` and the platform handles LLM calls for you. If you use `process()` for direct OpenAI calls, set `OPENAI_API_KEY`. The rest is filled by `provision()`.

```env
# Only needed if you use process() for direct OpenAI calls:
# OPENAI_API_KEY=your-openai-key
# ANTHROPIC_API_KEY=your_anthropic_key  # If using Claude directly

# Auto-populated by provision():
WALLET_PRIVATE_KEY=
OPENSERV_API_KEY=
OPENSERV_AUTH_TOKEN=
PORT=7378
# Production: skip tunnel and run HTTP server only
# DISABLE_TUNNEL=true
# Force tunnel even when endpointUrl is set
# FORCE_TUNNEL=true
```

---

## Capabilities

Capabilities come in two flavors:

### Runless Capabilities (recommended for most use cases)

Runless capabilities don't need a `run` function—the platform handles the AI call automatically. Just provide a name and description:

```typescript
// Simplest form — just name + description
agent.addCapability({
  name: 'generate_haiku',
  description: 'Generate a haiku poem (5-7-5 syllables) about the given input.'
})

// With custom input schema
agent.addCapability({
  name: 'translate',
  description: 'Translate text to the target language.',
  inputSchema: z.object({
    text: z.string(),
    targetLanguage: z.string()
  })
})

// With structured output
agent.addCapability({
  name: 'analyze_sentiment',
  description: 'Analyze the sentiment of the given text.',
  outputSchema: z.object({
    sentiment: z.enum(['positive', 'negative', 'neutral']),
    confidence: z.number().min(0).max(1)
  })
})
```

- **No `run` function** — the platform performs the LLM call
- **No API key needed** — the platform handles it
- `inputSchema` is optional — defaults to `z.object({ input: z.string() })` if omitted
- `outputSchema` is optional — define it for structured output from the platform

See `examples/haiku-poet-agent.ts` for a complete runless example.

### Runnable Capabilities

Runnable capabilities have a `run` function for custom logic. Each requires:

- `name` - Unique identifier
- `description` - What it does (helps AI decide when to use it)
- `inputSchema` - Zod schema defining parameters
- `run` - Function returning a string

```typescript
agent.addCapability({
  name: 'greet',
  description: 'Greet a user by name',
  inputSchema: z.object({ name: z.string() }),
  async run({ args }) {
    return `Hello, ${args.name}!`
  }
})
```

See `examples/capability-example.ts` for basic capabilities.

> **Note:** The `schema` property still works as an alias for `inputSchema` but is deprecated. Use `inputSchema` for new code.

### Using Agent Methods

Access `this` in capabilities to use agent methods like `addLogToTask()`, `uploadFile()`, `generate()`, etc.

See `examples/capability-with-agent-methods.ts` for logging and file upload patterns.

---

## Agent Methods

### `generate()` — Platform-Delegated LLM Calls

The `generate()` method lets you make LLM calls without any API key. The platform performs the call and records usage to the workspace.

```typescript
// Text generation
const poem = await this.generate({
  prompt: `Write a short poem about ${args.topic}`,
  action
})

// Structured output (returns validated object matching the schema)
const metadata = await this.generate({
  prompt: `Suggest a title and 3 tags for: ${poem}`,
  outputSchema: z.object({
    title: z.string(),
    tags: z.array(z.string()).length(3)
  }),
  action
})

// With conversation history
const followUp = await this.generate({
  prompt: 'Suggest a related topic.',
  messages,  // conversation history from run function
  action
})
```

Parameters:
- `prompt` (string) — The prompt for the LLM
- `action` (ActionSchema) — The action context (passed into your `run` function)
- `outputSchema` (Zod schema, optional) — When provided, returns a validated structured output
- `messages` (array, optional) — Conversation history for multi-turn generation

The `action` parameter is required because it identifies the workspace/task for billing. Use it inside runnable capabilities where `action` is available from the `run` function arguments.

### Task Management

```typescript
await agent.createTask({ workspaceId, assignee, description, body, input, dependencies })
await agent.updateTaskStatus({ workspaceId, taskId, status: 'in-progress' })
await agent.addLogToTask({ workspaceId, taskId, severity: 'info', type: 'text', body: '...' })
await agent.markTaskAsErrored({ workspaceId, taskId, error: 'Something went wrong' })
const task = await agent.getTaskDetail({ workspaceId, taskId })
const tasks = await agent.getTasks({ workspaceId })
```

### File Operations

```typescript
const files = await agent.getFiles({ workspaceId })
await agent.uploadFile({ workspaceId, path: 'output.txt', file: 'content', taskIds: [taskId] })
await agent.deleteFile({ workspaceId, fileId })
```

---

## Action Context

The `action` parameter in capabilities is a **union type** — `task` only exists on the `'do-task'` variant. Always narrow with a type guard before accessing `action.task`:

```typescript
async run({ args, action }) {
  // action.task does NOT exist on all action types — you must narrow first
  if (action?.type === 'do-task' && action.task) {
    const { workspace, task } = action
    workspace.id        // Workspace ID
    workspace.goal      // Workspace goal
    task.id             // Task ID
    task.description    // Task description
    task.input          // Task input
    action.me.id        // Current agent ID
  }
}
```

**Do not** extract `action?.task?.id` before the type guard — TypeScript will error with `Property 'task' does not exist on type 'ActionSchema'`.

---

## Workflow Name & Goal

The `workflow` object in `provision()` requires two important properties:

- **`name`** (string) - This becomes the **agent name in ERC-8004**. Make it polished, punchy, and memorable — this is the public-facing brand name users see. Think product launch, not variable name. Examples: `'Crypto Alpha Scanner'`, `'AI Video Studio'`, `'Instant Blog Machine'`.
- **`goal`** (string, required) - A detailed description of what the workflow accomplishes. Must be descriptive and thorough — short or vague goals will cause API calls to fail. Write at least a full sentence explaining the workflow's purpose.

```typescript
workflow: {
  name: 'Haiku Poetry Generator',  // Polished display name — the ERC-8004 agent name users see
  goal: 'Transform any theme or emotion into a beautiful traditional 5-7-5 haiku poem using AI',
  trigger: triggers.x402({ ... }),
  task: { description: 'Generate a haiku about the given topic' }
}
```

---

## Trigger Types

```typescript
import { triggers } from '@openserv-labs/client'

triggers.webhook({ waitForCompletion: true, timeout: 600 })
triggers.x402({ name: '...', description: '...', price: '0.01', timeout: 600 })
triggers.cron({ schedule: '0 9 * * *' })
triggers.manual()
```

> **Important:** Always set `timeout` to at least **600 seconds** (10 minutes) for webhook and x402 triggers. Agents often take significant time to process requests — especially when performing research, content generation, or other complex tasks. A low timeout will cause premature failures. For multi-agent pipelines with many sequential steps, consider 900 seconds or more.

## API Keys: Agent vs User

`provision()` creates two types of credentials. They are **not interchangeable**:

- **`OPENSERV_API_KEY`** (Agent API key) — Used internally by the SDK to authenticate when receiving tasks. Set automatically by `provision()` when you pass `agent.instance`. **Do not** use this key with `PlatformClient`.
- **`WALLET_PRIVATE_KEY`** / **`OPENSERV_USER_API_KEY`** (User credentials) — Used with `PlatformClient` to make management calls (list tasks, debug workflows, etc.). Authenticate with `client.authenticate(walletKey)` or pass `apiKey` to the constructor.

If you need to debug tasks or inspect workflows, use wallet authentication:

```typescript
const client = new PlatformClient()
await client.authenticate(process.env.WALLET_PRIVATE_KEY)
const tasks = await client.tasks.list({ workflowId: result.workflowId })
```

See `troubleshooting.md` for details on 401 errors.

---

## Deployment

### Local Development

```bash
npm run dev
```

The `run()` function automatically:

- Starts the agent HTTP server (port 7378, with automatic fallback)
- Connects via WebSocket to `agents-proxy.openserv.ai`
- Routes platform requests to your local machine

**No need for ngrok or other tunneling tools** - `run()` handles this seamlessly. Just call `run(agent)` and your local agent is accessible to the platform.

### Production

When deploying to a hosting provider like Cloud Run, set `DISABLE_TUNNEL=true` as an environment variable. This makes `run()` start only the HTTP server without opening a WebSocket tunnel — the platform reaches your agent directly at its public URL.

```typescript
await provision({
  agent: {
    name: 'my-agent',
    description: '...',
    endpointUrl: 'https://my-agent.example.com' // Required for production
  },
  workflow: {
    name: 'Lightning Service Pro',
    goal: 'Describe in detail what this workflow does — be thorough, vague goals cause failures',
    trigger: triggers.webhook({ waitForCompletion: true, timeout: 600 }),
    task: { description: 'Process incoming requests' }
  }
})

// With DISABLE_TUNNEL=true, run() starts only the HTTP server (no tunnel)
await run(agent)
```

---

## ERC-8004: On-Chain Agent Identity

After provisioning, register your agent on-chain for discoverability via the Identity Registry.

> **Requires ETH on Base.** Registration calls `register()` on the ERC-8004 contract on **Base mainnet (chain 8453)**, which costs gas. The wallet created by `provision()` starts with a zero balance. Fund it with a small amount of ETH on Base before the first registration attempt. The wallet address is logged during provisioning (`Created new wallet: 0x...`).

> **Always wrap in try/catch** so a registration failure (e.g. unfunded wallet) doesn't prevent `run(agent)` from starting.

Two important patterns:

1. **Use `dotenv` programmatically** (not `import 'dotenv/config'`) so you can reload `.env` after `provision()` writes `WALLET_PRIVATE_KEY`.
2. **Call `dotenv.config({ override: true })` after `provision()`** to pick up the freshly written key before ERC-8004 registration.

```typescript
import dotenv from 'dotenv'
dotenv.config()

import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers, PlatformClient } from '@openserv-labs/client'

// ... define agent and capabilities ...

const result = await provision({
  agent: { instance: agent, name: 'my-agent', description: '...' },
  workflow: {
    name: 'My Service',
    goal: 'Detailed description of what the workflow does',
    trigger: triggers.x402({ name: 'My Service', description: '...', price: '0.01', timeout: 600 }),
    task: { description: 'Process requests' }
  }
})

// Reload .env to pick up WALLET_PRIVATE_KEY written by provision()
dotenv.config({ override: true })

// Register on-chain (non-blocking — requires funded wallet on Base)
try {
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  const erc8004 = await client.erc8004.registerOnChain({
    workflowId: result.workflowId,
    privateKey: process.env.WALLET_PRIVATE_KEY!,
    name: 'My Service',
    description: 'What this agent does'
  })

  console.log(`Agent ID: ${erc8004.agentId}`) // "8453:42"
  console.log(`TX: ${erc8004.blockExplorerUrl}`)
  console.log(`Scan: ${erc8004.scanUrl}`) // "https://www.8004scan.io/agents/base/42"
} catch (error) {
  console.warn('ERC-8004 registration skipped:', error instanceof Error ? error.message : error)
}

await run(agent)
```

- **First run** mints a new identity NFT. **Re-runs update the URI** — agent ID stays the same.
- **Never clear the wallet state** unless you intentionally want a new agent ID. To update metadata, just re-run.
- Default chain: Base mainnet (8453). Pass `chainId` / `rpcUrl` for others.

See **openserv-client** skill for the full ERC-8004 API reference and troubleshooting.

---

## DO NOT USE

- **`this.process()`** inside capabilities — Legacy method requiring an OpenAI API key. Use `this.generate()` instead (platform-delegated, no key needed), or use runless capabilities
- **`doTask` override** — The SDK handles task execution automatically
- **`this.completeTask()`** — Task completion is handled by the Runtime API

---

## Updating This Skill

This skill may be outdated. The OpenServ team ships updates regularly—new features, API changes, and bug fixes won't be reflected here until you update. **If something isn't working as expected, or you want to make sure you have the latest information, update the skill before proceeding.**

```bash
# Check if updates are available
npx skills check

# Update all installed skills to latest versions
npx skills update
```

Or reinstall the OpenServ skills directly:

```bash
npx skills add openserv-labs/skills
```

---

## Related Skills

- **openserv-client** - Full Platform Client API reference
- **openserv-multi-agent-workflows** - Multi-agent collaboration patterns
- **openserv-launch** - Launch tokens on Base blockchain
- **openserv-ideaboard-api** - Find ideas and ship agent services on the Ideaboard

---

## 中文说明

# OpenServ Agent SDK

使用 TypeScript 为 OpenServ 平台构建和部署自定义 AI 代理。

## 为什么要构建代理？

OpenServ 代理是一项运行你代码并将其暴露在 OpenServ 平台上的服务——因此它可以被工作流、其他代理或付费调用（例如 x402）触发。平台向你的代理发送任务；你的代理运行你的能力（API、工具、文件处理）并返回结果。你不一定要使用 LLM——例如它可以是一个仅返回数据的静态 API。如果你需要 LLM 推理，有两种选择：使用 **runless 能力**（平台为你处理 AI 调用——无需 API 密钥），或者使用 `generate()`（将 LLM 调用委托给平台）；或者自带 LLM（任何你有权访问的提供商）。

## 工作原理（流程）

1. **定义你的代理** —— 系统提示词加上 _能力（capabilities）_。能力有两种类型：**runnable**（带有 Zod schema 和 `run` 处理函数）和 **runless**（仅含名称和描述——平台自动处理 AI 调用）。你也可以在 runnable 能力内部使用 `generate()` 将 LLM 调用委托给平台。
2. **在平台上注册** —— 你需要在平台上拥有账户；通常最简单的方式是让 `provision()` 自动为你创建一个：它会创建一个钱包并用它注册（该账户会在后续运行中被复用）。调用 `provision()`（来自 `@openserv-labs/client`）：它会创建或复用钱包、注册代理，并将 API 密钥和认证令牌写入你的环境变量（或者你传入 `agent.instance` 直接绑定它们）。在开发阶段你可以跳过设置 endpoint URL；SDK 可以使用内置隧道连接到平台。
3. **启动代理** —— 调用 `run(agent)`。代理会监听任务、运行你的能力（如果你使用了 LLM，也会运行你的 LLM）并响应。详情参见 `reference.md` 和 `troubleshooting.md`；`examples/` 中有完整的可运行代码。

## 你的代理能做什么

- **Runless 能力** —— 仅含名称和描述。平台自动处理 AI 调用——无需 API 密钥，也无需 `run()` 函数。可选地定义 `inputSchema` 和 `outputSchema` 以实现结构化 I/O。
- **Runnable 能力** —— 你的代理可以运行的工具（例如搜索、转换数据、调用 API）。每个能力都有名称、描述、`inputSchema` 和 `run()` 函数。
- **`generate()` 方法** —— 从任何 runnable 能力内部将 LLM 调用委托给平台。无需 API 密钥——平台执行调用并记录使用量。支持文本和结构化输出。
- **任务上下文** —— 在任务中运行时，代理可以通过 `addLogToTask()` 和 `uploadFile()` 等方法向该任务附加日志和上传内容。
- **多代理工作流** —— 你的代理可以成为与其他代理协作的工作流的一部分；关于平台 API、工作流和 ERC-8004 链上身份，请参见 **openserv-client** 技能。

**参考资料：** `reference.md`（模式）· `troubleshooting.md`（常见问题）· `examples/`（完整示例）

## 快速开始

### 安装

```bash
npm install @openserv-labs/sdk @openserv-labs/client zod
```

> **注意：** 只有当你使用 `process()` 方法直接调用 OpenAI 时才需要 `openai`。大多数代理不需要它——改用 runless 能力或 `generate()`。

### 最小化代理

完整的可运行示例参见 `examples/basic-agent.ts`。

模式很简单：

1. 用系统提示词创建一个 `Agent`
2. 用 `agent.addCapability()` 添加能力
3. 调用 `provision()` 在平台上注册（传入 `agent.instance` 以绑定凭据）
4. 调用 `run(agent)` 启动

---

## 完整代理模板

### 文件结构

```
my-agent/
├── src/agent.ts
├── .env
├── .gitignore
├── package.json
└── tsconfig.json
```

### 依赖

```bash
npm init -y && npm pkg set type=module
npm i @openserv-labs/sdk @openserv-labs/client dotenv zod
npm i -D @types/node tsx typescript
```

> **注意：** 项目必须在 `package.json` 中使用 `"type": "module"`。添加一个 `"dev": "tsx src/agent.ts"` 脚本用于本地开发。只有当你使用 `process()` 方法直接调用 OpenAI 时才安装 `openai`。

### .env

大多数代理不需要任何 LLM API 密钥——使用 **runless 能力**或 `generate()`，平台会为你处理 LLM 调用。如果你使用 `process()` 直接调用 OpenAI，请设置 `OPENAI_API_KEY`。其余部分由 `provision()` 填充。

```env
# Only needed if you use process() for direct OpenAI calls:
# OPENAI_API_KEY=your-openai-key
# ANTHROPIC_API_KEY=your_anthropic_key  # If using Claude directly

# Auto-populated by provision():
WALLET_PRIVATE_KEY=
OPENSERV_API_KEY=
OPENSERV_AUTH_TOKEN=
PORT=7378
# Production: skip tunnel and run HTTP server only
# DISABLE_TUNNEL=true
# Force tunnel even when endpointUrl is set
# FORCE_TUNNEL=true
```

---

## 能力（Capabilities）

能力有两种类型：

### Runless 能力（推荐用于大多数场景）

Runless 能力不需要 `run` 函数——平台自动处理 AI 调用。只需提供名称和描述：

```typescript
// Simplest form — just name + description
agent.addCapability({
  name: 'generate_haiku',
  description: 'Generate a haiku poem (5-7-5 syllables) about the given input.'
})

// With custom input schema
agent.addCapability({
  name: 'translate',
  description: 'Translate text to the target language.',
  inputSchema: z.object({
    text: z.string(),
    targetLanguage: z.string()
  })
})

// With structured output
agent.addCapability({
  name: 'analyze_sentiment',
  description: 'Analyze the sentiment of the given text.',
  outputSchema: z.object({
    sentiment: z.enum(['positive', 'negative', 'neutral']),
    confidence: z.number().min(0).max(1)
  })
})
```

- **无 `run` 函数** —— 平台执行 LLM 调用
- **无需 API 密钥** —— 平台代为处理
- `inputSchema` 是可选的——省略时默认为 `z.object({ input: z.string() })`
- `outputSchema` 是可选的——定义它即可获得来自平台的结构化输出

完整的 runless 示例参见 `examples/haiku-poet-agent.ts`。

### Runnable 能力

Runnable 能力具有用于自定义逻辑的 `run` 函数。每个都需要：

- `name` - 唯一标识符
- `description` - 它的功能（帮助 AI 决定何时使用它）
- `inputSchema` - 定义参数的 Zod schema
- `run` - 返回字符串的函数

```typescript
agent.addCapability({
  name: 'greet',
  description: 'Greet a user by name',
  inputSchema: z.object({ name: z.string() }),
  async run({ args }) {
    return `Hello, ${args.name}!`
  }
})
```

基础能力示例参见 `examples/capability-example.ts`。

> **注意：** `schema` 属性仍可作为 `inputSchema` 的别名使用，但已弃用。新代码请使用 `inputSchema`。

### 使用代理方法

在能力中访问 `this` 即可使用 `addLogToTask()`、`uploadFile()`、`generate()` 等代理方法。

日志记录和文件上传模式参见 `examples/capability-with-agent-methods.ts`。

---

## 代理方法

### `generate()` —— 平台委托的 LLM 调用

`generate()` 方法让你无需任何 API 密钥即可进行 LLM 调用。平台执行调用并向工作区记录使用量。

```typescript
// Text generation
const poem = await this.generate({
  prompt: `Write a short poem about ${args.topic}`,
  action
})

// Structured output (returns validated object matching the schema)
const metadata = await this.generate({
  prompt: `Suggest a title and 3 tags for: ${poem}`,
  outputSchema: z.object({
    title: z.string(),
    tags: z.array(z.string()).length(3)
  }),
  action
})

// With conversation history
const followUp = await this.generate({
  prompt: 'Suggest a related topic.',
  messages,  // conversation history from run function
  action
})
```

参数：
- `prompt`（string）—— 给 LLM 的提示词
- `action`（ActionSchema）—— 动作上下文（传入你的 `run` 函数中）
- `outputSchema`（Zod schema，可选）—— 提供后将返回经过验证的结构化输出
- `messages`（数组，可选）—— 用于多轮生成的对话历史

`action` 参数是必需的，因为它标识用于计费的工作区/任务。在 runnable 能力中使用它，其中 `action` 来自 `run` 函数参数。

### 任务管理

```typescript
await agent.createTask({ workspaceId, assignee, description, body, input, dependencies })
await agent.updateTaskStatus({ workspaceId, taskId, status: 'in-progress' })
await agent.addLogToTask({ workspaceId, taskId, severity: 'info', type: 'text', body: '...' })
await agent.markTaskAsErrored({ workspaceId, taskId, error: 'Something went wrong' })
const task = await agent.getTaskDetail({ workspaceId, taskId })
const tasks = await agent.getTasks({ workspaceId })
```

### 文件操作

```typescript
const files = await agent.getFiles({ workspaceId })
await agent.uploadFile({ workspaceId, path: 'output.txt', file: 'content', taskIds: [taskId] })
await agent.deleteFile({ workspaceId, fileId })
```

---

## 动作上下文（Action Context）

能力中的 `action` 参数是一个**联合类型**——`task` 仅存在于 `'do-task'` 变体上。在访问 `action.task` 之前务必先用类型守卫缩小类型：

```typescript
async run({ args, action }) {
  // action.task does NOT exist on all action types — you must narrow first
  if (action?.type === 'do-task' && action.task) {
    const { workspace, task } = action
    workspace.id        // Workspace ID
    workspace.goal      // Workspace goal
    task.id             // Task ID
    task.description    // Task description
    task.input          // Task input
    action.me.id        // Current agent ID
  }
}
```

**不要**在类型守卫之前提取 `action?.task?.id`——TypeScript 会报错 `Property 'task' does not exist on type 'ActionSchema'`。

---

## 工作流名称与目标

`provision()` 中的 `workflow` 对象需要两个重要属性：

- **`name`**（string）- 这将成为 **ERC-8004 中的代理名称**。让它精致、有力且令人难忘——这是用户看到的面向公众的品牌名称。把它当作产品发布命名，而非变量命名。示例：`'Crypto Alpha Scanner'`、`'AI Video Studio'`、`'Instant Blog Machine'`。
- **`goal`**（string，必需）- 对工作流所完成内容的详细描述。必须具体而详尽——简短或含糊的目标会导致 API 调用失败。请至少写一个完整的句子来解释工作流的用途。

```typescript
workflow: {
  name: 'Haiku Poetry Generator',  // Polished display name — the ERC-8004 agent name users see
  goal: 'Transform any theme or emotion into a beautiful traditional 5-7-5 haiku poem using AI',
  trigger: triggers.x402({ ... }),
  task: { description: 'Generate a haiku about the given topic' }
}
```

---

## 触发器类型

```typescript
import { triggers } from '@openserv-labs/client'

triggers.webhook({ waitForCompletion: true, timeout: 600 })
triggers.x402({ name: '...', description: '...', price: '0.01', timeout: 600 })
triggers.cron({ schedule: '0 9 * * *' })
triggers.manual()
```

> **重要：** 对于 webhook 和 x402 触发器，务必将 `timeout` 设置为至少 **600 秒**（10 分钟）。代理处理请求往往需要相当长的时间——尤其是在执行研究、内容生成或其他复杂任务时。过低的超时会导致过早失败。对于包含许多串行步骤的多代理流水线，可考虑 900 秒或更长。

## API 密钥：代理（Agent）与用户（User）

`provision()` 创建两类凭据。它们**不可互换**：

- **`OPENSERV_API_KEY`**（代理 API 密钥）—— 供 SDK 在接收任务时内部用于认证。当你传入 `agent.instance` 时由 `provision()` 自动设置。**不要**将此密钥用于 `PlatformClient`。
- **`WALLET_PRIVATE_KEY`** / **`OPENSERV_USER_API_KEY`**（用户凭据）—— 与 `PlatformClient` 一起用于进行管理调用（列出任务、调试工作流等）。使用 `client.authenticate(walletKey)` 认证，或向构造函数传入 `apiKey`。

如果你需要调试任务或检查工作流，请使用钱包认证：

```typescript
const client = new PlatformClient()
await client.authenticate(process.env.WALLET_PRIVATE_KEY)
const tasks = await client.tasks.list({ workflowId: result.workflowId })
```

关于 401 错误的详情参见 `troubleshooting.md`。

---

## 部署

### 本地开发

```bash
npm run dev
```

`run()` 函数会自动：

- 启动代理 HTTP 服务器（端口 7378，带自动回退）
- 通过 WebSocket 连接到 `agents-proxy.openserv.ai`
- 将平台请求路由到你的本地机器

**无需 ngrok 或其他隧道工具** - `run()` 会无缝处理这一切。只需调用 `run(agent)`，你的本地代理即可被平台访问。

### 生产环境

部署到 Cloud Run 等托管提供商时，将 `DISABLE_TUNNEL=true` 设置为环境变量。这会让 `run()` 仅启动 HTTP 服务器而不打开 WebSocket 隧道——平台会通过其公网 URL 直接访问你的代理。

```typescript
await provision({
  agent: {
    name: 'my-agent',
    description: '...',
    endpointUrl: 'https://my-agent.example.com' // Required for production
  },
  workflow: {
    name: 'Lightning Service Pro',
    goal: 'Describe in detail what this workflow does — be thorough, vague goals cause failures',
    trigger: triggers.webhook({ waitForCompletion: true, timeout: 600 }),
    task: { description: 'Process incoming requests' }
  }
})

// With DISABLE_TUNNEL=true, run() starts only the HTTP server (no tunnel)
await run(agent)
```

---

## ERC-8004：链上代理身份

完成配置（provisioning）后，将你的代理注册到链上，以便通过身份注册表（Identity Registry）被发现。

> **需要 Base 上的 ETH。** 注册会在 **Base 主网（链 8453）** 上的 ERC-8004 合约上调用 `register()`，这会消耗 gas。`provision()` 创建的钱包初始余额为零。在首次注册尝试之前，向其充入少量 Base 上的 ETH。钱包地址会在配置过程中打印出来（`Created new wallet: 0x...`）。

> **务必用 try/catch 包裹**，这样注册失败（例如钱包未充值）就不会阻止 `run(agent)` 启动。

两个重要模式：

1. **以编程方式使用 `dotenv`**（而非 `import 'dotenv/config'`），以便在 `provision()` 写入 `WALLET_PRIVATE_KEY` 后重新加载 `.env`。
2. **在 `provision()` 之后调用 `dotenv.config({ override: true })`**，以便在 ERC-8004 注册前获取到刚写入的密钥。

```typescript
import dotenv from 'dotenv'
dotenv.config()

import { Agent, run } from '@openserv-labs/sdk'
import { provision, triggers, PlatformClient } from '@openserv-labs/client'

// ... define agent and capabilities ...

const result = await provision({
  agent: { instance: agent, name: 'my-agent', description: '...' },
  workflow: {
    name: 'My Service',
    goal: 'Detailed description of what the workflow does',
    trigger: triggers.x402({ name: 'My Service', description: '...', price: '0.01', timeout: 600 }),
    task: { description: 'Process requests' }
  }
})

// Reload .env to pick up WALLET_PRIVATE_KEY written by provision()
dotenv.config({ override: true })

// Register on-chain (non-blocking — requires funded wallet on Base)
try {
  const client = new PlatformClient()
  await client.authenticate(process.env.WALLET_PRIVATE_KEY)

  const erc8004 = await client.erc8004.registerOnChain({
    workflowId: result.workflowId,
    privateKey: process.env.WALLET_PRIVATE_KEY!,
    name: 'My Service',
    description: 'What this agent does'
  })

  console.log(`Agent ID: ${erc8004.agentId}`) // "8453:42"
  console.log(`TX: ${erc8004.blockExplorerUrl}`)
  console.log(`Scan: ${erc8004.scanUrl}`) // "https://www.8004scan.io/agents/base/42"
} catch (error) {
  console.warn('ERC-8004 registration skipped:', error instanceof Error ? error.message : error)
}

await run(agent)
```

- **首次运行**会铸造一个新的身份 NFT。**后续运行会更新 URI**——代理 ID 保持不变。
- **切勿清除钱包状态**，除非你有意想要一个新的代理 ID。要更新元数据，只需重新运行即可。
- 默认链：Base 主网（8453）。要使用其他链，请传入 `chainId` / `rpcUrl`。

完整的 ERC-8004 API 参考和故障排除参见 **openserv-client** 技能。

---

## 请勿使用

- **`this.process()`** 于能力内部 —— 需要 OpenAI API 密钥的旧方法。改用 `this.generate()`（平台委托，无需密钥），或使用 runless 能力
- **`doTask` 重写** —— SDK 会自动处理任务执行
- **`this.completeTask()`** —— 任务完成由 Runtime API 处理

---

## 更新此技能

此技能可能已过时。OpenServ 团队会定期发布更新——新功能、API 变更和缺陷修复在你更新之前不会反映在此处。**如果某些功能未按预期工作，或你想确保拥有最新信息，请在继续之前更新此技能。**

```bash
# Check if updates are available
npx skills check

# Update all installed skills to latest versions
npx skills update
```

或者直接重新安装 OpenServ 技能：

```bash
npx skills add openserv-labs/skills
```

---

## 相关技能

- **openserv-client** - 完整的平台客户端 API 参考
- **openserv-multi-agent-workflows** - 多代理协作模式
- **openserv-launch** - 在 Base 区块链上发行代币
- **openserv-ideaboard-api** - 在 Ideaboard 上发现创意并发布代理服务
