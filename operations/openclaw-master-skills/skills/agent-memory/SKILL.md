---
name: "agent-memory"
description: "Persistent memory system for AI agents. Remember facts, learn from experience, and track entities across sessions."
description_zh: "面向 AI 智能体的持久记忆系统。记住事实、从经验中学习，并跨会话追踪实体。"
description_ar: "نظام ذاكرة دائم لوكلاء الذكاء الاصطناعي. يتذكر الحقائق ويتعلم من التجارب ويتتبع الكيانات عبر الجلسات."
description_ms: "Sistem memori berterusan untuk ejen AI. Ingat fakta, belajar daripada pengalaman dan jejaki entiti merentas sesi."
description_vi: "Hệ thống bộ nhớ liên tục cho các tác nhân AI. Ghi nhớ sự kiện, học hỏi từ kinh nghiệm và theo dõi các thực thể qua nhiều phiên làm việc."
---

# AgentMemory Skill

Persistent memory system for AI agents. Remember facts, learn from experience, and track entities across sessions.

## Installation

```bash
clawdhub install agent-memory
```

## Usage

```python
from src.memory import AgentMemory

mem = AgentMemory()

# Remember facts
mem.remember("Important information", tags=["category"])

# Learn from experience
mem.learn(
    action="What was done",
    context="situation",
    outcome="positive",  # or "negative"
    insight="What was learned"
)

# Recall memories
facts = mem.recall("search query")
lessons = mem.get_lessons(context="topic")

# Track entities
mem.track_entity("Name", "person", {"role": "engineer"})
```

## When to Use

- **Starting a session**: Load relevant context from memory
- **After conversations**: Store important facts
- **After failures**: Record lessons learned
- **Meeting new people/projects**: Track as entities

## Integration with Clawdbot

Add to your AGENTS.md or HEARTBEAT.md:

```markdown
## Memory Protocol

On session start:
1. Load recent lessons: `mem.get_lessons(limit=5)`
2. Check entity context for current task
3. Recall relevant facts

On session end:
1. Extract durable facts from conversation
2. Record any lessons learned
3. Update entity information
```

## Database Location

Default: `~/.agent-memory/memory.db`

Custom: `AgentMemory(db_path="/path/to/memory.db")`

---

## 中文说明

# AgentMemory Skill

面向 AI 智能体的持久化记忆系统。记住事实、从经验中学习，并跨会话追踪实体。

## 安装

```bash
clawdhub install agent-memory
```

## 用法

```python
from src.memory import AgentMemory

mem = AgentMemory()

# Remember facts
mem.remember("Important information", tags=["category"])

# Learn from experience
mem.learn(
    action="What was done",
    context="situation",
    outcome="positive",  # or "negative"
    insight="What was learned"
)

# Recall memories
facts = mem.recall("search query")
lessons = mem.get_lessons(context="topic")

# Track entities
mem.track_entity("Name", "person", {"role": "engineer"})
```

## 何时使用

- **会话开始时**：从记忆中加载相关上下文
- **对话之后**：存储重要事实
- **失败之后**：记录吸取的教训
- **遇到新的人/项目时**：作为实体进行追踪

## 与 Clawdbot 集成

将以下内容添加到你的 AGENTS.md 或 HEARTBEAT.md：

```markdown
## Memory Protocol

On session start:
1. Load recent lessons: `mem.get_lessons(limit=5)`
2. Check entity context for current task
3. Recall relevant facts

On session end:
1. Extract durable facts from conversation
2. Record any lessons learned
3. Update entity information
```

## 数据库位置

默认：`~/.agent-memory/memory.db`

自定义：`AgentMemory(db_path="/path/to/memory.db")`
