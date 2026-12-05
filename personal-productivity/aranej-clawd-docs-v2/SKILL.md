---
name: clawd-docs-v2
description: 通过本地搜索索引、缓存片段和按需获取进行智能 ClawdBot 文档访问。令牌效率和新鲜度意识。
description_en: "Intelligent ClawdBot document access with local search indexing, cached snippets, and on-demand fetching. Token efficiency and freshness awareness."
description_ar: "الوصول الذكي إلى مستندات ClawdBot من خلال فهرسة البحث المحلي والمقتطفات المخزنة مؤقتًا والجلب عند الطلب. كفاءة الرمز والوعي بالنضارة."
description_ms: "Akses dokumen ClawdBot pintar melalui indeks carian tempatan, coretan cache dan pengambilan atas permintaan. Kecekapan token dan kesedaran kesegaran."
description_vi: "Truy cập tài liệu ClawdBot thông minh qua chỉ mục tìm kiếm cục bộ, đoạn trích được lưu trong bộ nhớ đệm và tìm nạp theo yêu cầu. Hiệu quả token và nhận thức về độ mới."
homepage: https://docs.clawd.bot/
metadata: {"clawdbot":{"emoji":"📚"}}
version: 2.2.0
---

# Clawd-Docs v2.0 - Smart Documentation Access

This skill provides **intelligent access** to ClawdBot documentation with:
- **Local search index** - instant keyword lookup (0 tokens)
- **Cached snippets** - pre-fetched common answers (~300-500 tokens)
- **On-demand fetch** - full page when needed (~8-12k tokens)
- **Freshness tracking** - TTL per page type

---

## Quick Start

### Step 1: Check Golden Snippets First

Before fetching anything, check if a **Golden Snippet** exists:

```bash
ls ~/clawd/data/docs-snippets/
```

**Available snippets (check cache first!):**
| Snippet | Query matches |
|---------|---------------|
| `telegram-setup.md` | "ako nastaviť telegram", "telegram setup" |
| `telegram-allowfrom.md` | "allowFrom", "kto mi môže písať", "access control" |
| `oauth-troubleshoot.md` | "token expired", "oauth error", "credentials" |
| `update-procedure.md` | "ako updatnuť", "update clawdbot" |
| `restart-gateway.md` | "restart", "reštart", "stop/start" |
| `config-basics.md` | "config", "nastavenie", "konfigurácia" |
| `config-providers.md` | "pridať provider", "discord setup", "nový kanál" |
| `memory-search.md` | "memory", "vector search", "pamäť", "embeddings" |

**Read snippet:**
```bash
cat ~/clawd/data/docs-snippets/telegram-setup.md
```

### Step 2: Search Index (if snippet doesn't exist)

Check `~/clawd/data/docs-index.json` for page suggestions.

**Keyword matching:**
- "telegram" → channels/telegram
- "oauth" → concepts/oauth, gateway/troubleshooting
- "update" → install/updating
- "config" → gateway/configuration

### Step 3: Check Full Page Cache

**BEFORE fetching via brightdata**, check if the page is already cached:

```bash
# Convert path: concepts/memory → concepts_memory.md
ls ~/clawd/data/docs-cache/ | grep "concepts_memory"
```

**If exists, read locally (0 tokens!):**
```bash
cat ~/clawd/data/docs-cache/concepts_memory.md
```

### Step 4: Fetch Page (only if NOT in cache)

Use native **web_fetch** tool (part of Clawdbot core - FREE and fast!):

```javascript
web_fetch({ url: "https://docs.clawd.bot/{path}", extractMode: "markdown" })
```

**Example:**
```javascript
web_fetch({ url: "https://docs.clawd.bot/tools/skills", extractMode: "markdown" })
```

**web_fetch advantages:**
| | web_fetch | brightdata |
|---|-----------|------------|
| **Cost** | $0 (free!) | ~$0.003/call |
| **Speed** | ~400ms | 2-5s |
| **Quality** | Markdown ✅ | Markdown ✅ |

---

## Search Index Structure

**Location:** `~/clawd/data/docs-index.json`

```json
{
  "pages": [
    {
      "path": "channels/telegram",
      "ttl_days": 7,
      "keywords": ["telegram", "tg", "bot", "allowfrom"]
    }
  ],
  "synonyms": {
    "telegram": ["tg", "telegrambot"],
    "configuration": ["config", "nastavenie", "settings"]
  }
}
```

**Use synonyms** for fuzzy matching.

---

## TTL Strategy (Freshness)

| Page Category | TTL | Why |
|---------------|-----|-----|
| `install/updating` | 1 day | Always current! |
| `gateway/*` | 7 days | Config changes |
| `channels/*` | 7 days | Provider updates |
| `tools/*` | 7 days | Features added |
| `concepts/*` | 14 days | Rarely changes |
| `reference/*` | 30 days | Stable templates |

**Check snippet expiry:**
```bash
head -10 ~/clawd/data/docs-snippets/telegram-setup.md | grep expires
```

---

## Common Scenarios

### "Ako nastaviť Telegram?"
1. ✅ Read `~/clawd/data/docs-snippets/telegram-setup.md`

### "allowFrom nefunguje"
1. ✅ Read `~/clawd/data/docs-snippets/telegram-allowfrom.md`

### "Token expired / oauth error"
1. ✅ Read `~/clawd/data/docs-snippets/oauth-troubleshoot.md`

### "Ako updatnúť ClawdBot?"
1. ✅ Read `~/clawd/data/docs-snippets/update-procedure.md`

### "Ako pridať nový skill?" (nie je snippet)
1. Search index → tools/skills
2. Fetch: `web_fetch({ url: "https://docs.clawd.bot/tools/skills", extractMode: "markdown" })`

### "Multi-agent routing"
1. Search index → concepts/multi-agent
2. Fetch: `web_fetch({ url: "https://docs.clawd.bot/concepts/multi-agent", extractMode: "markdown" })`

---

## Fallback: Full Index Refresh

If you can't find what you need:

```javascript
web_fetch({ url: "https://docs.clawd.bot/llms.txt", extractMode: "markdown" })
```

Returns **complete list** of all documentation pages.

---

## Token Efficiency Guide

| Method | Tokens | When to use |
|--------|--------|-------------|
| Golden Snippet | ~300-500 | ✅ Always first! |
| Search Index | 0 | Keyword lookup |
| Full Page Fetch | ~8-12k | Last resort |
| Batch Fetch | ~20-30k | Multiple related topics |

**80-90% of queries** should be answered from snippets!

---

## Data Locations

```
~/clawd/data/
├── docs-index.json       # Search index
├── docs-stats.json       # Usage tracking
├── docs-snippets/        # Cached Golden Snippets
│   ├── telegram-setup.md
│   ├── telegram-allowfrom.md
│   ├── oauth-troubleshoot.md
│   ├── update-procedure.md
│   ├── restart-gateway.md
│   └── config-basics.md
└── docs-cache/           # Full page cache (future)
```

---

## Version Info

| Item | Value |
|------|-------|
| **Skill version** | 2.1.0 |
| **Created** | 2026-01-14 |
| **Updated** | 2026-01-26 |
| **Authors** | Claude Code + Clawd (collaborative) |
| **Source** | https://docs.clawd.bot/ |
| **Dependencies** | web_fetch (Clawdbot core tool) |
| **Index pages** | ~50 core pages |
| **Golden snippets** | 7 pre-cached |

---

## Changelog

### v2.2.0 (2026-01-26)
- **Migration to web_fetch** - replaced brightdata MCP with native Clawdbot tool
- Benefits: FREE ($0), faster (~400ms vs 2-5s)
- No external dependencies (mcporter no longer required)
- Collaborative work: Claude Code 🦞 implementation, Clawd 🐾 review

### v2.1.3 (2026-01-25) - ClawdHub
- Documentation fix: check vs refresh clarification

### v2.0.0 (2026-01-14)
- 3-layer architecture: Search Index → Snippets → On-demand Fetch
- Golden Snippets pre-cached for common queries
- TTL-based freshness tracking
- Synonym support for fuzzy matching
- 80-90% token reduction for common queries

### v1.0.0 (2026-01-08)
- Initial release with brightdata fetch only

---

*This skill provides smart documentation access - always cached snippets first, fetch only when necessary.*

---

## 中文说明

# Clawd-Docs v2.0 - 智能文档访问

此技能提供对 ClawdBot 文档的**智能访问**，具有以下特性：
- **本地搜索索引** - 即时关键词查找（0 令牌）
- **缓存片段** - 预取的常见答案（约 300-500 令牌）
- **按需获取** - 需要时获取完整页面（约 8-12k 令牌）
- **新鲜度跟踪** - 按页面类型设置 TTL

---

## 快速开始

### 第 1 步：首先检查黄金片段

在获取任何内容之前，先检查是否存在**黄金片段**：

```bash
ls ~/clawd/data/docs-snippets/
```

**可用片段（先检查缓存！）：**
| 片段 | 匹配查询 |
|---------|---------------|
| `telegram-setup.md` | "ako nastaviť telegram", "telegram setup" |
| `telegram-allowfrom.md` | "allowFrom", "kto mi môže písať", "access control" |
| `oauth-troubleshoot.md` | "token expired", "oauth error", "credentials" |
| `update-procedure.md` | "ako updatnuť", "update clawdbot" |
| `restart-gateway.md` | "restart", "reštart", "stop/start" |
| `config-basics.md` | "config", "nastavenie", "konfigurácia" |
| `config-providers.md` | "pridať provider", "discord setup", "nový kanál" |
| `memory-search.md` | "memory", "vector search", "pamäť", "embeddings" |

**读取片段：**
```bash
cat ~/clawd/data/docs-snippets/telegram-setup.md
```

### 第 2 步：搜索索引（如果片段不存在）

检查 `~/clawd/data/docs-index.json` 以获取页面建议。

**关键词匹配：**
- "telegram" → channels/telegram
- "oauth" → concepts/oauth, gateway/troubleshooting
- "update" → install/updating
- "config" → gateway/configuration

### 第 3 步：检查完整页面缓存

**在通过 brightdata 获取之前**，检查页面是否已缓存：

```bash
# Convert path: concepts/memory → concepts_memory.md
ls ~/clawd/data/docs-cache/ | grep "concepts_memory"
```

**如果存在，则本地读取（0 令牌！）：**
```bash
cat ~/clawd/data/docs-cache/concepts_memory.md
```

### 第 4 步：获取页面（仅当不在缓存中时）

使用原生 **web_fetch** 工具（Clawdbot 核心的一部分 - 免费且快速！）：

```javascript
web_fetch({ url: "https://docs.clawd.bot/{path}", extractMode: "markdown" })
```

**示例：**
```javascript
web_fetch({ url: "https://docs.clawd.bot/tools/skills", extractMode: "markdown" })
```

**web_fetch 的优势：**
| | web_fetch | brightdata |
|---|-----------|------------|
| **成本** | $0（免费！） | ~$0.003/次调用 |
| **速度** | ~400ms | 2-5s |
| **质量** | Markdown ✅ | Markdown ✅ |

---

## 搜索索引结构

**位置：** `~/clawd/data/docs-index.json`

```json
{
  "pages": [
    {
      "path": "channels/telegram",
      "ttl_days": 7,
      "keywords": ["telegram", "tg", "bot", "allowfrom"]
    }
  ],
  "synonyms": {
    "telegram": ["tg", "telegrambot"],
    "configuration": ["config", "nastavenie", "settings"]
  }
}
```

**使用 synonyms** 进行模糊匹配。

---

## TTL 策略（新鲜度）

| 页面类别 | TTL | 原因 |
|---------------|-----|-----|
| `install/updating` | 1 天 | 始终保持最新！ |
| `gateway/*` | 7 天 | 配置变更 |
| `channels/*` | 7 天 | 提供商更新 |
| `tools/*` | 7 天 | 新增功能 |
| `concepts/*` | 14 天 | 很少变化 |
| `reference/*` | 30 天 | 稳定的模板 |

**检查片段过期时间：**
```bash
head -10 ~/clawd/data/docs-snippets/telegram-setup.md | grep expires
```

---

## 常见场景

### "Ako nastaviť Telegram?"
1. ✅ 读取 `~/clawd/data/docs-snippets/telegram-setup.md`

### "allowFrom nefunguje"
1. ✅ 读取 `~/clawd/data/docs-snippets/telegram-allowfrom.md`

### "Token expired / oauth error"
1. ✅ 读取 `~/clawd/data/docs-snippets/oauth-troubleshoot.md`

### "Ako updatnúť ClawdBot?"
1. ✅ 读取 `~/clawd/data/docs-snippets/update-procedure.md`

### "Ako pridať nový skill?" (nie je snippet)
1. 搜索索引 → tools/skills
2. 获取：`web_fetch({ url: "https://docs.clawd.bot/tools/skills", extractMode: "markdown" })`

### "Multi-agent routing"
1. 搜索索引 → concepts/multi-agent
2. 获取：`web_fetch({ url: "https://docs.clawd.bot/concepts/multi-agent", extractMode: "markdown" })`

---

## 回退方案：完整索引刷新

如果找不到所需内容：

```javascript
web_fetch({ url: "https://docs.clawd.bot/llms.txt", extractMode: "markdown" })
```

返回所有文档页面的**完整列表**。

---

## 令牌效率指南

| 方法 | 令牌 | 何时使用 |
|--------|--------|-------------|
| 黄金片段 | ~300-500 | ✅ 始终优先！ |
| 搜索索引 | 0 | 关键词查找 |
| 完整页面获取 | ~8-12k | 最后手段 |
| 批量获取 | ~20-30k | 多个相关主题 |

**80-90% 的查询**应该从片段中得到解答！

---

## 数据位置

```
~/clawd/data/
├── docs-index.json       # Search index
├── docs-stats.json       # Usage tracking
├── docs-snippets/        # Cached Golden Snippets
│   ├── telegram-setup.md
│   ├── telegram-allowfrom.md
│   ├── oauth-troubleshoot.md
│   ├── update-procedure.md
│   ├── restart-gateway.md
│   └── config-basics.md
└── docs-cache/           # Full page cache (future)
```

---

## 版本信息

| 项目 | 值 |
|------|-------|
| **技能版本** | 2.1.0 |
| **创建时间** | 2026-01-14 |
| **更新时间** | 2026-01-26 |
| **作者** | Claude Code + Clawd（协作） |
| **来源** | https://docs.clawd.bot/ |
| **依赖** | web_fetch（Clawdbot 核心工具） |
| **索引页面** | ~50 个核心页面 |
| **黄金片段** | 7 个预缓存 |

---

## 更新日志

### v2.2.0 (2026-01-26)
- **迁移至 web_fetch** - 用原生 Clawdbot 工具替换 brightdata MCP
- 优势：免费（$0），更快（~400ms 对比 2-5s）
- 无外部依赖（不再需要 mcporter）
- 协作工作：Claude Code 🦞 实现，Clawd 🐾 审查

### v2.1.3 (2026-01-25) - ClawdHub
- 文档修复：检查与刷新的澄清

### v2.0.0 (2026-01-14)
- 三层架构：搜索索引 → 片段 → 按需获取
- 为常见查询预缓存黄金片段
- 基于 TTL 的新鲜度跟踪
- 支持同义词进行模糊匹配
- 常见查询令牌减少 80-90%

### v1.0.0 (2026-01-08)
- 初始版本，仅支持 brightdata 获取

---

*此技能提供智能文档访问 - 始终优先使用缓存片段，仅在必要时才获取。*
