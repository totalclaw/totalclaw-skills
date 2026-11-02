# AgentSecrets — OpenClaw Integration

> Native zero-knowledge credential resolution for OpenClaw via the built-in exec provider

AgentSecrets ships as a native exec provider for OpenClaw's SecretRef system. Your agent resolves credentials at execution time without storing them anywhere OpenClaw can read — no plaintext config, no env block, no values in agent context.

## Setup

### From ClawHub
```bash
openclaw skill install agentsecrets
```

### Manual
```bash
cp -r integrations/openclaw ~/.openclaw/skills/agentsecrets
```

## Prerequisites

Install the AgentSecrets CLI:

```bash
brew install The-17/tap/agentsecrets
# or
npm install -g @the-17/agentsecrets
# or
pip install agentsecrets-cli
```

Then initialise and configure:

```bash
agentsecrets init
agentsecrets secrets set STRIPE_KEY=sk_live_...
agentsecrets workspace allowlist add api.stripe.com
```

## How the Exec Provider Works

AgentSecrets registers itself as an exec provider in OpenClaw's SecretRef system (shipped in v2026.2.26). When your agent references a secret, OpenClaw calls the AgentSecrets binary directly to resolve it. The value is injected into the process at execution time and never written to any OpenClaw config file.

```bash
# OpenClaw resolves this via the AgentSecrets exec provider
# The agent never sees the value — only the response
agentsecrets exec
```

This means you do not need to configure credentials in `~/.openclaw/.env` or any OpenClaw config. The SecretRef system handles the resolution, and AgentSecrets handles the zero-knowledge guarantee.

## What the Agent Can Do

Once installed, your OpenClaw agent can manage the full credentials workflow autonomously:

```bash
agentsecrets status                          # check workspace, project, and active environment
agentsecrets environment switch production   # switch to the correct environment
agentsecrets secrets diff                    # detect any drift between local and cloud
agentsecrets secrets pull                    # sync if needed
agentsecrets call \
  --url https://api.stripe.com/v1/balance \
  --bearer STRIPE_KEY                        # make the authenticated call
agentsecrets proxy logs                      # audit what happened
```

The agent passes key names. It never sees values. Every call is logged against the active environment.

## Environment Variable Injection

For processes that need credentials as environment variables:

```bash
agentsecrets env -- npm run dev
agentsecrets env -- python script.py
```

Values are injected into the child process at spawn time. Nothing is written to disk.

## Links

- [Official Website](https://agentsecrets.theseventeen.co)
- [Engineering Blog](https://engineering.theseventeen.co/series/building-agentsecrets)
- [GitHub](https://github.com/The-17/agentsecrets)
- [Security Docs](https://github.com/The-17/agentsecrets/blob/main/docs/PROXY.md)

---

## 中文说明

# AgentSecrets — OpenClaw 集成

> 通过内置 exec 提供方为 OpenClaw 提供原生的零知识凭据解析

AgentSecrets 以原生 exec 提供方的形式接入 OpenClaw 的 SecretRef 系统。你的智能体在执行时解析凭据，而不会将其存储在任何 OpenClaw 可读取的位置 —— 无明文配置、无 env 块、智能体上下文中也无凭据值。

## 安装

### 从 ClawHub 安装
```bash
openclaw skill install agentsecrets
```

### 手动安装
```bash
cp -r integrations/openclaw ~/.openclaw/skills/agentsecrets
```

## 前置条件

安装 AgentSecrets CLI：

```bash
brew install The-17/tap/agentsecrets
# or
npm install -g @the-17/agentsecrets
# or
pip install agentsecrets-cli
```

然后初始化并配置：

```bash
agentsecrets init
agentsecrets secrets set STRIPE_KEY=sk_live_...
agentsecrets workspace allowlist add api.stripe.com
```

## Exec 提供方的工作原理

AgentSecrets 将自身注册为 OpenClaw SecretRef 系统中的 exec 提供方（随 v2026.2.26 发布）。当你的智能体引用某个 secret 时，OpenClaw 直接调用 AgentSecrets 二进制文件来解析它。该值在执行时被注入进程，永远不会写入任何 OpenClaw 配置文件。

```bash
# OpenClaw resolves this via the AgentSecrets exec provider
# The agent never sees the value — only the response
agentsecrets exec
```

这意味着你无需在 `~/.openclaw/.env` 或任何 OpenClaw 配置中配置凭据。SecretRef 系统负责解析，AgentSecrets 负责零知识保证。

## 智能体能做什么

一旦安装，你的 OpenClaw 智能体即可自主管理完整的凭据工作流：

```bash
agentsecrets status                          # check workspace, project, and active environment
agentsecrets environment switch production   # switch to the correct environment
agentsecrets secrets diff                    # detect any drift between local and cloud
agentsecrets secrets pull                    # sync if needed
agentsecrets call \
  --url https://api.stripe.com/v1/balance \
  --bearer STRIPE_KEY                        # make the authenticated call
agentsecrets proxy logs                      # audit what happened
```

智能体传递的是 key 名称，它永远看不到值。每次调用都会针对活动环境被记录。

## 环境变量注入

对于需要将凭据作为环境变量的进程：

```bash
agentsecrets env -- npm run dev
agentsecrets env -- python script.py
```

值在子进程派生时被注入。没有任何内容写入磁盘。

## 链接

- [Official Website](https://agentsecrets.theseventeen.co)
- [Engineering Blog](https://engineering.theseventeen.co/series/building-agentsecrets)
- [GitHub](https://github.com/The-17/agentsecrets)
- [Security Docs](https://github.com/The-17/agentsecrets/blob/main/docs/PROXY.md)