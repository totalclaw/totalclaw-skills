---
name: nano-web-search
description: |
  通过 NanoGPT API 与多个提供商（linkup、tavily、exa、kagi、perplexity、valyu、brave）进行人工智能驱动的网络搜索。支持 searchResults、sourcedAnswer 和结构化输出格式。
description_en: "AI-powered web search across multiple providers (linkup, tavily, exa, kagi, perplexity, valyu, brave) via NanoGPT API. Supports searchResults, sourcedAnswer, and structured output formats."
description_ar: "بحث ويب مدعوم بالذكاء الاصطناعي عبر NanoGPT API مع عدة مزودين (linkup، tavily، exa، kagi، perplexity، valyu، brave). يدعم searchResults وsourcedAnswer وتنسيقات الإخراج المنظمة."
description_ms: "Carian web dipacu AI merentas berbilang penyedia (linkup, tavily, exa, kagi, perplexity, valyu, brave) melalui NanoGPT API. Menyokong searchResults, sourcedAnswer dan format output berstruktur."
description_vi: "Tìm kiếm web do AI điều khiển với nhiều nhà cung cấp (linkup, tavily, exa, kagi, perplexity, valyu, brave) thông qua NanoGPT API. Hỗ trợ searchResults, sourcedAnswer và định dạng đầu ra có cấu trúc."
homepage: https://nano-gpt.com
metadata: {"clawdbot":{"requires":{"bins":["python3","curl"],"packages":["requests"],"env":["NANOGPT_API_KEY"]},"primaryEnv":"NANOGPT_API_KEY"}}
---

# NanoGPT Web Search

AI-powered web search via NanoGPT API with multiple providers.

## Requirements

- `python3` - For payload building and output formatting
- `curl` - For HTTP requests
- `requests` Python package - For Python API usage

## Setup

Install the requests package:

```bash
pip install requests
```

Set your NanoGPT API key as an environment variable:

```bash
export NANOGPT_API_KEY="sk-nano-your-key-here"
```

Get your API key from [nano-gpt.com](https://nano-gpt.com).

## Usage

```bash
# Basic search
./search.sh "your query"

# With specific provider
./search.sh "AI trends 2025" --provider tavily

# Deep search
./search.sh "quantum computing" --depth deep

# Search with date filter
./search.sh "climate news" --from-date 2025-01-01 --to-date 2025-02-18

# Sourced answer (synthesized response with citations)
./search.sh "what is RAG" --output-type sourcedAnswer

# JSON output (for scripting)
./search.sh "python tutorials" --json
```

## Providers

- `linkup` (default) - $0.006 standard, $0.06 deep
- `tavily` - $0.008 standard, $0.016 deep
- `exa` - $0.005 base + per-page
- `kagi` - $0.002 web/news, $0.025 search
- `perplexity` - $0.005 flat
- `valyu` - ~$0.0015/result
- `brave` - $0.005 flat

## Options

- `--provider` - Search provider (default: linkup)
- `--depth` - Search depth: standard or deep
- `--output-type` - Output format: searchResults, sourcedAnswer, structured
- `--from-date` - Start date filter (YYYY-MM-DD)
- `--to-date` - End date filter (YYYY-MM-DD)
- `--include-domains` - Comma-separated domains to include
- `--exclude-domains` - Comma-separated domains to exclude
- `--max-results` - Max results (provider-specific)
- `--json` - Output raw JSON

## Python API

```python
from search import NanoWebSearch

# Pass API key explicitly (recommended)
search = NanoWebSearch(api_key="sk-nano-your-key")

# Or use NANOGPT_API_KEY environment variable
search = NanoWebSearch()

results = search.search("AI trends", provider="tavily", depth="deep")
for r in results['data']:
    print(f"{r['title']}: {r['url']}")
```
