---
name: "pfaria32-capability-awareness"
description: "Makes OpenClaw agents aware of custom skills and capabilities. Skills-first approach with on-demand documentation loading. Zero overhead when not in use. Foundation for skill marketplace discovery."
description_zh: "让 TotalClaw 智能体感知自定义技能与能力。采用技能优先的方式，按需加载文档。未使用时零开销。为技能市场发现奠定基础。"
description_ar: "يجعل وكلاء TotalClaw على دراية بالمهارات والقدرات المخصصة. نهج المهارات أولاً مع تحميل الوثائق عند الطلب. بلا أي عبء إضافي عند عدم الاستخدام. أساس لاكتشاف سوق المهارات."
description_ms: "Menjadikan ejen TotalClaw sedar tentang kemahiran dan keupayaan tersuai. Pendekatan kemahiran-dahulu dengan pemuatan dokumentasi atas permintaan. Sifar overhed apabila tidak digunakan. Asas untuk penemuan pasaran kemahiran."
description_vi: "Giúp tác nhân TotalClaw nhận biết các kỹ năng và năng lực tùy chỉnh. Cách tiếp cận ưu tiên kỹ năng với tải tài liệu theo yêu cầu. Không tốn chi phí khi không dùng. Nền tảng cho khám phá chợ kỹ năng."
---

# Capability Awareness System

Makes OpenClaw agents aware of custom skills and capabilities. Skills-first approach with on-demand documentation loading. Zero overhead when not in use. Foundation for skill marketplace discovery.

**When to use:** Skill discovery, capability documentation, agent self-awareness of available tools

**What to know:**

**Repository:** https://github.com/pfaria32/openclaw-capability-awareness

## Problem

Default OpenClaw agents don't know about custom skills you've installed. They need to:
1. Discover what capabilities exist
2. Know when to use each skill
3. Access skill documentation on demand

## Solution

**Skills-First Approach:**
- Agent sees skill descriptions in prompt
- Reads full SKILL.md when topic is relevant
- Zero overhead when skills not in use
- Simple, proven, low-risk

## Implementation Options

### Option 1: Skills-First (Recommended for v1)
Add capability cards to agent prompt:
```
Available Skills:
- token-economy: Model routing and cost optimization
- health-tracking: Apple Health and Strava integration
- memory-system: RAG-based semantic search
```

Agent reads full SKILL.md when needed.

### Option 2: Full Injection (Advanced)
- Router-gated skill loading
- Dynamic prompt injection
- Context-aware capability exposure
- Zero baseline cost (only loads when relevant)

## Installation

```bash
cd /home/node/.openclaw/workspace
git clone https://github.com/pfaria32/openclaw-capability-awareness.git projects/capability-awareness-system
```

## Usage

### Current Implementation (Skills-First)
Skills are documented in `workspace/skills/*/SKILL.md`. The agent loads these automatically through the AGENTS.md workflow:

```markdown
## Skills (mandatory)
Before replying: scan <available_skills> <description> entries.
- If exactly one skill clearly applies: read its SKILL.md at <location> with `read`, then follow it.
```

This is already working! Just add new skills to the workspace/skills directory.

### Future Implementation (Full Injection)
See repository for:
- Router design and schema
- Embedding-based skill matching
- Dynamic prompt injection strategy
- Cost/token analysis

## Status

✅ **Skills-First approach** — Deployed and working
📋 **Full Injection design** — Documented, not yet implemented

## Attribution

Built to support the emerging OpenClaw skill ecosystem. Simple beats clever.

## Documentation

Implementation options, design decisions, and upgrade path documented in repository.

---

## 中文说明

# Capability Awareness System

让 OpenClaw 智能体了解自定义技能和能力。采用技能优先方法，按需加载文档。不使用时零开销。技能市场发现的基础。

**何时使用：** 技能发现、能力文档、智能体对可用工具的自我感知

**需要了解的：**

**仓库：** https://github.com/pfaria32/openclaw-capability-awareness

## 问题

默认的 OpenClaw 智能体不知道你已安装的自定义技能。它们需要：
1. 发现存在哪些能力
2. 知道何时使用每个技能
3. 按需访问技能文档

## 解决方案

**技能优先方法：**
- 智能体在提示中看到技能描述
- 当主题相关时读取完整的 SKILL.md
- 技能不使用时零开销
- 简单、经过验证、低风险

## 实现选项

### 选项 1：技能优先（推荐用于 v1）
在智能体提示中添加能力卡片：
```
Available Skills:
- token-economy: Model routing and cost optimization
- health-tracking: Apple Health and Strava integration
- memory-system: RAG-based semantic search
```

智能体在需要时读取完整的 SKILL.md。

### 选项 2：完全注入（高级）
- 路由器门控的技能加载
- 动态提示注入
- 上下文感知的能力暴露
- 零基线成本（仅在相关时加载）

## 安装

```bash
cd /home/node/.openclaw/workspace
git clone https://github.com/pfaria32/openclaw-capability-awareness.git projects/capability-awareness-system
```

## 用法

### 当前实现（技能优先）
技能记录在 `workspace/skills/*/SKILL.md` 中。智能体通过 AGENTS.md 工作流自动加载这些内容：

```markdown
## Skills (mandatory)
Before replying: scan <available_skills> <description> entries.
- If exactly one skill clearly applies: read its SKILL.md at <location> with `read`, then follow it.
```

这已经在运作！只需将新技能添加到 workspace/skills 目录即可。

### 未来实现（完全注入）
仓库中提供：
- 路由器设计与 schema
- 基于嵌入的技能匹配
- 动态提示注入策略
- 成本/token 分析

## 状态

✅ **技能优先方法** — 已部署并运作
📋 **完全注入设计** — 已记录，尚未实现

## 归属

为支持新兴的 OpenClaw 技能生态系统而构建。简单胜过聪明。

## 文档

实现选项、设计决策和升级路径已在仓库中记录。
