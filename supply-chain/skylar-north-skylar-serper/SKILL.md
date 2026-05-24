---
name: serper
description: 使用 Serper.dev API 以编程方式搜索 Google。当您需要执行网络搜索、在线查找信息或研究主题时使用。支持查询参数、结果限制和地理/语言定位。
metadata:
  openclaw:
    requires:
      env:
        - name: SERPER_API_KEY
          description: Serper.dev API key for Google search
          required: true
---

# Serper.dev Google Search

Search Google via Serper.dev API. Clean, structured results without scraping.

## Quick Start

Requires `SERPER_API_KEY` environment variable.

```javascript
serper_search({
  q: "OpenClaw AI agent",
  num: 5,
  gl: "us",
  hl: "en"
})
```

## Parameters

| Param | Required | Default | Description |
|-------|----------|---------|-------------|
| `q` | Yes | — | Search query |
| `num` | No | 5 | Results count (1-100) |
| `gl` | No | — | Country code (us, uk, th) |
| `hl` | No | — | Language code (en, th) |

## Setup

1. Get API key: https://serper.dev
2. Set environment: `export SERPER_API_KEY=your_key`

## Tool Location

`tools/serper_search.js`
