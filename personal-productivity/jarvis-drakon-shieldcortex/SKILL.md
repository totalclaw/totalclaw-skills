---
name: shieldcortex
description: |
  为人工智能代理提供安全保障的持久内存系统。通过知识图、衰减、矛盾检测以及带有 Iron Dome 行为保护的 6 层防御管道来记住跨会话的决策、偏好、架构和上下文。当被要求“记住这一点”、“我们知道什么”、“调用上下文”、“扫描威胁”、“运行安全审核”、“检查内存统计信息”时，或者在开始新会话并需要先前的上下文时使用。
description_en: >-
  A persistent memory system that provides security guarantees for AI agents. Remember decisions, preferences, architecture, and context across sessions through knowledge graphs, decay, contradiction detection, and a 6-layer defense pipeline with Iron Dome behavioral protection. Use when asked to "remember this," "what do we know," "recall context," "scan for threats," "run a security audit," "check memory stats," or when starting a new session and needing prior context.
description_ar: >-
  نظام ذاكرة دائم آمن لوكلاء الذكاء الاصطناعي. يتذكر القرارات والتفضيلات والبنية والسياق عبر الجلسات بواسطة رسم معرفي وتحلّل التلاشي وكشف التناقضات وخط أنابيب دفاع من 6 طبقات مع حماية سلوك Iron Dome. يُستخدم عند الطلب "تذكّر هذا" أو "ماذا نعرف" أو "استدعِ السياق" أو "افحص التهديدات" أو "شغّل تدقيق أمان" أو "تحقق من إحصاءات الذاكرة"، أو عند بدء جلسة جديدة والحاجة إلى السياق السابق.
description_ms: >-
  Sediakan sistem memori berterusan yang selamat untuk ejen AI. Ingat keputusan, keutamaan, seni bina dan konteks merentas Sesi melalui graf pengetahuan, pereputan, pengesanan percanggahan dan saluran pertahanan 6 lapis dengan perlindungan tingkah laku Iron Dome. Gunakan apabila diminta untuk "ingat ini", "apa yang kita tahu", "panggil konteks", "imbas ancaman", "jalankan audit keselamatan", "semak statistik memori", atau apabila memulakan Sesi baharu dan memerlukan konteks terdahulu.
description_vi: >-
  Cung cấp hệ thống bộ nhớ liên tục được bảo mật cho đại lý AI. Ghi nhớ các quyết định, sở thích, kiến trúc và ngữ cảnh qua Phiên thông qua đồ thị tri thức, phân rã, phát hiện mâu thuẫn và đường ống phòng thủ 6 lớp với bảo vệ hành vi Iron Dome. Sử dụng khi được yêu cầu "ghi nhớ điều này", "chúng ta biết gì", "gọi ngữ cảnh", "quét mối đe dọa", "chạy kiểm toán bảo mật", "kiểm tra thống kê bộ nhớ" hoặc khi bắt đầu Phiên mới và cần ngữ cảnh trước đó.
license: MIT
metadata:
  author: Drakon Systems
  version: 3.4.3
  mcp-server: shieldcortex
  category: memory-and-security
  tags: [memory, security, knowledge-graph, mcp, iron-dome]
---

# ShieldCortex — Persistent Memory & Security for AI Agents

Give your agent a brain that persists between sessions and protect it from memory poisoning attacks.

## Safety & Scope

- This skill documents a local memory/security tool. It does not auto-install packages or silently execute shell commands.
- Any install command shown here is a manual setup step for the user to approve and run explicitly.
- Local ShieldCortex usage does not require credentials. API keys are optional and only needed for ShieldCortex Cloud.
- Only scan instruction files or other prompts when the user has named the path or clearly asked for that review.
- `shieldcortex install` writes local MCP configuration; it does not deploy a remote service or request background privileges.

## When to Use This Skill

- You want to remember things between sessions (decisions, preferences, architecture, context)
- You need to recall relevant past context at the start of a session
- You want knowledge graph extraction from memories (entities, relationships)
- You need to protect memory from prompt injection or poisoning attacks
- You want credential leak detection in memory writes
- You want to audit what has been stored in and retrieved from memory
- You want to scan instruction files (SKILL.md, .cursorrules, CLAUDE.md) for threats

## Setup

Install the npm package globally, then configure the MCP server, only when the user explicitly wants ShieldCortex enabled:

```bash
npm install -g shieldcortex
shieldcortex install
```

Python SDK also available:

```bash
pip install shieldcortex
```

## Core Workflow

### Session Start

At the start of every session, retrieve prior context:

1. Call `start_session` to begin a new session and get relevant memories
2. Or call `get_context` with a query describing the current task

### Remembering

Call `remember` immediately when any of these happen:

- **Architecture decisions** — "We're using PostgreSQL for the database"
- **Bug fixes** — capture root cause and solution
- **User preferences** — "Always use TypeScript strict mode"
- **Completed features** — what was built and why
- **Error resolutions** — what broke and how it was fixed
- **Project context** — tech stack, key patterns, file structure

Parameters:
- `title` (required): Short summary
- `content` (required): Detailed information
- `category`: architecture, pattern, preference, error, context, learning, todo, note
- `importance`: low, normal, high, critical
- `project`: Scope to a specific project (auto-detected if omitted)
- `tags`: Array of tags for categorisation

### Recalling

Call `recall` to search for past memories:

- `mode: "search"` — query-based semantic search (default)
- `mode: "recent"` — most recent memories
- `mode: "important"` — highest-salience memories

Filter by `category`, `tags`, `project`, or `type` (short_term, long_term, episodic).

### Forgetting

Call `forget` to remove outdated or incorrect memories:

- Delete by `id` for a specific memory
- Delete by `query` to match content
- Always use `dryRun: true` first to preview what will be deleted
- Use `confirm: true` for bulk deletions

### Session End

Call `end_session` with a summary to trigger memory consolidation. This promotes short-term memories to long-term and runs decay on old, unaccessed memories.

## Knowledge Graph

ShieldCortex automatically extracts entities and relationships from memories.

- `graph_query` — traverse from an entity, returns connected entities up to N hops
- `graph_entities` — list known entities, filter by type (person, tool, concept, file, language, service, pattern)
- `graph_explain` — find the path connecting two entities

Use the knowledge graph to understand relationships between concepts, technologies, and decisions across the project.

## Memory Intelligence

- `consolidate` — merge duplicate/similar memories, run decay. Use `dryRun: true` to preview
- `detect_contradictions` — find conflicting memories (e.g., "use Redis" vs "don't use Redis")
- `get_related` — find memories connected to a specific memory ID
- `link_memories` — create explicit relationships (references, extends, contradicts, related)
- `memory_stats` — view total counts, category breakdown, decay stats

## Security & Defence

Every memory write passes through a 6-layer defence pipeline:

1. Input Sanitisation — strips control characters and null bytes
2. Pattern Detection — regex matching for known injection patterns
3. Semantic Analysis — embedding similarity to attack corpus
4. Structural Validation — JSON/format integrity checks
5. Behavioural Scoring — anomaly detection over time
6. Credential Leak Detection — blocks API keys, tokens, private keys (25+ patterns, 11 providers)

### Iron Dome

Behavioural security layer that controls what agents can do, not just what they remember:

- `iron_dome_activate` — activate with a profile: `school`, `enterprise`, `personal`, or `paranoid`
- `iron_dome_status` — check active profile, trusted channels, and approval rules
- `iron_dome_check` — gate an action (e.g., send_email, delete_file) before execution
- `iron_dome_scan` — scan text for prompt injection patterns

Profiles control action gates (what actions require approval), channel trust (which instruction sources are trusted), and approval rules.

### Security Tools

- `audit_query` — query the forensic audit log of all memory operations
- `defence_stats` — view defence system statistics (blocks, allows, quarantines)
- `quarantine_review` — review and manage quarantined memories (list, approve, reject)
- `scan_memories` — scan existing memories for signs of poisoning
- `scan_skill` — scan an instruction file for hidden threats (SKILL.md, .cursorrules, CLAUDE.md, etc.)

## Universal Memory Bridge

ShieldCortex can act as a security layer for any memory backend — not just its own. Use `ShieldCortexGuardedMemoryBridge` to wrap any memory system with the full defence pipeline:

```javascript
import { ShieldCortexGuardedMemoryBridge, MarkdownMemoryBackend } from 'shieldcortex';

const bridge = new ShieldCortexGuardedMemoryBridge({
  backend: new MarkdownMemoryBackend('~/.my-memories/'),
});

// All writes pass through the 6-layer defence pipeline
await bridge.write({ title: 'Decision', content: 'Use PostgreSQL' });
```

Built-in backends: `MarkdownMemoryBackend`, `OpenClawMarkdownBackend`. Implement the backend interface for custom storage.
ShieldCortex does not auto-discover remote backends or obtain their credentials; the host application must wire that in explicitly.

## Project Scoping

- `set_project` — switch active project context
- `get_project` — show current project scope
- Use `project: "*"` for global/cross-project memories

## Best Practices

1. **Remember immediately** — call `remember` right after a decision is made or a bug is fixed, not at the end of the session
2. **Use categories** — architecture, pattern, preference, error, context, learning
3. **Set importance** — mark critical decisions as `importance: "critical"` so they resist decay
4. **Recall at session start** — always call `get_context` or `start_session` first
5. **End sessions properly** — call `end_session` with a summary to trigger consolidation
6. **Review contradictions** — periodically run `detect_contradictions` to catch conflicting information
7. **Scope by project** — memories are automatically scoped to the current project directory

## Troubleshooting

**Memory not found in recall:**
- Try `mode: "search"` with different query phrasing
- Check `set_project` — you may be searching the wrong project scope
- Use `includeDecayed: true` to find memories that have faded

**Memory blocked by firewall:**
- The defence pipeline detected a potential threat (injection, credential leak)
- Check `audit_query` for the specific block reason
- Review with `quarantine_review` if it was a false positive
- Avoid including literal API keys or tokens in memory content

**Consolidation removing memories:**
- Run `consolidate` with `dryRun: true` first to preview
- Mark important memories as `importance: "critical"` to prevent decay
- Access memories regularly — `recall` boosts activation and prevents decay

## OpenClaw Auto-Memory

When using the OpenClaw hook, auto-memory extraction is off by default. Enable it to automatically extract memories from session output:

```bash
shieldcortex config --openclaw-auto-memory
```

When enabled, the system deduplicates against recent memories to avoid storing duplicates. Configure with:

- `openclawAutoMemory` — enable/disable (default: false)
- `openclawAutoMemoryDedupe` — deduplicate against existing memories (default: true)
- `openclawAutoMemoryNoveltyThreshold` — similarity threshold for deduplication (default: 0.88)
- `openclawAutoMemoryMaxRecent` — number of recent memories to check (default: 300)

## Links

- npm: https://www.npmjs.com/package/shieldcortex
- PyPI: https://pypi.org/project/shieldcortex
- GitHub: https://github.com/Drakon-Systems-Ltd/ShieldCortex
- Website: https://shieldcortex.ai

---

## 中文说明

# ShieldCortex — 面向 AI 代理的持久内存与安全

为你的代理提供一个在会话之间持久保留的大脑，并保护它免受内存投毒攻击。

## 安全与范围

- 此 skill 记录的是一个本地内存/安全工具。它不会自动安装软件包或静默执行 shell 命令。
- 此处展示的任何安装命令都是供用户批准并显式运行的手动设置步骤。
- 本地使用 ShieldCortex 不需要凭据。API 密钥是可选的，仅在使用 ShieldCortex Cloud 时才需要。
- 仅在用户指定了路径或明确要求进行该审查时，才扫描指令文件或其他提示词。
- `shieldcortex install` 写入本地 MCP 配置；它不会部署远程服务或请求后台权限。

## 何时使用此 Skill

- 你想在会话之间记住事情（决策、偏好、架构、上下文）
- 你需要在会话开始时调用相关的过往上下文
- 你想从记忆中提取知识图谱（实体、关系）
- 你需要保护记忆免受提示词注入或投毒攻击
- 你想在记忆写入中检测凭据泄露
- 你想审计已存储到记忆和从记忆中检索的内容
- 你想扫描指令文件（SKILL.md、.cursorrules、CLAUDE.md）以发现威胁

## 设置

仅在用户明确希望启用 ShieldCortex 时，全局安装 npm 包，然后配置 MCP 服务器：

```bash
npm install -g shieldcortex
shieldcortex install
```

也提供 Python SDK：

```bash
pip install shieldcortex
```

## 核心工作流

### 会话开始

在每次会话开始时，检索先前的上下文：

1. 调用 `start_session` 开始一个新会话并获取相关记忆
2. 或调用 `get_context` 并传入描述当前任务的查询

### 记忆

当出现以下任何情况时，立即调用 `remember`：

- **架构决策** — "我们使用 PostgreSQL 作为数据库"
- **Bug 修复** — 捕获根本原因和解决方案
- **用户偏好** — "始终使用 TypeScript 严格模式"
- **已完成的功能** — 构建了什么以及为什么
- **错误解决** — 什么坏了以及如何修复的
- **项目上下文** — 技术栈、关键模式、文件结构

参数：
- `title`（必需）：简短摘要
- `content`（必需）：详细信息
- `category`：architecture、pattern、preference、error、context、learning、todo、note
- `importance`：low、normal、high、critical
- `project`：限定到特定项目（省略时自动检测）
- `tags`：用于分类的标签数组

### 调用

调用 `recall` 来搜索过往记忆：

- `mode: "search"` — 基于查询的语义搜索（默认）
- `mode: "recent"` — 最近的记忆
- `mode: "important"` — 显著性最高的记忆

按 `category`、`tags`、`project` 或 `type`（short_term、long_term、episodic）筛选。

### 遗忘

调用 `forget` 来移除过时或错误的记忆：

- 按 `id` 删除特定记忆
- 按 `query` 删除以匹配内容
- 始终先使用 `dryRun: true` 预览将被删除的内容
- 对批量删除使用 `confirm: true`

### 会话结束

调用 `end_session` 并附上摘要以触发记忆整合。这会将短期记忆提升为长期记忆，并对旧的、未被访问的记忆运行衰减。

## 知识图谱

ShieldCortex 自动从记忆中提取实体和关系。

- `graph_query` — 从一个实体遍历，返回最多 N 跳内连接的实体
- `graph_entities` — 列出已知实体，按类型筛选（person、tool、concept、file、language、service、pattern）
- `graph_explain` — 查找连接两个实体的路径

使用知识图谱来理解整个项目中概念、技术和决策之间的关系。

## 记忆智能

- `consolidate` — 合并重复/相似的记忆，运行衰减。使用 `dryRun: true` 预览
- `detect_contradictions` — 查找冲突的记忆（例如，"use Redis" 与 "don't use Redis"）
- `get_related` — 查找与特定记忆 ID 相关的记忆
- `link_memories` — 创建显式关系（references、extends、contradicts、related）
- `memory_stats` — 查看总数、类别细分、衰减统计

## 安全与防御

每次记忆写入都会经过一个 6 层防御管道：

1. 输入净化 — 剥离控制字符和空字节
2. 模式检测 — 对已知注入模式进行正则匹配
3. 语义分析 — 与攻击语料库的嵌入相似度
4. 结构验证 — JSON/格式完整性检查
5. 行为评分 — 随时间的异常检测
6. 凭据泄露检测 — 拦截 API 密钥、令牌、私钥（25+ 种模式，11 家提供商）

### Iron Dome

控制代理能做什么（而不仅是它记住什么）的行为安全层：

- `iron_dome_activate` — 使用某个配置激活：`school`、`enterprise`、`personal` 或 `paranoid`
- `iron_dome_status` — 检查活跃配置、受信任的通道和审批规则
- `iron_dome_check` — 在执行前对某个操作（例如 send_email、delete_file）进行把关
- `iron_dome_scan` — 扫描文本中的提示词注入模式

配置控制操作门（哪些操作需要审批）、通道信任（哪些指令来源受信任）和审批规则。

### 安全工具

- `audit_query` — 查询所有记忆操作的取证审计日志
- `defence_stats` — 查看防御系统统计（拦截、放行、隔离）
- `quarantine_review` — 审查和管理被隔离的记忆（列出、批准、拒绝）
- `scan_memories` — 扫描现有记忆以发现投毒迹象
- `scan_skill` — 扫描指令文件以发现隐藏威胁（SKILL.md、.cursorrules、CLAUDE.md 等）

## 通用记忆桥接

ShieldCortex 可以作为任何记忆后端的安全层——而不仅是它自己的。使用 `ShieldCortexGuardedMemoryBridge` 为任何记忆系统包裹完整的防御管道：

```javascript
import { ShieldCortexGuardedMemoryBridge, MarkdownMemoryBackend } from 'shieldcortex';

const bridge = new ShieldCortexGuardedMemoryBridge({
  backend: new MarkdownMemoryBackend('~/.my-memories/'),
});

// All writes pass through the 6-layer defence pipeline
await bridge.write({ title: 'Decision', content: 'Use PostgreSQL' });
```

内置后端：`MarkdownMemoryBackend`、`OpenClawMarkdownBackend`。实现后端接口以支持自定义存储。
ShieldCortex 不会自动发现远程后端或获取它们的凭据；宿主应用必须显式地接入这一点。

## 项目范围限定

- `set_project` — 切换活跃的项目上下文
- `get_project` — 显示当前项目范围
- 对全局/跨项目记忆使用 `project: "*"`

## 最佳实践

1. **立即记忆** — 在做出决策或修复 bug 后立即调用 `remember`，而不是在会话结束时
2. **使用类别** — architecture、pattern、preference、error、context、learning
3. **设置重要性** — 将关键决策标记为 `importance: "critical"`，使其抗衰减
4. **会话开始时调用** — 始终首先调用 `get_context` 或 `start_session`
5. **正确结束会话** — 调用 `end_session` 并附上摘要以触发整合
6. **审查矛盾** — 定期运行 `detect_contradictions` 以捕获冲突信息
7. **按项目限定范围** — 记忆会自动限定到当前项目目录

## 故障排查

**调用时找不到记忆：**
- 尝试用不同的查询措辞使用 `mode: "search"`
- 检查 `set_project` — 你可能在搜索错误的项目范围
- 使用 `includeDecayed: true` 查找已淡出的记忆

**记忆被防火墙拦截：**
- 防御管道检测到潜在威胁（注入、凭据泄露）
- 检查 `audit_query` 以了解具体的拦截原因
- 如果是误报，使用 `quarantine_review` 进行审查
- 避免在记忆内容中包含字面的 API 密钥或令牌

**整合移除了记忆：**
- 先用 `dryRun: true` 运行 `consolidate` 进行预览
- 将重要记忆标记为 `importance: "critical"` 以防止衰减
- 定期访问记忆 — `recall` 会提升激活度并防止衰减

## OpenClaw 自动记忆

使用 OpenClaw 钩子时，自动记忆提取默认关闭。启用它以自动从会话输出中提取记忆：

```bash
shieldcortex config --openclaw-auto-memory
```

启用后，系统会针对近期记忆进行去重以避免存储重复项。配置项：

- `openclawAutoMemory` — 启用/禁用（默认：false）
- `openclawAutoMemoryDedupe` — 针对现有记忆去重（默认：true）
- `openclawAutoMemoryNoveltyThreshold` — 去重的相似度阈值（默认：0.88）
- `openclawAutoMemoryMaxRecent` — 要检查的近期记忆数量（默认：300）

## 链接

- npm: https://www.npmjs.com/package/shieldcortex
- PyPI: https://pypi.org/project/shieldcortex
- GitHub: https://github.com/Drakon-Systems-Ltd/ShieldCortex
- Website: https://shieldcortex.ai
