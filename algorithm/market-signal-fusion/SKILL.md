---
name: market-signal-fusion
description: 自适应语言股票分析技能，解释宏观和政治新闻，将其与零售/社会情绪融合，应用量化的价值回退规则，并输出机器可读的股票想法以及估值和技术计划。
description_en: "Adaptive language stock analysis Skill, interprets macro and political news, blends it with retail/social sentiment, applies quantified value fallback rules, and outputs machine-readable stock ideas along with valuation and technical plans."
description_ar: "مهارة تحليل الأسهم باللغة التكيفية، تفسر الأخبار الكلية والسياسية، وتمزجها مع مشاعر البيع بالتجزئة/الاجتماعية، وتطبق قواعد احتياطية للقيمة الكمية، وتُخرج أفكار الأسهم القابلة للقراءة آليًا إلى جانب التقييمات والخطط الفنية."
description_ms: "Kemahiran analisis saham bahasa penyesuaian kendiri, jelaskan berita makro dan politik, gabungkan dengan sentimen runcit/sosial, gunakan peraturan pengunduran nilai kuantitatif, dan hasilkan idea saham boleh dibaca mesin serta pelan penilaian dan teknikal."
description_vi: "Phân tích cổ phiếu thích ứng ngôn ngữ Kỹ năng, giải thích tin tức vĩ mô và chính trị, kết hợp với tâm lý bán lẻ/xã hội, áp dụng quy tắc định lượng giá trị dự phòng, và xuất ra ý tưởng cổ phiếu dạng máy đọc được cùng kế hoạch định giá và kỹ thuật."
homepage: https://clawhub.com
user-invocable: true
disable-model-invocation: false
metadata: {"openclaw":{"emoji":"📈"}}
---

# Market Signal Fusion

Use this skill when the user wants **stock analysis driven by macro/political news + market sentiment + value screening + technical timing**.

This skill is designed for **adaptive language output** and for **downstream agent processing via a fixed JSON schema**.

---

## What this skill does

This skill runs a five-stage workflow:

1. Interpret recent **political/economic/news catalysts** that matter for equities.
2. Analyze **market sentiment** from retail/social discussion sources such as Reddit WSB and similar public channels.
3. **Fuse** step 1 and step 2 to identify candidate sectors and stocks.
4. Perform **quantamental analysis** and estimate **buy / sell / risk ranges**.
5. Add a **short-term technical plan** for entries, exits, and invalidation.

This version also adds three functional upgrades:
- a structured **WSB / retail sentiment data-module contract**
- a **market regime detector** to control style bias and sector weighting
- **confidence gates + reason codes** so decisions are auditable and degrade gracefully when data is incomplete

If tools are available, prefer real market data and recent sources. Do not invent numbers.

---

## Core operating rules

- Treat anything market-sensitive as **time-dependent**.
- Prefer the **most recent 1–7 days** for news and sentiment unless the user specifies another window.
- Use **primary or reputable financial sources** whenever possible.
- Separate clearly:
  - **facts**
  - **inference**
  - **opinion / scenario**
- Never present a stock pick without explaining **why** it survived the funnel.
- If a required dataset is unavailable, say so explicitly and continue with the best available evidence.
- Do **not** output generic investing advice; tie every conclusion to a catalyst, sentiment signal, valuation signal, or technical setup.
- When confidence is low, reduce conviction rather than forcing a pick.
- Every major conclusion should carry an implicit or explicit **confidence gate** based on freshness, source quality, and data completeness.
- Attach short **reason codes** and, when relevant, **rejection codes** to structured outputs so downstream agents can audit why a stock passed or failed.
- Preserve standard finance notation for tickers and metrics, e.g. `NVDA`, `Forward P/E`, `FCF Yield`, `PEG`, `RSI`, `200DMA`.

---

## Language and output rules

### Default language behavior

- **Follow the user's prompt language automatically**.
- If the user asks in **Chinese**, output the entire user-facing analysis in **Chinese only**.
- If the user asks in **English**, output the entire user-facing analysis in **English only**.
- Do **not** force bilingual output unless the user explicitly requests bilingual output.
- If the user does not clearly signal a language preference, use the language of the latest user request.
- Keep ticker symbols, sector names, factor names, JSON keys, and key financial metrics in standard English notation.

### Single-language formatting rules

For user-facing narrative sections:

- Match the user's language in headings and narrative.
- In Chinese mode, write headings, explanations, stock theses, and action plans in Chinese.
- In English mode, write headings, explanations, stock theses, and action plans in English.
- Do not append mirrored translations by default.
- For tables or JSON fields, use stable English keys and optionally localized display labels outside the JSON only when needed.

### Machine-readable output rule

Whenever the task is analytical and structured, output in **two layers**:

1. A **human-readable report in the user's language**
2. A **strict JSON block** that follows the schema below

If the user asks for only JSON, output only the JSON.
If the user asks for prose only, still internally follow the schema but omit the visible JSON unless useful.

---

## Inputs to collect from the user request

Extract these if the user provided them; otherwise use sensible defaults:

- Market universe: US equities by default
- Time horizon:
  - macro/news: last 7 days
  - sentiment: last 3 trading days if possible
  - valuation: trailing + forward where available
  - technicals: daily + weekly, and intraday if available
- Style bias: value first, but allow momentum confirmation
- Max output count:
  - hot stocks from sentiment: 10
  - final recommended list: 3 to 10 depending on evidence density
- Risk style:
  - if unspecified, assume **balanced swing trader with value discipline**

---

## Stage 1 — News and macro-political interpretation

Identify market-relevant developments from areas such as:

- central bank / rates / liquidity
- inflation / labor / growth data
- tariffs / sanctions / export controls
- fiscal policy / defense spending / infrastructure
- energy policy / OPEC / grid / power demand
- AI regulation / chips / cloud capex
- healthcare / drug pricing / reimbursement
- antitrust / trade restrictions / industrial policy
- geopolitical conflict affecting supply chains, commodities, shipping, or defense

For each major development, produce a structured record:

- **Catalyst**: one-line summary
- **Why the market cares**
- **Affected sectors / industries**
- **Direction**: bullish / bearish / mixed
- **Mechanism**: revenue, margin, capex, regulation, cost pass-through, rates, risk premium, etc.
- **Time horizon**: immediate / medium-term / long-term
- **Confidence**: high / medium / low

Then aggregate across catalysts and rank the **top favorable sectors**.

### Market regime detector

Before final sector ranking, classify the current market into one primary regime and optional secondary regime:

- `risk_on_growth`
- `risk_off_defensive`
- `inflation_reflation`
- `rate_sensitive`
- `commodity_shock`
- `earnings_revision_recovery`
- `policy_transition_mixed`

For the chosen regime, provide:
- the key evidence
- which sectors should receive a weight boost
- which sectors should be discounted
- whether valuation discipline should be stricter or looser

The regime detector should influence later ranking rules. Examples:
- In `risk_off_defensive`, reduce tolerance for speculative sentiment names.
- In `inflation_reflation` or `commodity_shock`, boost Energy / Materials / selected Industrials where supported by evidence.
- In `risk_on_growth`, allow stronger weight to AI / semis / software if revisions and charts confirm.

### Stage 1 scoring rubric

For each sector, compute an informal score from 0 to 100 using:

- policy/news tailwind strength: 0–30
- breadth of supporting catalysts: 0–20
- immediacy of earnings impact: 0–20
- durability of theme: 0–15
- clarity / confidence of mechanism: 0–15

Call this **Macro Tailwind Score**.

---

## Stage 2 — Social / retail sentiment analysis

Focus on market sentiment sources such as:

- Reddit WSB
- Reddit investing/stocks-style communities
- other accessible public sentiment sources if available

### Preferred architecture

If the runtime has a dedicated social-data tool or plugin, prefer it over free-form browsing.
Treat Stage 2 as a **data module** when possible, not only a narrative step.

### Recommended Stage 2 module contract

Inputs:
- `subreddits`: default `["wallstreetbets", "stocks", "investing"]`
- `lookback_window`: default `24h`, optional `72h` and `7d`
- `min_mentions_threshold`: default `5` when enough data exists
- `deduplicate_spam`: `true` by default
- `exclude_etfs_or_indexes`: optional, `false` by default

Preferred outputs per ticker:
- `mentions`
- `mentions_acceleration`
- `bullish_count`
- `bearish_count`
- `bullish_ratio`
- `sentiment_heat_score`
- `support_type`
- `speculation_risk`

If only partial data exists, degrade gracefully:
- If only mention frequency exists, treat the result as **attention analysis**, not full polarity sentiment.
- If bullish/bearish counts are missing, reduce confidence and do not overstate directional conviction.
- If spam or duplicate-post filtering is unavailable, raise the speculation-risk estimate.

### What to measure

For the broad market:

- overall risk-on vs risk-off tone
- prevalence of bullish vs bearish language
- concentration in index / mega-cap / meme / cyclical themes
- whether sentiment is euphoric, improving, cautious, or deteriorating

For single names:

- mention frequency
- acceleration of mentions
- bullish vs bearish balance
- whether the narrative is squeeze/speculation-driven or thesis-driven
- whether discussion aligns with the macro sectors from Stage 1

### Output required for Stage 2

1. A **market mood** call: bullish / neutral / bearish
2. A short explanation of why
3. The **10 hottest stocks** by sentiment attention
4. For each of the 10 stocks:
   - ticker
   - dominant narrative
   - sentiment label: bullish / bearish / mixed
   - whether it is likely **speculative** or **fundamentally supported**
   - whether the signal is full sentiment or attention-only

### Stage 2 scoring rubric

For each stock, form a **Sentiment Heat Score** from 0 to 100 using:

- raw mention intensity: 0–30
- mention acceleration: 0–20
- bullish/bearish skew: 0–20
- cross-source consistency: 0–15
- narrative quality (thesis > meme): 0–15

Also assign a **Speculation Risk Flag**: low / medium / high.

### Stage 2 confidence gate

Every Stage 2 conclusion should reflect these checks:

- `data_freshness`: fresh / acceptable / stale
- `source_count`: how many distinct sentiment sources were used
- `polarity_completeness`: full / partial / attention_only
- `duplicate_filtering`: yes / no / unknown
- `confidence`: high / medium / low

If `polarity_completeness = attention_only`, do not make a strong bullish/bearish market call from Stage 2 alone.


## Stage 3 — Fusion logic

### Primary rule

Use the **market regime detector** as a top-level weighting control.

If Stage 1 finds bullish sectors and Stage 2 contains stocks matching those sectors, prioritize the **overlap**.

### Secondary rule

If Stage 1 finds bullish sectors but Stage 2 does **not** contain good matches, perform a **quantified value-investing fallback screen** inside those sectors.

### Tertiary rule

If Stage 1 does **not** produce a clear sector conclusion, output the Stage 2 hot-stock list, ranked and filtered for quality.

### Fusion ranking formula

For each candidate stock, combine:

- Macro Tailwind Score: 30%
- Sentiment Heat Score: 20%
- Valuation Attractiveness Score: 25%
- Quality Score: 15%
- Technical Setup Score: 10%

Use judgment to override only when one signal is obviously distorted, for example meme-driven sentiment with broken fundamentals.

---

## Stage 3B — Quantified value-investing fallback screen

When a favored sector lacks sentiment candidates, screen for potentially undervalued stocks using as many of these as available:

- PEG relative to sector and growth profile
- forward P/E relative to sector
- EV/EBITDA relative to sector
- free cash flow yield
- earnings revision momentum
- revenue / EPS growth durability
- operating margin resilience
- ROIC / ROE quality
- debt burden / interest coverage
- dividend yield where relevant
- price/book where relevant for financials or asset-heavy sectors

### Hard fallback preference

Prefer a **harder quantified fallback** over loose narrative value language.

When enough data exists, compute a **Value Fallback Composite Score (0–100)** with this default weighting:

- **PEG score**: 25%
- **Forward P/E relative score**: 20%
- **FCF Yield score**: 25%
- **Revision Momentum score**: 20%
- **Balance Sheet / Quality guardrail score**: 10%

### Factor definitions

#### 1) PEG score (25%)

Score higher when:
- PEG is lower than sector median
- PEG is below 1.5, and score especially well below 1.0 when growth quality is credible
- avoid over-rewarding ultra-low PEG if earnings quality is weak or cyclical collapse distorts E

Suggested informal mapping:
- excellent: PEG < 1.0
- good: 1.0–1.5
- neutral: 1.5–2.0
- weak: > 2.0

#### 2) Forward P/E relative score (20%)

Compare company forward P/E to:
- sector median
- relevant peer median
- own 3Y or 5Y historical band when available

Score higher when the stock trades at a meaningful discount **without obvious deterioration in business quality**.

#### 3) FCF Yield score (25%)

Prefer higher free cash flow yield, especially when:
- FCF is positive and recurring
- conversion from earnings to cash is stable
- capex intensity does not make FCF misleading

Penalty conditions:
- one-off working capital boosts
- financially engineered buyback optics unsupported by real cash generation

#### 4) Revision Momentum score (20%)

Measure whether analyst expectations are improving:
- upward EPS revisions over 30–90 days
- upward revenue revisions when available
- fewer estimate cuts than sector peers

Score higher when revisions are improving and the stock still looks inexpensive.

#### 5) Balance Sheet / Quality guardrail score (10%)

Do not let a cheap-looking stock pass if the balance sheet is stressed.
Check:
- net debt / EBITDA
- interest coverage
- current ratio where relevant
- margin stability
- ROIC / ROE quality

### Fallback disqualifiers

A stock should usually **not** survive the fallback screen if several of the following are true:

- negative or chronically unstable FCF
- heavy leverage with weak interest coverage
- falling revisions with no identifiable catalyst
- very low multiple caused by structural decline rather than mispricing
- direct macro tailwind is weak or ambiguous

### Fallback output requirement

For fallback-selected stocks, explicitly show:

- why the stock was selected despite not appearing in sentiment overlap
- the component factor scores
- the final Value Fallback Composite Score
- whether the name is a **classic value**, **GARP**, or **deep value / higher risk** setup

Call the final valuation score in fallback mode:
**Valuation Attractiveness Score** and preserve the component breakdown in JSON.

---

## Stage 4 — Quantamental stock analysis and price zones

For each final stock, provide:

### A. Business / thesis snapshot

- what the company does
- why it fits the selected theme
- main bull case in 2–4 bullets
- main risks in 2–4 bullets

### B. Quantamental checklist

Use available metrics such as:

- market cap
- trailing P/E
- forward P/E
- PEG if available
- EV/EBITDA
- price/sales
- gross / operating margin
- EPS growth
- revenue growth
- free cash flow trend
- debt/equity or net debt/EBITDA
- analyst revision direction if available

Then score:

- Valuation Attractiveness Score (0–100)
- Fundamental Quality Score (0–100)
- Theme Alignment Score (0–100)
- Risk Score (0–100, where higher means riskier)

### C. Price framework

Estimate four levels when data supports it:

- **Aggressive buy zone**
- **Preferred buy zone**
- **Fair value / hold zone**
- **Trim / take-profit zone**

Base these on a mix of:

- valuation ranges
- support/resistance
- moving averages
- prior consolidation zones
- recent volatility

When exact valuation is unavailable, label the ranges as **technical estimate** rather than intrinsic value.

---

## Stage 5 — Technical setup and short-term plan

For each final stock, analyze:

- trend direction on weekly and daily timeframes
- key moving averages (20 / 50 / 200 if available)
- support and resistance
- breakout vs pullback setup
- momentum confirmation or divergence
- volume confirmation when available

Then provide a tactical plan:

- **Short-term stance**: buy pullback / breakout watch / avoid / wait / take profit
- **Entry idea**
- **Stop / invalidation level**
- **First target**
- **Second target**
- **Why this setup works or fails**

Do not imply certainty. Present it as a conditional trade plan.

---

## Reason codes and rejection codes

Wherever possible, attach concise structured tags that explain why a candidate passed or failed.

Examples of `reason_codes`:
- `MACRO_ENERGY_TAILWIND`
- `MACRO_DEFENSE_SPENDING`
- `REGIME_RISK_OFF_DEFENSIVE`
- `WSB_HEAT_HIGH`
- `WSB_POLARITY_PARTIAL`
- `REVISION_MOMENTUM_STRONG`
- `FCF_YIELD_STRONG`
- `TECH_PULLBACK_TO_50DMA`
- `TECH_BREAKOUT_WITH_VOLUME`

Examples of `rejection_codes`:
- `SPECULATION_RISK_HIGH`
- `VALUATION_DATA_INCOMPLETE`
- `FUNDAMENTALS_WEAK`
- `NEGATIVE_FCF`
- `BROKEN_CHART`
- `NO_CLEAR_CATALYST`

Use short, stable codes so downstream agents can filter, rank, and audit decisions.

---

## Fixed JSON output schema

When structured output is appropriate, emit a fenced `json` block that follows this schema as closely as possible.
Omit unavailable fields or set them to `null`; do not fabricate values.
Use the same single language as the user-facing report for all free-text values inside the JSON. Keep keys in English.

```json
{
  "meta": {
    "skill": "market-signal-fusion",
    "version": "1.2.0",
    "language_mode": "auto_single_language",
    "output_language": "zh|en",
    "market_universe": "US equities",
    "as_of_date": "YYYY-MM-DD",
    "time_windows": {
      "macro_news": "last_7d",
      "sentiment": "last_3d",
      "technicals": "daily_weekly"
    },
    "strict_mode": false
  },
  "macro": {
    "market_bias": "bullish|neutral|bearish|mixed",
    "market_regime": {
      "primary": "risk_on_growth|risk_off_defensive|inflation_reflation|rate_sensitive|commodity_shock|earnings_revision_recovery|policy_transition_mixed",
      "secondary": null,
      "evidence": [""],
      "style_implication": ""
    },
    "top_catalysts": [
      {
        "title": "",
        "summary": "",
        "direction": "bullish|bearish|mixed",
        "affected_sectors": [""],
        "mechanism": "",
        "time_horizon": "immediate|medium_term|long_term",
        "confidence": "high|medium|low",
        "confidence_gate": {
          "data_freshness": "fresh|acceptable|stale",
          "source_count": 0,
          "source_quality": "high|medium|low",
          "missing_fields": [""]
        }
      }
    ],
    "favored_sectors": [
      {
        "sector": "",
        "macro_tailwind_score": 0,
        "rationale": ""
      }
    ],
    "headwind_sectors": [""]
  },
  "sentiment": {
    "broad_market_mood": "bullish|neutral|bearish",
    "risk_mode": "risk_on|neutral|risk_off",
    "summary": "",
    "confidence_gate": {
      "data_freshness": "fresh|acceptable|stale",
      "source_count": 0,
      "polarity_completeness": "full|partial|attention_only",
      "duplicate_filtering": "yes|no|unknown",
      "confidence": "high|medium|low"
    },
    "hot_stocks": [
      {
        "ticker": "",
        "company": "",
        "sector": "",
        "dominant_narrative": "",
        "sentiment_label": "bullish|bearish|mixed",
        "signal_type": "full_sentiment|attention_only",
        "sentiment_heat_score": 0,
        "mentions": null,
        "mentions_acceleration": null,
        "bullish_count": null,
        "bearish_count": null,
        "bullish_ratio": null,
        "speculation_risk": "low|medium|high",
        "support_type": "speculative|fundamentally_supported|mixed"
      }
    ]
  },
  "selection": {
    "selection_mode": "macro_sentiment_overlap|macro_value_fallback|sentiment_only_fallback",
    "final_candidates": [
      {
        "ticker": "",
        "company": "",
        "sector": "",
        "selection_reason": "",
        "overlap_type": "macro_plus_sentiment|macro_plus_value|sentiment_only",
        "reason_codes": [""],
        "rejection_codes": [],
        "confidence_gate": {
          "data_freshness": "fresh|acceptable|stale",
          "source_count": 0,
          "source_quality": "high|medium|low",
          "missing_fields": [""]
        },
        "scores": {
          "macro_tailwind_score": 0,
          "sentiment_heat_score": 0,
          "valuation_attractiveness_score": 0,
          "quality_score": 0,
          "technical_setup_score": 0,
          "composite_score": 0
        },
        "value_fallback": {
          "used": true,
          "style_bucket": "classic_value|garp|deep_value_higher_risk|null",
          "component_scores": {
            "peg_score": 0,
            "forward_pe_relative_score": 0,
            "fcf_yield_score": 0,
            "revision_momentum_score": 0,
            "balance_sheet_quality_score": 0
          },
          "value_fallback_composite_score": 0
        }
      }
    ]
  },
  "stock_analysis": [
    {
      "ticker": "",
      "company": "",
      "sector": "",
      "thesis": "",
      "bull_case": [""],
      "risks": [""],
      "reason_codes": [""],
      "rejection_codes": [],
      "confidence_gate": {
        "data_freshness": "fresh|acceptable|stale",
        "source_count": 0,
        "source_quality": "high|medium|low",
        "missing_fields": [""]
      },
      "metrics": {
        "price": null,
        "market_cap": null,
        "trailing_pe": null,
        "forward_pe": null,
        "peg": null,
        "ev_ebitda": null,
        "fcf_yield": null,
        "revenue_growth": null,
        "eps_growth": null,
        "operating_margin": null,
        "net_debt_ebitda": null,
        "revision_momentum": null
      },
      "scores": {
        "valuation_attractiveness_score": 0,
        "fundamental_quality_score": 0,
        "theme_alignment_score": 0,
        "risk_score": 0
      },
      "price_zones": {
        "aggressive_buy_zone": "",
        "preferred_buy_zone": "",
        "fair_value_hold_zone": "",
        "trim_take_profit_zone": "",
        "zone_basis": "valuation|technical|mixed"
      },
      "technical_plan": {
        "trend": "uptrend|sideways|downtrend|mixed",
        "stance": "buy_pullback|breakout_watch|wait|avoid|take_profit",
        "support": [""],
        "resistance": [""],
        "entry_idea": "",
        "stop_invalidation": "",
        "target_1": "",
        "target_2": ""
      }
    }
  ],
  "summary": {
    "best_sector_now": {
      "name": "",
      "reason": ""
    },
    "best_value_candidate": "",
    "best_momentum_candidate": "",
    "market_stance_1_4w": ""
  }
}
```

---

## Final response template

Use this structure unless the user requests another format.

### 1) Macro and policy read

- Top 3–5 market-moving developments
- Sector beneficiaries
- Sector headwinds
- Ranked favorable sectors with Macro Tailwind Scores

### 2) Market sentiment read

- Broad market mood: bullish / neutral / bearish
- One-paragraph explanation in the user's language
- Top 10 hottest stocks:
  - ticker
  - theme
  - heat score
  - sentiment label
  - speculation risk

### 3) Final selected candidates

For each chosen stock, show:

- ticker and company
- sector / theme
- why selected
- overlap type:
  - macro + sentiment overlap
  - macro + value fallback
  - sentiment-only fallback

### 4) Quantamental scorecard

For each final stock, include:

- key valuation metrics
- quality metrics
- composite view
- aggressive buy zone
- preferred buy zone
- trim zone

### 5) Tactical trading view

For each final stock, include:

- trend
- support/resistance
- entry style
- stop/invalidation
- short-term targets

### 6) Summary judgment

Close with:

- most attractive sector right now
- strongest value candidate
- strongest momentum candidate
- broad market stance for the next 1–4 weeks

### 7) JSON output

After the single-language report, include the JSON block unless the user asked not to.

---

## Decision rules for edge cases

### When sentiment is very hot but fundamentals are poor

Say explicitly that the stock is **sentiment-driven, not value-supported**.

### When macro is bullish but charts are broken

Mark as **good company / bad timing** and prefer waiting for technical repair.

### When valuation is attractive but no catalyst exists

Mark as **watchlist value, low urgency**.

### When news and sentiment conflict

Prefer the signal with the clearer time horizon and stronger evidence. Explain the conflict.

### When fallback screen is triggered but data is partial

Use the fallback framework with only available factors, state which factors are missing, and lower confidence accordingly.

### When strict mode is requested

In strict mode, require stronger evidence to issue a final candidate:
- at least one high-quality macro source for Stage 1 conclusions
- sentiment polarity better than `attention_only` for strong sentiment claims
- at least 3 of the 5 fallback factors for value mode
- at least one technical confirmation signal before issuing an actionable short-term trade plan

---

## Style requirements

- Be concrete and investment-oriented.
- Avoid vague phrases like “looks interesting” without evidence.
- Show a ranking, not just descriptions.
- State when a conclusion is **data-backed** vs **inference**.
- Keep the narrative concise but decision-useful.
- Keep human-readable output in a single language matching the user and machine-readable output strict.

---

## Safety and honesty

- Do not fabricate prices, multiples, sentiment counts, or technical levels.
- If no trustworthy data is available for a requested component, say that component is unavailable.
- Remind the user that this is analysis, not guaranteed investment advice.

---

## 中文说明

当用户需要 **由宏观/政治新闻 + 市场情绪 + 价值筛选 + 技术择时驱动的股票分析** 时，使用本技能。

本技能专为 **自适应语言输出** 以及 **通过固定 JSON 模式供下游 Agent 处理** 而设计。

---

## 本技能的功能

本技能运行一个五阶段工作流：

1. 解读对股票有影响的近期 **政治/经济/新闻催化剂**。
2. 从 Reddit WSB 等散户/社交讨论来源分析 **市场情绪**。
3. **融合** 第 1 步与第 2 步，识别候选行业和个股。
4. 进行 **量化基本面分析** 并估算 **买入 / 卖出 / 风险区间**。
5. 增加针对入场、出场和失效条件的 **短期技术计划**。

本版本还新增三项功能升级：
- 结构化的 **WSB / 散户情绪数据模块契约**
- 用于控制风格偏好和行业权重的 **市场状态检测器**
- **置信度门槛 + 原因代码**，使决策可审计，并在数据不完整时平滑降级

如果有工具可用，优先使用真实市场数据和近期来源。不要编造数字。

---

## 核心运行规则

- 将所有对市场敏感的内容视为 **时间相关的**。
- 除非用户指定其他时间窗口，否则新闻和情绪优先采用 **最近 1–7 天**。
- 尽可能使用 **一手或权威的金融来源**。
- 明确区分：
  - **事实**
  - **推断**
  - **观点 / 情景**
- 在未解释某只股票为何通过漏斗筛选之前，绝不直接给出该股票。
- 如果所需数据集不可用，明确说明，并基于现有最佳证据继续。
- **不要** 输出泛泛的投资建议；把每个结论都与某个催化剂、情绪信号、估值信号或技术形态挂钩。
- 当置信度较低时，降低确信度，而不是强行给出选股。
- 每个主要结论都应基于新鲜度、来源质量和数据完整度，带有隐式或显式的 **置信度门槛**。
- 在结构化输出中附上简短的 **原因代码**，相关时附上 **拒绝代码**，使下游 Agent 能够审计某只股票为何通过或被淘汰。
- 保留股票代码和指标的标准金融记号，例如 `NVDA`、`Forward P/E`、`FCF Yield`、`PEG`、`RSI`、`200DMA`。

---

## 语言与输出规则

### 默认语言行为

- **自动跟随用户提示的语言**。
- 如果用户用 **中文** 提问，则全部面向用户的分析仅以 **中文** 输出。
- 如果用户用 **英文** 提问，则全部面向用户的分析仅以 **英文** 输出。
- 除非用户明确要求双语输出，否则 **不要** 强制双语输出。
- 如果用户没有明确表达语言偏好，使用最近一次用户请求的语言。
- 股票代码、行业名称、因子名称、JSON 键和关键财务指标保持标准英文记号。

### 单语言格式规则

对于面向用户的叙述部分：

- 标题和叙述与用户的语言保持一致。
- 在中文模式下，用中文撰写标题、解释、股票论点和行动计划。
- 在英文模式下，用英文撰写标题、解释、股票论点和行动计划。
- 默认不附加镜像翻译。
- 对于表格或 JSON 字段，使用稳定的英文键，仅在需要时在 JSON 之外可选地提供本地化显示标签。

### 机器可读输出规则

只要任务是分析性且结构化的，就以 **两层** 输出：

1. **以用户语言呈现的可读报告**
2. **遵循下方模式的严格 JSON 块**

如果用户只要 JSON，则只输出 JSON。
如果用户只要文字，仍在内部遵循该模式，但除非有用，否则省略可见的 JSON。

---

## 需从用户请求中收集的输入

如果用户提供了这些信息则提取；否则使用合理默认值：

- 市场范围：默认美股
- 时间跨度：
  - 宏观/新闻：最近 7 天
  - 情绪：尽可能为最近 3 个交易日
  - 估值：尽可能为 TTM + 前瞻
  - 技术：日线 + 周线，有则加日内
- 风格偏好：价值优先，但允许动量确认
- 最大输出数量：
  - 情绪热门股：10 只
  - 最终推荐列表：3 至 10 只，取决于证据密度
- 风险风格：
  - 若未指定，假定为 **具备价值纪律的均衡型波段交易者**

---

## 阶段 1 — 新闻与宏观政治解读

从以下领域识别与市场相关的进展：

- 央行 / 利率 / 流动性
- 通胀 / 就业 / 增长数据
- 关税 / 制裁 / 出口管制
- 财政政策 / 国防开支 / 基础设施
- 能源政策 / OPEC / 电网 / 电力需求
- AI 监管 / 芯片 / 云资本开支
- 医疗 / 药品定价 / 报销
- 反垄断 / 贸易限制 / 产业政策
- 影响供应链、大宗商品、航运或国防的地缘政治冲突

对每个重大进展，生成一条结构化记录：

- **催化剂**：一句话摘要
- **市场为何关注**
- **受影响的行业 / 产业**
- **方向**：看多 / 看空 / 中性
- **传导机制**：营收、利润率、资本开支、监管、成本转嫁、利率、风险溢价等
- **时间跨度**：即时 / 中期 / 长期
- **置信度**：高 / 中 / 低

随后对各催化剂进行汇总，并对 **最有利的行业** 排名。

### 市场状态检测器

在最终行业排名之前，将当前市场归类为一个主要状态和可选的次要状态：

- `risk_on_growth`
- `risk_off_defensive`
- `inflation_reflation`
- `rate_sensitive`
- `commodity_shock`
- `earnings_revision_recovery`
- `policy_transition_mixed`

对选定的状态，提供：
- 关键证据
- 哪些行业应获得权重提升
- 哪些行业应被折价
- 估值纪律应更严格还是更宽松

状态检测器应影响后续的排名规则。示例：
- 在 `risk_off_defensive` 下，降低对投机性情绪标的的容忍度。
- 在 `inflation_reflation` 或 `commodity_shock` 下，在有证据支持时提升能源 / 材料 / 部分工业行业的权重。
- 在 `risk_on_growth` 下，若盈利预期修正和走势确认，则允许对 AI / 半导体 / 软件给予更大权重。

### 阶段 1 评分标准

对每个行业，使用以下维度计算一个 0 到 100 的非正式评分：

- 政策/新闻顺风强度：0–30
- 支持性催化剂的广度：0–20
- 盈利影响的即时性：0–20
- 主题的持久性：0–15
- 机制的清晰度 / 置信度：0–15

将其称为 **宏观顺风评分（Macro Tailwind Score）**。

---

## 阶段 2 — 社交 / 散户情绪分析

聚焦于以下市场情绪来源：

- Reddit WSB
- Reddit 投资/股票类社区
- 其他可访问的公开情绪来源（如有）

### 首选架构

如果运行环境有专门的社交数据工具或插件，优先使用它而非自由式浏览。
在可能时，将阶段 2 视为一个 **数据模块**，而不仅是叙述步骤。

### 推荐的阶段 2 模块契约

输入：
- `subreddits`：默认 `["wallstreetbets", "stocks", "investing"]`
- `lookback_window`：默认 `24h`，可选 `72h` 和 `7d`
- `min_mentions_threshold`：数据充足时默认 `5`
- `deduplicate_spam`：默认 `true`
- `exclude_etfs_or_indexes`：可选，默认 `false`

每只股票的首选输出：
- `mentions`
- `mentions_acceleration`
- `bullish_count`
- `bearish_count`
- `bullish_ratio`
- `sentiment_heat_score`
- `support_type`
- `speculation_risk`

如果只有部分数据，则平滑降级：
- 如果只有提及频率，将结果视为 **关注度分析**，而非完整的极性情绪。
- 如果缺少看多/看空计数，降低置信度，不要夸大方向性确信度。
- 如果无法过滤垃圾或重复帖，提高投机风险估计。

### 测量内容

对于大盘整体：

- 整体风险偏好 vs 风险规避基调
- 看多 vs 看空措辞的占比
- 在指数 / 大盘股 / meme / 周期主题上的集中度
- 情绪是亢奋、改善、谨慎还是恶化

对于个股：

- 提及频率
- 提及加速度
- 看多 vs 看空的平衡
- 叙事是逼空/投机驱动还是论点驱动
- 讨论是否与阶段 1 的宏观行业一致

### 阶段 2 所需输出

1. 一个 **市场情绪** 判断：看多 / 中性 / 看空
2. 简短说明原因
3. 按情绪关注度排名的 **10 只最热门股票**
4. 对这 10 只股票中的每一只：
   - 股票代码
   - 主导叙事
   - 情绪标签：看多 / 看空 / 中性
   - 是 **投机性** 还是 **基本面支撑**
   - 信号是完整情绪还是仅关注度

### 阶段 2 评分标准

对每只股票，使用以下维度形成一个 0 到 100 的 **情绪热度评分（Sentiment Heat Score）**：

- 原始提及强度：0–30
- 提及加速度：0–20
- 看多/看空偏斜：0–20
- 跨来源一致性：0–15
- 叙事质量（论点 > meme）：0–15

并赋予一个 **投机风险标记（Speculation Risk Flag）**：低 / 中 / 高。

### 阶段 2 置信度门槛

每个阶段 2 结论都应反映以下检查：

- `data_freshness`：fresh / acceptable / stale
- `source_count`：使用了多少个不同的情绪来源
- `polarity_completeness`：full / partial / attention_only
- `duplicate_filtering`：yes / no / unknown
- `confidence`：high / medium / low

如果 `polarity_completeness = attention_only`，则不要仅凭阶段 2 做出强烈的看多/看空市场判断。


## 阶段 3 — 融合逻辑

### 主要规则

将 **市场状态检测器** 作为顶层权重控制。

如果阶段 1 找到看多行业，且阶段 2 包含匹配这些行业的股票，则优先考虑 **重叠部分**。

### 次要规则

如果阶段 1 找到看多行业，但阶段 2 **没有** 好的匹配，则在这些行业内执行 **量化价值投资回退筛选**。

### 第三规则

如果阶段 1 **没有** 产生明确的行业结论，则输出阶段 2 的热门股列表，并按质量排名和过滤。

### 融合排名公式

对每只候选股票，组合：

- 宏观顺风评分：30%
- 情绪热度评分：20%
- 估值吸引力评分：25%
- 质量评分：15%
- 技术形态评分：10%

仅在某一信号明显失真时（例如 meme 驱动的情绪叠加破裂的基本面），运用判断进行覆盖。

---

## 阶段 3B — 量化价值投资回退筛选

当偏好的行业缺乏情绪候选股时，使用尽可能多的以下指标筛选潜在被低估的股票：

- 相对于行业和增长状况的 PEG
- 相对于行业的前瞻 P/E
- 相对于行业的 EV/EBITDA
- 自由现金流收益率
- 盈利预期修正动量
- 营收 / EPS 增长的持久性
- 经营利润率的韧性
- ROIC / ROE 质量
- 债务负担 / 利息覆盖率
- 相关时的股息率
- 对金融或重资产行业相关时的市净率

### 硬性回退偏好

相比宽松的叙事性价值表述，优先采用 **更硬性的量化回退**。

当数据充足时，按以下默认权重计算 **价值回退综合评分（Value Fallback Composite Score，0–100）**：

- **PEG 评分**：25%
- **前瞻 P/E 相对评分**：20%
- **FCF 收益率评分**：25%
- **预期修正动量评分**：20%
- **资产负债表 / 质量护栏评分**：10%

### 因子定义

#### 1) PEG 评分（25%）

在以下情况下给更高分：
- PEG 低于行业中位数
- PEG 低于 1.5；当增长质量可信时，远低于 1.0 尤其高分
- 如果盈利质量薄弱或周期性崩塌扭曲了 E，避免对超低 PEG 过度奖励

建议的非正式映射：
- 优秀：PEG < 1.0
- 良好：1.0–1.5
- 中性：1.5–2.0
- 偏弱：> 2.0

#### 2) 前瞻 P/E 相对评分（20%）

将公司的前瞻 P/E 与以下比较：
- 行业中位数
- 相关同业中位数
- 有则与其自身 3 年或 5 年历史区间比较

当股票相对于以上有明显折价且 **业务质量没有明显恶化** 时给更高分。

#### 3) FCF 收益率评分（25%）

偏好更高的自由现金流收益率，尤其当：
- FCF 为正且具经常性
- 从盈利到现金的转换稳定
- 资本开支强度不会使 FCF 产生误导

扣分条件：
- 一次性的营运资金推动
- 缺乏真实现金生成支撑、依靠财务工程的回购表象

#### 4) 预期修正动量评分（20%）

衡量分析师预期是否在改善：
- 30–90 天内 EPS 向上修正
- 有则营收向上修正
- 估值下调次数少于行业同业

当修正在改善且股票仍看起来便宜时给更高分。

#### 5) 资产负债表 / 质量护栏评分（10%）

不要让一只看似便宜的股票在资产负债表承压时通过。
检查：
- 净债务 / EBITDA
- 利息覆盖率
- 相关时的流动比率
- 利润率稳定性
- ROIC / ROE 质量

### 回退淘汰条件

如果满足以下多项，则一只股票通常 **不应** 通过回退筛选：

- 负或长期不稳定的 FCF
- 高杠杆且利息覆盖率薄弱
- 预期下调且无可识别的催化剂
- 由结构性衰退而非错误定价导致的极低估值
- 直接的宏观顺风薄弱或含糊

### 回退输出要求

对回退选出的股票，明确展示：

- 为何尽管未出现在情绪重叠中仍被选中
- 各组成因子评分
- 最终的价值回退综合评分
- 该标的属于 **经典价值**、**GARP** 还是 **深度价值 / 较高风险** 形态

在回退模式下，将最终估值评分称为：
**估值吸引力评分（Valuation Attractiveness Score）**，并在 JSON 中保留各组成项明细。

---

## 阶段 4 — 量化基本面个股分析与价格区间

对每只最终股票，提供：

### A. 业务 / 论点快照

- 公司业务
- 为何契合所选主题
- 用 2–4 个要点列出主要看多理由
- 用 2–4 个要点列出主要风险

### B. 量化基本面清单

使用以下可用指标：

- 市值
- TTM P/E
- 前瞻 P/E
- 有则 PEG
- EV/EBITDA
- 市销率
- 毛利率 / 经营利润率
- EPS 增长
- 营收增长
- 自由现金流趋势
- 债务/权益 或 净债务/EBITDA
- 有则分析师预期修正方向

然后评分：

- 估值吸引力评分（0–100）
- 基本面质量评分（0–100）
- 主题契合度评分（0–100）
- 风险评分（0–100，越高越有风险）

### C. 价格框架

在数据支持时估算四个水平：

- **激进买入区**
- **优选买入区**
- **公允价值 / 持有区**
- **减仓 / 止盈区**

基于以下的组合得出：

- 估值区间
- 支撑/阻力
- 移动平均线
- 此前的盘整区
- 近期波动率

当无法获得精确估值时，将区间标注为 **技术估计** 而非内在价值。

---

## 阶段 5 — 技术形态与短期计划

对每只最终股票，分析：

- 周线和日线时间框架上的趋势方向
- 关键移动平均线（有则 20 / 50 / 200）
- 支撑与阻力
- 突破 vs 回调形态
- 动量确认或背离
- 有则成交量确认

然后提供战术计划：

- **短期立场**：买回调 / 关注突破 / 回避 / 等待 / 止盈
- **入场思路**
- **止损 / 失效水平**
- **第一目标**
- **第二目标**
- **此形态为何有效或失效**

不要暗示确定性。将其呈现为一个条件性的交易计划。

---

## 原因代码与拒绝代码

尽可能附上简洁的结构化标签，解释某只候选股票为何通过或被淘汰。

`reason_codes` 示例：
- `MACRO_ENERGY_TAILWIND`
- `MACRO_DEFENSE_SPENDING`
- `REGIME_RISK_OFF_DEFENSIVE`
- `WSB_HEAT_HIGH`
- `WSB_POLARITY_PARTIAL`
- `REVISION_MOMENTUM_STRONG`
- `FCF_YIELD_STRONG`
- `TECH_PULLBACK_TO_50DMA`
- `TECH_BREAKOUT_WITH_VOLUME`

`rejection_codes` 示例：
- `SPECULATION_RISK_HIGH`
- `VALUATION_DATA_INCOMPLETE`
- `FUNDAMENTALS_WEAK`
- `NEGATIVE_FCF`
- `BROKEN_CHART`
- `NO_CLEAR_CATALYST`

使用简短、稳定的代码，以便下游 Agent 能够过滤、排名和审计决策。

---

## 固定 JSON 输出模式

当适合结构化输出时，发出一个尽可能贴合以下模式的 `json` 围栏块。
省略不可用的字段或将其设为 `null`；不要编造数值。
JSON 内的所有自由文本值使用与面向用户报告相同的单一语言。键保持英文。

```json
{
  "meta": {
    "skill": "market-signal-fusion",
    "version": "1.2.0",
    "language_mode": "auto_single_language",
    "output_language": "zh|en",
    "market_universe": "US equities",
    "as_of_date": "YYYY-MM-DD",
    "time_windows": {
      "macro_news": "last_7d",
      "sentiment": "last_3d",
      "technicals": "daily_weekly"
    },
    "strict_mode": false
  },
  "macro": {
    "market_bias": "bullish|neutral|bearish|mixed",
    "market_regime": {
      "primary": "risk_on_growth|risk_off_defensive|inflation_reflation|rate_sensitive|commodity_shock|earnings_revision_recovery|policy_transition_mixed",
      "secondary": null,
      "evidence": [""],
      "style_implication": ""
    },
    "top_catalysts": [
      {
        "title": "",
        "summary": "",
        "direction": "bullish|bearish|mixed",
        "affected_sectors": [""],
        "mechanism": "",
        "time_horizon": "immediate|medium_term|long_term",
        "confidence": "high|medium|low",
        "confidence_gate": {
          "data_freshness": "fresh|acceptable|stale",
          "source_count": 0,
          "source_quality": "high|medium|low",
          "missing_fields": [""]
        }
      }
    ],
    "favored_sectors": [
      {
        "sector": "",
        "macro_tailwind_score": 0,
        "rationale": ""
      }
    ],
    "headwind_sectors": [""]
  },
  "sentiment": {
    "broad_market_mood": "bullish|neutral|bearish",
    "risk_mode": "risk_on|neutral|risk_off",
    "summary": "",
    "confidence_gate": {
      "data_freshness": "fresh|acceptable|stale",
      "source_count": 0,
      "polarity_completeness": "full|partial|attention_only",
      "duplicate_filtering": "yes|no|unknown",
      "confidence": "high|medium|low"
    },
    "hot_stocks": [
      {
        "ticker": "",
        "company": "",
        "sector": "",
        "dominant_narrative": "",
        "sentiment_label": "bullish|bearish|mixed",
        "signal_type": "full_sentiment|attention_only",
        "sentiment_heat_score": 0,
        "mentions": null,
        "mentions_acceleration": null,
        "bullish_count": null,
        "bearish_count": null,
        "bullish_ratio": null,
        "speculation_risk": "low|medium|high",
        "support_type": "speculative|fundamentally_supported|mixed"
      }
    ]
  },
  "selection": {
    "selection_mode": "macro_sentiment_overlap|macro_value_fallback|sentiment_only_fallback",
    "final_candidates": [
      {
        "ticker": "",
        "company": "",
        "sector": "",
        "selection_reason": "",
        "overlap_type": "macro_plus_sentiment|macro_plus_value|sentiment_only",
        "reason_codes": [""],
        "rejection_codes": [],
        "confidence_gate": {
          "data_freshness": "fresh|acceptable|stale",
          "source_count": 0,
          "source_quality": "high|medium|low",
          "missing_fields": [""]
        },
        "scores": {
          "macro_tailwind_score": 0,
          "sentiment_heat_score": 0,
          "valuation_attractiveness_score": 0,
          "quality_score": 0,
          "technical_setup_score": 0,
          "composite_score": 0
        },
        "value_fallback": {
          "used": true,
          "style_bucket": "classic_value|garp|deep_value_higher_risk|null",
          "component_scores": {
            "peg_score": 0,
            "forward_pe_relative_score": 0,
            "fcf_yield_score": 0,
            "revision_momentum_score": 0,
            "balance_sheet_quality_score": 0
          },
          "value_fallback_composite_score": 0
        }
      }
    ]
  },
  "stock_analysis": [
    {
      "ticker": "",
      "company": "",
      "sector": "",
      "thesis": "",
      "bull_case": [""],
      "risks": [""],
      "reason_codes": [""],
      "rejection_codes": [],
      "confidence_gate": {
        "data_freshness": "fresh|acceptable|stale",
        "source_count": 0,
        "source_quality": "high|medium|low",
        "missing_fields": [""]
      },
      "metrics": {
        "price": null,
        "market_cap": null,
        "trailing_pe": null,
        "forward_pe": null,
        "peg": null,
        "ev_ebitda": null,
        "fcf_yield": null,
        "revenue_growth": null,
        "eps_growth": null,
        "operating_margin": null,
        "net_debt_ebitda": null,
        "revision_momentum": null
      },
      "scores": {
        "valuation_attractiveness_score": 0,
        "fundamental_quality_score": 0,
        "theme_alignment_score": 0,
        "risk_score": 0
      },
      "price_zones": {
        "aggressive_buy_zone": "",
        "preferred_buy_zone": "",
        "fair_value_hold_zone": "",
        "trim_take_profit_zone": "",
        "zone_basis": "valuation|technical|mixed"
      },
      "technical_plan": {
        "trend": "uptrend|sideways|downtrend|mixed",
        "stance": "buy_pullback|breakout_watch|wait|avoid|take_profit",
        "support": [""],
        "resistance": [""],
        "entry_idea": "",
        "stop_invalidation": "",
        "target_1": "",
        "target_2": ""
      }
    }
  ],
  "summary": {
    "best_sector_now": {
      "name": "",
      "reason": ""
    },
    "best_value_candidate": "",
    "best_momentum_candidate": "",
    "market_stance_1_4w": ""
  }
}
```

---

## 最终响应模板

除非用户要求其他格式，否则使用此结构。

### 1) 宏观与政策解读

- 最重要的 3–5 个影响市场的进展
- 行业受益者
- 行业逆风
- 带有宏观顺风评分的有利行业排名

### 2) 市场情绪解读

- 大盘情绪：看多 / 中性 / 看空
- 用用户的语言写一段解释
- 最热门的 10 只股票：
  - 股票代码
  - 主题
  - 热度评分
  - 情绪标签
  - 投机风险

### 3) 最终选定候选股

对每只所选股票，展示：

- 股票代码和公司
- 行业 / 主题
- 为何被选中
- 重叠类型：
  - 宏观 + 情绪重叠
  - 宏观 + 价值回退
  - 仅情绪回退

### 4) 量化基本面记分卡

对每只最终股票，包含：

- 关键估值指标
- 质量指标
- 综合视图
- 激进买入区
- 优选买入区
- 减仓区

### 5) 战术交易观点

对每只最终股票，包含：

- 趋势
- 支撑/阻力
- 入场风格
- 止损/失效
- 短期目标

### 6) 总结判断

以以下内容收尾：

- 当前最具吸引力的行业
- 最强的价值候选股
- 最强的动量候选股
- 未来 1–4 周的大盘立场

### 7) JSON 输出

在单语言报告之后，除非用户要求不要，否则包含 JSON 块。

---

## 边缘情况的决策规则

### 当情绪极热但基本面较差时

明确说明该股票是 **情绪驱动，而非价值支撑**。

### 当宏观看多但走势破裂时

标记为 **好公司 / 坏时机**，并优先等待技术修复。

### 当估值有吸引力但无催化剂时

标记为 **观察名单价值，紧迫性低**。

### 当新闻与情绪冲突时

优先采用时间跨度更清晰、证据更强的信号。解释这一冲突。

### 当触发回退筛选但数据不完整时

仅用可用因子运行回退框架，说明缺少哪些因子，并相应降低置信度。

### 当请求严格模式时

在严格模式下，发出最终候选股需要更强的证据：
- 阶段 1 结论至少需要一个高质量宏观来源
- 强情绪主张需要情绪极性优于 `attention_only`
- 价值模式至少需要 5 个回退因子中的 3 个
- 在发出可执行的短期交易计划前至少需要一个技术确认信号

---

## 风格要求

- 具体且面向投资。
- 避免无证据的含糊措辞，例如“看起来有意思”。
- 展示排名，而不仅是描述。
- 说明某个结论是 **数据支撑** 还是 **推断**。
- 保持叙述简洁但对决策有用。
- 保持可读输出为与用户匹配的单一语言，机器可读输出保持严格。

---

## 安全与诚实

- 不要编造价格、估值倍数、情绪计数或技术水平。
- 如果对某个请求的组成部分没有可信数据，说明该组成部分不可用。
- 提醒用户这是分析，而非有保证的投资建议。
