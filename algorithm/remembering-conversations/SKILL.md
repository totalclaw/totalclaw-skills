---
name: remembering-conversations
description: 当用户在探索代码后询问“我应该如何...”或“最好的方法是什么...”时，或者当您尝试解决某些问题但遇到困难时，或者不熟悉的工作流程时，或者当用户引用过去的工作时使用。搜索对话历史记录。
description_en: >-
  Use when users ask "How should I..." or "What is the best way to..." after exploring the code, or when you are trying to solve some problem and encounter difficulty, or when the process is unfamiliar, or when users refer to past work. Search Chat history.
description_ar: >-
  يُستخدم عندما يسأل المستخدمون "كيف يجب أن..." أو "ما هي أفضل طريقة لـ..." بعد استكشاف الكود، أو عندما تحاول حل بعض المشكلات وتواجه صعوبة، أو عندما تكون العملية غير مألوفة، أو عندما يشير المستخدمون إلى العمل السابق. بحث في سجل المحادثة.
description_ms: >-
  Gunakan apabila pengguna bertanya "bagaimana saya patut..." atau "apakah cara terbaik..." selepas meneroka kod, atau apabila anda cuba menyelesaikan sesuatu tetapi menghadapi kesukaran, atau apabila tidak biasa dengan aliran kerja Aliran Kerja, atau apabila pengguna merujuk kerja lampau. Cari sejarah Sembang.
description_vi: >-
  Sử dụng khi người dùng hỏi "Tôi nên làm thế nào..." hoặc "Cách tốt nhất là gì..." sau khi khám phá mã, hoặc khi bạn cố gắng giải quyết một vấn đề nào đó nhưng gặp khó khăn, hoặc khi gặp quy trình Quy trình không quen thuộc, hoặc khi người dùng tham chiếu đến công việc trước đây. Tìm kiếm lịch sử Trò chuyện.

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
