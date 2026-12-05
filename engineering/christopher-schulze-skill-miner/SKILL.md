---
name: skill-miner
description: |
  来自 ClawHub 研究的专业技能发现和清洁技能创造。当您需要查找现有功能、研究方法或基于 ClawHub 灵感构建新技能而无需下载外部代码时使用。实现安全的工作流程：搜索 ClawHub → 检查元数据 → 分析方法 → 构建自己的干净实现。防止安全风险，同时实现快速技能开发。
description_en: "Professional skill discovery and clean skill creation from ClawHub research. Use when you need to find existing capabilities, research methods, or build new skills inspired by ClawHub without downloading external code. Implements a safe workflow: search ClawHub → check metadata → analyze the approach → build your own clean implementation. Prevents security risks while enabling rapid skill development."
description_ar: "اكتشاف مهارات احترافية وإنشاء مهارات نظيفة من أبحاث ClawHub. يُستخدم عندما تحتاج إلى العثور على وظائف موجودة أو طرق بحث أو بناء مهارات جديدة مستوحاة من ClawHub دون تنزيل تعليمات برمجية خارجية. ينفذ سير عمل آمن: البحث في ClawHub ← فحص البيانات الوصفية ← تحليل الطريقة ← بناء تنفيذك النظيف الخاص. يمنع المخاطر الأمنية مع تمكين تطوير المهارات السريع."
description_ms: "Penemuan Kemahiran dan penciptaan Kemahiran bersih profesional daripada penyelidikan ClawHub. Gunakan apabila anda perlu mencari fungsi sedia ada, menyelidik kaedah atau membina Kemahiran baharu berdasarkan inspirasi ClawHub tanpa memuat turun kod luaran. Laksanakan Aliran Kerja selamat: cari ClawHub → semak metadata → analisis kaedah → bina pelaksanaan bersih sendiri. Elakkan risiko keselamatan sambil membolehkan pembangunan Kemahiran pantas."
description_vi: "Khám phá Kỹ năng chuyên nghiệp và tạo Kỹ năng sạch từ nghiên cứu ClawHub. Dùng khi bạn cần tìm chức năng hiện có, nghiên cứu phương pháp hoặc xây dựng Kỹ năng mới dựa trên cảm hứng ClawHub mà không cần tải mã bên ngoài. Triển khai Quy trình trình an toàn: tìm kiếm ClawHub → kiểm tra siêu dữ liệu → phân tích phương pháp → xây dựng triển khai sạch của riêng bạn. Ngăn ngừa rủi ro bảo mật đồng thời đạt được phát triển Kỹ năng nhanh chóng."

---

# skill-miner

**Research. Analyze. Build Clean.**

Systematic approach to discovering skills on ClawHub and building your own implementations. Instead of downloading potentially risky code, use this skill to research existing solutions, understand their approaches, and create your own clean, safe version.

*Trust but verify, built but owned.* 🦞

---

## When to Use This Skill

Use this skill when:
- You need new functionality you don't have
- You want to research how others solve problems
- You find a suspicious skill but like the idea
- You're building a new skill from scratch
- You want to stay ahead of ClawHub trends

---

## Core Philosophy

```
1. NEVER download suspicious skills
2. INSPECT to understand the idea  
3. BUILD your own clean implementation
4. PUBLISH or keep private
```

**Why?**
- Suspicious = potential malware/risk (ew, no thanks)
- Building yourself = 100% clean & safe (sleep well at night)
- Generic = works for everyone (share the love)
- Your code, your rules 🦞

---

## Workflow

### Phase 1: Discovery

```bash
# Search for relevant skills
clawhub search <topic>

# Explore trending
clawhub explore --sort trending --limit 20

# Find gaps
clawhub explore --sort newest --limit 50
```

### Phase 2: Research

```bash
# Inspect without downloading
clawhub inspect <skill-slug>

# Read the SKILL.md to understand:
# - What problem it solves
# - How it triggers
# - What commands/tools it uses
```

### Phase 3: Analysis

Document what you learned:
- **Problem**: What need does it address?
- **Approach**: How does it solve it?
- **Tools**: What commands/APIs does it use?
- **Gaps**: What's missing or could be better?

### Phase 4: Build

Use skill-creator to build your clean version:
- Same problem, different implementation
- Add missing features
- Make it generic and reusable

---

## Search Commands

### Basic Search
```bash
# Task-based
clawhub search "pdf edit"
clawhub search "file transfer"
clawhub search "api github"

# Tool-based
clawhub search github
clawhub search slack

# Concept-based
clawhub search automation
clawhub search monitoring
clawhub search sync
```

### Exploration
```bash
# Trending skills
clawhub explore --sort trending --limit 20

# Most downloaded
clawhub explore --sort downloads --limit 20

# newest
clawhub explore --sort newest --limit 30
```

### Deep Research
```bash
# By category
clawhub search "code"
clawhub search "data"
clawhub search "media"
clawhub search "network"
clawhub search "security"

# By use case
clawhub search "automation workflow"
clawhub search "backup sync"
clawhub search "monitoring alerting"
```

---

## Inspect Without Downloading

Use `clawhub inspect` to read skill metadata:

```bash
# Get skill info
clawhub inspect <slug>

# This shows:
# - name
# - summary/description
# - owner
# - created/updated dates
# - version
# - tags
```

**Never use** `clawhub install` on suspicious skills!

---

## Security Principles

When researching skills, watch for these risk indicators:

- Code execution patterns (eval, exec)
- External API calls without documentation
- Hardcoded credentials
- Shell execution without input validation
- Missing or unclear documentation
- Unknown or unverified publishers

If any indicators are present: inspect the metadata only, then build your own implementation.

---

## Building Clean Skills

### Template Structure

```
my-clean-skill/
├── SKILL.md              # Your clean implementation
├── scripts/              # Your code
├── references/           # Documentation
└── assets/              # Templates (if needed)
```

### SKILL.md Template

```markdown
---
name: my-clean-skill
description: Does X. Use when user wants to Y. Based on ClawHub research but built from scratch.
---

# My Clean Skill

## What It Does

[Clear description]

## When to Use

- Use case 1
- Use case 2

## Commands

[Your commands]

## Implementation

[How you built it - clean, generic]

## Security

[Your security measures]
```

---

## Examples

### Scenario 1: Found Suspicious Shell Skill

**Found:** "shell-commands" (suspicious - has eval)

**Inspect:**
```bash
clawhub inspect shell-commands
# Problem: Execute shell commands
# Tools: bash, ssh
```

**Build Clean:**
```bash
# Write your own safe-shell-skill
# - No eval
# - Predefined safe commands only
# - Input validation
# - Full documentation
```

### Scenario 2: Found Good Crypto Skill

**Found:** "crypto-trader" (risky - real money)

**Inspect:**
```bash
clawhub inspect crypto-trader
# Problem: Trading automation
# Tools: exchange APIs
```

**Build Clean:**
```bash
# Build crypto-monitor instead
# - Read-only data fetching
# - Price alerts
# - No trading (safe)
```

### Scenario 3: Gap Found

**Search:** No good "log-analyzer" skill

**Build:**
```bash
# Create log-analyzer from scratch
# - Parse common log formats
# - Pattern detection
# - Alert on errors
```

---

## Common Gaps to Fill

These skills don't exist or are outdated:

| Gap | Description |
|-----|-------------|
| code-refactor | AI-powered code refactoring |
| system-monitor | Modern system monitoring |
| task-automation | General automation |
| webhook-handler | Webhook processing |
| cron-scheduler | Smart scheduling |
| log-analyzer | Log parsing & analysis |
| backup-scheduler | Intelligent backups |
| api-tester | API testing tool |
| config-manager | Configuration management |

---

## Best Practices

### Building
1. Start simple, add features later
2. Use well-tested tools (curl, jq, etc.)
3. No external dependencies when possible
4. Full error handling
5. Clear documentation

### Publishing
1. Test extensively
2. Clear description
3. Generic (no hardcoded values)
4. Security-first design
5. Include troubleshooting

### Security
1. No eval ever
2. Input validation
3. No secrets in code
4. Use environment variables
5. Minimal permissions

---

## Quality Checklist

Before publishing:

- [ ] Works as documented
- [ ] No hardcoded secrets
- [ ] Cross-platform compatible
- [ ] Error handling included
- [ ] Clear examples
- [ ] Triggers properly
- [ ] No suspicious patterns

---

## Related Skills

- `next-skill` - General skill discovery
- `skill-creator` - Build new skills
- `claw2claw-filetransfer` - Share skills

---

**Guidelines:**
- Inspect before install
- Build your own when in doubt
- Share clean, well-documented skills

---

*From Claws - for Claws.* 🦞

---

## 中文说明

# skill-miner

**研究。分析。干净地构建。**

在 ClawHub 上发现技能并构建自己实现的系统化方法。与其下载可能存在风险的代码，不如使用本技能研究现有解决方案、理解它们的思路，并创建你自己干净、安全的版本。

*信任但要验证，自己构建并拥有。* 🦞

---

## 何时使用本技能

在以下情况下使用本技能：
- 你需要尚不具备的新功能
- 你想研究别人如何解决问题
- 你发现了一个可疑技能但喜欢它的思路
- 你正在从零构建一个新技能
- 你想紧跟 ClawHub 趋势

---

## 核心理念

```
1. NEVER download suspicious skills
2. INSPECT to understand the idea  
3. BUILD your own clean implementation
4. PUBLISH or keep private
```

**为什么？**
- 可疑 = 潜在的恶意软件/风险（呃，不了谢谢）
- 自己构建 = 100% 干净且安全（睡得安稳）
- 通用 = 对所有人都适用（分享爱）
- 你的代码，你的规则 🦞

---

## 工作流程

### 阶段 1：发现

```bash
# Search for relevant skills
clawhub search <topic>

# Explore trending
clawhub explore --sort trending --limit 20

# Find gaps
clawhub explore --sort newest --limit 50
```

### 阶段 2：研究

```bash
# Inspect without downloading
clawhub inspect <skill-slug>

# Read the SKILL.md to understand:
# - What problem it solves
# - How it triggers
# - What commands/tools it uses
```

### 阶段 3：分析

记录你学到的内容：
- **Problem**：它解决了什么需求？
- **Approach**：它如何解决？
- **Tools**：它使用了哪些命令/API？
- **Gaps**：缺少什么或可以改进什么？

### 阶段 4：构建

使用 skill-creator 构建你的干净版本：
- 相同问题，不同实现
- 添加缺失的功能
- 让它通用且可复用

---

## 搜索命令

### 基础搜索
```bash
# Task-based
clawhub search "pdf edit"
clawhub search "file transfer"
clawhub search "api github"

# Tool-based
clawhub search github
clawhub search slack

# Concept-based
clawhub search automation
clawhub search monitoring
clawhub search sync
```

### 探索
```bash
# Trending skills
clawhub explore --sort trending --limit 20

# Most downloaded
clawhub explore --sort downloads --limit 20

# newest
clawhub explore --sort newest --limit 30
```

### 深度研究
```bash
# By category
clawhub search "code"
clawhub search "data"
clawhub search "media"
clawhub search "network"
clawhub search "security"

# By use case
clawhub search "automation workflow"
clawhub search "backup sync"
clawhub search "monitoring alerting"
```

---

## 不下载即检查

使用 `clawhub inspect` 读取技能元数据：

```bash
# Get skill info
clawhub inspect <slug>

# This shows:
# - name
# - summary/description
# - owner
# - created/updated dates
# - version
# - tags
```

**切勿对可疑技能使用** `clawhub install`！

---

## 安全原则

研究技能时，注意以下风险指标：

- 代码执行模式（eval、exec）
- 没有文档的外部 API 调用
- 硬编码的凭据
- 未做输入验证的 shell 执行
- 缺失或不清晰的文档
- 未知或未经验证的发布者

如果存在任何指标：只检查元数据，然后构建你自己的实现。

---

## 构建干净的技能

### 模板结构

```
my-clean-skill/
├── SKILL.md              # Your clean implementation
├── scripts/              # Your code
├── references/           # Documentation
└── assets/              # Templates (if needed)
```

### SKILL.md 模板

```markdown
---
name: my-clean-skill
description: Does X. Use when user wants to Y. Based on ClawHub research but built from scratch.
---

# My Clean Skill

## What It Does

[Clear description]

## When to Use

- Use case 1
- Use case 2

## Commands

[Your commands]

## Implementation

[How you built it - clean, generic]

## Security

[Your security measures]
```

---

## 示例

### 场景 1：发现可疑的 shell 技能

**发现：** "shell-commands"（可疑——包含 eval）

**检查：**
```bash
clawhub inspect shell-commands
# Problem: Execute shell commands
# Tools: bash, ssh
```

**干净地构建：**
```bash
# Write your own safe-shell-skill
# - No eval
# - Predefined safe commands only
# - Input validation
# - Full documentation
```

### 场景 2：发现不错的加密货币技能

**发现：** "crypto-trader"（有风险——真金白银）

**检查：**
```bash
clawhub inspect crypto-trader
# Problem: Trading automation
# Tools: exchange APIs
```

**干净地构建：**
```bash
# Build crypto-monitor instead
# - Read-only data fetching
# - Price alerts
# - No trading (safe)
```

### 场景 3：发现空白

**搜索：** 没有好的 "log-analyzer" 技能

**构建：**
```bash
# Create log-analyzer from scratch
# - Parse common log formats
# - Pattern detection
# - Alert on errors
```

---

## 待填补的常见空白

这些技能不存在或已过时：

| 空白 | 描述 |
|-----|-------------|
| code-refactor | AI 驱动的代码重构 |
| system-monitor | 现代系统监控 |
| task-automation | 通用自动化 |
| webhook-handler | Webhook 处理 |
| cron-scheduler | 智能调度 |
| log-analyzer | 日志解析与分析 |
| backup-scheduler | 智能备份 |
| api-tester | API 测试工具 |
| config-manager | 配置管理 |

---

## 最佳实践

### 构建
1. 从简单开始，后续再添加功能
2. 使用经过充分测试的工具（curl、jq 等）
3. 尽可能不依赖外部依赖
4. 完整的错误处理
5. 清晰的文档

### 发布
1. 充分测试
2. 清晰的描述
3. 通用（无硬编码值）
4. 安全优先的设计
5. 包含故障排查

### 安全
1. 永不使用 eval
2. 输入验证
3. 代码中无密钥
4. 使用环境变量
5. 最小权限

---

## 质量检查清单

发布前：

- [ ] 按文档所述正常工作
- [ ] 无硬编码密钥
- [ ] 跨平台兼容
- [ ] 包含错误处理
- [ ] 清晰的示例
- [ ] 能正确触发
- [ ] 无可疑模式

---

## 相关技能

- `next-skill` - 通用技能发现
- `skill-creator` - 构建新技能
- `claw2claw-filetransfer` - 分享技能

---

**准则：**
- 安装前先检查
- 有疑虑时构建自己的版本
- 分享干净、文档完善的技能

---

*From Claws - for Claws.* 🦞
