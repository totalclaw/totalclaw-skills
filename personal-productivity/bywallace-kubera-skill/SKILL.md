---
name: kubera
description: |
  阅读和管理 Kubera.com 投资组合数据（净值、资产、债务、分配、持有）。当用户询问其财务状况、净资产、投资组合、投资、持股、资产配置或想要更新 Kubera 中的资产价值时使用。可与任何可以运行 Python 脚本的 AI 代理或 CLI 配合使用。
description_en: "Read and manage Kubera.com portfolio data (net worth, assets, debts, allocation, holdings). Use when users ask about their financial situation, net worth, portfolio, investments, holdings, asset allocation, or want to update asset values in Kubera. Works with any AI agent or CLI that can run Python scripts."
description_ar: "قراءة وإدارة بيانات محفظة Kubera.com (صافي القيمة، الأصول، الديون، التوزيع، الحيازات). يُستخدم عندما يسأل المستخدم عن وضعه المالي أو صافي ثروته أو محفظته أو استثماراته أو حيازاته أو توزيع أصوله، أو يريد تحديث قيمة الأصول في Kubera. يعمل مع أي وكيل ذكاء اصطناعي أو CLI يمكنه تشغيل سكربتات Python."
description_ms: "Baca dan urus data portfolio Kubera.com (nilai bersih, aset, hutang, peruntukan, pegangan). Digunakan apabila pengguna bertanya tentang keadaan kewangan, nilai bersih, portfolio, pelaburan, pegangan, peruntukan aset atau ingin mengemas kini nilai aset dalam Kubera. Boleh digunakan dengan mana-mana agen AI atau CLI yang boleh menjalankan skrip Python."
description_vi: "Đọc và quản lý dữ liệu danh mục đầu tư Kubera.com (giá trị ròng, tài sản, nợ, phân bổ, nắm giữ). Dùng khi người dùng hỏi về tình hình tài chính, giá trị ròng, danh mục đầu tư, đầu tư, cổ phần nắm giữ, phân bổ tài sản hoặc muốn cập nhật giá trị tài sản trong Kubera. Có thể dùng với bất kỳ AI agent hoặc CLI nào chạy được script Python."

---

# Kubera

Query and update portfolio data via the [Kubera API](https://www.kubera.com).

## Setup

Set environment variables:
```bash
export KUBERA_API_KEY="your-api-key"
export KUBERA_SECRET="your-api-secret"
```

Generate keys at **Kubera Settings > API**. Read-only is recommended unless updates are needed.

## Usage

Run `scripts/kubera.py` with a subcommand:

```bash
# List portfolios
python3 scripts/kubera.py portfolios

# Net worth summary with allocation + top holdings
python3 scripts/kubera.py summary

# Full portfolio JSON (for detailed analysis)
python3 scripts/kubera.py json

# List assets, optionally filter by sheet or sort
python3 scripts/kubera.py assets --sheet Crypto --sort value

# Search assets by name/ticker/account
python3 scripts/kubera.py search "shopify"

# Update an asset (requires write permission + --confirm flag)
python3 scripts/kubera.py update <ITEM_ID> --value 5000 --confirm
```

Use `--json` on `summary`, `assets`, `search`, or `portfolios` for machine-readable output. Use `json` subcommand for the complete raw API response.

For multi-portfolio accounts, pass `--portfolio <ID>`. Single-portfolio accounts auto-select.

## Rate Limits

- 30 req/min, 100/day (Essentials) or 1,000/day (Black)
- Cache `json` output when running multiple queries in a session

## API Details

See [references/api.md](references/api.md) for authentication, endpoints, and object schemas.
