---
name: answeroverflow
description: 通过 Answer Overflow 搜索已索引的 Discord 社区讨论。查找仅存在于 Discord 对话中的编程问题解决方案、库相关问题以及社区问答。
description_en: "Search indexed Discord community discussions via Answer Overflow. Find programming solutions, library-related questions, and community Q&A that exist only in Discord conversations."
description_ar: "ابحث في مناقشات مجتمع Discord المفهرسة عبر Answer Overflow. اعثر على حلول مشكلات البرمجة الموجودة فقط في محادثات Discord، والمشكلات المتعلقة بالمكتبات، وأسئلة وأجوبة المجتمع."
description_ms: "Cari perbincangan komuniti Discord yang telah diindeks melalui Answer Overflow. Temui penyelesaian masalah pengaturcaraan, isu berkaitan pustaka dan soal jawab komuniti yang hanya wujud dalam perbualan Discord."
description_vi: "Tìm kiếm các thảo luận cộng đồng Discord đã được lập chỉ mục qua Answer Overflow. Tìm giải pháp cho các vấn đề lập trình, câu hỏi về thư viện và hỏi đáp cộng đồng chỉ tồn tại trong các cuộc trò chuyện trên Discord."
---

# Answer Overflow Skill

Search indexed Discord community discussions via Answer Overflow. Great for finding solutions to coding problems, library issues, and community Q&A.

## What is Answer Overflow?

Answer Overflow indexes public Discord support channels and makes them searchable via Google and direct API access. Perfect for finding answers that only exist in Discord conversations.

## Quick Search

Use web_search to find Answer Overflow results:
```bash
# Search for a topic (Answer Overflow results often appear in Google)
web_search "site:answeroverflow.com prisma connection pooling"
```

## Fetching Thread Content

### Markdown URLs
Add `/m/` prefix or `.md` suffix to get markdown-formatted content:

```
# Standard URL
https://www.answeroverflow.com/m/1234567890123456789

# With .md suffix (alternative)
https://www.answeroverflow.com/m/1234567890123456789.md
```

### Using web_fetch
```bash
# Fetch a thread in markdown format
web_fetch url="https://www.answeroverflow.com/m/<message-id>"
```

### Accept Header
When making requests, the API checks for `Accept: text/markdown` header to return markdown format.

## MCP Server (Reference)

Answer Overflow has an MCP server at `https://www.answeroverflow.com/mcp` with these tools:

| Tool | Description |
|------|-------------|
| `search_answeroverflow` | Search across all indexed Discord communities. Can filter by server or channel ID. |
| `search_servers` | Discover Discord servers indexed on Answer Overflow. Returns server IDs for filtered searching. |
| `get_thread_messages` | Get all messages from a specific thread/discussion. |
| `find_similar_threads` | Find threads similar to a given thread. |

## URL Patterns

| Pattern | Example |
|---------|---------|
| Thread | `https://www.answeroverflow.com/m/<message-id>` |
| Server | `https://www.answeroverflow.com/c/<server-slug>` |
| Channel | `https://www.answeroverflow.com/c/<server-slug>/<channel-slug>` |

## Common Searches

```bash
# Find Discord.js help
web_search "site:answeroverflow.com discord.js slash commands"

# Find Next.js solutions
web_search "site:answeroverflow.com nextjs app router error"

# Find Prisma answers
web_search "site:answeroverflow.com prisma many-to-many"
```

## Tips

- Results are real Discord conversations, so context may be informal
- Threads often have back-and-forth discussion before the solution
- Check the server/channel name to understand the context (e.g., official support vs community)
- Many open source projects index their Discord support channels here

## Links

- **Website:** https://www.answeroverflow.com
- **Docs:** https://docs.answeroverflow.com
- **MCP:** https://www.answeroverflow.com/mcp
- **Discord:** https://discord.answeroverflow.com

---

## 中文说明

# Answer Overflow Skill

通过 Answer Overflow 搜索已索引的 Discord 社区讨论。非常适合查找编程问题解决方案、库相关问题以及社区问答。

## 什么是 Answer Overflow？

Answer Overflow 会索引公开的 Discord 支持频道，并使其可通过 Google 和直接 API 访问进行搜索。非常适合查找那些仅存在于 Discord 对话中的答案。

## 快速搜索

使用 web_search 查找 Answer Overflow 结果：
```bash
# Search for a topic (Answer Overflow results often appear in Google)
web_search "site:answeroverflow.com prisma connection pooling"
```

## 获取主题贴内容

### Markdown URL
添加 `/m/` 前缀或 `.md` 后缀即可获取 markdown 格式的内容：

```
# Standard URL
https://www.answeroverflow.com/m/1234567890123456789

# With .md suffix (alternative)
https://www.answeroverflow.com/m/1234567890123456789.md
```

### 使用 web_fetch
```bash
# Fetch a thread in markdown format
web_fetch url="https://www.answeroverflow.com/m/<message-id>"
```

### Accept 请求头
发起请求时，API 会检查 `Accept: text/markdown` 请求头以返回 markdown 格式。

## MCP 服务器（参考）

Answer Overflow 在 `https://www.answeroverflow.com/mcp` 提供了一个 MCP 服务器，包含以下工具：

| 工具 | 说明 |
|------|-------------|
| `search_answeroverflow` | 在所有已索引的 Discord 社区中搜索。可按服务器或频道 ID 过滤。 |
| `search_servers` | 发现 Answer Overflow 上已索引的 Discord 服务器。返回服务器 ID 用于过滤搜索。 |
| `get_thread_messages` | 获取某个特定主题贴/讨论中的所有消息。 |
| `find_similar_threads` | 查找与给定主题贴相似的主题贴。 |

## URL 模式

| 模式 | 示例 |
|---------|---------|
| 主题贴 | `https://www.answeroverflow.com/m/<message-id>` |
| 服务器 | `https://www.answeroverflow.com/c/<server-slug>` |
| 频道 | `https://www.answeroverflow.com/c/<server-slug>/<channel-slug>` |

## 常见搜索

```bash
# Find Discord.js help
web_search "site:answeroverflow.com discord.js slash commands"

# Find Next.js solutions
web_search "site:answeroverflow.com nextjs app router error"

# Find Prisma answers
web_search "site:answeroverflow.com prisma many-to-many"
```

## 小贴士

- 结果是真实的 Discord 对话，因此上下文可能比较随意
- 主题贴在给出解决方案之前往往会有来回的讨论
- 查看服务器/频道名称以理解上下文（例如官方支持还是社区讨论）
- 许多开源项目会在此索引其 Discord 支持频道

## 链接

- **网站：** https://www.answeroverflow.com
- **文档：** https://docs.answeroverflow.com
- **MCP：** https://www.answeroverflow.com/mcp
- **Discord：** https://discord.answeroverflow.com
