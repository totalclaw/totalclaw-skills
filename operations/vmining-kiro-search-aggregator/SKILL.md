---
name: kiro-search-aggregator
description: OpenClaw 上 Kiro 的多源搜索技能。对 Google、Google Scholar、YouTube 和 X 的结果进行汇总和排名，然后输出简洁的摘要。
description_en: "Multi-source search for Kiro on OpenClaw Skill. Aggregates and ranks results from Google, Google Scholar, YouTube, and X and outputs concise summaries."
description_ar: "بحث متعدد المصادر عن Kiro على OpenClaw مهارة. يقوم بتجميع وتصنيف النتائج من Google وGoogle Scholar وYouTube وX وإخراج ملخصات موجزة."
description_ms: "Pencarian berbilang sumber Kiro pada OpenClaw. Mengagregat dan menyusun hasil daripada Google, Google Scholar, YouTube dan X, kemudian mengeluarkan ringkasan padat."
description_vi: "Tìm kiếm đa nguồn Kỹ năng trên Kiro của OpenClaw. Tổng hợp và xếp hạng kết quả từ Google, Google Scholar, YouTube và X, sau đó xuất ra bản tóm tắt ngắn gọn."
homepage: https://openclaw.ai
metadata:
  {
    "openclaw":
      {
        "emoji": "🔎",
        "primaryEnv": "SERPER_API_KEY",
        "requires":
          {
            "bins": ["python3"],
            "env": ["SERPER_API_KEY", "SERPAPI_API_KEY", "X_BEARER_TOKEN"],
          },
      },
  }
---

# Kiro Search Aggregator

Plugin producer: `kiroai.io`

Aggregate search results across multiple providers and return one ranked list with a short summary.

## Supported Sources

- `google` (Serper API)
- `scholar` (SerpAPI, `google_scholar` engine)
- `youtube` (Serper videos API)
- `x` (X recent search API)

## API keys

Optional, per source:

- `SERPER_API_KEY` for `google`, `youtube`
- `SERPAPI_API_KEY` for `scholar`
- `X_BEARER_TOKEN` for `x`

## Quick start

```bash
python3 skills/kiro-search-aggregator/scripts/search_aggregator.py \
  --query "AI agents workflow" \
  --sources "google,scholar,youtube,x" \
  --per-source 5
```

## Output

Default folder: `outputs/search-aggregator/`

- `latest.json`: full machine-readable result
- `latest.md`: readable summary + top results

---

## 中文说明

# Kiro 搜索聚合器（Kiro Search Aggregator）

插件提供方：`kiroai.io`

跨多个提供方聚合搜索结果，返回一份排序后的列表及一段简短摘要。

## 支持的来源

- `google`（Serper API）
- `scholar`（SerpAPI，`google_scholar` 引擎）
- `youtube`（Serper videos API）
- `x`（X recent search API）

## API 密钥

可选，按来源配置：

- `SERPER_API_KEY` 用于 `google`、`youtube`
- `SERPAPI_API_KEY` 用于 `scholar`
- `X_BEARER_TOKEN` 用于 `x`

## 快速开始

```bash
python3 skills/kiro-search-aggregator/scripts/search_aggregator.py \
  --query "AI agents workflow" \
  --sources "google,scholar,youtube,x" \
  --per-source 5
```

## 输出

默认文件夹：`outputs/search-aggregator/`

- `latest.json`：完整的机器可读结果
- `latest.md`：可读摘要 + 顶部结果
