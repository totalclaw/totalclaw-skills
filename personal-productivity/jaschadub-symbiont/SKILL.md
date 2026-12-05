---
name: symbiont
description: |
  OpenClaw 的零信任人工智能代理治理。添加 ORGA 运行时、Cedar 策略执行、SchemaPin 工具验证、ClawHavoc 技能扫描和加密审计跟踪。当您需要代理治理、安全策略、Cedar 授权、MCP 工具验证、审核日志记录时，或者在构建受治理代理项目、扫描恶意模式技能或编写 Symbiont DSL 定义时使用。
description_en: "Zero-trust AI agent governance for OpenClaw. Adds ORGA runtime, Cedar policy enforcement, SchemaPin tool verification, ClawHavoc skill scanning, and encrypted audit trails. Use when you need agent governance, security policies, Cedar authorization, MCP tool verification, audit logging, or when building governed agent projects, scanning skills for malicious patterns, or writing Symbiont DSL definitions."
description_ar: "حوكمة وكلاء الذكاء الاصطناعي بنموذج الثقة الصفرية لـ OpenClaw. أضف وقت تشغيل ORGA، وتنفيذ سياسات Cedar، والتحقق من أدوات SchemaPin، وفحص مهارات ClawHavoc، ومسار تدقيق مشفّر. استخدمه عندما تحتاج إلى حوكمة الوكلاء، أو سياسات أمان، أو تفويض Cedar، أو التحقق من أدوات MCP، أو تسجيل سجلات التدقيق، أو عند بناء مشاريع وكلاء محوكمة، أو فحص مهارات الأنماط الخبيثة، أو كتابة تعريفات Symbiont DSL."
description_ms: "Tadbir urus ejen AI zero-trust OpenClaw. Tambah runtime ORGA, penguatkuasaan dasar Cedar, pengesahan alat SchemaPin, imbasan Kemahiran ClawHavoc dan jejak audit disulitkan. Gunakan apabila anda memerlukan tadbir urus ejen, dasar keselamatan, kebenaran Cedar, pengesahan alat MCP, log audit, atau semasa membina projek ejen bertadbir, mengimbas corak berniat jahat Kemahiran atau menulis definisi Symbiont DSL."
description_vi: "Quản trị tác nhân AI zero-trust của OpenClaw. Thêm runtime ORGA, thực thi chính sách Cedar, xác minh công cụ SchemaPin, quét Kỹ năng ClawHavoc và nhật ký kiểm toán mã hóa. Dùng khi bạn cần quản trị tác nhân, chính sách bảo mật, ủy quyền Cedar, xác minh công cụ MCP, ghi nhật ký kiểm toán, hoặc khi xây dựng dự án tác nhân được quản trị, quét mẫu độc hại Kỹ năng hoặc viết định nghĩa Symbiont DSL."
version: 0.1.0
metadata:
  clawdbot:
    emoji: "🛡️"
    requires:
      bins:
        - jq
      env: []
    install:
      - id: brew
        kind: brew
        formula: symbi
        tap: thirdkeyai/tap
        bins: [symbi]
        label: "Install symbi (Homebrew)"
    primaryEnv: ""
    homepage: https://symbiont.dev
    repository: https://github.com/thirdkeyai/symbi-openclaw
    tags:
      - security
      - governance
      - zero-trust
      - cedar
      - mcp
      - agent-runtime
      - policy-enforcement
      - audit
      - schemapin
      - enterprise
---

# Symbiont Governance for OpenClaw

Bring [Symbiont](https://symbiont.dev)'s zero-trust AI agent governance to your OpenClaw workflow. Enforce Cedar authorization policies, verify MCP tool integrity with SchemaPin, scan skills with ClawHavoc, maintain cryptographic audit trails, and manage governed agents.

This skill is the OpenClaw counterpart to [symbi-claude-code](https://github.com/thirdkeyai/symbi-claude-code) and [symbi-gemini-cli](https://github.com/thirdkeyai/symbi-gemini-cli). All three deliver the same Symbiont governance capabilities, adapted for each platform's skill/extension format.

A companion SOUL.md for the Symbiont governance agent personality is available separately on [onlycrabs.ai](https://onlycrabs.ai/jaschadub/symbiont).

## Prerequisites

- [OpenClaw](https://openclaw.ai) installed
- `jq` for JSON parsing (`apt install jq` / `brew install jq`)
- `symbi` binary on PATH (optional; skill degrades gracefully without it)

Install `symbi`:
```bash
# Via Homebrew (recommended)
brew tap thirdkeyai/tap && brew install symbi

# Or from source
cargo install symbi

# Or via Docker
docker pull ghcr.io/thirdkeyai/symbi:latest
```

## Quick Start

After installing this skill:

1. Tell the agent: **"Initialize a Symbiont-governed project"**
2. Define agents in `agents/*.dsl`
3. Create Cedar policies in `policies/*.cedar`
4. Ask the agent: **"Check Symbiont status"**

## Capabilities

This skill provides six governed workflows. Invoke them by describing what you need; the agent will follow the appropriate procedure.

### 1. Initialize a Governed Project

**Trigger**: "Set up Symbiont governance", "Initialize a governed project", "Add agent governance to this repo"

Create the governed project scaffold in the current directory:

1. Check if `symbiont.toml` already exists. If it does, confirm before overwriting.
2. Create directory structure:
   ```
   agents/          # Agent DSL definitions
   policies/        # Cedar policy files
   .symbiont/       # Local governance config and audit logs
   .symbiont/audit/ # Audit log output
   ```
3. Write `symbiont.toml` with defaults:
   ```toml
   [runtime]
   security_tier = "tier1"
   log_level = "info"

   [policy]
   engine = "cedar"
   enforcement = "strict"

   [schemapin]
   mode = "tofu"
   ```
4. Write a starter agent at `agents/assistant.dsl`:
   ```symbiont
   metadata {
       version = "1.0.0"
       description = "Default governed assistant"
   }

   agent assistant(input: Query) -> Response {
       capabilities = ["read", "analyze"]

       policy default_access {
           allow: read(input) if true
           deny: write(any) if not approved
           audit: all_operations
       }

       with memory = "session" {
           result = process(input)
           return result
       }
   }
   ```
5. Write a starter Cedar policy at `policies/default.cedar`:
   ```cedar
   permit(
       principal,
       action == Action::"read",
       resource
   );

   forbid(
       principal,
       action == Action::"write",
       resource
   ) unless {
       principal.approved == true
   };
   ```
6. Write `.symbiont/local-policy.toml` with default deny rules:
   ```toml
   [deny]
   paths = [".env", ".ssh/", ".aws/", ".gnupg/", "credentials"]
   commands = ["rm -rf", "git push --force", "mkfs", "dd if="]
   branches = ["main", "master", "production"]
   ```
7. Write `AGENTS.md` manifest.
8. Report what was created and suggest next steps.

### 2. Create or Edit Cedar Policies

**Trigger**: "Create a Cedar policy", "Edit authorization policy", "Add a policy for X"

Steps:
1. Ask what the policy should govern (read/write access, tool invocation, sandbox tier, etc.).
2. Check existing policies in `policies/*.cedar`.
3. Write or update the `.cedar` file using Cedar syntax.
4. If `symbi` is on PATH, validate with `symbi policy validate policies/`.
5. Explain what the policy permits and forbids.

Reference: Read `references/cedar-patterns.md` for common Cedar policy patterns.

### 3. Verify MCP Tool Schemas (SchemaPin)

**Trigger**: "Verify this MCP tool", "Check tool schema", "Is this tool signed?"

Steps:
1. Identify the tool name and domain.
2. If `symbi` is on PATH, run `symbi verify --tool <tool_name> --domain <domain>`.
3. Otherwise, explain SchemaPin's ECDSA P-256 verification model and suggest manual steps.
4. Report verification result: signature valid/invalid, TOFU pin status, revocation status.

### 4. Query Audit Logs

**Trigger**: "Show audit logs", "What did the agent do?", "Review tool usage"

Steps:
1. Check for `.symbiont/audit/tool-usage.jsonl`.
2. Parse JSONL entries and summarize: tool name, timestamp, action, result, policy decision.
3. If `symbi` is on PATH, use `symbi audit query` for richer queries.
4. Highlight any denied or flagged operations.

### 5. Write or Validate DSL Agent Definitions

**Trigger**: "Create an agent definition", "Write a DSL agent", "Validate my agent DSL"

Steps:
1. Determine agent purpose, capabilities, and policy requirements.
2. Write or edit the `.dsl` file in `agents/`.
3. If `symbi` is on PATH, validate with `symbi dsl parse agents/<name>.dsl`.
4. Update `AGENTS.md` manifest.

Reference: Read `references/dsl-guide.md` for DSL syntax and patterns.

### 6. Scan Skills for Malicious Patterns (ClawHavoc)

**Trigger**: "Scan this skill", "Is this skill safe?", "Check for malicious patterns", "ClawHavoc scan"

Steps:
1. Identify the skill directory or SKILL.md to scan.
2. Run `scripts/clawhavoc-scan.sh <skill-path>` to check against 40+ built-in detection rules.
3. Report findings by severity: Critical, High, Medium, Warning, Info.
4. Critical or High findings mean the skill should NOT be loaded.
5. Suggest remediation for any findings.

The scanner covers: reverse shells, credential harvesting, network exfiltration, process injection, privilege escalation, symlink/path traversal, and downloader chains.

## Governance Tiers

This skill provides three progressive levels of protection, matching `symbi-claude-code` and `symbi-gemini-cli`:

### Tier 1: Awareness (default)

All tool calls proceed. State-modifying actions are logged to `.symbiont/audit/tool-usage.jsonl` for post-hoc review.

No `symbi` binary required. The `scripts/audit-log.sh` script handles logging.

### Tier 2: Protection

Create `.symbiont/local-policy.toml` to block dangerous patterns:

```toml
[deny]
paths = [".env", ".ssh/", ".aws/"]
commands = ["rm -rf", "git push --force"]
branches = ["main", "master", "production"]
```

The `scripts/policy-guard.sh` script checks tool calls against this deny list. Built-in patterns (destructive commands, force pushes, writes to sensitive files) are always blocked regardless of config.

No `symbi` binary required. The same `.symbiont/local-policy.toml` works across symbi-claude-code, symbi-gemini-cli, and this skill.

### Tier 3: Governance

If `symbi` is on PATH and `policies/` exists, Cedar policies are evaluated for formal authorization decisions on every tool call.

## Dual-Mode Architecture

### Mode A: Standalone (Skill-First)

Developer installs this skill into OpenClaw. The skill provides advisory policy checking, audit logging, and access to Symbiont MCP tools if `symbi` is on PATH.

```
Developer -> OpenClaw + symbiont skill -> symbi mcp (stdio)
```

Best for: individual developers adding governance awareness to their workflow.

### Mode B: ORGA-Managed (Runtime-First)

Symbiont's CliExecutor spawns OpenClaw as a governed subprocess. The skill detects `SYMBIONT_MANAGED=true` and connects back to the parent runtime's MCP server instead of spawning a new one. The outer ORGA Gate provides hard enforcement that cannot be bypassed.

```
Symbiont Runtime (ORGA Loop)
  -> CliExecutor (sandbox + budget enforcement)
    -> OpenClaw (with symbiont skill)
      -> Skill connects back to parent MCP server
```

Best for: automated pipelines, dark factory deployments, enterprise governance.

## Rules

- ALWAYS check `.symbiont/local-policy.toml` before executing commands that modify files, run shell commands, or interact with git branches.
- ALWAYS log state-modifying tool calls to `.symbiont/audit/tool-usage.jsonl`.
- NEVER execute commands matching deny patterns in the local policy.
- NEVER write to paths listed in the deny list (`.env`, `.ssh/`, `.aws/`, etc.).
- NEVER force-push to protected branches.
- If `SYMBIONT_MANAGED=true` is set in the environment, defer all policy decisions to the parent Symbiont runtime via MCP.
- When scanning skills with ClawHavoc, ALWAYS refuse to load skills with Critical or High findings.
- When verifying tools with SchemaPin, ALWAYS warn the user if a tool's signature is invalid or its key has been revoked.

## File Conventions

| Path | Purpose |
|------|---------|
| `agents/*.dsl` | Agent DSL definitions |
| `policies/*.cedar` | Cedar authorization policies |
| `symbiont.toml` | Symbiont runtime configuration |
| `AGENTS.md` | Agent manifest |
| `.symbiont/audit/` | Audit log output |
| `.symbiont/local-policy.toml` | Local deny list (Tier 2) |

## Comparison with Other Symbiont Plugins

| Aspect | Claude Code | Gemini CLI | OpenClaw |
|--------|-------------|------------|----------|
| Format | Plugin (`.claude-plugin/`) | Extension (`gemini-extension.json`) | Skill (`SKILL.md`) |
| Commands | Markdown files | TOML files | Natural language triggers |
| MCP tool prefix | `mcp__symbi__` | `symbi__` | `symbi__` (when connected) |
| Native policies | No | Yes (`policies/*.toml`) | No |
| Tool restriction | Allow list | Deny list (`excludeTools`) | Deny list (`.symbiont/local-policy.toml`) |
| Context file | `CLAUDE.md` | `GEMINI.md` | `SOUL.md` (via onlycrabs.ai) |
| Skill scanning | Via hook | Via hook | Built-in ClawHavoc scanner |

## Links

- [Symbiont Documentation](https://docs.symbiont.dev)
- [ThirdKey AI](https://thirdkey.ai)
- [SchemaPin](https://schemapin.org)
- [AgentPin](https://agentpin.org)
- [Claude Code Plugin](https://github.com/thirdkeyai/symbi-claude-code)
- [Gemini CLI Extension](https://github.com/thirdkeyai/symbi-gemini-cli)

## License

Apache 2.0

## Disclaimer

This project is not affiliated with, endorsed by, or sponsored by Anthropic PBC, Google LLC, or the OpenClaw project. "OpenClaw" and "ClawHub" are trademarks of their respective owners. "Symbiont" and "ThirdKey" are trademarks of ThirdKey AI.

---

## 中文说明

# OpenClaw 的 Symbiont 治理

将 [Symbiont](https://symbiont.dev) 的零信任 AI 智能体治理引入你的 OpenClaw 工作流。强制执行 Cedar 授权策略，使用 SchemaPin 验证 MCP 工具完整性，使用 ClawHavoc 扫描技能，维护加密审计跟踪，并管理受治理的智能体。

本技能是 [symbi-claude-code](https://github.com/thirdkeyai/symbi-claude-code) 和 [symbi-gemini-cli](https://github.com/thirdkeyai/symbi-gemini-cli) 的 OpenClaw 对应版本。这三者提供相同的 Symbiont 治理能力，针对各平台的技能/扩展格式进行了适配。

用于 Symbiont 治理智能体人格的配套 SOUL.md 可在 [onlycrabs.ai](https://onlycrabs.ai/jaschadub/symbiont) 上单独获取。

## 先决条件

- 已安装 [OpenClaw](https://openclaw.ai)
- 用于 JSON 解析的 `jq`（`apt install jq` / `brew install jq`）
- PATH 上的 `symbi` 二进制文件（可选；缺少它时技能会优雅降级）

安装 `symbi`：
```bash
# Via Homebrew (recommended)
brew tap thirdkeyai/tap && brew install symbi

# Or from source
cargo install symbi

# Or via Docker
docker pull ghcr.io/thirdkeyai/symbi:latest
```

## 快速开始

安装本技能后：

1. 告诉智能体：**"Initialize a Symbiont-governed project"**
2. 在 `agents/*.dsl` 中定义智能体
3. 在 `policies/*.cedar` 中创建 Cedar 策略
4. 询问智能体：**"Check Symbiont status"**

## 能力

本技能提供六种受治理的工作流。通过描述你的需求来调用它们；智能体将遵循相应的流程。

### 1. 初始化受治理的项目

**触发词**："Set up Symbiont governance"、"Initialize a governed project"、"Add agent governance to this repo"

在当前目录中创建受治理的项目脚手架：

1. 检查 `symbiont.toml` 是否已存在。如果存在，覆盖前先确认。
2. 创建目录结构：
   ```
   agents/          # Agent DSL definitions
   policies/        # Cedar policy files
   .symbiont/       # Local governance config and audit logs
   .symbiont/audit/ # Audit log output
   ```
3. 使用默认值写入 `symbiont.toml`：
   ```toml
   [runtime]
   security_tier = "tier1"
   log_level = "info"

   [policy]
   engine = "cedar"
   enforcement = "strict"

   [schemapin]
   mode = "tofu"
   ```
4. 在 `agents/assistant.dsl` 写入一个起始智能体：
   ```symbiont
   metadata {
       version = "1.0.0"
       description = "Default governed assistant"
   }

   agent assistant(input: Query) -> Response {
       capabilities = ["read", "analyze"]

       policy default_access {
           allow: read(input) if true
           deny: write(any) if not approved
           audit: all_operations
       }

       with memory = "session" {
           result = process(input)
           return result
       }
   }
   ```
5. 在 `policies/default.cedar` 写入一个起始 Cedar 策略：
   ```cedar
   permit(
       principal,
       action == Action::"read",
       resource
   );

   forbid(
       principal,
       action == Action::"write",
       resource
   ) unless {
       principal.approved == true
   };
   ```
6. 写入带默认拒绝规则的 `.symbiont/local-policy.toml`：
   ```toml
   [deny]
   paths = [".env", ".ssh/", ".aws/", ".gnupg/", "credentials"]
   commands = ["rm -rf", "git push --force", "mkfs", "dd if="]
   branches = ["main", "master", "production"]
   ```
7. 写入 `AGENTS.md` 清单。
8. 报告创建了哪些内容并建议后续步骤。

### 2. 创建或编辑 Cedar 策略

**触发词**："Create a Cedar policy"、"Edit authorization policy"、"Add a policy for X"

步骤：
1. 询问该策略应治理什么（读/写访问、工具调用、沙箱层级等）。
2. 检查 `policies/*.cedar` 中的现有策略。
3. 使用 Cedar 语法编写或更新 `.cedar` 文件。
4. 如果 `symbi` 在 PATH 上，使用 `symbi policy validate policies/` 进行验证。
5. 说明该策略允许和禁止什么。

参考：阅读 `references/cedar-patterns.md` 了解常见的 Cedar 策略模式。

### 3. 验证 MCP 工具 Schema（SchemaPin）

**触发词**："Verify this MCP tool"、"Check tool schema"、"Is this tool signed?"

步骤：
1. 识别工具名称和域名。
2. 如果 `symbi` 在 PATH 上，运行 `symbi verify --tool <tool_name> --domain <domain>`。
3. 否则，说明 SchemaPin 的 ECDSA P-256 验证模型并建议手动步骤。
4. 报告验证结果：签名有效/无效、TOFU 固定状态、吊销状态。

### 4. 查询审计日志

**触发词**："Show audit logs"、"What did the agent do?"、"Review tool usage"

步骤：
1. 检查 `.symbiont/audit/tool-usage.jsonl`。
2. 解析 JSONL 条目并汇总：工具名称、时间戳、操作、结果、策略决策。
3. 如果 `symbi` 在 PATH 上，使用 `symbi audit query` 进行更丰富的查询。
4. 突出显示任何被拒绝或标记的操作。

### 5. 编写或验证 DSL 智能体定义

**触发词**："Create an agent definition"、"Write a DSL agent"、"Validate my agent DSL"

步骤：
1. 确定智能体的目的、能力和策略要求。
2. 在 `agents/` 中编写或编辑 `.dsl` 文件。
3. 如果 `symbi` 在 PATH 上，使用 `symbi dsl parse agents/<name>.dsl` 进行验证。
4. 更新 `AGENTS.md` 清单。

参考：阅读 `references/dsl-guide.md` 了解 DSL 语法和模式。

### 6. 扫描技能中的恶意模式（ClawHavoc）

**触发词**："Scan this skill"、"Is this skill safe?"、"Check for malicious patterns"、"ClawHavoc scan"

步骤：
1. 识别要扫描的技能目录或 SKILL.md。
2. 运行 `scripts/clawhavoc-scan.sh <skill-path>`，对照 40 多条内置检测规则进行检查。
3. 按严重程度报告发现：严重、高、中、警告、信息。
4. 严重或高级别的发现意味着该技能不应被加载。
5. 为任何发现建议补救措施。

扫描器涵盖：反向 shell、凭证窃取、网络外泄、进程注入、权限提升、符号链接/路径遍历以及下载器链。

## 治理层级

本技能提供三个递进的保护级别，与 `symbi-claude-code` 和 `symbi-gemini-cli` 一致：

### 层级 1：感知（默认）

所有工具调用都会继续执行。状态修改操作会被记录到 `.symbiont/audit/tool-usage.jsonl` 以供事后审查。

无需 `symbi` 二进制文件。`scripts/audit-log.sh` 脚本负责日志记录。

### 层级 2：保护

创建 `.symbiont/local-policy.toml` 以阻止危险模式：

```toml
[deny]
paths = [".env", ".ssh/", ".aws/"]
commands = ["rm -rf", "git push --force"]
branches = ["main", "master", "production"]
```

`scripts/policy-guard.sh` 脚本对照此拒绝列表检查工具调用。无论配置如何，内置模式（破坏性命令、强制推送、写入敏感文件）始终被阻止。

无需 `symbi` 二进制文件。同一份 `.symbiont/local-policy.toml` 可在 symbi-claude-code、symbi-gemini-cli 和本技能之间通用。

### 层级 3：治理

如果 `symbi` 在 PATH 上且 `policies/` 存在，则对每次工具调用评估 Cedar 策略以做出正式授权决策。

## 双模式架构

### 模式 A：独立（技能优先）

开发者将本技能安装到 OpenClaw 中。如果 `symbi` 在 PATH 上，本技能提供建议性策略检查、审计日志记录以及对 Symbiont MCP 工具的访问。

```
Developer -> OpenClaw + symbiont skill -> symbi mcp (stdio)
```

最适合：希望为工作流添加治理感知的个人开发者。

### 模式 B：ORGA 管理（运行时优先）

Symbiont 的 CliExecutor 将 OpenClaw 作为受治理的子进程派生。本技能检测到 `SYMBIONT_MANAGED=true` 并连接回父运行时的 MCP 服务器，而不是派生一个新的。外层的 ORGA Gate 提供无法绕过的硬性强制执行。

```
Symbiont Runtime (ORGA Loop)
  -> CliExecutor (sandbox + budget enforcement)
    -> OpenClaw (with symbiont skill)
      -> Skill connects back to parent MCP server
```

最适合：自动化流水线、暗工厂部署、企业级治理。

## 规则

- 在执行修改文件、运行 shell 命令或与 git 分支交互的命令之前，始终检查 `.symbiont/local-policy.toml`。
- 始终将状态修改的工具调用记录到 `.symbiont/audit/tool-usage.jsonl`。
- 绝不执行与本地策略中拒绝模式匹配的命令。
- 绝不写入拒绝列表中列出的路径（`.env`、`.ssh/`、`.aws/` 等）。
- 绝不强制推送到受保护的分支。
- 如果环境中设置了 `SYMBIONT_MANAGED=true`，将所有策略决策通过 MCP 推迟给父 Symbiont 运行时。
- 使用 ClawHavoc 扫描技能时，始终拒绝加载有严重或高级别发现的技能。
- 使用 SchemaPin 验证工具时，如果工具的签名无效或其密钥已被吊销，始终警告用户。

## 文件约定

| 路径 | 用途 |
|------|---------|
| `agents/*.dsl` | 智能体 DSL 定义 |
| `policies/*.cedar` | Cedar 授权策略 |
| `symbiont.toml` | Symbiont 运行时配置 |
| `AGENTS.md` | 智能体清单 |
| `.symbiont/audit/` | 审计日志输出 |
| `.symbiont/local-policy.toml` | 本地拒绝列表（层级 2） |

## 与其他 Symbiont 插件的对比

| 方面 | Claude Code | Gemini CLI | OpenClaw |
|--------|-------------|------------|----------|
| 格式 | Plugin (`.claude-plugin/`) | Extension (`gemini-extension.json`) | Skill (`SKILL.md`) |
| 命令 | Markdown 文件 | TOML 文件 | 自然语言触发词 |
| MCP 工具前缀 | `mcp__symbi__` | `symbi__` | `symbi__`（连接时） |
| 原生策略 | 否 | 是 (`policies/*.toml`) | 否 |
| 工具限制 | 允许列表 | 拒绝列表 (`excludeTools`) | 拒绝列表 (`.symbiont/local-policy.toml`) |
| 上下文文件 | `CLAUDE.md` | `GEMINI.md` | `SOUL.md`（通过 onlycrabs.ai） |
| 技能扫描 | 通过 hook | 通过 hook | 内置 ClawHavoc 扫描器 |

## 链接

- [Symbiont Documentation](https://docs.symbiont.dev)
- [ThirdKey AI](https://thirdkey.ai)
- [SchemaPin](https://schemapin.org)
- [AgentPin](https://agentpin.org)
- [Claude Code Plugin](https://github.com/thirdkeyai/symbi-claude-code)
- [Gemini CLI Extension](https://github.com/thirdkeyai/symbi-gemini-cli)

## 许可证

Apache 2.0

## 免责声明

本项目不隶属于 Anthropic PBC、Google LLC 或 OpenClaw 项目，也未获其认可或赞助。"OpenClaw" 和 "ClawHub" 是其各自所有者的商标。"Symbiont" 和 "ThirdKey" 是 ThirdKey AI 的商标。
