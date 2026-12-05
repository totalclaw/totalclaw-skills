---
name: session-history
description: 搜索并浏览所有会话中过去的对话历史记录。当回忆以前的工作、查找旧的讨论、恢复删除的线程或当用户引用以前的对话中不在内存文件中的内容时使用。当要求“记住”之前讨论过的内容、查找“关于 X 的对话”或继续过去会话的工作时也可使用。
description_en: >-
  Search and browse past Chat history across all Session. Used when recalling previous work, finding old discussions, recovering deleted threads, or when the user references content from a previous Chat that is not in the memory file. Also used when asked to "remember" something previously discussed, to find "Chat about X", or to continue work from the past Session.
description_ar: >-
  ابحث وتصفح سجل المحادثة السابق عبر جميع الجلسات. يُستخدم عند استدعاء العمل السابق، أو البحث عن المناقشات القديمة، أو استعادة المواضيع المحذوفة، أو عندما يشير المستخدم إلى محتوى من محادثة سابقة غير موجود في ملف الذاكرة. يُستخدم أيضًا عندما يُطلب منك "تذكر" شيء تمت مناقشته مسبقًا، أو للعثور على "المحادثة حول X"، أو مواصلة العمل من جلسة سابقة.
description_ms: >-
  Cari dan layari semua sejarah Sembang yang lalu dalam Sesi. Gunakan apabila mengingati kerja terdahulu, mencari perbincangan lama, memulihkan utas yang dipadam atau apabila pengguna merujuk kandungan dalam Sembang terdahulu yang tiada dalam fail memori. Juga digunakan apabila diminta untuk "ingat" perkara yang dibincangkan sebelum ini, mencari "Sembang tentang X" atau meneruskan kerja dalam Sesi yang lalu.
description_vi: >-
  Tìm kiếm và duyệt lịch sử Trò chuyện trước đây trong tất cả Phiên. Dùng khi nhớ lại công việc trước, tìm thảo luận cũ, khôi phục luồng đã xóa hoặc khi người dùng tham chiếu nội dung trong Trò chuyện trước đây không có trong tệp bộ nhớ. Cũng dùng khi được yêu cầu "ghi nhớ" nội dung đã thảo luận trước đó, tìm "Trò chuyện về X" hoặc tiếp tục công việc trong Phiên trước đây.

---

# Session History

Search through past OpenClaw session transcripts (JSONL files in `~/.openclaw/agents/*/sessions/`).

## Quick Reference

```bash
# Search for conversations about a topic
python3 scripts/search_sessions.py "gclid pipeline error"

# List recent sessions
python3 scripts/search_sessions.py --list --days 3

# Search specific agent's history
python3 scripts/search_sessions.py "flight monitor" --agent main

# Wider time range
python3 scripts/search_sessions.py "quantum encryption" --days 30 --max-results 5
```

## Workflow

1. Run `search_sessions.py` with the user's query terms to find relevant sessions
2. Use `sessions_history` tool with the `sessionKey` to pull full context from a match
3. If `sessions_history` doesn't work (old/closed sessions), read the JSONL file directly with `read`
4. Summarize what was found — don't dump raw transcripts

## When to Use

- User says "remember when we discussed X?" or "we talked about Y last week"
- Resuming a thread that isn't captured in memory files
- Finding a decision, code snippet, or error from a past session
- Cross-referencing what was said vs what's in MEMORY.md

## Tips

- Also check `memory_search` first — it indexes session transcripts too
- Combine both: `memory_search` for semantic matching, `search_sessions.py` for keyword/exact matching
- The script searches user AND assistant messages
- JSONL path format: `~/.openclaw/agents/{agent_id}/sessions/{session_uuid}.jsonl`
