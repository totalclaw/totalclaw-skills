# Market Signal Fusion Skill for OpenClaw

This skill teaches OpenClaw how to run a structured stock-analysis workflow with:

1. Macro / political / economic news interpretation
2. Reddit WSB and retail sentiment reading
3. Fusion of macro tailwinds with sentiment signals
4. Quantified value-investing fallback screening
5. Quantamental and technical analysis with buy/sell zones
6. Automatic single-language output plus fixed JSON schema for downstream agents
7. Market regime detection, confidence gates, and reason codes for auditability

## What's new in this version

- **WSB / retail sentiment module contract**: clear input/output expectations and graceful degradation when only attention data is available
- **Market regime detector**: top-down style control such as risk-off defensive vs inflation reflation
- **Confidence gates + reason codes**: auditable pass/fail logic for downstream agents
- **Automatic language switching**: Chinese prompt -> Chinese output; English prompt -> English output; bilingual only when requested
- **Fixed JSON schema**: easier for downstream agent pipelines
- **Harder value fallback**: explicit composite score using:
  - PEG
  - Forward P/E relative
  - FCF Yield
  - Revision Momentum
  - Balance-sheet / quality guardrail

## Local install

Put this folder in one of these locations:

- `./skills/market-signal-fusion`
- `~/.openclaw/skills/market-signal-fusion`

OpenClaw loads skills from workspace or user skill folders.

## Publish to ClawHub

Example:

```bash
clawhub publish ./market-signal-fusion-skill \
  --slug market-signal-fusion \
  --name "Market Signal Fusion" \
  --version 1.2.0 \
  --tags latest,finance,stocks,macro,sentiment
```

Or scan and publish updates for all local skills:

```bash
clawhub sync --all
```

## Suggested invocation prompts

- `Use market-signal-fusion to analyze this week's market and give me the best 5 stocks.`
- `Use market-signal-fusion for AI infrastructure stocks with a value bias.`
- `Use market-signal-fusion for tariff beneficiaries and short-term trading setups.`
- `Use market-signal-fusion and return Chinese report plus JSON.`
- `Use market-signal-fusion with macro + sentiment overlap only.`

## Notes

This skill is instruction-only. It works best when your OpenClaw setup has good web/search/browser tools and market-data access.

Recommended runtime capabilities:
- web / browser
- news search
- market data API
- optional Reddit or social-data plugin

If social sentiment data is unavailable, the skill can still run with fallback logic and reduced confidence.


## New structured capabilities

This version is better suited for multi-agent or downstream processing because the JSON schema now includes:
- `market_regime`
- sentiment `confidence_gate`
- ticker-level `reason_codes` and `rejection_codes`
- candidate-level `confidence_gate`
- optional `strict_mode`

---

## 中文说明

# Market Signal Fusion Skill for OpenClaw

本技能教 OpenClaw 如何运行一套结构化的股票分析工作流，包含：

1. 宏观 / 政治 / 经济新闻解读
2. Reddit WSB 和散户情绪研判
3. 将宏观顺风因素与情绪信号融合
4. 量化的价值投资回退筛选
5. 带买入/卖出区间的量化基本面（Quantamental）与技术分析
6. 自动的单语种输出，外加供下游 agent 使用的固定 JSON schema
7. 市场状态检测、置信度门槛和可审计的原因代码（reason codes）

## 本版本的新内容

- **WSB / 散户情绪模块约定**：清晰的输入/输出预期，以及仅有注意力数据时的优雅降级
- **市场状态检测器**：自上而下的风格控制，例如 risk-off 防御型 vs 通胀再通胀（inflation reflation）
- **置信度门槛 + 原因代码**：供下游 agent 使用的可审计通过/失败逻辑
- **自动语言切换**：中文提示 -> 中文输出；英文提示 -> 英文输出；仅在请求时才双语
- **固定 JSON schema**：更便于下游 agent 流水线
- **更严格的价值回退**：使用以下指标的显式综合评分：
  - PEG
  - 相对的预期市盈率（Forward P/E relative）
  - FCF Yield（自由现金流收益率）
  - Revision Momentum（预期修正动能）
  - 资产负债表 / 质量护栏

## 本地安装

将此文件夹放在以下任一位置：

- `./skills/market-signal-fusion`
- `~/.openclaw/skills/market-signal-fusion`

OpenClaw 会从工作区或用户技能文件夹加载技能。

## 发布到 ClawHub

示例：

```bash
clawhub publish ./market-signal-fusion-skill \
  --slug market-signal-fusion \
  --name "Market Signal Fusion" \
  --version 1.2.0 \
  --tags latest,finance,stocks,macro,sentiment
```

或扫描并发布所有本地技能的更新：

```bash
clawhub sync --all
```

## 建议的调用提示词

- `Use market-signal-fusion to analyze this week's market and give me the best 5 stocks.`
- `Use market-signal-fusion for AI infrastructure stocks with a value bias.`
- `Use market-signal-fusion for tariff beneficiaries and short-term trading setups.`
- `Use market-signal-fusion and return Chinese report plus JSON.`
- `Use market-signal-fusion with macro + sentiment overlap only.`

## 注意事项

本技能仅为指令。当你的 OpenClaw 配置具备良好的 web/搜索/浏览器工具和市场数据访问能力时效果最佳。

推荐的运行时能力：
- web / browser
- news search
- market data API
- 可选的 Reddit 或社交数据插件

如果社交情绪数据不可用，本技能仍可使用回退逻辑运行，并相应降低置信度。


## 新增的结构化能力

本版本更适合多 agent 或下游处理，因为 JSON schema 现在包含：
- `market_regime`
- 情绪 `confidence_gate`
- 代币（ticker）级别的 `reason_codes` 和 `rejection_codes`
- 候选（candidate）级别的 `confidence_gate`
- 可选的 `strict_mode`
