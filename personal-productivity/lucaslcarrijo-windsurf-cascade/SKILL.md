---
name: windsurf-cascade
version: 1.0.0
description: 使用 Windsurf IDE 及其 Cascade AI 代理执行各种软件工程任务的综合技能（更新了 2026 年功能，包括技能、工作流程、内存、MCP 和多代理会话）。
description_en: "Comprehensive Skill using Windsurf IDE and its Cascade AI agent to perform various software engineering tasks (updated for 2026 functionality including Skill, Workflow, memory, MCP, and multi-agent Session)."
description_ar: "مهارة شاملة تستخدم Windsurf IDE ووكيل Cascade AI الخاص به لتنفيذ مهام هندسة البرمجيات المختلفة (تم تحديثها بوظائف 2026 بما في ذلك المهارات، سير العمل، الذاكرة، MCP، وجلسات الوكلاء المتعددين)."
description_ms: "Kemahiran Komprehensif menggunakan Windsurf IDE dan ejen AI Cascade-nya untuk melaksanakan pelbagai tugas kejuruteraan perisian (dikemas kini untuk fungsi 2026 termasuk Skill, Workflow, memori, MCP, dan Sesi berbilang ejen)."
description_vi: "Hướng dẫn toàn diện về việc sử dụng Windsurf IDE và tác nhân AI Cascade của nó để thực hiện các tác vụ kỹ thuật phần mềm khác nhau (cập nhật tính năng 2026, bao gồm Kỹ năng, Quy trình trình, bộ nhớ, MCP và đa tác nhân Phiên)."
author: Lucas Carrijo
---

# Windsurf Cascade Agent Skill

This skill provides a comprehensive guide and set of workflows for utilizing the Windsurf IDE and its Cascade AI agent, including all features from Wave 13 (January 2026).

## Installation

### Download

Download Windsurf Editor from [windsurf.com](https://windsurf.com) for your platform:
- **macOS**: `.dmg` installer (Intel and Apple Silicon)
- **Windows**: `.exe` installer
- **Linux**: `.deb` package (Debian/Ubuntu) or `.tar.gz` tarball

### Post-Installation Setup

**Add to PATH (optional but recommended):**

During onboarding, you can optionally install `windsurf` in PATH to launch from the command line:

```bash
# macOS - create symlink manually if needed
sudo ln -sF /Applications/Windsurf.app/Contents/Resources/app/bin/windsurf /usr/local/bin/windsurf

# Open a project from terminal
windsurf /path/to/project
```

**Import existing configuration:**

Windsurf supports importing settings, extensions, and keybindings from VS Code or Cursor during onboarding. You can also do this later via the Command Palette:

```
Cmd+Shift+P → "Import VS Code Settings"
Cmd+Shift+P → "Import Cursor Settings"
```

### WSL Setup (Windows)

Windsurf supports WSL (Beta). Connect to your WSL instance:
1. Click the bottom-left remote connection button
2. Select "Connect to WSL" or use Command Palette: `Remote-WSL: Connect to WSL`

For CLI access from WSL terminal, create a helper script:

```bash
#!/bin/bash
CURRENT_PATH=$(readlink -f "$1")
windsurf --folder-uri "vscode-remote://wsl+Ubuntu$CURRENT_PATH"
```

### Authentication

Sign up or log in to your Windsurf (formerly Codeium) account during onboarding or via the profile menu.

## Cascade — The AI Agent

Cascade is Windsurf's agentic AI assistant. It understands your entire codebase, tracks your real-time actions (edits, terminal, clipboard), and can autonomously create files, edit code across multiple files, run terminal commands, and maintain project memory.

### Cascade Modes

Cascade comes in two primary modes:

- **Write Mode** (`Cmd+L` / `Ctrl+L`): Full write access — creates files, edits code, runs terminal commands, and makes modifications to your codebase.
- **Chat Mode** (`Cmd+Shift+L` / `Ctrl+Shift+L` to toggle): Read-only — answers questions about your codebase and general coding principles without making changes.

### Model Selection

Switch between models from the dropdown below the Cascade input box. Available models include:

- **SWE-1.5** (Windsurf's own near-frontier model, free for all users)
- **Claude Opus 4.6**, Claude Sonnet 4.5
- **GPT-5.2**, GPT-5.2-Codex, GPT-5.1, GPT-5.1-Codex
- **Gemini 3 Flash**, Gemini 3 Pro
- **Falcon Alpha** (stealth model, speed-optimized)
- **BYOK** (Bring Your Own Key) for custom models

Each prompt consumes credits depending on the model selected.

### Tool Calling

Cascade has a variety of built-in tools:

- **Search**: Semantic code search across your repository
- **Analyze**: Deep analysis of code structure and relationships
- **Web Search**: Search the web for documentation and references
- **MCP**: Call external tools via Model Context Protocol
- **Terminal**: Execute shell commands directly

Cascade can make up to **25 tool calls per prompt**. If the trajectory stops, type `continue` and Cascade will resume.

### Context Selection with @ Mentions

Reference specific files, functions, or context in your prompts:

```
@filename.ts
@src/components/
@function:calculateTotal
```

You can also:
- Drag and drop files from the File Explorer into Cascade
- Send problems from the Problems panel to Cascade
- Highlight errors and click "Explain and Fix"
- @-mention previous conversations for cross-session context

### Voice Input

Use voice input to interact with Cascade via speech-to-text transcription.

### Checkpoints and Reverts

Cascade creates named checkpoints. You can revert changes by hovering over a prompt and clicking the revert arrow, or via the table of contents. **Reverts are currently irreversible.**

## Keyboard Shortcuts

| Action | macOS | Windows/Linux |
|---|---|---|
| Open Cascade (Write) | `Cmd+L` | `Ctrl+L` |
| Toggle Write/Chat | `Cmd+Shift+L` | `Ctrl+Shift+L` |
| Command Palette | `Cmd+Shift+P` | `Ctrl+Shift+P` |
| Inline AI (terminal) | `Cmd+I` | `Ctrl+I` |
| Accept focused diff hunk | `Option+Enter` | `Alt+Enter` |
| Reject focused diff hunk | `Option+Shift+Backspace` | `Alt+Shift+Backspace` |
| Fast Context (first msg) | `Cmd+Enter` | `Ctrl+Enter` |

## Skills

Skills let you bundle instructions, templates, checklists, and supporting files into folders that Cascade can invoke for complex, multi-step tasks.

### Creating a Skill

1. Click the Customizations icon in Cascade's top-right slider menu
2. Navigate to the Skills panel
3. Click `+ Workspace` (project-specific) or `+ Global`
4. Name the skill (lowercase letters, numbers, hyphens only)

### Skill Structure

Each skill is a folder with a `SKILL.md` file and optional supporting files:

```
.windsurf/skills/deploy-to-production/
├── SKILL.md
├── deployment-checklist.md
├── rollback-procedure.md
└── config-template.yaml
```

### SKILL.md Format

```markdown
---
name: deploy-to-production
description: Guides the deployment process to production with safety checks
---

## Pre-deployment Checklist
1. Run all tests
2. Check for pending migrations
3. Verify environment variables
...
```

The `name` field is used for display and @-mentions. The `description` helps Cascade decide when to automatically invoke the skill.

### Invoking Skills

- **Automatic**: Cascade uses progressive disclosure to invoke skills when they're relevant to your task
- **Manual**: @-mention the skill name in your prompt

For the full Skills specification, visit [agentskills.io](https://agentskills.io).

## Workflows

Workflows define a series of steps to guide Cascade through repetitive tasks. They are saved as markdown files and invoked via slash commands.

### Creating a Workflow

1. Click Customizations icon → Workflows panel → `+ Workflow`
2. Or ask Cascade to generate a Workflow for you

### Workflow Storage

Workflows are saved in `.windsurf/workflows/` directories. Windsurf discovers them from:
- Current workspace and sub-directories
- Parent directories up to the git root (for git repos)
- Multiple workspace support with deduplication

Workflow files are limited to **12,000 characters** each.

### Invoking Workflows

```
/workflow-name
```

Workflows can call other workflows:

```markdown
## Steps
1. Call /lint-and-format
2. Call /run-tests
3. Deploy to staging
```

### Example Workflow — PR Review

```markdown
---
name: pr-review
description: Review PR comments and address them
---

## Steps
1. Check out the PR branch: `gh pr checkout [id]`
2. Get comments on PR:
   ```bash
   gh api --paginate repos/[owner]/[repo]/pulls/[id]/comments | jq '.[] | {user: .user.login, body, path, line}'
   ```
3. For EACH comment, address the feedback and commit the fix
4. Push changes and reply to each comment
```

## Memories & Rules

Memories persist context across Cascade conversations. Rules guide Cascade behavior.

### Memories

- **Auto-generated**: Cascade creates memories when it encounters useful context. Does NOT consume credits.
- **User-created**: Type `create memory ...` in Cascade to manually save context.
- Auto-generated memories are workspace-specific.

**Managing Memories:**
- Windsurf Settings → Settings tab → Manage next to "Cascade-Generated Memories"
- Or: three dots in Cascade → Manage Memories
- Toggle auto-generation: Settings → "Auto-Generate Memories"

### Rules

Rules are manually defined instructions for Cascade.

**Rule Levels:**
- `global_rules.md` — applies across all workspaces
- `.windsurf/rules/` — workspace-level directory with rules tied to globs or descriptions
- System-level rules (Enterprise) — deployed via MDM policies

**Activation Modes:**
- **Always**: Rule is always active
- **Glob**: Applied to files matching a pattern (e.g., `*.js`, `src/**/*.ts`)
- **Manual / Description-based**: Activated by natural language match

**Rules Best Practices:**
- Keep rules simple, concise, and specific
- Use bullet points and markdown formatting
- Avoid generic rules like "write good code"
- Use XML tags to group similar rules

**Example Rule:**

```markdown
# Coding Guidelines
- My project's programming language is Python
- Use early returns when possible
- Always add documentation when creating new functions and classes
- Use pytest for testing
- Follow PEP 8 style guide
```

## Terminal Integration

### Inline AI Terminal

Press `Cmd+I` / `Ctrl+I` in the terminal to access an inline chat box that generates CLI commands from natural language.

### Cascade Terminal Execution

Cascade can run terminal commands directly. Configure auto-execution levels in Windsurf Settings:

1. **Manual**: Always ask for permission (default)
2. **Semi-auto**: Auto-run safe commands
3. **Turbo Mode**: Auto-execute all commands without confirmation
4. **Custom**: Use Allow/Deny lists for specific commands

### Dedicated Terminal (Wave 13)

Windsurf uses a dedicated zsh shell for Cascade command execution, providing improved reliability. It uses your `.zshrc` environment variables and is fully interactive.

### ⚠️ Using with AI Agents / Automation

When running Windsurf from automated environments (AI agents, scripts, orchestrators), the IDE requires a GUI context. For headless automation scenarios, consider:

1. **Using Windsurf's Workflows**: Define multi-step tasks as Workflows that Cascade executes
2. **MCP Integration**: Connect external automation tools via MCP servers
3. **Cascade Hooks**: Execute custom shell commands at key points in Cascade's workflow

## MCP Integration

Windsurf supports Model Context Protocol (MCP) for connecting external tools and services.

### Configuration

Configure MCP servers in `mcp_config.json`:

```json
{
  "mcpServers": {
    "github": {
      "command": "uvx",
      "args": ["github-mcp"],
      "env": {
        "GITHUB_TOKEN": "your_token_here"
      }
    }
  }
}
```

Access via: Windsurf Settings → Cascade → Manage MCPs → View raw config

### MCP Features

- **MCP Marketplace**: Browse curated servers in Windsurf Settings for one-click setup
- **@ Mentions**: Trigger MCP tools by @-mentioning in Cascade
- **Enable/Disable**: Toggle MCP servers from the Cascade header
- **Transports**: Supports stdio, Streamable HTTP, and SSE
- **Enterprise**: Team admins can whitelist/blacklist MCP servers

Each MCP tool call costs one prompt credit.

## Cascade Hooks

Execute custom shell commands at key points during Cascade's workflow:

- **On model response**: For logging, auditing, security controls
- **Pre/Post hooks**: For validation and governance (Enterprise)

## Simultaneous Cascades

Run multiple Cascade sessions in parallel:

- Open side-by-side Cascade panes
- Use Git worktrees to work on different branches without conflicts
- Start work in a new Cascade while another is executing

## Fast Context

Press `Cmd+Enter` / `Ctrl+Enter` on the first message to enable Fast Context. Uses SWE-grep models for up to 20x faster code retrieval from large codebases.

## Ignoring Files

Add files to `.codeiumignore` at the root of your workspace (same syntax as `.gitignore`). For global ignore rules across all repositories, place `.codeiumignore` in `~/.codeium/`.

## Workflows (Common Use Cases)

### Code Review

```
Review the changes in the current branch against main.
Focus on security and performance.
```

### Refactoring

```
Refactor src/utils.ts to reduce complexity and improve type safety.
```

### Debugging

```
Analyze the following error log and suggest a fix: [paste error]
```

Or: Highlight error → "Explain and Fix"

### Git Integration

```
Generate a commit message for the staged changes adhering to conventional commits.
```

### Deployment

Create a Workflow in `.windsurf/workflows/deploy.md`:

```markdown
---
name: deploy
description: Deploy to production with safety checks
---

## Steps
1. Run all tests: `npm test`
2. Build the project: `npm run build`
3. Run linter: `npm run lint`
4. If all pass, deploy: `npm run deploy:production`
5. Verify deployment health checks
```

Invoke with `/deploy` in Cascade.

### Live Preview

Windsurf has built-in live preview for web apps. Ask Cascade to start a dev server and preview will appear inside the editor. Click any element to let Cascade reshape it.

### App Deploy

Deploy your app with one click via Cascade tool calls (beta Netlify deployment support).

## Pricing

| Plan | Price | Credits/month | Best For |
|---|---|---|---|
| Free | $0 | 25 | Students, hobbyists |
| Pro | $15/mo | 500 | Individual developers |
| Teams | $30/user/mo | Custom | Development teams |
| Enterprise | $60/user/mo | Custom | Large organizations |

## Key Differences from Cursor

| Feature | Windsurf | Cursor |
|---|---|---|
| AI Agent | Cascade (agentic, flow-aware) | Cursor Agent (CLI-based) |
| Rules | `.windsurf/rules/` + `global_rules.md` | `.cursor/rules` + `CLAUDE.md` |
| Workflows | `.windsurf/workflows/` (slash commands) | N/A (manual) |
| Memories | Auto-generated + user-created | Codebase indexing + Project Rules |
| Skills | `.windsurf/skills/` (bundled folders) | N/A |
| Terminal | Dedicated zsh shell + Turbo Mode | Standard terminal |
| Live Preview | Built-in | Extension-based |
| MCP | Native with marketplace | Native |

---

## 中文说明

# Windsurf Cascade 代理技能

本技能提供了使用 Windsurf IDE 及其 Cascade AI 代理的全面指南和工作流程集合，涵盖 Wave 13（2026 年 1 月）的所有功能。

## 安装

### 下载

从 [windsurf.com](https://windsurf.com) 下载适用于你平台的 Windsurf Editor：
- **macOS**：`.dmg` 安装程序（Intel 和 Apple Silicon）
- **Windows**：`.exe` 安装程序
- **Linux**：`.deb` 包（Debian/Ubuntu）或 `.tar.gz` 压缩包

### 安装后设置

**添加到 PATH（可选但推荐）：**

在引导过程中，你可以选择将 `windsurf` 安装到 PATH 中，以便从命令行启动：

```bash
# macOS - create symlink manually if needed
sudo ln -sF /Applications/Windsurf.app/Contents/Resources/app/bin/windsurf /usr/local/bin/windsurf

# Open a project from terminal
windsurf /path/to/project
```

**导入现有配置：**

Windsurf 支持在引导过程中从 VS Code 或 Cursor 导入设置、扩展和键位绑定。你也可以稍后通过命令面板执行此操作：

```
Cmd+Shift+P → "Import VS Code Settings"
Cmd+Shift+P → "Import Cursor Settings"
```

### WSL 设置（Windows）

Windsurf 支持 WSL（Beta）。连接到你的 WSL 实例：
1. 点击左下角的远程连接按钮
2. 选择 "Connect to WSL" 或使用命令面板：`Remote-WSL: Connect to WSL`

要从 WSL 终端访问 CLI，创建一个辅助脚本：

```bash
#!/bin/bash
CURRENT_PATH=$(readlink -f "$1")
windsurf --folder-uri "vscode-remote://wsl+Ubuntu$CURRENT_PATH"
```

### 身份验证

在引导过程中或通过个人资料菜单注册或登录你的 Windsurf（前身为 Codeium）账户。

## Cascade —— AI 代理

Cascade 是 Windsurf 的代理式 AI 助手。它理解你的整个代码库，跟踪你的实时操作（编辑、终端、剪贴板），并能自主创建文件、跨多个文件编辑代码、运行终端命令以及维护项目内存。

### Cascade 模式

Cascade 提供两种主要模式：

- **Write 模式**（`Cmd+L` / `Ctrl+L`）：完全写入权限——创建文件、编辑代码、运行终端命令并修改你的代码库。
- **Chat 模式**（`Cmd+Shift+L` / `Ctrl+Shift+L` 切换）：只读——回答关于你的代码库和通用编码原则的问题，不做任何更改。

### 模型选择

从 Cascade 输入框下方的下拉菜单切换模型。可用模型包括：

- **SWE-1.5**（Windsurf 自有的近前沿模型，所有用户免费）
- **Claude Opus 4.6**、Claude Sonnet 4.5
- **GPT-5.2**、GPT-5.2-Codex、GPT-5.1、GPT-5.1-Codex
- **Gemini 3 Flash**、Gemini 3 Pro
- **Falcon Alpha**（隐身模型，速度优化）
- **BYOK**（自带密钥）用于自定义模型

每条提示根据所选模型消耗额度。

### 工具调用

Cascade 拥有多种内置工具：

- **Search**：在你的仓库中进行语义代码搜索
- **Analyze**：深入分析代码结构和关系
- **Web Search**：在网络上搜索文档和参考资料
- **MCP**：通过 Model Context Protocol 调用外部工具
- **Terminal**：直接执行 shell 命令

Cascade 每条提示最多可进行 **25 次工具调用**。如果执行轨迹停止，输入 `continue`，Cascade 将继续。

### 用 @ 提及进行上下文选择

在提示中引用特定文件、函数或上下文：

```
@filename.ts
@src/components/
@function:calculateTotal
```

你还可以：
- 从文件资源管理器将文件拖放到 Cascade 中
- 从 Problems 面板将问题发送到 Cascade
- 高亮错误并点击 "Explain and Fix"
- @ 提及之前的对话以实现跨会话上下文

### 语音输入

使用语音输入，通过语音转文本转写与 Cascade 交互。

### 检查点与回退

Cascade 会创建命名检查点。你可以通过将鼠标悬停在某条提示上并点击回退箭头，或通过目录来回退更改。**回退目前是不可逆的。**

## 键盘快捷键

| 操作 | macOS | Windows/Linux |
|---|---|---|
| 打开 Cascade（Write） | `Cmd+L` | `Ctrl+L` |
| 切换 Write/Chat | `Cmd+Shift+L` | `Ctrl+Shift+L` |
| 命令面板 | `Cmd+Shift+P` | `Ctrl+Shift+P` |
| 内联 AI（终端） | `Cmd+I` | `Ctrl+I` |
| 接受聚焦的 diff 块 | `Option+Enter` | `Alt+Enter` |
| 拒绝聚焦的 diff 块 | `Option+Shift+Backspace` | `Alt+Shift+Backspace` |
| Fast Context（首条消息） | `Cmd+Enter` | `Ctrl+Enter` |

## Skills（技能）

Skills 让你能够将指令、模板、清单和支持文件捆绑到文件夹中，供 Cascade 在处理复杂的多步骤任务时调用。

### 创建技能

1. 点击 Cascade 右上角滑块菜单中的 Customizations 图标
2. 导航到 Skills 面板
3. 点击 `+ Workspace`（项目专属）或 `+ Global`
4. 命名技能（仅限小写字母、数字、连字符）

### 技能结构

每个技能是一个包含 `SKILL.md` 文件和可选支持文件的文件夹：

```
.windsurf/skills/deploy-to-production/
├── SKILL.md
├── deployment-checklist.md
├── rollback-procedure.md
└── config-template.yaml
```

### SKILL.md 格式

```markdown
---
name: deploy-to-production
description: Guides the deployment process to production with safety checks
---

## Pre-deployment Checklist
1. Run all tests
2. Check for pending migrations
3. Verify environment variables
...
```

`name` 字段用于显示和 @ 提及。`description` 帮助 Cascade 决定何时自动调用该技能。

### 调用技能

- **自动**：Cascade 使用渐进式披露，在技能与你的任务相关时调用它们
- **手动**：在你的提示中 @ 提及技能名称

完整的 Skills 规范，请访问 [agentskills.io](https://agentskills.io)。

## Workflows（工作流程）

Workflows 定义了一系列步骤，引导 Cascade 完成重复性任务。它们保存为 markdown 文件，并通过斜杠命令调用。

### 创建工作流程

1. 点击 Customizations 图标 → Workflows 面板 → `+ Workflow`
2. 或让 Cascade 为你生成一个 Workflow

### 工作流程存储

Workflows 保存在 `.windsurf/workflows/` 目录中。Windsurf 从以下位置发现它们：
- 当前工作区及子目录
- 向上直到 git 根目录的父目录（针对 git 仓库）
- 支持多工作区并去重

工作流程文件每个限制为 **12,000 个字符**。

### 调用工作流程

```
/workflow-name
```

工作流程可以调用其他工作流程：

```markdown
## Steps
1. Call /lint-and-format
2. Call /run-tests
3. Deploy to staging
```

### 示例工作流程 —— PR 审查

```markdown
---
name: pr-review
description: Review PR comments and address them
---

## Steps
1. Check out the PR branch: `gh pr checkout [id]`
2. Get comments on PR:
   ```bash
   gh api --paginate repos/[owner]/[repo]/pulls/[id]/comments | jq '.[] | {user: .user.login, body, path, line}'
   ```
3. For EACH comment, address the feedback and commit the fix
4. Push changes and reply to each comment
```

## Memories 与 Rules

Memories 在 Cascade 对话之间持久保留上下文。Rules 引导 Cascade 的行为。

### Memories

- **自动生成**：Cascade 在遇到有用的上下文时创建 memories。**不**消耗额度。
- **用户创建**：在 Cascade 中输入 `create memory ...` 以手动保存上下文。
- 自动生成的 memories 是工作区专属的。

**管理 Memories：**
- Windsurf Settings → Settings 选项卡 → "Cascade-Generated Memories" 旁的 Manage
- 或：Cascade 中的三个点 → Manage Memories
- 切换自动生成：Settings → "Auto-Generate Memories"

### Rules

Rules 是为 Cascade 手动定义的指令。

**Rule 层级：**
- `global_rules.md` —— 适用于所有工作区
- `.windsurf/rules/` —— 工作区级目录，规则绑定到 glob 或描述
- 系统级规则（企业版）—— 通过 MDM 策略部署

**激活模式：**
- **Always**：规则始终激活
- **Glob**：应用于匹配某模式的文件（例如 `*.js`、`src/**/*.ts`）
- **Manual / 基于描述**：通过自然语言匹配激活

**Rules 最佳实践：**
- 让规则简单、简洁、具体
- 使用项目符号和 markdown 格式
- 避免像 "write good code" 这样的通用规则
- 使用 XML 标签对相似规则进行分组

**示例 Rule：**

```markdown
# Coding Guidelines
- My project's programming language is Python
- Use early returns when possible
- Always add documentation when creating new functions and classes
- Use pytest for testing
- Follow PEP 8 style guide
```

## 终端集成

### 内联 AI 终端

在终端中按 `Cmd+I` / `Ctrl+I` 以访问一个内联聊天框，从自然语言生成 CLI 命令。

### Cascade 终端执行

Cascade 可以直接运行终端命令。在 Windsurf Settings 中配置自动执行级别：

1. **Manual**：始终请求许可（默认）
2. **Semi-auto**：自动运行安全命令
3. **Turbo Mode**：无需确认自动执行所有命令
4. **Custom**：对特定命令使用 Allow/Deny 列表

### 专用终端（Wave 13）

Windsurf 使用专用的 zsh shell 来执行 Cascade 命令，提供更高的可靠性。它使用你的 `.zshrc` 环境变量，并且完全可交互。

### ⚠️ 与 AI 代理/自动化一起使用

当从自动化环境（AI 代理、脚本、编排器）运行 Windsurf 时，IDE 需要 GUI 上下文。对于无头自动化场景，可考虑：

1. **使用 Windsurf 的 Workflows**：将多步骤任务定义为由 Cascade 执行的 Workflows
2. **MCP 集成**：通过 MCP 服务器连接外部自动化工具
3. **Cascade Hooks**：在 Cascade 工作流程的关键节点执行自定义 shell 命令

## MCP 集成

Windsurf 支持 Model Context Protocol（MCP），用于连接外部工具和服务。

### 配置

在 `mcp_config.json` 中配置 MCP 服务器：

```json
{
  "mcpServers": {
    "github": {
      "command": "uvx",
      "args": ["github-mcp"],
      "env": {
        "GITHUB_TOKEN": "your_token_here"
      }
    }
  }
}
```

访问途径：Windsurf Settings → Cascade → Manage MCPs → View raw config

### MCP 功能

- **MCP Marketplace**：在 Windsurf Settings 中浏览精选服务器以实现一键设置
- **@ 提及**：在 Cascade 中通过 @ 提及触发 MCP 工具
- **启用/禁用**：从 Cascade 头部切换 MCP 服务器
- **传输方式**：支持 stdio、Streamable HTTP 和 SSE
- **企业版**：团队管理员可将 MCP 服务器加入白名单/黑名单

每次 MCP 工具调用消耗一个提示额度。

## Cascade Hooks

在 Cascade 工作流程的关键节点执行自定义 shell 命令：

- **On model response**：用于日志记录、审计、安全控制
- **Pre/Post hooks**：用于校验和治理（企业版）

## 同时运行多个 Cascade

并行运行多个 Cascade 会话：

- 并排打开多个 Cascade 窗格
- 使用 Git worktrees 在不同分支上工作而不产生冲突
- 在另一个 Cascade 执行时在新 Cascade 中开始工作

## Fast Context

在首条消息上按 `Cmd+Enter` / `Ctrl+Enter` 以启用 Fast Context。使用 SWE-grep 模型，从大型代码库中检索代码的速度最高可提升 20 倍。

## 忽略文件

将文件添加到工作区根目录的 `.codeiumignore` 中（语法与 `.gitignore` 相同）。要为所有仓库设置全局忽略规则，将 `.codeiumignore` 放在 `~/.codeium/` 中。

## Workflows（常见用例）

### 代码审查

```
Review the changes in the current branch against main.
Focus on security and performance.
```

### 重构

```
Refactor src/utils.ts to reduce complexity and improve type safety.
```

### 调试

```
Analyze the following error log and suggest a fix: [paste error]
```

或：高亮错误 → "Explain and Fix"

### Git 集成

```
Generate a commit message for the staged changes adhering to conventional commits.
```

### 部署

在 `.windsurf/workflows/deploy.md` 中创建一个 Workflow：

```markdown
---
name: deploy
description: Deploy to production with safety checks
---

## Steps
1. Run all tests: `npm test`
2. Build the project: `npm run build`
3. Run linter: `npm run lint`
4. If all pass, deploy: `npm run deploy:production`
5. Verify deployment health checks
```

在 Cascade 中用 `/deploy` 调用。

### 实时预览

Windsurf 内置 Web 应用的实时预览。让 Cascade 启动一个开发服务器，预览将出现在编辑器内部。点击任意元素让 Cascade 重塑它。

### 应用部署

通过 Cascade 工具调用一键部署你的应用（beta 版 Netlify 部署支持）。

## 定价

| 方案 | 价格 | 额度/月 | 最适合 |
|---|---|---|---|
| Free | $0 | 25 | 学生、爱好者 |
| Pro | $15/月 | 500 | 个人开发者 |
| Teams | $30/用户/月 | 自定义 | 开发团队 |
| Enterprise | $60/用户/月 | 自定义 | 大型组织 |

## 与 Cursor 的主要区别

| 功能 | Windsurf | Cursor |
|---|---|---|
| AI 代理 | Cascade（代理式、感知工作流） | Cursor Agent（基于 CLI） |
| Rules | `.windsurf/rules/` + `global_rules.md` | `.cursor/rules` + `CLAUDE.md` |
| Workflows | `.windsurf/workflows/`（斜杠命令） | 无（手动） |
| Memories | 自动生成 + 用户创建 | 代码库索引 + Project Rules |
| Skills | `.windsurf/skills/`（捆绑文件夹） | 无 |
| 终端 | 专用 zsh shell + Turbo Mode | 标准终端 |
| 实时预览 | 内置 | 基于扩展 |
| MCP | 原生且带 marketplace | 原生 |
