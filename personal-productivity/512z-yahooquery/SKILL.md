---
name: yahooquery
description: 通过 yahooquery Python 库访问雅虎财经数据，包括实时定价、基本面、分析师估计、期权、新闻和历史数据。
description_en: "Access Yahoo Finance data including real-time pricing, fundamentals, analyst estimates, options, news, and historical data via the yahooquery Python library."
description_ar: "قم بالوصول إلى بيانات Yahoo Finance بما في ذلك التسعير في الوقت الفعلي والأساسيات وتقديرات المحللين والخيارات والأخبار والبيانات التاريخية عبر مكتبة yahooquery Python."
description_ms: "Akses data Yahoo Finance melalui pustaka yahooquery Python, termasuk harga masa nyata, asas, anggaran penganalisis, opsyen, berita dan data sejarah."
description_vi: "Truy cập dữ liệu Yahoo Finance qua thư viện yahooquery Python, bao gồm giá thời gian thực, dữ liệu cơ bản, ước tính của nhà phân tích, quyền chọn, tin tức và dữ liệu lịch sử."

---

# yahooquery Skill

Comprehensive access to Yahoo Finance data via the `yahooquery` Python library. This library provides programmatic access to nearly all Yahoo Finance endpoints, including real-time pricing, fundamentals, analyst estimates, options, news, and premium research.

## Core Classes

### 1. **Ticker** (Company-Specific Data)
The primary interface for retrieving data about one or more securities.

```python
from yahooquery import Ticker

# Single or multiple symbols
aapl = Ticker('AAPL')
tickers = Ticker('AAPL MSFT NVDA', asynchronous=True)
```

### 2. **Screener** (Predefined Stock Lists)
Access to pre-built screeners for discovering stocks by criteria.

```python
from yahooquery import Screener

s = Screener()
screeners = s.available_screeners  # List all available screeners
data = s.get_screeners(['day_gainers', 'most_actives'], count=10)
```

### 3. **Research** (Premium Subscription Required)
Access proprietary research reports and trade ideas.

```python
from yahooquery import Research

r = Research(username='you@email.com', password='password')
reports = r.reports(report_type='Analyst Report', report_date='Last Week')
trades = r.trades(trend='Bullish', term='Short term')
```

---

## Ticker Class: Data Modules

The `Ticker` class exposes dozens of data endpoints via properties and methods.

### 📊 **Financial Statements**
- `.income_statement(frequency='a', trailing=True)` - Income statement (annual/quarterly)
- `.balance_sheet(frequency='a', trailing=True)` - Balance sheet
- `.cash_flow(frequency='a', trailing=True)` - Cash flow statement
- `.all_financial_data(frequency='a')` - Combined financials + valuation measures
- `.valuation_measures` - EV/EBITDA, P/E, P/B, P/S across periods

### 📈 **Pricing & Market Data**
- `.price` - Current pricing, market cap, 52-week range
- `.history(period='1y', interval='1d', start=None, end=None)` - Historical OHLC
  - **period**: `1d`, `5d`, `1mo`, `3mo`, `6mo`, `1y`, `2y`, `5y`, `10y`, `ytd`, `max`
  - **interval**: `1m`, `2m`, `5m`, `15m`, `30m`, `60m`, `90m`, `1h`, `1d`, `5d`, `1wk`, `1mo`, `3mo`
- `.option_chain` - Full options chain (all expirations)

### 🔍 **Analysis & Estimates**
- `.calendar_events` - Next earnings date, EPS/revenue estimates
- `.earning_history` - Actual vs. estimated EPS (last 4 quarters)
- `.earnings` - Historical quarterly/annual earnings and revenue
- `.earnings_trend` - Analyst estimates for upcoming periods
- `.recommendation_trend` - Buy/Sell/Hold rating changes over time
- `.gradings` - Recent analyst upgrades/downgrades

### 🏢 **Company Fundamentals**
- `.asset_profile` - Address, industry, sector, business summary, officers
- `.company_officers` - Executives with compensation details
- `.summary_profile` - Condensed company information
- `.key_stats` - Forward P/E, profit margin, beta, shares outstanding
- `.financial_data` - Financial KPIs (ROE, ROA, debt-to-equity, margins)

### 👥 **Ownership & Governance**
- `.insider_holders` - List of insider holders and positions
- `.insider_transactions` - Recent buy/sell transactions by insiders
- `.institution_ownership` - Top institutional holders
- `.fund_ownership` - Top mutual fund holders
- `.major_holders` - Ownership summary (institutional %, insider %, float)

### 🌍 **ESG & Ratings**
- `.esg_scores` - Environmental, Social, Governance scores and controversies
- `.recommendation_rating` - Analyst consensus (Strong Buy → Strong Sell)

### 📰 **News & Insights**
- `.news()` - Recent news articles
- `.technical_insights` - Bullish/bearish technical patterns

### 💰 **Funds & ETFs Only**
- `.fund_holding_info` - Top holdings, bond/equity breakdown
- `.fund_performance` - Historical performance and returns
- `.fund_bond_holdings` / `.fund_bond_ratings` - Bond maturity and credit ratings
- `.fund_equity_holdings` - P/E, P/B, P/S for equity holdings

### 📊 **Other Modules**
- `.summary_detail` - Trading stats (day high/low, volume, avg volume)
- `.default_key_statistics` - Enterprise value, trailing P/E, forward P/E
- `.index_trend` - Performance relative to a benchmark index
- `.quote_type` - Security type, exchange, market

---

## Global Functions

```python
import yahooquery as yq

# Search
results = yq.search('NVIDIA')

# Market Data
market = yq.get_market_summary(country='US')  # Major indices snapshot
trending = yq.get_trending(country='US')  # Trending tickers

# Utilities
currencies = yq.get_currencies()  # List of supported currencies
exchanges = yq.get_exchanges()  # List of exchanges
rate = yq.currency_converter('USD', 'EUR')  # Exchange rate
```

---

## Configuration & Keyword Arguments

The `Ticker`, `Screener`, and `Research` classes accept these optional parameters:

### Performance & Reliability
- `asynchronous=True` - Make requests asynchronously (for multiple symbols)
- `max_workers=8` - Number of concurrent workers (when async)
- `retry=5` - Number of retry attempts
- `backoff_factor=0.3` - Exponential backoff between retries
- `status_forcelist=[429, 500, 502, 503, 504]` - HTTP codes to retry
- `timeout=5` - Request timeout in seconds

### Data Format & Validation
- `formatted=False` - If `True`, returns data with `{raw, fmt, longFmt}` structure
- `validate=True` - Validate symbols on instantiation (invalid → `.invalid_symbols`)
- `country='United States'` - Regional data/news (france, germany, canada, etc.)

### Network & Auth
- `proxies={'http': 'http://proxy:port'}` - HTTP/HTTPS proxy
- `user_agent='...'` - Custom user agent string
- `verify=True` - SSL certificate verification
- `username='you@email.com'` / `password='...'` - Yahoo Finance Premium login

### Advanced (Shared Sessions)
- `session=...` / `crumb=...` - Share auth between `Research` and `Ticker` instances

---

## Best Practices

### 1. **Async for Multiple Symbols**
```python
tickers = Ticker('AAPL MSFT NVDA TSLA', asynchronous=True)
prices = tickers.price  # Returns dict keyed by symbol
```

### 2. **Handling DataFrames**
Most financial methods return `pandas.DataFrame`. Convert for JSON output:
```python
df = aapl.income_statement()
print(df.to_json(orient='records', date_format='iso'))
```

### 3. **Historical Data - 1-Minute Intervals**
Yahoo limits 1-minute data to 7 days per request. For 30 days:
```python
tickers = Ticker('AAPL', asynchronous=True)
df = tickers.history(period='1mo', interval='1m')  # Makes 4 requests automatically
```

### 4. **Premium Users: Combining Research + Ticker**
```python
r = Research(username='...', password='...')
reports = r.reports(sector='Technology', investment_rating='Bullish')

# Reuse session for Ticker
tickers = Ticker('AAPL', session=r.session, crumb=r.crumb)
data = tickers.asset_profile
```

---

## Common Use Cases

### Portfolio Analysis
```python
portfolio = Ticker('AAPL MSFT NVDA', asynchronous=True)
summary = portfolio.summary_detail
earnings = portfolio.earnings
history = portfolio.history(period='1y')
```

### Screening & Discovery
```python
s = Screener()
gainers = s.get_screeners(['day_gainers'], count=20)
# Returns DataFrame with price, volume, % change, etc.
```

### Options Analysis
```python
nvda = Ticker('NVDA')
options = nvda.option_chain
# Filter for calls/puts, strikes, expirations
```

### Earnings Calendar
```python
tickers = Ticker('AAPL MSFT NVDA')
calendar = tickers.calendar_events
# Shows next earnings date + analyst estimates
```

---

## Reference Documentation

Full API docs at: `/Users/henryzha/.openclaw/workspace-research/skills/yahooquery/references/`

- `index.md` - Overview of classes and functions
- `ticker/` - Detailed breakdown of all Ticker methods
- `screener.md` - Screener class guide
- `research.md` - Research class (Premium)
- `keyword_arguments.md` - Complete list of configuration options
- `misc.md` - Global utility functions
- `advanced.md` - Sharing sessions between Research and Ticker

---

## Environment

- **Installation**: `python3 -m pip install yahooquery`
- **Dependencies**: pandas, requests-futures, tqdm, beautifulsoup4, lxml
- **Python Version**: 3.7+

---

## Notes

- Yahoo Finance may rate-limit or block requests. Use `retry`, `backoff_factor`, and `status_forcelist` for robustness.
- Premium features (Research class) require a paid Yahoo Finance Premium subscription.
- Data accuracy and availability depend on Yahoo Finance's upstream data providers.

---

## 中文说明

# yahooquery 技能

通过 `yahooquery` Python 库全面访问雅虎财经数据。该库提供对几乎所有雅虎财经端点的编程访问，包括实时定价、基本面、分析师估计、期权、新闻和高级研究。

## 核心类

### 1. **Ticker**（公司特定数据）
检索一个或多个证券数据的主要接口。

```python
from yahooquery import Ticker

# Single or multiple symbols
aapl = Ticker('AAPL')
tickers = Ticker('AAPL MSFT NVDA', asynchronous=True)
```

### 2. **Screener**（预定义股票列表）
访问预构建的筛选器，按条件发现股票。

```python
from yahooquery import Screener

s = Screener()
screeners = s.available_screeners  # List all available screeners
data = s.get_screeners(['day_gainers', 'most_actives'], count=10)
```

### 3. **Research**（需要高级订阅）
访问专有研究报告和交易建议。

```python
from yahooquery import Research

r = Research(username='you@email.com', password='password')
reports = r.reports(report_type='Analyst Report', report_date='Last Week')
trades = r.trades(trend='Bullish', term='Short term')
```

---

## Ticker 类：数据模块

`Ticker` 类通过属性和方法暴露数十个数据端点。

### 📊 **财务报表**
- `.income_statement(frequency='a', trailing=True)` - 利润表（年度/季度）
- `.balance_sheet(frequency='a', trailing=True)` - 资产负债表
- `.cash_flow(frequency='a', trailing=True)` - 现金流量表
- `.all_financial_data(frequency='a')` - 综合财务数据 + 估值指标
- `.valuation_measures` - 跨周期的 EV/EBITDA、P/E、P/B、P/S

### 📈 **定价与市场数据**
- `.price` - 当前定价、市值、52 周区间
- `.history(period='1y', interval='1d', start=None, end=None)` - 历史 OHLC
  - **period**：`1d`、`5d`、`1mo`、`3mo`、`6mo`、`1y`、`2y`、`5y`、`10y`、`ytd`、`max`
  - **interval**：`1m`、`2m`、`5m`、`15m`、`30m`、`60m`、`90m`、`1h`、`1d`、`5d`、`1wk`、`1mo`、`3mo`
- `.option_chain` - 完整期权链（所有到期日）

### 🔍 **分析与估计**
- `.calendar_events` - 下次财报日期、EPS/营收估计
- `.earning_history` - 实际 vs 估计 EPS（最近 4 个季度）
- `.earnings` - 历史季度/年度盈利和营收
- `.earnings_trend` - 即将到来周期的分析师估计
- `.recommendation_trend` - 随时间变化的买入/卖出/持有评级
- `.gradings` - 近期分析师上调/下调

### 🏢 **公司基本面**
- `.asset_profile` - 地址、行业、板块、业务摘要、高管
- `.company_officers` - 含薪酬详情的高管
- `.summary_profile` - 浓缩的公司信息
- `.key_stats` - 远期 P/E、利润率、贝塔、流通股数
- `.financial_data` - 财务 KPI（ROE、ROA、负债权益比、利润率）

### 👥 **持股与治理**
- `.insider_holders` - 内部持有人及持仓列表
- `.insider_transactions` - 内部人近期买卖交易
- `.institution_ownership` - 顶级机构持有人
- `.fund_ownership` - 顶级共同基金持有人
- `.major_holders` - 持股摘要（机构 %、内部人 %、流通量）

### 🌍 **ESG 与评级**
- `.esg_scores` - 环境、社会、治理评分及争议
- `.recommendation_rating` - 分析师共识（强烈买入 → 强烈卖出）

### 📰 **新闻与洞察**
- `.news()` - 近期新闻文章
- `.technical_insights` - 看涨/看跌技术形态

### 💰 **仅限基金与 ETF**
- `.fund_holding_info` - 顶级持仓、债券/股权细分
- `.fund_performance` - 历史表现与回报
- `.fund_bond_holdings` / `.fund_bond_ratings` - 债券到期与信用评级
- `.fund_equity_holdings` - 股权持仓的 P/E、P/B、P/S

### 📊 **其他模块**
- `.summary_detail` - 交易统计（日高/低、成交量、平均成交量）
- `.default_key_statistics` - 企业价值、滚动 P/E、远期 P/E
- `.index_trend` - 相对于基准指数的表现
- `.quote_type` - 证券类型、交易所、市场

---

## 全局函数

```python
import yahooquery as yq

# Search
results = yq.search('NVIDIA')

# Market Data
market = yq.get_market_summary(country='US')  # Major indices snapshot
trending = yq.get_trending(country='US')  # Trending tickers

# Utilities
currencies = yq.get_currencies()  # List of supported currencies
exchanges = yq.get_exchanges()  # List of exchanges
rate = yq.currency_converter('USD', 'EUR')  # Exchange rate
```

---

## 配置与关键字参数

`Ticker`、`Screener` 和 `Research` 类接受以下可选参数：

### 性能与可靠性
- `asynchronous=True` - 异步发起请求（用于多个符号）
- `max_workers=8` - 并发工作者数量（异步时）
- `retry=5` - 重试次数
- `backoff_factor=0.3` - 重试之间的指数退避
- `status_forcelist=[429, 500, 502, 503, 504]` - 要重试的 HTTP 代码
- `timeout=5` - 请求超时（秒）

### 数据格式与验证
- `formatted=False` - 若为 `True`，返回带 `{raw, fmt, longFmt}` 结构的数据
- `validate=True` - 实例化时验证符号（无效 → `.invalid_symbols`）
- `country='United States'` - 区域数据/新闻（france、germany、canada 等）

### 网络与认证
- `proxies={'http': 'http://proxy:port'}` - HTTP/HTTPS 代理
- `user_agent='...'` - 自定义 user agent 字符串
- `verify=True` - SSL 证书验证
- `username='you@email.com'` / `password='...'` - 雅虎财经高级版登录

### 高级（共享会话）
- `session=...` / `crumb=...` - 在 `Research` 和 `Ticker` 实例之间共享认证

---

## 最佳实践

### 1. **多符号使用异步**
```python
tickers = Ticker('AAPL MSFT NVDA TSLA', asynchronous=True)
prices = tickers.price  # Returns dict keyed by symbol
```

### 2. **处理 DataFrame**
大多数财务方法返回 `pandas.DataFrame`。转换以输出 JSON：
```python
df = aapl.income_statement()
print(df.to_json(orient='records', date_format='iso'))
```

### 3. **历史数据 - 1 分钟间隔**
雅虎将 1 分钟数据限制为每次请求 7 天。要获取 30 天：
```python
tickers = Ticker('AAPL', asynchronous=True)
df = tickers.history(period='1mo', interval='1m')  # Makes 4 requests automatically
```

### 4. **高级用户：组合 Research + Ticker**
```python
r = Research(username='...', password='...')
reports = r.reports(sector='Technology', investment_rating='Bullish')

# Reuse session for Ticker
tickers = Ticker('AAPL', session=r.session, crumb=r.crumb)
data = tickers.asset_profile
```

---

## 常见用例

### 投资组合分析
```python
portfolio = Ticker('AAPL MSFT NVDA', asynchronous=True)
summary = portfolio.summary_detail
earnings = portfolio.earnings
history = portfolio.history(period='1y')
```

### 筛选与发现
```python
s = Screener()
gainers = s.get_screeners(['day_gainers'], count=20)
# Returns DataFrame with price, volume, % change, etc.
```

### 期权分析
```python
nvda = Ticker('NVDA')
options = nvda.option_chain
# Filter for calls/puts, strikes, expirations
```

### 财报日历
```python
tickers = Ticker('AAPL MSFT NVDA')
calendar = tickers.calendar_events
# Shows next earnings date + analyst estimates
```

---

## 参考文档

完整 API 文档位于：`/Users/henryzha/.openclaw/workspace-research/skills/yahooquery/references/`

- `index.md` - 类和函数概览
- `ticker/` - 所有 Ticker 方法的详细分解
- `screener.md` - Screener 类指南
- `research.md` - Research 类（高级）
- `keyword_arguments.md` - 完整的配置选项列表
- `misc.md` - 全局工具函数
- `advanced.md` - 在 Research 和 Ticker 之间共享会话

---

## 环境

- **安装**：`python3 -m pip install yahooquery`
- **依赖**：pandas、requests-futures、tqdm、beautifulsoup4、lxml
- **Python 版本**：3.7+

---

## 备注

- 雅虎财经可能限制速率或阻止请求。使用 `retry`、`backoff_factor` 和 `status_forcelist` 增强稳健性。
- 高级功能（Research 类）需要付费的雅虎财经高级订阅。
- 数据准确性和可用性取决于雅虎财经的上游数据提供商。
