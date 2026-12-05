---
name: financial-overview
description: 获取企业完整的财务概况，包括余额、最近的交易、未清发票和即将到期的纳税义务。当用户询问其财务状况、仪表板、摘要或“我的业务进展如何？”时使用
description_en: >-
  Get a complete financial overview of your business, including balances, recent transactions, outstanding invoices and upcoming tax obligations. Used when users ask about their financials, dashboards, summaries, or "How is my business doing?"
description_ar: >-
  احصل على نظرة مالية كاملة لأعمالك، بما في ذلك الأرصدة والمعاملات الأخيرة والفواتير المستحقة والالتزامات الضريبية القادمة. يُستخدم عندما يسأل المستخدمون عن بياناتهم المالية، أو لوحات المعلومات، أو الملخصات، أو "كيف تسير أعمالي؟"
description_ms: >-
  Dapatkan gambaran kewangan lengkap perniagaan, termasuk baki, transaksi terkini, invois belum jelas dan obligasi cukai yang hampir tamat tempoh. Gunakan apabila pengguna bertanya tentang keadaan kewangan mereka, papan pemuka, ringkasan atau "bagaimana perniagaan saya?"
description_vi: "Lấy tổng quan tài chính đầy đủ của doanh nghiệp, bao gồm số dư, giao dịch gần đây, hóa đơn chưa thanh toán và nghĩa vụ thuế sắp đến hạn. Dùng khi người dùng hỏi về tình hình tài chính, bảng điều khiển, tóm tắt hoặc “doanh nghiệp của tôi đang thế nào?”"
version: 1.0.0
metadata:
  openclaw:
    emoji: "\U0001F4CA"
    homepage: https://norman.finance
    requires:
      mcp:
        - norman-finance
---

Provide a comprehensive financial overview by gathering data from multiple sources:

1. **Company details**: Call `get_company_details` to get the business name and context
2. **Current balance**: Call `get_company_balance` to show available funds
3. **Recent transactions**: Call `search_transactions` with a recent date range (last 30 days) to show cash flow
4. **Outstanding invoices**: Call `list_invoices` and highlight unpaid or overdue ones
5. **Tax status**: Call `get_vat_next_report` to show upcoming tax deadlines and `get_company_tax_statistics` for the tax overview

Present the information in a clear, structured format:

- Start with the company name and current balance
- Show a brief income vs expenses summary from recent transactions
- List any overdue invoices that need attention
- Highlight upcoming tax deadlines
- End with actionable recommendations (e.g., "You have 3 overdue invoices totaling X EUR")

Use EUR currency formatting. Be concise but thorough.
