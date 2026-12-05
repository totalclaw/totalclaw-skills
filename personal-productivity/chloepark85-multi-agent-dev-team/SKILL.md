---
name: Multi-Agent Dev Team
description: OpenClaw 的 2 代理协作软件开发工作流程
description_en: "OpenClaw's 2-agent collaborative software development workflow"
description_ar: "سير عمل لتطوير البرمجيات بالتعاون بين وكيلين لـ OpenClaw"
description_ms: "Aliran kerja pembangunan perisian kolaboratif 2 ejen untuk OpenClaw"
description_vi: "Quy trình phát triển phần mềm cộng tác 2 tác nhân của OpenClaw"
homepage: https://ubik.systems
metadata: {"clawdbot":{"emoji":"🤝","requires":{"agents":["multi-agent-pm","multi-agent-dev"]}}}
---

# Multi-Agent Dev Team

**2-agent collaborative software development workflow for OpenClaw**

Build complete software projects using AI agents that work together like a real development team.

## What is this?

The Multi-Agent Dev Team skill provides a **PM (Project Manager)** and **Dev (Developer)** agent that collaborate to build software projects. You describe what you want, the PM breaks it down into tasks, and the Dev agent implements them.

**Perfect for:**
- Landing pages and websites
- Small web applications
- Prototypes and MVPs
- Code generation projects
- Learning multi-agent workflows

## Quick Start

### 1. Install the skill

```bash
npx clawhub install multi-agent-dev-team
```

### 2. Set up agents

The skill includes two pre-configured agents:

**PM Agent** (`multi-agent-pm`)
- Handles project planning
- Coordinates the Dev agent
- Reports progress to you

**Dev Agent** (`multi-agent-dev`)
- Implements code
- Tests functionality
- Commits to Git

### 3. Configure in `~/.openclaw/config.yaml`

```yaml
agents:
  multi-agent-pm:
    soul: ~/.openclaw/skills/multi-agent-dev-team/agents/pm-agent/SOUL.md
    model: anthropic/claude-sonnet-4-5-20250929  # or your preferred model
    
  multi-agent-dev:
    soul: ~/.openclaw/skills/multi-agent-dev-team/agents/dev-agent/SOUL.md
    model: google/gemini-2.5-flash  # faster for code generation
```

### 4. Start your PM agent

```bash
openclaw chat --agent multi-agent-pm
```

## Usage Example

### Building a Landing Page

**You (Director):**
> Build me a Next.js landing page with hero section, features, and contact form. Use Tailwind CSS and TypeScript.

**PM Agent:**
> I'll break this down into a clear task for the Dev agent. Starting now...
> 
> *[Spawns Dev agent with detailed spec]*
> 
> Dev agent is working on the project. I'll monitor progress and report back when complete.

**PM Agent (later):**
> ✅ Landing page completed!
> 
> **Deliverables:**
> - Next.js 14+ App Router project
> - Hero, Features, Contact sections
> - Fully responsive design
> - TypeScript + Tailwind CSS
> - Git repository initialized
> 
> **Location:** `~/projects/my-landing-page/`
> 
> Ready for deployment. Would you like me to deploy to Vercel?

## How It Works

### Architecture

```
You (Director)
    ↓
PM Agent (Orchestrator)
    ↓
Dev Agent (Implementer)
    ↓
Working Code
```

### Workflow

1. **You** describe your project to the **PM agent**
2. **PM** creates a structured task specification
3. **PM** spawns **Dev agent** with the spec
4. **Dev** implements the code
5. **PM** reviews the deliverables
6. **PM** reports completion (or requests revisions)
7. Repeat steps 4-6 if needed (max 3 iterations)

### Task Specification Format

The PM agent uses this template to communicate with Dev:

```markdown
## Project: [NAME]
## Task: [ACTION]

## Requirements:
1. [Requirement 1]
2. [Requirement 2]

## Technical Constraints:
- [Constraint 1]
- [Constraint 2]

## Acceptance Criteria:
- [ ] [Criterion 1]
- [ ] [Criterion 2]

## Deliverables:
- [Deliverable 1]
- [Deliverable 2]
```

## Supported Project Types

### ✅ Works Great
- **Next.js** landing pages & apps
- **React** components & SPAs
- **Node.js** scripts & APIs
- **TypeScript** projects
- **Static sites** (HTML/CSS/JS)
- **Documentation** sites

### ⚠️ Limited Support
- Complex backend systems (use Pro version)
- Real-time applications
- Multi-service architectures
- Mobile apps

### ❌ Not Recommended
- Large enterprise systems
- Mission-critical production code without human review
- Projects requiring specialized agents (use Pro version)

## Configuration Options

### Agent Models

**PM Agent** (orchestration):
- `anthropic/claude-sonnet-4-5` - Best reasoning
- `google/gemini-2.5-flash` - Fast & efficient
- `openai/gpt-4o` - Balanced

**Dev Agent** (code generation):
- `google/gemini-2.5-flash` - Fast iteration (recommended)
- `anthropic/claude-sonnet-4-5` - Higher quality
- `openai/gpt-4o-mini` - Budget-friendly

### Workspace Configuration

Set a dedicated workspace for projects:

```yaml
agents:
  multi-agent-pm:
    soul: ~/.openclaw/skills/multi-agent-dev-team/agents/pm-agent/SOUL.md
    model: anthropic/claude-sonnet-4-5-20250929
    cwd: ~/dev-projects  # All projects created here
```

## Best Practices

### 1. Start Small
Don't ask for everything at once. Start with an MVP:

❌ Bad:
> Build a full e-commerce site with user auth, payments, admin dashboard, and inventory management.

✅ Good:
> Build a simple product landing page with hero, features, and signup form.

### 2. Be Specific
The more specific your requirements, the better the result:

❌ Vague:
> Make a nice website.

✅ Specific:
> Create a Next.js landing page with:
> - Hero section with CTA button
> - 3-column feature grid
> - Contact form with email validation
> - Tailwind CSS styling
> - Dark mode support

### 3. Iterate Incrementally
Build in phases:

**Phase 1:** Basic structure
**Phase 2:** Add features
**Phase 3:** Polish & deploy

### 4. Review Output
Always review the generated code before deploying. The agents are good, but human oversight is important.

### 5. Provide Examples
If you have a specific style or pattern in mind, share examples:

> Build a landing page similar to https://example.com, but for [your product].

## Troubleshooting

### "Dev agent didn't complete the task"

**Check:**
1. Was the task specification clear?
2. Are required tools available (Node.js, Git)?
3. Did the agent hit resource limits?

**Solution:**
- Simplify the task
- Check PM agent logs via `sessions_history`
- Try again with clearer requirements

### "Code doesn't work"

**Check:**
1. Dependencies installed? (`npm install`)
2. Environment variables set?
3. Correct Node.js version?

**Solution:**
- Ask PM agent: "The code has errors. Please review and fix."
- The PM will spawn Dev again for corrections

### "Task took too long"

**Solutions:**
- Break into smaller tasks
- Use faster model for Dev agent (`gemini-2.5-flash`)
- Simplify requirements

## Examples

### Example 1: Simple Landing Page

```
You: Build a landing page for a SaaS product called "TaskFlow". 
Include hero, features (3 cards), and pricing table. Use Next.js 
and Tailwind CSS.

PM: Working on it... 
[2 minutes later]
PM: ✅ TaskFlow landing page complete! Ready for deployment.
```

### Example 2: React Component Library

```
You: Create a reusable Button component library with variants 
(primary, secondary, outline) and sizes (sm, md, lg). Use 
TypeScript and class-variance-authority.

PM: Task received. Spawning Dev agent...
[3 minutes later]
PM: ✅ Button component library complete with Storybook examples.
```

### Example 3: API Integration

```
You: Build a Next.js app that fetches and displays GitHub user 
profiles. Include search functionality and responsive cards.

PM: Starting development...
[4 minutes later]
PM: ✅ GitHub profile viewer complete with search and error handling.
```

## Upgrading to Pro

Want more power? Upgrade to **Multi-Agent Dev Team Pro** ($49):

### Pro Features
- 🎯 **6 specialized agents**: PM, Architect, Dev, QA, DevOps, BizDev
- 🔄 **Lobster pipelines**: Automated workflows with approval gates
- 🏗️ **Architecture design**: Dedicated agent for system design
- ✅ **Automated QA**: Code review & testing agent
- 🚀 **DevOps automation**: Deployment & CI/CD setup
- 💼 **Business planning**: Market research & strategy agent
- 📚 **Comprehensive guides**: English + Korean setup docs

[**Get Pro →**](https://ubik-collective.lemonsqueezy.com)

## Support

- 📖 **Documentation**: [docs.openclaw.ai](https://docs.openclaw.ai)
- 💬 **Discord**: [discord.com/invite/clawd](https://discord.com/invite/clawd)
- 🐛 **Issues**: [github.com/openclaw/openclaw](https://github.com/openclaw/openclaw)
- 📧 **Email**: support@ubik.systems

## License

MIT License - See LICENSE file for details

## Credits

Built by [UBIK Collective](https://ubik.systems)

Powered by [OpenClaw](https://openclaw.ai)

---

**Ready to build with AI agents? Install now:**

```bash
npx clawhub install multi-agent-dev-team
```

---

## 中文说明

# Multi-Agent Dev Team

**面向 OpenClaw 的双智能体协作软件开发工作流**

使用像真实开发团队一样协同工作的 AI 智能体来构建完整的软件项目。

## 这是什么？

Multi-Agent Dev Team 技能提供一个 **PM（项目经理）** 和一个 **Dev（开发者）** 智能体，二者协作构建软件项目。你描述你想要什么，PM 将其拆解为任务，Dev 智能体负责实现。

**非常适合：**
- 落地页和网站
- 小型 Web 应用
- 原型和 MVP
- 代码生成项目
- 学习多智能体工作流

## 快速开始

### 1. 安装技能

```bash
npx clawhub install multi-agent-dev-team
```

### 2. 设置智能体

本技能包含两个预配置的智能体：

**PM 智能体**（`multi-agent-pm`）
- 负责项目规划
- 协调 Dev 智能体
- 向你汇报进度

**Dev 智能体**（`multi-agent-dev`）
- 实现代码
- 测试功能
- 提交到 Git

### 3. 在 `~/.openclaw/config.yaml` 中配置

```yaml
agents:
  multi-agent-pm:
    soul: ~/.openclaw/skills/multi-agent-dev-team/agents/pm-agent/SOUL.md
    model: anthropic/claude-sonnet-4-5-20250929  # or your preferred model
    
  multi-agent-dev:
    soul: ~/.openclaw/skills/multi-agent-dev-team/agents/dev-agent/SOUL.md
    model: google/gemini-2.5-flash  # faster for code generation
```

### 4. 启动你的 PM 智能体

```bash
openclaw chat --agent multi-agent-pm
```

## 用法示例

### 构建一个落地页

**你（Director）：**
> 帮我构建一个 Next.js 落地页，包含 hero 区块、功能区和联系表单。使用 Tailwind CSS 和 TypeScript。

**PM 智能体：**
> 我会把它拆解成一个清晰的任务交给 Dev 智能体。现在开始……
> 
> *[使用详细规格派生出 Dev 智能体]*
> 
> Dev 智能体正在处理该项目。我会监控进度，完成后向你汇报。

**PM 智能体（稍后）：**
> ✅ 落地页已完成！
> 
> **交付物：**
> - Next.js 14+ App Router 项目
> - Hero、Features、Contact 区块
> - 完全响应式设计
> - TypeScript + Tailwind CSS
> - 已初始化 Git 仓库
> 
> **位置：** `~/projects/my-landing-page/`
> 
> 可以部署了。要我部署到 Vercel 吗？

## 工作原理

### 架构

```
You (Director)
    ↓
PM Agent (Orchestrator)
    ↓
Dev Agent (Implementer)
    ↓
Working Code
```

### 工作流

1. **你** 向 **PM 智能体** 描述你的项目
2. **PM** 创建一份结构化的任务规格
3. **PM** 带着规格派生出 **Dev 智能体**
4. **Dev** 实现代码
5. **PM** 审查交付物
6. **PM** 汇报完成（或请求修订）
7. 如有需要，重复第 4-6 步（最多 3 次迭代）

### 任务规格格式

PM 智能体使用此模板与 Dev 沟通：

```markdown
## Project: [NAME]
## Task: [ACTION]

## Requirements:
1. [Requirement 1]
2. [Requirement 2]

## Technical Constraints:
- [Constraint 1]
- [Constraint 2]

## Acceptance Criteria:
- [ ] [Criterion 1]
- [ ] [Criterion 2]

## Deliverables:
- [Deliverable 1]
- [Deliverable 2]
```

## 支持的项目类型

### ✅ 效果很好
- **Next.js** 落地页和应用
- **React** 组件和单页应用（SPA）
- **Node.js** 脚本和 API
- **TypeScript** 项目
- **静态站点**（HTML/CSS/JS）
- **文档** 站点

### ⚠️ 支持有限
- 复杂的后端系统（请使用 Pro 版）
- 实时应用
- 多服务架构
- 移动应用

### ❌ 不推荐
- 大型企业系统
- 未经人工审查的关键生产代码
- 需要专用智能体的项目（请使用 Pro 版）

## 配置选项

### 智能体模型

**PM 智能体**（编排）：
- `anthropic/claude-sonnet-4-5` - 推理能力最佳
- `google/gemini-2.5-flash` - 快速且高效
- `openai/gpt-4o` - 均衡

**Dev 智能体**（代码生成）：
- `google/gemini-2.5-flash` - 快速迭代（推荐）
- `anthropic/claude-sonnet-4-5` - 质量更高
- `openai/gpt-4o-mini` - 经济实惠

### 工作区配置

为项目设置一个专用工作区：

```yaml
agents:
  multi-agent-pm:
    soul: ~/.openclaw/skills/multi-agent-dev-team/agents/pm-agent/SOUL.md
    model: anthropic/claude-sonnet-4-5-20250929
    cwd: ~/dev-projects  # All projects created here
```

## 最佳实践

### 1. 从小做起
不要一次性要求所有东西。从 MVP 开始：

❌ 不好：
> 构建一个完整的电商网站，包含用户认证、支付、管理后台和库存管理。

✅ 好：
> 构建一个简单的产品落地页，包含 hero、功能区和注册表单。

### 2. 要具体
你的需求越具体，结果越好：

❌ 含糊：
> 做一个漂亮的网站。

✅ 具体：
> 创建一个 Next.js 落地页，包含：
> - 带 CTA 按钮的 hero 区块
> - 三列功能网格
> - 带邮箱校验的联系表单
> - Tailwind CSS 样式
> - 暗色模式支持

### 3. 增量迭代
分阶段构建：

**第 1 阶段：** 基础结构
**第 2 阶段：** 添加功能
**第 3 阶段：** 打磨并部署

### 4. 审查输出
在部署前务必审查生成的代码。智能体很出色，但人工监督很重要。

### 5. 提供示例
如果你心中有特定的风格或模式，分享示例：

> 构建一个类似 https://example.com 的落地页，但用于 [你的产品]。

## 故障排查

### “Dev 智能体没有完成任务”

**检查：**
1. 任务规格是否清晰？
2. 所需工具是否可用（Node.js、Git）？
3. 智能体是否触及了资源上限？

**解决方案：**
- 简化任务
- 通过 `sessions_history` 查看 PM 智能体日志
- 用更清晰的需求重试

### “代码无法运行”

**检查：**
1. 依赖是否已安装？（`npm install`）
2. 环境变量是否已设置？
3. Node.js 版本是否正确？

**解决方案：**
- 告诉 PM 智能体：“代码有错误，请审查并修复。”
- PM 会再次派生 Dev 进行修正

### “任务耗时太长”

**解决方案：**
- 拆分为更小的任务
- 为 Dev 智能体使用更快的模型（`gemini-2.5-flash`）
- 简化需求

## 示例

### 示例 1：简单落地页

```
You: Build a landing page for a SaaS product called "TaskFlow". 
Include hero, features (3 cards), and pricing table. Use Next.js 
and Tailwind CSS.

PM: Working on it... 
[2 minutes later]
PM: ✅ TaskFlow landing page complete! Ready for deployment.
```

### 示例 2：React 组件库

```
You: Create a reusable Button component library with variants 
(primary, secondary, outline) and sizes (sm, md, lg). Use 
TypeScript and class-variance-authority.

PM: Task received. Spawning Dev agent...
[3 minutes later]
PM: ✅ Button component library complete with Storybook examples.
```

### 示例 3：API 集成

```
You: Build a Next.js app that fetches and displays GitHub user 
profiles. Include search functionality and responsive cards.

PM: Starting development...
[4 minutes later]
PM: ✅ GitHub profile viewer complete with search and error handling.
```

## 升级到 Pro

想要更强大的能力？升级到 **Multi-Agent Dev Team Pro**（49 美元）：

### Pro 功能
- 🎯 **6 个专用智能体**：PM、Architect、Dev、QA、DevOps、BizDev
- 🔄 **Lobster 流水线**：带审批关卡的自动化工作流
- 🏗️ **架构设计**：用于系统设计的专用智能体
- ✅ **自动化 QA**：代码审查与测试智能体
- 🚀 **DevOps 自动化**：部署与 CI/CD 搭建
- 💼 **业务规划**：市场调研与策略智能体
- 📚 **完整指南**：英文 + 韩文配置文档

[**获取 Pro →**](https://ubik-collective.lemonsqueezy.com)

## 支持

- 📖 **文档**：[docs.openclaw.ai](https://docs.openclaw.ai)
- 💬 **Discord**：[discord.com/invite/clawd](https://discord.com/invite/clawd)
- 🐛 **Issues**：[github.com/openclaw/openclaw](https://github.com/openclaw/openclaw)
- 📧 **Email**：support@ubik.systems

## 许可证

MIT License - 详见 LICENSE 文件

## 致谢

由 [UBIK Collective](https://ubik.systems) 打造

由 [OpenClaw](https://openclaw.ai) 提供支持

---

**准备好用 AI 智能体来构建了吗？立即安装：**

```bash
npx clawhub install multi-agent-dev-team
```
