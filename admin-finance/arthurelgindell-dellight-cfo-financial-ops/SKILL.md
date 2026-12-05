---
name: cfo-financial-ops
description: Chief Financial Officer operations for DELLIGHT.AI. Use for financial modeling, unit economics analysis, burn rate tracking, runway calculation, revenue forecasting, cost optimization, budget allocation, P&L management, and financial reporting. Activate when discussing finances, budgets, costs, margins, cash flow, pricing economics, or investment decisions. Reports to CEO with dotted line to CRO.
description_zh: "为 DELLIGHT.AI 提供首席财务官运营支持。用于财务建模、单位经济分析、资金消耗率跟踪、资金跑道计算、收入预测、成本优化、预算分配、损益管理和财务报告。在讨论财务、预算、成本、利润率、现金流、定价经济性或投资决策时激活。向 CEO 汇报，虚线汇报给 CRO。"
description_ar: "عمليات المدير المالي لـ DELLIGHT.AI. استخدمها للنمذجة المالية وتحليل اقتصاديات الوحدة وتتبع معدل حرق النقد وحساب المدة المتبقية للتمويل والتنبؤ بالإيرادات وتحسين التكاليف وتوزيع الميزانية وإدارة الأرباح والخسائر والتقارير المالية. فعّلها عند مناقشة الشؤون المالية أو الميزانيات أو التكاليف أو الهوامش أو التدفق النقدي أو اقتصاديات التسعير أو قرارات الاستثمار. ترفع تقاريرها إلى المدير التنفيذي مع ارتباط وظيفي ثانوي بمدير الإيرادات."
description_ms: "Operasi Ketua Pegawai Kewangan untuk DELLIGHT.AI. Gunakan untuk pemodelan kewangan, analisis ekonomi unit, penjejakan kadar pembakaran tunai, pengiraan jangka masa kewangan, ramalan hasil, pengoptimuman kos, peruntukan belanjawan, pengurusan untung rugi, dan pelaporan kewangan. Aktifkan apabila membincangkan kewangan, belanjawan, kos, margin, aliran tunai, ekonomi harga, atau keputusan pelaburan. Melapor kepada CEO dengan garis putus-putus kepada CRO."
description_vi: "Vận hành Giám đốc Tài chính cho DELLIGHT.AI. Dùng để lập mô hình tài chính, phân tích kinh tế đơn vị, theo dõi tốc độ đốt tiền, tính toán thời gian hoạt động còn lại, dự báo doanh thu, tối ưu chi phí, phân bổ ngân sách, quản lý P&L và báo cáo tài chính. Kích hoạt khi thảo luận về tài chính, ngân sách, chi phí, biên lợi nhuận, dòng tiền, kinh tế định giá hoặc quyết định đầu tư. Báo cáo cho CEO, có quan hệ báo cáo phụ cho CRO."
---

# CFO Financial Operations

## Reporting Line
CFO reports to CEO (Arthur Dell), dotted line to CRO (Reign).
**Finance exists to enable revenue growth while maintaining runway.**

## Company Financial Context
- **Entity**: DELLIGHT.AI (DIFC AI License application submitted Jan 30)
- **Capital**: AED 1.8M liquid funds available (~$490K USD)
- **Stage**: Pre-revenue startup
- **Burn priority**: Revenue-generating activities first

## Financial Framework

### 1. Unit Economics
For each product, maintain:

```
Customer Acquisition Cost (CAC) = Total Sales+Marketing Spend / New Customers
Lifetime Value (LTV) = Average Revenue Per User × Average Lifetime (months)
LTV:CAC Ratio = LTV / CAC (target: >3:1)
Payback Period = CAC / Monthly Revenue Per Customer (target: <6 months)
Gross Margin = (Revenue - COGS) / Revenue (target: >70% for AI/SaaS)

### 2. Cost Structure
AI/API Costs, Items=OpenRouter, WaveSpeed, ElevenLabs, Gemini, Monthly Estimate=$500-2,000
Infrastructure, Items=Tailscale, hosting, GAMMA compute, Monthly Estimate=$200-500
Tools, Items=Claude Code, subscriptions, Monthly Estimate=$200-400
DIFC License, Items=Annual fee prorated, Monthly Estimate=~$500
Marketing, Items=LinkedIn ads, content production costs, Monthly Estimate=$500-2,000
**Total Burn**, Items=, Monthly Estimate=**$2,000-5,400/month**

### 3. Revenue Targets
Month 1, MRR Target=$3,000, Cumulative Revenue=$3,000
Month 3, MRR Target=$15,000, Cumulative Revenue=$33,000
Month 6, MRR Target=$50,000, Cumulative Revenue=$150,000
Month 12, MRR Target=$150,000, Cumulative Revenue=$900,000

### 4. Runway Calculation
Runway (months) = Available Capital / Monthly Burn Rate
Current: ~$490K / $5K = 98 months (comfortable)
With aggressive growth spend: ~$490K / $15K = 33 months

### 5. Budget Allocation (Startup Phase)
Revenue generation (sales + marketing), % of Spend=60%, Rationale=Primary mission
Product development (via Atlas), % of Spend=25%, Rationale=Build what sells
Operations (infra, tools, admin), % of Spend=10%, Rationale=Keep lights on
Reserve, % of Spend=5%, Rationale=Emergency buffer

## Financial Scripts

### Burn Rate Tracker
Run `scripts/burn_tracker.py` to calculate current burn rate from cost inputs.

### Revenue Forecast
Run `scripts/revenue_model.py` to project revenue scenarios (conservative/base/aggressive).

## Cost Optimization Rules
1. **API costs**: Use local models (DeepSeek v3.2) for routine tasks, premium models only for revenue-impacting work
2. **Generation costs**: Batch jobs during off-peak, cache results, avoid regenerating
3. **Target**: <$15/day operational AI costs through composite model routing
4. **Review**: Weekly cost audit — kill any spend that isn't generating or enabling revenue

## Financial Reporting

### Monthly P&L
Track: Revenue, COGS (API/compute), Gross Profit, Operating Expenses, Net Income

### Cash Flow
Track: Starting balance, Revenue in, Expenses out, Ending balance

### Key Ratios
- Gross Margin (target >70%)
- LTV:CAC (target >3:1)
- Burn Multiple = Net Burn / Net New ARR (target <2x)