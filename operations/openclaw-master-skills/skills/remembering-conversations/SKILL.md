---
name: remembering-conversations
description: Use when user asks 'how should I...' or 'what's the best approach...' after exploring code, OR when you've tried to solve something and are stuck, OR for unfamiliar workflows, OR when user references past work. Searches conversation history.
description_zh: "当用户在探索代码后问“我该怎么做……”或“最佳方法是什么……”，或当你尝试解决某问题却陷入困境，或面对不熟悉的工作流，或用户提及过往工作时使用。会搜索对话历史。"
description_ar: "استخدمه عندما يسأل المستخدم 'كيف ينبغي أن...' أو 'ما أفضل نهج...' بعد استكشاف الشيفرة، أو عندما تكون قد حاولت حل شيء ما وعلقت، أو لسير عمل غير مألوف، أو عندما يشير المستخدم إلى عمل سابق. يبحث في سجل المحادثات."
description_ms: "Gunakan apabila pengguna bertanya 'bagaimana saya patut...' atau 'apakah pendekatan terbaik...' selepas meneroka kod, ATAU apabila anda telah cuba menyelesaikan sesuatu dan tersekat, ATAU untuk aliran kerja yang tidak biasa, ATAU apabila pengguna merujuk kerja lampau. Mencari sejarah perbualan."
description_vi: "Dùng khi người dùng hỏi 'tôi nên...' hoặc 'cách tiếp cận tốt nhất là gì...' sau khi khám phá mã, HOẶC khi bạn đã thử giải quyết vấn đề và bị mắc kẹt, HOẶC với quy trình làm việc lạ, HOẶC khi người dùng nhắc đến công việc trước đây. Tìm kiếm lịch sử hội thoại."
---

# Remembering Conversations

**Core principle:** Search before reinventing. Searching costs nothing; reinventing or repeating mistakes costs everything.

## Mandatory: Use the Search Agent

**YOU MUST dispatch the search-conversations agent for any historical search.**

Announce: "Dispatching search agent to find [topic]."

Then use the Task tool with `subagent_type: "search-conversations"`:

```
Task tool:
  description: "Search past conversations for [topic]"
  prompt: "Search for [specific query or topic]. Focus on [what you're looking for - e.g., decisions, patterns, gotchas, code examples]."
  subagent_type: "search-conversations"
```

The agent will:
1. Search with the `search` tool
2. Read top 2-5 results with the `show` tool
3. Synthesize findings (200-1000 words)
4. Return actionable insights + sources

**Saves 50-100x context vs. loading raw conversations.**

## When to Use

You often get value out of consulting your episodic memory once you understand what you're being asked. Search memory in these situations:

**After understanding the task:**
- User asks "how should I..." or "what's the best approach..."
- You've explored current codebase and need to make architectural decisions
- User asks for implementation approach after describing what they want

**When you're stuck:**
- You've investigated a problem and can't find the solution
- Facing a complex problem without obvious solution in current code
- Need to follow an unfamiliar workflow or process

**When historical signals are present:**
- User says "last time", "before", "we discussed", "you implemented"
- User asks "why did we...", "what was the reason..."
- User says "do you remember...", "what do we know about..."

**Don't search first:**
- For current codebase structure (use Grep/Read to explore first)
- For info in current conversation
- Before understanding what you're being asked to do

## Direct Tool Access (Discouraged)

You CAN use MCP tools directly, but DON'T:
- `mcp__plugin_episodic-memory_episodic-memory__search`
- `mcp__plugin_episodic-memory_episodic-memory__show`

Using these directly wastes your context window. Always dispatch the agent instead.

See MCP-TOOLS.md for complete API reference if needed for advanced usage.
