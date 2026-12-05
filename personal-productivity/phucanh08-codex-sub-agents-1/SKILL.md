---
name: codex-cli
description: 使用 OpenAI Codex CLI 执行编码任务。触发器：codex、代码审查、修复 CI、重构代码、实现功能、编码代理、gpt-5-codex。使 Clawdbot 能够将编码工作委托给 Codex CLI 作为子代理或直接工具。
description_en: "Use OpenAI Codex CLI to perform coding tasks. Triggers: codex, code review, fix CI, refactor code, implement feature, coding agent, gpt-5-codex. Enables Clawdbot to delegate coding work to Codex CLI as a subagent or direct tool."
description_ar: "استخدم OpenAI Codex CLI لتنفيذ مهام الترميز. المشغلات: المخطوطة، مراجعة الكود، إصلاح CI، كود إعادة التصنيع، ميزة التنفيذ، وكيل الترميز، gpt-5-codex. يُمكّن Clawdbot من تفويض عمل البرمجة إلى Codex CLI كوكيل فرعي أو أداة مباشرة."
description_ms: "Gunakan OpenAI Codex CLI untuk melaksanakan tugas pengekodan. Pencetus: codex, semakan kod, baiki CI, refaktor kod, laksanakan ciri, agen pengekodan, gpt-5-codex. Membolehkan Clawdbot mewakilkan kerja pengekodan kepada Codex CLI sebagai subagen atau alat langsung."
description_vi: "Sử dụng OpenAI Codex CLI để thực hiện các tác vụ lập trình. Kích hoạt: codex, đánh giá mã, sửa CI, tái cấu trúc mã, triển khai tính năng, tác nhân lập trình, gpt-5-codex. Cho phép Clawdbot ủy thác công việc lập trình cho Codex CLI như một tác nhân con hoặc công cụ trực tiếp."

---

# OpenAI Codex CLI Skill

Use OpenAI Codex CLI (`codex`) for coding tasks including code review, refactoring, bug fixes, CI repairs, and feature implementation. Codex CLI runs locally on your machine with full filesystem access.

## When to Use

- User asks for code changes, refactoring, or implementation
- CI/build failures need fixing
- Code review before commit/push
- Large codebase exploration or explanation
- Tasks requiring file editing + command execution
- When GPT-5-Codex model strengths are needed (code generation, tool use)

## Installation & Auth

Codex CLI requires ChatGPT Plus/Pro/Business/Enterprise subscription.

```bash
# Install
npm i -g @openai/codex

# Authenticate (opens browser for OAuth)
codex login

# Or use API key
printenv OPENAI_API_KEY | codex login --with-api-key

# Verify auth
codex login status
```

## Core Commands

### Interactive Mode (TUI)
```bash
codex                           # Launch interactive terminal UI
codex "explain this codebase"   # Start with a prompt
codex --cd ~/projects/myapp     # Set working directory
```

### Non-Interactive (Scripting)
```bash
codex exec "fix the CI failure"                    # Run and exit
codex exec --full-auto "add input validation"      # Auto-approve workspace writes
codex exec --json "list all API endpoints"         # JSON output for parsing
codex exec -i screenshot.png "match this design"   # With image input
```

### Session Management
```bash
codex resume               # Pick from recent sessions
codex resume --last        # Continue most recent
codex resume <SESSION_ID>  # Resume specific session
```

## Slash Commands (In TUI)

| Command | Purpose |
|---------|---------|
| `/model` | Switch model (gpt-5-codex, gpt-5) |
| `/approvals` | Set approval mode (Auto, Read Only, Full Access) |
| `/review` | Code review against branch, uncommitted changes, or specific commit |
| `/diff` | Show Git diff including untracked files |
| `/compact` | Summarize conversation to free context |
| `/init` | Generate AGENTS.md scaffold |
| `/status` | Show session config and token usage |
| `/undo` | Revert most recent turn |
| `/new` | Start fresh conversation |
| `/mcp` | List configured MCP tools |
| `/mention <path>` | Attach file to conversation |

## Approval Modes

| Mode | Behavior |
|------|----------|
| **Auto** (default) | Read/edit/run commands in workspace; asks for outside access |
| **Read Only** | Browse files only; requires approval for changes |
| **Full Access** | Full machine access including network (use sparingly) |

## Key Flags

| Flag | Purpose |
|------|---------|
| `--model, -m <model>` | Override model (gpt-5-codex, gpt-5) |
| `--cd, -C <path>` | Set working directory |
| `--add-dir <path>` | Add additional writable roots |
| `--image, -i <path>` | Attach image(s) to prompt |
| `--full-auto` | Workspace write + approve on failure |
| `--sandbox <mode>` | read-only, workspace-write, danger-full-access |
| `--json` | Output newline-delimited JSON |
| `--search` | Enable web search tool |

## Clawdbot Integration Patterns

### Pattern 1: Direct exec Tool
Call Codex from Clawdbot's exec tool for coding tasks:

```bash
# In Clawdbot session
exec codex exec --full-auto --cd ~/projects/medreport "fix the TypeScript errors in src/components"
```

### Pattern 2: Subagent Delegation
Spawn a coding subagent that uses Codex:

```json5
// In agents.defaults or per-agent config
{
  agents: {
    list: [
      {
        id: "coder",
        workspace: "~/clawd-coder",
        model: "openai-codex/gpt-5.2",  // Uses Codex auth
        tools: {
          allow: ["exec", "read", "write", "edit", "apply_patch", "process"]
        }
      }
    ]
  }
}
```

### Pattern 3: CLI Backend Fallback
Configure Codex as a text-only fallback:

```json5
{
  agents: {
    defaults: {
      cliBackends: {
        "codex-cli": {
          command: "codex",
          args: ["exec", "--full-auto"],
          output: "text",
          sessionArg: null  // Codex manages its own sessions
        }
      }
    }
  }
}
```

### Pattern 4: MCP Server Mode
Run Codex as an MCP server for other agents:

```bash
codex mcp-server  # Exposes Codex tools via stdio MCP
```

## Clawdbot Config: OpenAI Codex Provider

Use your ChatGPT Pro subscription via the `openai-codex` provider:

```json5
{
  agents: {
    defaults: {
      model: { primary: "openai-codex/gpt-5.2" },
      models: {
        "openai-codex/gpt-5.2": { alias: "Codex" },
        "anthropic/claude-opus-4-5": { alias: "Opus" }
      }
    }
  }
}
```

Auth syncs automatically from `~/.codex/auth.json` to Clawdbot's auth profiles.

## Code Review Workflow

```bash
# Interactive review
codex
/review  # Choose: branch, uncommitted, or specific commit

# Non-interactive
codex exec "review the changes in this PR against main branch"
```

## Multi-Directory Projects

```bash
# Work across monorepo packages
codex --cd apps/frontend --add-dir ../backend --add-dir ../shared

# Or in TUI
codex --cd ~/projects/myapp --add-dir ~/projects/shared-lib
```

## Custom Slash Commands

Create reusable prompts in `~/.codex/prompts/`:

```markdown
<!-- ~/.codex/prompts/pr.md -->
---
description: Prepare and open a draft PR
argument-hint: [BRANCH=<name>] [TITLE="<title>"]
---

Create branch `dev/$BRANCH` if specified.
Stage and commit changes with a clear message.
Open a draft PR with title $TITLE or auto-generate one.
```

Invoke: `/prompts:pr BRANCH=feature-auth TITLE="Add OAuth flow"`

## MCP Integration

Add MCP servers to extend Codex:

```bash
# Add stdio server
codex mcp add github -- npx @anthropic/mcp-server-github

# Add HTTP server
codex mcp add docs --url https://mcp.deepwiki.com/mcp

# List configured
codex mcp list
```

## Web Search

Enable in `~/.codex/config.toml`:

```toml
[features]
web_search_request = true

[sandbox_workspace_write]
network_access = true
```

Then Codex can search for current docs, APIs, etc.

## Best Practices

1. **Start with `/init`** to create AGENTS.md with repo-specific instructions
2. **Use `/review` before commits** for AI code review
3. **Set `/approvals` appropriately** — Auto for trusted repos, Read Only for exploration
4. **Use `--add-dir`** for monorepos instead of `danger-full-access`
5. **Resume sessions** to maintain context across coding sessions
6. **Attach images** for UI work, design specs, error screenshots

## Example Workflows

### Fix CI Failure
```bash
codex exec --full-auto "The CI is failing on the lint step. Fix all ESLint errors."
```

### Refactor Component
```bash
codex exec --cd src/components "Refactor UserProfile.tsx to use React Query instead of useEffect for data fetching"
```

### Implement Feature from Spec
```bash
codex exec -i spec.png --cd ~/projects/app "Implement this feature based on the design spec"
```

### Code Review PR
```bash
codex exec "Review the diff between main and feature/auth branch. Focus on security issues."
```

## Troubleshooting

| Issue | Solution |
|-------|----------|
| Auth fails | Run `codex logout` then `codex login` |
| Commands blocked | Check `/approvals`, may need `--full-auto` |
| Out of context | Use `/compact` to summarize |
| Wrong directory | Use `--cd` flag or check `/status` |
| Model unavailable | Verify subscription tier supports model |

## References

- [Codex CLI Overview](https://developers.openai.com/codex/cli)
- [Codex CLI Features](https://developers.openai.com/codex/cli/features)
- [Codex CLI Reference](https://developers.openai.com/codex/cli/reference)
- [Slash Commands Guide](https://developers.openai.com/codex/cli/slash-commands)
- [AGENTS.md Spec](https://agents.md)
- [Codex GitHub](https://github.com/openai/codex)

---

## 中文说明

# OpenAI Codex CLI 技能

使用 OpenAI Codex CLI（`codex`）执行编码任务，包括代码审查、重构、缺陷修复、CI 修复和功能实现。Codex CLI 在你的本地机器上运行，拥有完整的文件系统访问权限。

## 何时使用

- 用户要求代码变更、重构或实现
- 需要修复 CI/构建失败
- 提交/推送前的代码审查
- 大型代码库的探索或讲解
- 需要文件编辑 + 命令执行的任务
- 需要发挥 GPT-5-Codex 模型优势时（代码生成、工具使用）

## 安装与认证

Codex CLI 需要 ChatGPT Plus/Pro/Business/Enterprise 订阅。

```bash
# Install
npm i -g @openai/codex

# Authenticate (opens browser for OAuth)
codex login

# Or use API key
printenv OPENAI_API_KEY | codex login --with-api-key

# Verify auth
codex login status
```

## 核心命令

### 交互模式（TUI）
```bash
codex                           # Launch interactive terminal UI
codex "explain this codebase"   # Start with a prompt
codex --cd ~/projects/myapp     # Set working directory
```

### 非交互模式（脚本化）
```bash
codex exec "fix the CI failure"                    # Run and exit
codex exec --full-auto "add input validation"      # Auto-approve workspace writes
codex exec --json "list all API endpoints"         # JSON output for parsing
codex exec -i screenshot.png "match this design"   # With image input
```

### 会话管理
```bash
codex resume               # Pick from recent sessions
codex resume --last        # Continue most recent
codex resume <SESSION_ID>  # Resume specific session
```

## 斜杠命令（在 TUI 中）

| 命令 | 用途 |
|---------|------|
| `/model` | 切换模型（gpt-5-codex、gpt-5） |
| `/approvals` | 设置审批模式（Auto、Read Only、Full Access） |
| `/review` | 针对分支、未提交的变更或特定提交进行代码审查 |
| `/diff` | 显示包含未跟踪文件的 Git diff |
| `/compact` | 总结对话以释放上下文 |
| `/init` | 生成 AGENTS.md 脚手架 |
| `/status` | 显示会话配置和令牌使用量 |
| `/undo` | 撤销最近一轮 |
| `/new` | 开始新对话 |
| `/mcp` | 列出已配置的 MCP 工具 |
| `/mention <path>` | 将文件附加到对话 |

## 审批模式

| 模式 | 行为 |
|------|------|
| **Auto**（默认） | 在工作区内读取/编辑/运行命令；外部访问需请求批准 |
| **Read Only** | 仅浏览文件；变更需批准 |
| **Full Access** | 完整的机器访问权限，包括网络（请谨慎使用） |

## 关键标志

| 标志 | 用途 |
|------|------|
| `--model, -m <model>` | 覆盖模型（gpt-5-codex、gpt-5） |
| `--cd, -C <path>` | 设置工作目录 |
| `--add-dir <path>` | 添加额外的可写根目录 |
| `--image, -i <path>` | 向提示词附加图像 |
| `--full-auto` | 工作区写入 + 失败时批准 |
| `--sandbox <mode>` | read-only、workspace-write、danger-full-access |
| `--json` | 输出换行分隔的 JSON |
| `--search` | 启用网络搜索工具 |

## Clawdbot 集成模式

### 模式 1：直接 exec 工具
从 Clawdbot 的 exec 工具调用 Codex 来执行编码任务：

```bash
# In Clawdbot session
exec codex exec --full-auto --cd ~/projects/medreport "fix the TypeScript errors in src/components"
```

### 模式 2：子代理委托
派生一个使用 Codex 的编码子代理：

```json5
// In agents.defaults or per-agent config
{
  agents: {
    list: [
      {
        id: "coder",
        workspace: "~/clawd-coder",
        model: "openai-codex/gpt-5.2",  // Uses Codex auth
        tools: {
          allow: ["exec", "read", "write", "edit", "apply_patch", "process"]
        }
      }
    ]
  }
}
```

### 模式 3：CLI 后端回退
将 Codex 配置为纯文本回退：

```json5
{
  agents: {
    defaults: {
      cliBackends: {
        "codex-cli": {
          command: "codex",
          args: ["exec", "--full-auto"],
          output: "text",
          sessionArg: null  // Codex manages its own sessions
        }
      }
    }
  }
}
```

### 模式 4：MCP 服务器模式
将 Codex 作为 MCP 服务器为其他代理运行：

```bash
codex mcp-server  # Exposes Codex tools via stdio MCP
```

## Clawdbot 配置：OpenAI Codex 提供商

通过 `openai-codex` 提供商使用你的 ChatGPT Pro 订阅：

```json5
{
  agents: {
    defaults: {
      model: { primary: "openai-codex/gpt-5.2" },
      models: {
        "openai-codex/gpt-5.2": { alias: "Codex" },
        "anthropic/claude-opus-4-5": { alias: "Opus" }
      }
    }
  }
}
```

认证会自动从 `~/.codex/auth.json` 同步到 Clawdbot 的认证配置文件。

## 代码审查工作流

```bash
# Interactive review
codex
/review  # Choose: branch, uncommitted, or specific commit

# Non-interactive
codex exec "review the changes in this PR against main branch"
```

## 多目录项目

```bash
# Work across monorepo packages
codex --cd apps/frontend --add-dir ../backend --add-dir ../shared

# Or in TUI
codex --cd ~/projects/myapp --add-dir ~/projects/shared-lib
```

## 自定义斜杠命令

在 `~/.codex/prompts/` 中创建可复用的提示词：

```markdown
<!-- ~/.codex/prompts/pr.md -->
---
description: Prepare and open a draft PR
argument-hint: [BRANCH=<name>] [TITLE="<title>"]
---

Create branch `dev/$BRANCH` if specified.
Stage and commit changes with a clear message.
Open a draft PR with title $TITLE or auto-generate one.
```

调用：`/prompts:pr BRANCH=feature-auth TITLE="Add OAuth flow"`

## MCP 集成

添加 MCP 服务器以扩展 Codex：

```bash
# Add stdio server
codex mcp add github -- npx @anthropic/mcp-server-github

# Add HTTP server
codex mcp add docs --url https://mcp.deepwiki.com/mcp

# List configured
codex mcp list
```

## 网络搜索

在 `~/.codex/config.toml` 中启用：

```toml
[features]
web_search_request = true

[sandbox_workspace_write]
network_access = true
```

然后 Codex 即可搜索最新的文档、API 等。

## 最佳实践

1. **从 `/init` 开始**，创建带有仓库特定说明的 AGENTS.md
2. **提交前使用 `/review`** 进行 AI 代码审查
3. **适当设置 `/approvals`** —— 受信任的仓库用 Auto，探索时用 Read Only
4. **使用 `--add-dir`** 处理 monorepo，而非 `danger-full-access`
5. **恢复会话**以在多个编码会话间保持上下文
6. **附加图像**用于 UI 工作、设计规范、错误截图

## 示例工作流

### 修复 CI 失败
```bash
codex exec --full-auto "The CI is failing on the lint step. Fix all ESLint errors."
```

### 重构组件
```bash
codex exec --cd src/components "Refactor UserProfile.tsx to use React Query instead of useEffect for data fetching"
```

### 根据规范实现功能
```bash
codex exec -i spec.png --cd ~/projects/app "Implement this feature based on the design spec"
```

### 审查 PR 代码
```bash
codex exec "Review the diff between main and feature/auth branch. Focus on security issues."
```

## 故障排除

| 问题 | 解决方案 |
|-------|---------|
| 认证失败 | 运行 `codex logout` 然后 `codex login` |
| 命令被阻止 | 检查 `/approvals`，可能需要 `--full-auto` |
| 上下文耗尽 | 使用 `/compact` 进行总结 |
| 目录错误 | 使用 `--cd` 标志或检查 `/status` |
| 模型不可用 | 确认订阅层级支持该模型 |

## 参考资料

- [Codex CLI Overview](https://developers.openai.com/codex/cli)
- [Codex CLI Features](https://developers.openai.com/codex/cli/features)
- [Codex CLI Reference](https://developers.openai.com/codex/cli/reference)
- [Slash Commands Guide](https://developers.openai.com/codex/cli/slash-commands)
- [AGENTS.md Spec](https://agents.md)
- [Codex GitHub](https://github.com/openai/codex)
