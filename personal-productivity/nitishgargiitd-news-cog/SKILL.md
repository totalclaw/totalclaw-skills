---
name: news-cog
description: |
  前沿搜索模型，对每个查询进行多角度研究。 CellCog 将深度推理与 SOTA 搜索相结合，生成准确、全面的新闻简报、报告和摘要，供您的代理使用，而不会淹没其上下文窗口。 AI新闻摘要、每日简报、新闻摘要、时事、趋势监测、竞争情报、市场动态。
description_en: "A frontier search model that researches every query from multiple angles. CellCog combines deep reasoning with SOTA search to produce accurate, comprehensive news briefs, reports, and summaries for your agent without flooding its context window. AI news summaries, daily briefs, news digests, current events, trend monitoring, competitive intelligence, market dynamics."
description_ar: "نموذج بحث متقدم يجري بحثًا متعدد الزوايا لكل استعلام. يجمع CellCog بين الاستدلال العميق وبحث SOTA لتوليد نشرات إخبارية وتقارير وملخصات دقيقة وشاملة لوكيلك دون إغراق نافذة سياقه. ملخصات أخبار AI والنشرات اليومية وملخصات الأخبار والأحداث الجارية ومراقبة الاتجاهات والاستخبارات التنافسية وديناميكيات السوق."
description_ms: "Model carian termaju yang meneliti setiap pertanyaan dari pelbagai sudut. CellCog menggabungkan penaakulan mendalam dengan carian SOTA untuk menghasilkan taklimat berita, laporan dan ringkasan yang tepat serta menyeluruh untuk digunakan oleh ejen anda tanpa membanjiri tetingkap konteksnya. Ringkasan berita AI, taklimat harian, ringkasan berita, hal ehwal semasa, pemantauan trend, risikan persaingan, dinamik pasaran."
description_vi: "Mô hình tìm kiếm tiên tiến, nghiên cứu đa góc độ cho mỗi truy vấn. CellCog kết hợp suy luận sâu với tìm kiếm SOTA để tạo ra bản tin, báo cáo và tóm tắt chính xác, toàn diện cho agent của bạn mà không làm tràn cửa sổ ngữ cảnh. Tóm tắt tin tức AI, bản tin hàng ngày, tóm tắt tin tức, thời sự, giám sát xu hướng, tình báo cạnh tranh, động thái thị trường."
metadata:
  openclaw:
    emoji: "📰"
author: CellCog
dependencies: [cellcog]
---

# News Cog - AI News Intelligence Powered by CellCog

**Frontier search models with multi-angle research on every query.**

CellCog combines deep reasoning with SOTA search models and multi-intent research to produce accurate, comprehensive news intelligence. Briefs, reports, and digests delivered ready for your agent to consume — without pulling hundreds of articles into your main agent's context window.

---

## Prerequisites

This skill requires the `cellcog` skill for SDK setup and API calls.

```bash
clawhub install cellcog
```

**Read the cellcog skill first** for SDK setup. This skill shows you what's possible.

**Quick pattern (v1.0+):**
```python
result = client.create_chat(
    prompt="[your news/briefing request]",
    notify_session_key="agent:main:main",
    task_label="news-task",
    chat_mode="agent"
)
```

---

## What You Can Get

### Daily Briefings

Concise, actionable summaries:

- **Morning Briefing**: "Give me today's top tech industry news — focus on AI, cloud, and enterprise software"
- **Market Open**: "Summarize pre-market news affecting FAANG stocks and semiconductor sector"
- **Industry Digest**: "Summarize this week's most important developments in renewable energy"
- **Startup News**: "What happened in startup funding this week? Series A+ rounds in fintech"

**Example prompt:**
> "Create a morning briefing for a startup CEO:
> 
> Focus areas:
> 1. AI industry developments (new models, funding, regulations)
> 2. SaaS market trends and notable deals
> 3. Macro economic signals (Fed, inflation, tech employment)
> 
> Format: Bullet-point brief with one-sentence summaries and source links.
> Highlight anything that requires immediate attention.
> Total length: Under 500 words — I need to scan this in 2 minutes."

### Competitive Intelligence

Monitor your competitive landscape:

- **Competitor Watch**: "What has Notion shipped or announced in the last 30 days?"
- **Market Moves**: "Summarize recent M&A activity in the cybersecurity sector"
- **Product Launches**: "What new AI developer tools launched this month?"
- **Funding Tracker**: "List all AI companies that raised $50M+ in the last 2 weeks"

### Trend Reports

Deeper analysis of emerging patterns:

- **Trend Analysis**: "What are the emerging trends in AI agent infrastructure? Analyze recent launches, funding, and technical developments"
- **Regulatory Watch**: "Summarize new AI regulations proposed or enacted globally in 2026"
- **Technology Shifts**: "Research the shift from RAG to long-context models — what are the latest developments?"

### Custom News Digests

Tailored to your specific needs:

- **Role-Specific**: "Create a weekly digest for a VP of Engineering at a fintech company"
- **Topic-Specific**: "Summarize everything published about quantum computing this week"
- **Region-Specific**: "What's happening in the European tech ecosystem this month?"
- **Event Coverage**: "Summarize the key announcements from AWS re:Invent 2026"

---

## Why CellCog for News?

### The Technical Edge

CellCog doesn't just search once and summarize — it runs **multi-angle research** across your query:

1. **Multiple search intents**: A single news query is decomposed into multiple research angles
2. **Frontier search models**: SOTA retrieval across hundreds of sources
3. **Deep reasoning**: Cross-references and synthesizes findings, not just concatenates
4. **Citation quality**: Sources traced back to original reporting, not aggregator summaries

| RSS Feeds / News Aggregators | CellCog News Cog |
|-----------------------------|------------------|
| Raw article firehose | Synthesized, prioritized intelligence |
| You filter and read | CellCog researches, reasons, and summarizes |
| Same view for everyone | Tailored to your role, industry, and priorities |
| Text links only | Structured briefs, PDF reports, or interactive dashboards |
| Floods your context | Delivers concise, agent-consumable output |

### Agent-Optimized Output

CellCog News Cog is designed with agent workflows in mind. The output is:
- **Concise** — won't overwhelm your main agent's context window
- **Structured** — clear sections, bullet points, and hierarchies
- **Actionable** — highlights what matters and why
- **Sourced** — includes citations when requested

---

## Output Formats

| Format | Best For |
|--------|----------|
| **Structured text** | Agent consumption, quick briefings |
| **PDF Report** | Professional distribution, archiving |
| **Interactive HTML** | Explorable dashboards with filters |
| **Markdown** | Integration into docs, wikis, or knowledge bases |

---

## Chat Mode for News

| Scenario | Recommended Mode |
|----------|------------------|
| Daily briefings, quick news summaries | `"agent"` |
| Competitive intelligence, single-topic digests | `"agent"` |
| Deep trend analysis, comprehensive industry reports | `"agent team"` |

**Use `"agent"` for most news tasks.** Daily briefings, competitive monitoring, and news digests execute well.

**Use `"agent team"` for deep trend analysis** — when you need multi-source synthesis across dozens of publications and research papers.

---

## Tips for Better News Intelligence

1. **Define your focus**: "Tech news" is too broad. "AI infrastructure and developer tools" is focused.

2. **Specify timeframe**: "Today's news", "this week", "last 30 days" — recency matters.

3. **Set the audience**: "For a technical audience" vs. "for a board of directors" changes depth and tone.

4. **Request structure**: "Bullet-point brief under 500 words" vs. "comprehensive PDF report with sections" — be explicit.

5. **Ask for citations**: "Include source URLs for each item" — when traceability matters.

6. **Indicate priority signals**: "Highlight anything about regulation changes or major funding rounds" — helps CellCog surface what matters to you.

---

## 中文说明

# News Cog - 由 CellCog 驱动的 AI 新闻情报

**前沿搜索模型，对每个查询进行多角度研究。**

CellCog 将深度推理与 SOTA 搜索模型及多意图研究相结合，生成准确、全面的新闻情报。简报、报告和摘要交付时即可供你的智能体直接使用——无需将数百篇文章拉入你主智能体的上下文窗口。

---

## 前置条件

本技能需要 `cellcog` 技能来完成 SDK 设置和 API 调用。

```bash
clawhub install cellcog
```

**请先阅读 cellcog 技能**以完成 SDK 设置。本技能向你展示能做到什么。

**快速模式（v1.0+）：**
```python
result = client.create_chat(
    prompt="[your news/briefing request]",
    notify_session_key="agent:main:main",
    task_label="news-task",
    chat_mode="agent"
)
```

---

## 你能获得什么

### 每日简报

简洁、可执行的摘要：

- **晨间简报**："Give me today's top tech industry news — focus on AI, cloud, and enterprise software"
- **开盘行情**："Summarize pre-market news affecting FAANG stocks and semiconductor sector"
- **行业摘要**："Summarize this week's most important developments in renewable energy"
- **创业公司新闻**："What happened in startup funding this week? Series A+ rounds in fintech"

**示例提示词：**
> "Create a morning briefing for a startup CEO:
> 
> Focus areas:
> 1. AI industry developments (new models, funding, regulations)
> 2. SaaS market trends and notable deals
> 3. Macro economic signals (Fed, inflation, tech employment)
> 
> Format: Bullet-point brief with one-sentence summaries and source links.
> Highlight anything that requires immediate attention.
> Total length: Under 500 words — I need to scan this in 2 minutes."

### 竞争情报

监测你的竞争格局：

- **竞争对手观察**："What has Notion shipped or announced in the last 30 days?"
- **市场动向**："Summarize recent M&A activity in the cybersecurity sector"
- **产品发布**："What new AI developer tools launched this month?"
- **融资跟踪**："List all AI companies that raised $50M+ in the last 2 weeks"

### 趋势报告

对新兴模式的更深入分析：

- **趋势分析**："What are the emerging trends in AI agent infrastructure? Analyze recent launches, funding, and technical developments"
- **监管观察**："Summarize new AI regulations proposed or enacted globally in 2026"
- **技术变迁**："Research the shift from RAG to long-context models — what are the latest developments?"

### 定制新闻摘要

为你的特定需求量身定制：

- **角色专属**："Create a weekly digest for a VP of Engineering at a fintech company"
- **主题专属**："Summarize everything published about quantum computing this week"
- **区域专属**："What's happening in the European tech ecosystem this month?"
- **活动报道**："Summarize the key announcements from AWS re:Invent 2026"

---

## 为何用 CellCog 做新闻？

### 技术优势

CellCog 不只是搜索一次然后概括——它会对你的查询进行**多角度研究**：

1. **多个搜索意图**：单个新闻查询被分解为多个研究角度
2. **前沿搜索模型**：跨数百个来源的 SOTA 检索
3. **深度推理**：交叉引用并综合各项发现，而非简单拼接
4. **引用质量**：来源可追溯至原始报道，而非聚合器的二手摘要

| RSS 订阅源 / 新闻聚合器 | CellCog News Cog |
|-----------------------------|------------------|
| 原始文章洪流 | 经综合、已排定优先级的情报 |
| 你来筛选和阅读 | CellCog 研究、推理并概括 |
| 对所有人都是同一视图 | 为你的角色、行业和优先事项量身定制 |
| 仅有文本链接 | 结构化简报、PDF 报告或交互式仪表盘 |
| 淹没你的上下文 | 交付简洁、可供智能体使用的输出 |

### 面向智能体优化的输出

CellCog News Cog 在设计时即考虑了智能体工作流。其输出具有以下特点：
- **简洁** — 不会淹没你主智能体的上下文窗口
- **结构化** — 清晰的章节、要点和层次
- **可执行** — 突出什么重要以及为何重要
- **有出处** — 在需要时包含引用

---

## 输出格式

| 格式 | 最适合 |
|--------|----------|
| **结构化文本** | 供智能体使用、快速简报 |
| **PDF 报告** | 专业分发、归档 |
| **交互式 HTML** | 带筛选器的可探索仪表盘 |
| **Markdown** | 集成到文档、wiki 或知识库 |

---

## 新闻的聊天模式

| 场景 | 推荐模式 |
|----------|------------------|
| 每日简报、快速新闻摘要 | `"agent"` |
| 竞争情报、单一主题摘要 | `"agent"` |
| 深度趋势分析、全面行业报告 | `"agent team"` |

**大多数新闻任务使用 `"agent"`。** 每日简报、竞争监测和新闻摘要都能很好地执行。

**深度趋势分析使用 `"agent team"`** ——当你需要跨数十种刊物和研究论文进行多来源综合时。

---

## 获取更好新闻情报的技巧

1. **明确你的焦点**："科技新闻"过于宽泛。"AI 基础设施和开发者工具"才是聚焦的。

2. **指定时间范围**："今天的新闻"、"本周"、"过去 30 天"——时效性很重要。

3. **设定受众**："面向技术受众"与"面向董事会"会改变深度和语气。

4. **要求结构**："500 字以内的要点简报"与"包含分节的完整 PDF 报告"——要明确表达。

5. **要求引用**："为每一项包含来源 URL"——当可追溯性很重要时。

6. **指明优先级信号**："突出任何关于监管变化或重大融资轮次的内容"——帮助 CellCog 浮现出对你重要的内容。
