# BTC Signals Pro for OpenClaw

Empower your OpenClaw AI agent with institutional-grade Bitcoin trading intelligence. This skill connects your local agent to over 50+ real-time data sources, providing AI-driven market analysis, derivatives flow, liquidation heatmaps, and macroeconomic calendars entirely through natural conversation.

## 🚀 What Your Agent Can Do Now

Instead of staring at charts and scanning Twitter, just ask your OpenClaw agent:

* **Market Snapshot:** *"What's Bitcoin doing right now? Give me the current trade score and Fear & Greed index."*
* **Contrarian Intel:** *"Are retail traders mostly long or short on Binance right now? Where are the nearest liquidation pools?"*
* **Trade Setups:** *"Give me a short-term scalp trade setup for BTC right now including stop loss, take profit targets, and the AI rationale."*
* **Macro & News:** *"Are there any high-impact economic events on the calendar today? Summarize the latest breaking crypto news."*
* **Deep Technicals:** *"Where is the strongest price confluence acting as a magnet below the current price?"*

## 🔒 Security & Privacy

We know crypto tools require the highest level of trust. 
* **Zero File System Access:** This skill only requests network access to query the secure `api.btcsignals.pro` endpoints. It cannot read, write, or access your local files.
* **Local Execution:** All AI processing of the data happens locally through your OpenClaw instance.
* **Credential Safety:** Your API key is stored securely in your OpenClaw config and is never printed in chat or shared with third parties.

## ⚙️ Installation & Setup

1. Install the skill via ClawHub:
   `clawhub install ricklaughhunn/btc-signals-pro`
2. This skill requires a Pro data plan to access the API endpoints. Get your API key at [btcsignals.pro/pricing](https://btcsignals.pro/pricing).
3. Add the key to your OpenClaw config when prompted, or manually update your config:
   `BTC_SIGNALS_API_KEY: "your_api_key_here"`

## 📊 Features Under the Hood

* **Unified Confluence Engine:** Maps ~49 weighted levels (pivots, fibs, VP).
* **Derivatives Flow:** Tracks CVD, Open Interest, Funding Rates, and ETF flows.
* **Live Economic Calendar:** FMP-powered macroeconomic event tracking (FOMC, CPI, NFP) to protect against sudden volatility.

---

**Disclaimer:** *This skill and the data provided by the BTC Signals Pro API are for informational, educational, and entertainment purposes only. It does not constitute financial advice, and should not be used as the sole basis for business or investment decisions. Always do your own research.*

---
**Tags:** `finance`, `crypto`, `bitcoin`, `trading`, `data-analysis`, `market-data`, `automation`, `investing`

---

## 中文说明

# BTC Signals Pro for OpenClaw

为你的 OpenClaw AI 代理赋予机构级的比特币交易情报。该技能将你的本地代理连接到 50 多个实时数据源，完全通过自然对话提供 AI 驱动的市场分析、衍生品资金流、清算热力图和宏观经济日历。

## 🚀 你的代理现在能做什么

无需盯着图表、刷 Twitter，只需向你的 OpenClaw 代理提问：

* **市场快照：** *"比特币现在的走势如何？给我当前的交易评分和恐惧贪婪指数。"*
* **逆向情报：** *"现在散户交易者在 Binance 上大多是做多还是做空？最近的清算池在哪里？"*
* **交易设置：** *"给我一个当前 BTC 的短线剥头皮交易设置，包括止损、止盈目标以及 AI 的理由。"*
* **宏观与新闻：** *"今天日历上有任何高影响力的经济事件吗？总结一下最新的突发加密新闻。"*
* **深度技术分析：** *"当前价格下方哪里有最强的价格汇聚区充当磁吸点？"*

## 🔒 安全与隐私

我们深知加密工具需要最高级别的信任。
* **零文件系统访问：** 该技能仅请求网络访问以查询安全的 `api.btcsignals.pro` 端点。它无法读取、写入或访问你的本地文件。
* **本地执行：** 所有对数据的 AI 处理均通过你的 OpenClaw 实例在本地完成。
* **凭据安全：** 你的 API 密钥安全地存储在你的 OpenClaw 配置中，绝不会在聊天中打印或与第三方共享。

## ⚙️ 安装与设置

1. 通过 ClawHub 安装该技能：
   `clawhub install ricklaughhunn/btc-signals-pro`
2. 该技能需要 Pro 数据套餐才能访问 API 端点。在 [btcsignals.pro/pricing](https://btcsignals.pro/pricing) 获取你的 API 密钥。
3. 在出现提示时将密钥添加到你的 OpenClaw 配置中，或手动更新你的配置：
   `BTC_SIGNALS_API_KEY: "your_api_key_here"`

## 📊 底层功能

* **统一汇聚引擎：** 映射约 49 个加权价位（枢轴点、斐波那契、成交量分布）。
* **衍生品资金流：** 追踪 CVD、未平仓合约、资金费率和 ETF 资金流。
* **实时经济日历：** 由 FMP 驱动的宏观经济事件追踪（FOMC、CPI、NFP），以防范突发波动。

---

**免责声明：** *本技能及 BTC Signals Pro API 提供的数据仅供参考、教育和娱乐之用。它不构成财务建议，不应作为商业或投资决策的唯一依据。请始终自行研究。*

---
**Tags:** `finance`, `crypto`, `bitcoin`, `trading`, `data-analysis`, `market-data`, `automation`, `investing`