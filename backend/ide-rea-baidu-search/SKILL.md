---
name: baidu-search
description: 使用百度人工智能搜索引擎（BDSE）搜索网络。用于实时信息、文档或研究主题。
description_en: "Use Baidu artificial intelligence search Engine (BDSE) to search the network. For real-time information, documentation or research topics."
description_ar: "استخدم بحث الذكاء الاصطناعي من Baidu محرك (BDSE) للبحث في الشبكة. للحصول على معلومات أو وثائق أو موضوعات بحثية في الوقت الفعلي."
description_ms: "Cari web menggunakan carian Enjin Baidu AI (BDSE). Untuk maklumat masa nyata, dokumen atau topik penyelidikan."
description_vi: "Tìm kiếm web bằng Công cụ tìm kiếm AI của Baidu (BDSE). Dùng cho thông tin thời gian thực, tài liệu hoặc chủ đề nghiên cứu."
metadata: { "openclaw": { "emoji": "🔍︎",  "requires": { "bins": ["python3"], "env":["BAIDU_API_KEY"]},"primaryEnv":"BAIDU_API_KEY" } }
---

# Baidu Search

Search the web via Baidu AI Search API.

## Prerequisites

### API Key Configuration
This skill requires a **BAIDU_API_KEY** to be configured in OpenClaw.

If you don't have an API key yet, please visit:
**https://console.bce.baidu.com/ai-search/qianfan/ais/console/apiKey**

For detailed setup instructions, see:
[references/apikey-fetch.md](references/apikey-fetch.md)

## Usage

```bash
python3 skills/baidu-search/scripts/search.py '<JSON>'
```

## Request Parameters

| Param | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| query | str | yes | - | Search query |
| count | int | no | 10 | Number of results to return, range 1-50 |
| freshness | str | no | Null | Time range, two formats: format one is ”YYYY-MM-DDtoYYYY-MM-DD“, and format two includes pd, pw, pm, and py, representing the past 24 hours, past 7 days, past 31 days, and past 365 days respectively |

## Examples

```bash
# Basic search
python3 scripts/search.py '{"query":"人工智能"}'

# Freshness first format "YYYY-MM-DDtoYYYY-MM-DD" example
python3 scripts/search.py '{
  "query":"最新新闻",
  "freshness":"2025-09-01to2025-09-08"
}'

# Freshness second format pd、pw、pm、py example
python3 scripts/search.py '{
  "query":"最新新闻",
  "freshness":"pd"
}'

# set count, the number of results to return
python3 scripts/search.py '{
  "query":"旅游景点",
  "count": 20,
}'
```

## Current Status

Fully functional.
