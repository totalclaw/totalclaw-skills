---
name: portfolio-tracker
description: |
  使用雅虎财经上的浏览器自动化自动化实时投资组合跟踪和分析。获取 Vish 27 只股票/ETF + 4 种加密货币的实时价格，更新投资组合-tracker.md，生成业绩摘要、赢家/输家、再平衡建议和市场新闻。用于：投资组合价值检查、绩效分析、每日/心跳更新、平均机会，或当用户提及股票、投资组合、投资或市场更新时。
description_en: "Automate real-time portfolio tracking and analysis using browser automation on Yahoo Finance. Fetch live prices for Vish's 27 stocks/ETFs + 4 cryptocurrencies, update portfolio-tracker.md, and generate performance summaries, winners/losers, rebalancing suggestions, and market news. Use for: portfolio value checks, performance analysis, daily/heartbeat updates, averaging opportunities, or when users mention stocks, portfolios, investments, or market updates."
description_ar: "أتمت تتبع وتحليل المحافظ الاستثمارية في الوقت الفعلي باستخدام أتمتة المتصفح على Yahoo Finance. احصل على أسعار فورية لـ 27 سهمًا/صندوقًا استثماريًا لدى Vish + 4 عملات مشفرة، وحدّث portfolio-tracker.md، وأنشئ ملخصات الأداء، والرابحين/الخاسرين، وتوصيات إعادة التوازن، وأخبار السوق. استخدمها من أجل: فحص قيمة المحفظة، وتحليل الأداء، والتحديثات اليومية/الدورية، وفرص المتوسط، أو عندما يذكر المستخدم الأسهم أو المحفظة أو الاستثمار أو تحديثات السوق."
description_ms: "Automatikkan penjejakan dan analisis portfolio masa nyata menggunakan automasi pelayar pada Yahoo Finance. Dapatkan harga masa nyata untuk 27 saham/ETF Vish + 4 mata wang kripto, kemas kini portfolio-tracker.md, jana ringkasan prestasi, pemenang/kalah, cadangan pengimbangan semula dan berita pasaran. Untuk: semakan nilai portfolio, analisis prestasi, kemas kini harian/debaran jantung, peluang purata, atau apabila pengguna menyebut saham, portfolio, pelaburan atau kemas kini pasaran."
description_vi: "Tự động hóa theo dõi và phân tích danh mục đầu tư thời gian thực bằng tự động hóa trình duyệt trên Yahoo Finance. Lấy giá thời gian thực của 27 cổ phiếu/ETF + 4 loại tiền mã hóa của Vish, cập nhật investment-portfolio-tracker.md, tạo tóm tắt hiệu suất, người thắng/kẻ thua, đề xuất tái cân bằng và tin tức thị trường. Dùng cho: kiểm tra giá trị danh mục, phân tích hiệu suất, cập nhật hàng ngày/nhịp tim, cơ hội trung bình, hoặc khi người dùng đề cập đến cổ phiếu, danh mục đầu tư, đầu tư hoặc cập nhật thị trường."

---

# Portfolio Tracker

## Quick Start
Run `portfolio update` or ask \"update my portfolio\" to fetch live prices via browser and generate analysis.

## Workflow
1. **Read holdings** from `references/portfolio-holdings.md`
2. **Browser automation**: Attach Chrome extension (profile=open-claw-chrome) to Yahoo Finance
3. **Fetch prices**: Snapshot ticker pages or portfolio view
4. **Update portfolio-tracker.md** with new values/performance
5. **Generate analysis**: Winners/losers, total value, suggestions

## Update Portfolio
```
1. browser action=tabs profile=open-claw-chrome (attach Yahoo Finance tab)
2. For each ticker in holdings:
   - browser navigate https://finance.yahoo.com/quote/[TICKER]
   - browser snapshot refs=aria (extract price, change, %change)
3. Parse snapshots, calculate values (shares * price)
4. edit portfolio-tracker.md with new table
5. Add analysis section (winners/losers, market summary)
```

**Crypto**: Use https://finance.yahoo.com/quote/BTC-USD etc.

## Analysis Patterns
- **Winners/Losers**: Top 5 +5% / -5%
- **Concentration Risk**: Flag if any position >15% total
- **Market Context**: S&P500/Nasdaq from ^GSPC/^IXIC snapshots
- **Suggestions**: Beaten-down positions (< -5% today)

## Structuring This Skill

[TODO: Choose the structure that best fits this skill's purpose. Common patterns:

**1. Workflow-Based** (best for sequential processes)
- Works well when there are clear step-by-step procedures
- Example: DOCX skill with "Workflow Decision Tree" -> "Reading" -> "Creating" -> "Editing"
- Structure: ## Overview -> ## Workflow Decision Tree -> ## Step 1 -> ## Step 2...

**2. Task-Based** (best for tool collections)
- Works well when the skill offers different operations/capabilities
- Example: PDF skill with "Quick Start" -> "Merge PDFs" -> "Split PDFs" -> "Extract Text"
- Structure: ## Overview -> ## Quick Start -> ## Task Category 1 -> ## Task Category 2...

**3. Reference/Guidelines** (best for standards or specifications)
- Works well for brand guidelines, coding standards, or requirements
- Example: Brand styling with "Brand Guidelines" -> "Colors" -> "Typography" -> "Features"
- Structure: ## Overview -> ## Guidelines -> ## Specifications -> ## Usage...

**4. Capabilities-Based** (best for integrated systems)
- Works well when the skill provides multiple interrelated features
- Example: Product Management with "Core Capabilities" -> numbered capability list
- Structure: ## Overview -> ## Core Capabilities -> ### 1. Feature -> ### 2. Feature...

Patterns can be mixed and matched as needed. Most skills combine patterns (e.g., start with task-based, add workflow for complex operations).

Delete this entire "Structuring This Skill" section when done - it's just guidance.]

## [TODO: Replace with the first main section based on chosen structure]

[TODO: Add content here. See examples in existing skills:
- Code samples for technical skills
- Decision trees for complex workflows
- Concrete examples with realistic user requests
- References to scripts/templates/references as needed]

## Resources

### references/portfolio-holdings.md
Vish's exact holdings (shares/amounts). Update manually when buying/selling.

### scripts/update-portfolio.py
Parses holdings, processes browser data (future: full automation).
