---
name: perplexity
description: 通过 Perplexity API 进行深度搜索。三种模式：搜索（快速事实）、推理（复杂分析）、研究（深入报告）。返回带有引文的基于 AI 的答案。
description_en: "Deep search via Perplexity API. Three modes: Search (quick facts), Reasoning (complex analysis), Research (in-depth reporting). Returns AI-based answers with citations."
description_ar: "بحث عميق عبر الحيرة API. ثلاثة أوضاع: البحث (الحقائق السريعة)، والتفكير (التحليل المعقد)، والبحث (التقارير المتعمقة). إرجاع الإجابات المستندة إلى الذكاء الاصطناعي مع الاستشهادات."
description_ms: "Carian mendalam melalui Perplexity API. Tiga mod: Carian (fakta pantas), Penaakulan (analisis kompleks), Penyelidikan (laporan mendalam). Memulangkan jawapan berasaskan AI dengan petikan."
description_vi: "Tìm kiếm chuyên sâu qua Perplexity API. Ba chế độ: Search (sự thật nhanh), Reasoning (phân tích phức tạp), Research (báo cáo chuyên sâu). Trả về câu trả lời dựa trên AI kèm trích dẫn."
homepage: https://docs.perplexity.ai
metadata: {"clawdbot":{"emoji":"🔮","requires":{"bins":["curl","jq"]},"primaryEnv":"PERPLEXITY_API_KEY"}}
---

# Perplexity Deep Search

AI-powered web search with three modes for different depth levels.

## Quick Start

```bash
# Quick search (sonar) - facts, summaries, current events
{baseDir}/scripts/search.sh "latest AI news"

# Reasoning (sonar-reasoning-pro) - complex analysis, multi-step
{baseDir}/scripts/search.sh --mode reason "compare React vs Vue for enterprise apps"

# Deep Research (sonar-deep-research) - full reports, exhaustive analysis
{baseDir}/scripts/search.sh --mode research "market analysis of AI in healthcare 2025"
```

## Modes

| Mode | Model | Best For | Cost |
|------|-------|----------|------|
| `search` (default) | `sonar-pro` | Quick facts, summaries, current events | Low |
| `reason` | `sonar-reasoning-pro` | Complex analysis, comparisons, problem-solving | Medium |
| `research` | `sonar-deep-research` | In-depth reports, market analysis, literature reviews | High |

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--mode` | `search`, `reason`, `research` | `search` |
| `--recency` | `hour`, `day`, `week`, `month` | — |
| `--domains` | Comma-separated domain filter | — |
| `--lang` | Language code (`pt`, `en`, `es`, etc.) | — |
| `--json` | Raw JSON output | off |

## Examples

```bash
# Search with recency filter
{baseDir}/scripts/search.sh --recency week "OpenAI latest announcements"

# Search restricted to specific domains
{baseDir}/scripts/search.sh --domains "arxiv.org,nature.com" "transformer architecture advances"

# Search in Portuguese
{baseDir}/scripts/search.sh --lang pt "inteligência artificial no Brasil"

# Deep research with JSON output
{baseDir}/scripts/search.sh --mode research --json "enterprise AI adoption trends"
```

## API Key

Set `PERPLEXITY_API_KEY` env var, or store it in a file:
```bash
mkdir -p ~/.config/perplexity
echo "your_key_here" > ~/.config/perplexity/api_key
chmod 600 ~/.config/perplexity/api_key
```

The script checks the env var first, then falls back to the file.

## Pricing Reference

- **Search (sonar-pro):** ~$0.01/query
- **Reasoning (sonar-reasoning-pro):** ~$0.02/query
- **Deep Research (sonar-deep-research):** ~$0.40/query (uses many searches + reasoning)

Use `search` for everyday queries. Reserve `research` for when you truly need exhaustive analysis.

---

## 中文说明

# Perplexity Deep Search

AI 驱动的网络搜索，提供三种不同深度级别的模式。

## 快速开始

```bash
# Quick search (sonar) - facts, summaries, current events
{baseDir}/scripts/search.sh "latest AI news"

# Reasoning (sonar-reasoning-pro) - complex analysis, multi-step
{baseDir}/scripts/search.sh --mode reason "compare React vs Vue for enterprise apps"

# Deep Research (sonar-deep-research) - full reports, exhaustive analysis
{baseDir}/scripts/search.sh --mode research "market analysis of AI in healthcare 2025"
```

## 模式

| 模式 | 模型 | 最适用于 | 成本 |
|------|-------|----------|------|
| `search`（默认） | `sonar-pro` | 快速事实、摘要、时事 | 低 |
| `reason` | `sonar-reasoning-pro` | 复杂分析、对比、问题求解 | 中 |
| `research` | `sonar-deep-research` | 深入报告、市场分析、文献综述 | 高 |

## 选项

| 标志 | 描述 | 默认值 |
|------|-------------|---------|
| `--mode` | `search`、`reason`、`research` | `search` |
| `--recency` | `hour`、`day`、`week`、`month` | — |
| `--domains` | 以逗号分隔的域名过滤器 | — |
| `--lang` | 语言代码（`pt`、`en`、`es` 等） | — |
| `--json` | 原始 JSON 输出 | 关闭 |

## 示例

```bash
# Search with recency filter
{baseDir}/scripts/search.sh --recency week "OpenAI latest announcements"

# Search restricted to specific domains
{baseDir}/scripts/search.sh --domains "arxiv.org,nature.com" "transformer architecture advances"

# Search in Portuguese
{baseDir}/scripts/search.sh --lang pt "inteligência artificial no Brasil"

# Deep research with JSON output
{baseDir}/scripts/search.sh --mode research --json "enterprise AI adoption trends"
```

## API 密钥

设置 `PERPLEXITY_API_KEY` 环境变量，或将其存储在文件中：
```bash
mkdir -p ~/.config/perplexity
echo "your_key_here" > ~/.config/perplexity/api_key
chmod 600 ~/.config/perplexity/api_key
```

脚本会先检查环境变量，然后回退到文件。

## 定价参考

- **Search (sonar-pro)：** 约 $0.01/次查询
- **Reasoning (sonar-reasoning-pro)：** 约 $0.02/次查询
- **Deep Research (sonar-deep-research)：** 约 $0.40/次查询（使用大量搜索 + 推理）

日常查询请使用 `search`。仅在你确实需要详尽分析时才保留使用 `research`。
