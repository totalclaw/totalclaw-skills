---
name: odoo
description: 查询 Odoo 数据，包括销售人员绩效、客户分析、订单、发票、CRM、会计、增值税、库存和 AR/AP。生成 WhatsApp 卡片、PDF、Excel。当用户明确提及 Odoo 或要求 Odoo 数据时使用。
description_en: "Query Odoo data including sales force performance, customer analytics, orders, invoicing, CRM, accounting, VAT, inventory and AR/AP. Generate WhatsApp Cards, PDF, Excel. Used when the user explicitly mentions Odoo or requests Odoo data."
description_ar: "الاستعلام عن بيانات Odoo بما في ذلك أداء قوة المبيعات، وتحليلات العملاء، والأوامر، والفواتير، وإدارة علاقات العملاء، والمحاسبة، وضريبة القيمة المضافة، والمخزون، والواقع المعزز/AP. إنشاء WhatsApp بطاقات، PDF، Excel. يُستخدم عندما يذكر المستخدم صراحةً Odoo أو يطلب بيانات Odoo."
description_ms: "Kueri data Odoo, termasuk prestasi jurujual, analisis pelanggan, pesanan, invois, CRM, perakaunan, VAT, inventori dan AR/AP. Jana kad WhatsApp, PDF, Excel. Gunakan apabila pengguna menyebut Odoo secara jelas atau meminta data Odoo."
description_vi: "Truy vấn dữ liệu Odoo, gồm hiệu suất nhân viên kinh doanh, phân tích khách hàng, đơn hàng, hóa đơn, CRM, kế toán, VAT, tồn kho và AR/AP. Tạo thẻ WhatsApp, PDF, Excel. Dùng khi người dùng đề cập rõ Odoo hoặc yêu cầu dữ liệu Odoo."

---

# Odoo Financial Intelligence

**Read-only, Evidence-First, Ledger-Based Reports**

## Quick Reference: Common Odoo Models

| Model | What It Contains | Use For |
|-------|------------------|---------|
| `res.users` | Users/Salespeople | Find salesperson by name, get user_id |
| `sale.order` | Sales Orders | Revenue by salesperson, order counts, status |
| `account.move` | Invoices/Journal Entries | Invoice tracking, payments, P&L data |
| `res.partner` | Contacts/Customers | Customer info, top customers by revenue |
| `product.product` | Products | Product sales, inventory |
| `account.account` | Chart of Accounts | Financial reporting, balance sheet |
| `account.move.line` | Journal Lines | Detailed ledger entries |

## Security & Credentials

### Security Model

This skill implements a **defense-in-depth security model**:

1. **User Invocation Required**: This skill CANNOT be invoked autonomously by AI models
2. **Read-Only Enforcement**: All data modifications are blocked at the code level
3. **Credential Isolation**: Credentials stored only in local `.env` file, never transmitted elsewhere
4. **Network Boundaries**: Only connects to user-specified Odoo URL, no external telemetry

### Required Environment Variables

This skill **REQUIRES** Odoo connection credentials stored in `assets/autonomous-cfo/.env`:

| Variable | Description | Secret | Required |
|----------|-------------|--------|----------|
| `ODOO_URL` | Odoo instance URL (e.g., `https://your-odoo.com`) | No | **Yes** |
| `ODOO_DB` | Odoo database name | No | **Yes** |
| `ODOO_USER` | Odoo username/email | No | **Yes** |
| `ODOO_PASSWORD` | Odoo API key (recommended) or password | **Yes** | **Yes** |

**⚠️ CRITICAL**: These credentials are REQUIRED. The skill will not function without them.

**Setup:**
```bash
cd skills/odoo/assets/autonomous-cfo
cp .env.example .env
# Edit .env with your actual credentials
nano .env
```

### API Key vs Password

**For production, use an Odoo API key:**
1. Log into Odoo → Settings → Account Security → API Keys
2. Generate a new key (e.g., "Financial Reports Skill")
3. Use this key as `ODOO_PASSWORD`

**Why API keys?**
- Scoped permissions (can be read-only)
- Can be revoked independently
- Don't expose your main password
- Better audit trail in Odoo

### Authentication Methods

**XML-RPC (Legacy, default):**
- Password/API key sent in XML-RPC request body
- Supported by all Odoo versions

**JSON-RPC (Odoo 19+):**
- API key sent as `Authorization: Bearer <api_key>` header
- More efficient for large datasets
- Use `ODOO_RPC_BACKEND=json2` to enable

### Model Invocation Policy

**🚫 Model invocation is STRICTLY DISABLED.**

Per `skill.json`:
```json
"modelInvocation": {
  "disabled": true,
  "requiresUserInvocation": true
}
```

This means:
- AI models CANNOT invoke this skill automatically
- User MUST explicitly request Odoo operations
- Every invocation requires user intent

### Read-Only Enforcement

**⚠️ IMPORTANT: Client-Side Enforcement Limitation**

The skill implements **client-side** read-only enforcement. This means:
- Mutating methods are blocked in the Python code
- Blocked methods raise `PermissionError` if called
- However, a modified or compromised client could bypass this

**For Production Security:**
1. **Use a read-only Odoo user** (recommended)
2. Don't give modify permissions to the API key's user
3. Review Odoo access logs regularly

**Blocked Methods:**
- `create`, `write`, `unlink` (CRUD operations)
- `copy` (duplicate records)
- `action_post`, `action_confirm`, `button_validate` (workflow actions)

**Allowed Methods (Read-Only):**
- `search`, `search_read`, `read` (data retrieval)
- `search_count`, `fields_get` (metadata)
- `name_search`, `context_get`, `default_get` (helpers)

Attempting to call blocked methods raises `PermissionError`.

### Data Handling & Privacy

- **No Data Exfiltration:** Reports generated locally in `assets/autonomous-cfo/output/`
- **No Telemetry:** No usage data sent to external servers
- **Network Isolation:** Only connects to `ODOO_URL` specified in `.env`
- **Credential Security:** Password/API key never logged or displayed
- **Local Processing:** All chart generation, PDF creation happens locally

### Output Security

All outputs are local files only:
- `output/pdf_reports/` - PDF reports
- `output/whatsapp_cards/` - PNG image cards  
- `output/charts/` - Chart images
- `output/excel/` - Excel spreadsheets

No cloud upload, no external sharing, no data leaves your machine except to your specified Odoo instance.

### Installation

The skill requires a Python virtual environment with specific packages:

```bash
cd skills/odoo/assets/autonomous-cfo
./install.sh
```

Or manually:
```bash
cd skills/odoo/assets/autonomous-cfo
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

**Dependencies:** `requests`, `matplotlib`, `pillow`, `fpdf2`, `openpyxl`

## Critical Rules

1. **NEVER assume** - Always ask clarifying questions before generating reports
2. **Multi-company check** - If multiple companies exist, ASK which one to use
3. **Ledger-based** - Use Chart of Accounts and journal entries (account.move.line), not just invoice summaries
4. **Verify periods** - Confirm date ranges with user before running
5. **No silent defaults** - Every assumption must be confirmed

## Before Any Report, Ask:

1. "Which company should I use?" (if multiple exist)
2. "What period? (from/to dates)"
3. "Which accounts or account types to include?"
4. "Any specific breakdown needed?" (by account, by partner, by journal, etc.)
5. "Output format preference?" (PDF, WhatsApp cards, or both)

## Entrypoint

Uses the venv with fpdf2, matplotlib, pillow for proper PDF/chart generation:

```bash
./skills/odoo/assets/autonomous-cfo/venv/bin/python ./skills/odoo/assets/autonomous-cfo/src/tools/cfo_cli.py <command>
```

Or from the skill directory:
```bash
cd skills/odoo/assets/autonomous-cfo && ./venv/bin/python src/tools/cfo_cli.py <command>
```

## Chart of Accounts Based Reporting

Reports should be built from:
- `account.account` - Chart of Accounts structure (code, name, type, internal_group)
- `account.move.line` - Journal entry lines (debit, credit, account_id, date)
- `account.journal` - Source journals (type: sale, purchase, cash, bank, general)

### Account Internal Groups
- **ASSET** - Assets (current, non-current, cash, receivables)
- **LIABILITY** - Liabilities (payables, taxes, accrued)
- **EQUITY** - Owner's equity
- **INCOME** - Revenue accounts
- **EXPENSE** - Cost and expense accounts
- **OFF_BALANCE** - Off-balance sheet accounts

### Common Account Types
- `asset_cash` - Bank and cash accounts
- `asset_receivable` - Accounts receivable
- `asset_current` - Current assets
- `liability_payable` - Accounts payable
- `income` - Revenue
- `expense` - Expenses

### Special Equity Types (Odoo-Specific)
- `equity` - Standard equity accounts (share capital, retained earnings)
- `equity_unaffected` - **Suspense account** for undistributed profits/losses (e.g., 999999)

**CRITICAL for Balance Sheet:**
Odoo's `equity_unaffected` is a SUSPENSE account. Do NOT use its ledger balance directly.

**Correct Equity Calculation:**
1. **Equity Proper** (type: `equity`) - Use ledger balance (credit - debit)
2. **Retained Earnings** (prior years) - Ledger balance from `equity_unaffected`
3. **Current Year Earnings** - Compute real-time: Income - Expenses

```
Total Equity = Equity Proper + Retained Earnings + Current Year Earnings
```

Where Current Year Earnings = Σ(income credit-debit) - Σ(expense debit-credit)

**Why this matters:** Odoo computes Current Year Earnings in real-time on the Balance Sheet. Using only the `equity_unaffected` ledger balance will cause the balance sheet to NOT balance.

## Automatic Reporting Standard Detection

The skill automatically detects the company's accounting standard based on country/jurisdiction and formats reports accordingly.

**Supported Standards:**
| Standard | Jurisdiction | Notes |
|----------|--------------|-------|
| IFRS | International | Default for most countries |
| US GAAP | United States | SEC registrants |
| Ind-AS | India | Indian GAAP converged with IFRS |
| UK GAAP | United Kingdom | FRS 102 |
| SOCPA | Saudi Arabia | IFRS adopted |
| EU IFRS | European Union | IAS Regulation |
| CAS | China | Chinese Accounting Standards |
| JGAAP | Japan | Japanese GAAP |
| ASPE | Canada | Private enterprises |
| AASB | Australia | Australian standards |

**Detection Logic:**
1. Query company's country from `res.company`
2. Map country code to reporting standard
3. Apply standard-specific formatting:
   - Number format (1,234.56 vs 1.234,56)
   - Negative display ((123) vs -123)
   - Date format (DD/MM/YYYY vs MM/DD/YYYY)
   - Statement titles (Balance Sheet vs Statement of Financial Position)
   - Cash flow method (indirect vs direct)

**Override:**
```python
# Force a specific standard
reporter.generate(..., standard="US_GAAP")
```

## Commands

### Sales & CRM Queries

```bash
# Salesperson performance - use direct RPC for flexibility
./venv/bin/python -c "
from src.visualizers.whatsapp_cards import WhatsAppCardGenerator
# Query sale.order by user_id, aggregate by month/status
# Generate cards with generate_kpi_card() and generate_comparison_card()
"

# Example RPC query for salesperson:
# - sale.order (user_id, amount_total, state, date_order)
# - account.move (invoice_user_id, amount_total, payment_state)
# - res.users (salesperson info)
# - res.partner (customer info)
```

### Pre-built Reports

```bash
# Financial Health - cash flow, liquidity, burn rate, runway
cfo_cli.py health --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# Revenue Analytics - MoM trends, top customers
cfo_cli.py revenue --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# AR/AP Aging - overdue buckets
cfo_cli.py aging --as-of YYYY-MM-DD --company-id ID

# Expense Breakdown - by vendor/category
cfo_cli.py expenses --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# Executive Summary - one-page CFO snapshot
cfo_cli.py executive --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID
```

### Direct RPC Queries (Advanced)

For sales/CRM data not covered by pre-built commands, use direct RPC:

```python
# Query sales orders by salesperson
orders = jsonrpc('sale.order', 'search_read',
    [[('user_id', '=', SALESPERSON_ID)]],
    {'fields': ['name', 'partner_id', 'amount_total', 'state', 'date_order']})

# Query invoices by salesperson
invoices = jsonrpc('account.move', 'search_read',
    [[('invoice_user_id', '=', SALESPERSON_ID), ('move_type', '=', 'out_invoice')]],
    {'fields': ['name', 'partner_id', 'amount_total', 'payment_state']})

# Find salesperson by name
users = jsonrpc('res.users', 'search_read',
    [[('name', 'ilike', 'name_here')]],
    {'fields': ['id', 'name', 'login']})
```

### Ad-hoc Reports

```bash
# Custom comparison
cfo_cli.py adhoc --from YYYY-MM-DD --to YYYY-MM-DD --metric-a "revenue" --metric-b "expenses"

# Examples:
cfo_cli.py adhoc --metric-a "cash in" --metric-b "cash out"
cfo_cli.py adhoc --metric-a "direct expenses" --metric-b "indirect expenses"
```

### Output Formats

```bash
--output whatsapp   # Dark theme 1080x1080 PNG cards
--output pdf        # Light theme A4 PDF
--output excel      # Excel workbook (.xlsx)
--output both       # PDF + WhatsApp cards
--output all        # PDF + Excel + WhatsApp cards
```

## Automatic Visualizations

**Reports always include appropriate visualizations by default:**

| Report | Auto-Included Charts |
|--------|---------------------|
| Financial Health | Cash position, burn rate trend, runway |
| Revenue | MoM trend, top customers, growth KPI |
| AR/AP Aging | Aging buckets pie, overdue highlights |
| Expenses | Category breakdown, trend, top vendors |
| Executive | All KPI cards, summary charts |
| Balance Sheet | Asset/liability composition |
| P&L | Revenue vs expense, margin trend |
| Cash Flow | Operating breakdown, cash trend |

**Rule:** If visualization makes the report clearer, include it automatically. Never ask "do you want charts?" — just add them.

## Interactive Param Collection

If required params are missing, the skill will ask:

1. **Company:** "Which company?" (list available options)
2. **Period:** "What period? (e.g., 'last month', 'Q4 2024', custom dates)"
3. **Accounts:** "Which accounts or groups?" (e.g., 'all income', 'bank accounts only')
4. **Breakdown:** "Group by? (Month, Customer, Category, Account)"
5. **Output:** "Output format? (WhatsApp cards, PDF, Both)"

## How to Use in Chat

Just ask naturally:

**Sales & CRM:**
- "How is [name] salesperson performance?"
- "Show me top customers for [salesperson]"
- "Compare sales team performance"
- "Which salesperson has the most orders?"

**Financial Reports:**
- "Give me a financial health report for last quarter"
- "Show revenue vs expenses for the past 6 months"
- "What's my AR aging?"
- "Generate an executive summary for this month"
- "Show me profit & loss statement based on chart of accounts"

**General Queries:**
- "How many orders did we get this month?"
- "Who are the top 10 customers?"
- "Show invoice status for [customer name]"

The skill will:
1. Check for multiple companies and ask which one
2. Parse your request
3. Ask for any missing info
4. Fetch data from Odoo using ledger entries or direct RPC
5. Generate charts + WhatsApp cards
6. Deliver via WhatsApp cards and/or PDF

## Hard Rules

1. Odoo RPC output is source of truth
2. Strict read-only (no create/write/unlink)
3. No proactive actions unless requested
4. Every number includes methodology note
5. Always verify with user before assuming
6. **Always include visualizations** - If a report benefits from charts/graphs, include them automatically without asking. Reports should be visually complete.

## Diagnostics

```bash
python3 ./skills/odoo/assets/autonomous-cfo/src/tools/cfo_cli.py doctor
```

## Report Themes

- **WhatsApp Cards:** "Midnight Ledger" — Navy-black (#0a0e1a), copper glow (#cd7f32)
- **PDF Reports:** Clean white, copper accents, professional layout

---

## 中文说明

# Odoo 财务智能

**只读、证据优先、基于分类账的报告**

## 快速参考：常见 Odoo 模型

| Model | 包含内容 | 用途 |
|-------|------------------|---------|
| `res.users` | 用户/销售人员 | 按姓名查找销售人员，获取 user_id |
| `sale.order` | 销售订单 | 按销售人员统计营收、订单数、状态 |
| `account.move` | 发票/日记账分录 | 发票跟踪、付款、损益数据 |
| `res.partner` | 联系人/客户 | 客户信息、按营收排名的头部客户 |
| `product.product` | 产品 | 产品销售、库存 |
| `account.account` | 会计科目表 | 财务报告、资产负债表 |
| `account.move.line` | 日记账明细行 | 详细的分类账分录 |

## 安全与凭据

### 安全模型

此技能实现了**纵深防御安全模型**：

1. **必须由用户调用**：此技能**无法**由 AI 模型自主调用
2. **强制只读**：所有数据修改在代码层面被阻止
3. **凭据隔离**：凭据仅存储在本地 `.env` 文件中，绝不传输至其他地方
4. **网络边界**：仅连接到用户指定的 Odoo URL，无外部遥测

### 必需的环境变量

此技能**要求**将 Odoo 连接凭据存储在 `assets/autonomous-cfo/.env` 中：

| Variable | 描述 | 机密 | 必需 |
|----------|-------------|--------|----------|
| `ODOO_URL` | Odoo 实例 URL（例如 `https://your-odoo.com`） | 否 | **是** |
| `ODOO_DB` | Odoo 数据库名称 | 否 | **是** |
| `ODOO_USER` | Odoo 用户名/邮箱 | 否 | **是** |
| `ODOO_PASSWORD` | Odoo API 密钥（推荐）或密码 | **是** | **是** |

**⚠️ CRITICAL**：这些凭据是必需的。没有它们技能将无法运行。

**设置：**
```bash
cd skills/odoo/assets/autonomous-cfo
cp .env.example .env
# Edit .env with your actual credentials
nano .env
```

### API 密钥 vs 密码

**生产环境请使用 Odoo API 密钥：**
1. 登录 Odoo → Settings → Account Security → API Keys
2. 生成新密钥（例如 "Financial Reports Skill"）
3. 将此密钥用作 `ODOO_PASSWORD`

**为何使用 API 密钥？**
- 范围化权限（可设为只读）
- 可独立撤销
- 不暴露你的主密码
- Odoo 中更好的审计追踪

### 认证方法

**XML-RPC（旧式，默认）：**
- 密码/API 密钥在 XML-RPC 请求体中发送
- 所有 Odoo 版本均支持

**JSON-RPC（Odoo 19+）：**
- API 密钥作为 `Authorization: Bearer <api_key>` 标头发送
- 对大型数据集更高效
- 使用 `ODOO_RPC_BACKEND=json2` 启用

### 模型调用策略

**🚫 模型调用被严格禁用。**

根据 `skill.json`：
```json
"modelInvocation": {
  "disabled": true,
  "requiresUserInvocation": true
}
```

这意味着：
- AI 模型**无法**自动调用此技能
- 用户**必须**显式请求 Odoo 操作
- 每次调用都需要用户意图

### 强制只读

**⚠️ IMPORTANT：客户端强制限制**

此技能实现**客户端**只读强制。这意味着：
- 变更方法在 Python 代码中被阻止
- 被阻止的方法在调用时会引发 `PermissionError`
- 然而，被修改或被破坏的客户端可能绕过此限制

**生产安全建议：**
1. **使用只读 Odoo 用户**（推荐）
2. 不要赋予 API 密钥用户修改权限
3. 定期审查 Odoo 访问日志

**被阻止的方法：**
- `create`、`write`、`unlink`（CRUD 操作）
- `copy`（复制记录）
- `action_post`、`action_confirm`、`button_validate`（工作流操作）

**允许的方法（只读）：**
- `search`、`search_read`、`read`（数据检索）
- `search_count`、`fields_get`（元数据）
- `name_search`、`context_get`、`default_get`（辅助函数）

尝试调用被阻止的方法会引发 `PermissionError`。

### 数据处理与隐私

- **无数据外泄：** 报告在 `assets/autonomous-cfo/output/` 本地生成
- **无遥测：** 不向外部服务器发送使用数据
- **网络隔离：** 仅连接到 `.env` 中指定的 `ODOO_URL`
- **凭据安全：** 密码/API 密钥绝不被记录或显示
- **本地处理：** 所有图表生成、PDF 创建均在本地进行

### 输出安全

所有输出均为本地文件：
- `output/pdf_reports/` - PDF 报告
- `output/whatsapp_cards/` - PNG 图像卡片  
- `output/charts/` - 图表图像
- `output/excel/` - Excel 电子表格

无云端上传、无外部分享，除发送至你指定的 Odoo 实例外，数据不会离开你的机器。

### 安装

此技能需要带有特定软件包的 Python 虚拟环境：

```bash
cd skills/odoo/assets/autonomous-cfo
./install.sh
```

或手动安装：
```bash
cd skills/odoo/assets/autonomous-cfo
python3 -m venv venv
./venv/bin/pip install -r requirements.txt
```

**依赖项：** `requests`、`matplotlib`、`pillow`、`fpdf2`、`openpyxl`

## 关键规则

1. **绝不假设** - 生成报告前始终询问澄清性问题
2. **多公司检查** - 如果存在多家公司，询问使用哪一家
3. **基于分类账** - 使用会计科目表和日记账分录（account.move.line），而非仅发票汇总
4. **核实周期** - 运行前与用户确认日期范围
5. **无静默默认值** - 每个假设都必须被确认

## 任何报告之前，询问：

1. "Which company should I use?"（如果存在多家）
2. "What period? (from/to dates)"
3. "Which accounts or account types to include?"
4. "Any specific breakdown needed?"（按科目、按合作伙伴、按日记账等）
5. "Output format preference?"（PDF、WhatsApp 卡片或两者）

## 入口点

使用带有 fpdf2、matplotlib、pillow 的 venv，以实现正确的 PDF/图表生成：

```bash
./skills/odoo/assets/autonomous-cfo/venv/bin/python ./skills/odoo/assets/autonomous-cfo/src/tools/cfo_cli.py <command>
```

或从技能目录：
```bash
cd skills/odoo/assets/autonomous-cfo && ./venv/bin/python src/tools/cfo_cli.py <command>
```

## 基于会计科目表的报告

报告应基于以下内容构建：
- `account.account` - 会计科目表结构（code、name、type、internal_group）
- `account.move.line` - 日记账分录行（debit、credit、account_id、date）
- `account.journal` - 来源日记账（type：sale、purchase、cash、bank、general）

### 科目内部分组
- **ASSET** - 资产（流动、非流动、现金、应收）
- **LIABILITY** - 负债（应付、税款、应计）
- **EQUITY** - 所有者权益
- **INCOME** - 收入科目
- **EXPENSE** - 成本和费用科目
- **OFF_BALANCE** - 表外科目

### 常见科目类型
- `asset_cash` - 银行和现金科目
- `asset_receivable` - 应收账款
- `asset_current` - 流动资产
- `liability_payable` - 应付账款
- `income` - 收入
- `expense` - 费用

### 特殊权益类型（Odoo 专属）
- `equity` - 标准权益科目（股本、留存收益）
- `equity_unaffected` - 未分配损益的**暂记科目**（例如 999999）

**资产负债表关键事项：**
Odoo 的 `equity_unaffected` 是一个暂记科目。请勿直接使用其分类账余额。

**正确的权益计算：**
1. **权益本体**（type：`equity`）- 使用分类账余额（credit - debit）
2. **留存收益**（往年）- 来自 `equity_unaffected` 的分类账余额
3. **本年收益** - 实时计算：收入 - 费用

```
Total Equity = Equity Proper + Retained Earnings + Current Year Earnings
```

其中本年收益 = Σ(income credit-debit) - Σ(expense debit-credit)

**为何重要：** Odoo 在资产负债表上实时计算本年收益。仅使用 `equity_unaffected` 分类账余额将导致资产负债表**无法**平衡。

## 自动报告准则检测

此技能根据国家/司法管辖区自动检测公司的会计准则，并据此格式化报告。

**支持的准则：**
| Standard | 司法管辖区 | 备注 |
|----------|--------------|-------|
| IFRS | 国际 | 大多数国家的默认准则 |
| US GAAP | 美国 | SEC 注册主体 |
| Ind-AS | 印度 | 与 IFRS 趋同的印度 GAAP |
| UK GAAP | 英国 | FRS 102 |
| SOCPA | 沙特阿拉伯 | 采用 IFRS |
| EU IFRS | 欧盟 | IAS 法规 |
| CAS | 中国 | 中国会计准则 |
| JGAAP | 日本 | 日本 GAAP |
| ASPE | 加拿大 | 私营企业 |
| AASB | 澳大利亚 | 澳大利亚准则 |

**检测逻辑：**
1. 从 `res.company` 查询公司所在国家
2. 将国家代码映射到报告准则
3. 应用准则特定的格式：
   - 数字格式（1,234.56 与 1.234,56）
   - 负数显示（(123) 与 -123）
   - 日期格式（DD/MM/YYYY 与 MM/DD/YYYY）
   - 报表标题（Balance Sheet 与 Statement of Financial Position）
   - 现金流量法（间接法与直接法）

**覆盖：**
```python
# Force a specific standard
reporter.generate(..., standard="US_GAAP")
```

## 命令

### 销售与 CRM 查询

```bash
# Salesperson performance - use direct RPC for flexibility
./venv/bin/python -c "
from src.visualizers.whatsapp_cards import WhatsAppCardGenerator
# Query sale.order by user_id, aggregate by month/status
# Generate cards with generate_kpi_card() and generate_comparison_card()
"

# Example RPC query for salesperson:
# - sale.order (user_id, amount_total, state, date_order)
# - account.move (invoice_user_id, amount_total, payment_state)
# - res.users (salesperson info)
# - res.partner (customer info)
```

### 预构建报告

```bash
# Financial Health - cash flow, liquidity, burn rate, runway
cfo_cli.py health --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# Revenue Analytics - MoM trends, top customers
cfo_cli.py revenue --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# AR/AP Aging - overdue buckets
cfo_cli.py aging --as-of YYYY-MM-DD --company-id ID

# Expense Breakdown - by vendor/category
cfo_cli.py expenses --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID

# Executive Summary - one-page CFO snapshot
cfo_cli.py executive --from YYYY-MM-DD --to YYYY-MM-DD --company-id ID
```

### 直接 RPC 查询（高级）

对于预构建命令未涵盖的销售/CRM 数据，使用直接 RPC：

```python
# Query sales orders by salesperson
orders = jsonrpc('sale.order', 'search_read',
    [[('user_id', '=', SALESPERSON_ID)]],
    {'fields': ['name', 'partner_id', 'amount_total', 'state', 'date_order']})

# Query invoices by salesperson
invoices = jsonrpc('account.move', 'search_read',
    [[('invoice_user_id', '=', SALESPERSON_ID), ('move_type', '=', 'out_invoice')]],
    {'fields': ['name', 'partner_id', 'amount_total', 'payment_state']})

# Find salesperson by name
users = jsonrpc('res.users', 'search_read',
    [[('name', 'ilike', 'name_here')]],
    {'fields': ['id', 'name', 'login']})
```

### 临时报告

```bash
# Custom comparison
cfo_cli.py adhoc --from YYYY-MM-DD --to YYYY-MM-DD --metric-a "revenue" --metric-b "expenses"

# Examples:
cfo_cli.py adhoc --metric-a "cash in" --metric-b "cash out"
cfo_cli.py adhoc --metric-a "direct expenses" --metric-b "indirect expenses"
```

### 输出格式

```bash
--output whatsapp   # Dark theme 1080x1080 PNG cards
--output pdf        # Light theme A4 PDF
--output excel      # Excel workbook (.xlsx)
--output both       # PDF + WhatsApp cards
--output all        # PDF + Excel + WhatsApp cards
```

## 自动可视化

**报告默认始终包含适当的可视化：**

| Report | 自动包含的图表 |
|--------|---------------------|
| Financial Health | 现金状况、消耗率趋势、可持续时长 |
| Revenue | 环比趋势、头部客户、增长 KPI |
| AR/AP Aging | 账龄分桶饼图、逾期重点 |
| Expenses | 类别细分、趋势、头部供应商 |
| Executive | 所有 KPI 卡片、汇总图表 |
| Balance Sheet | 资产/负债构成 |
| P&L | 收入对比费用、利润率趋势 |
| Cash Flow | 经营活动细分、现金趋势 |

**规则：** 如果可视化能让报告更清晰，则自动包含。绝不询问"do you want charts?"——直接添加它们。

## 交互式参数收集

如果缺少必需参数，此技能将询问：

1. **公司：** "Which company?"（列出可用选项）
2. **周期：** "What period? (e.g., 'last month', 'Q4 2024', custom dates)"
3. **科目：** "Which accounts or groups?"（例如 'all income'、'bank accounts only'）
4. **细分：** "Group by? (Month, Customer, Category, Account)"
5. **输出：** "Output format? (WhatsApp cards, PDF, Both)"

## 如何在聊天中使用

只需自然地询问：

**销售与 CRM：**
- "How is [name] salesperson performance?"
- "Show me top customers for [salesperson]"
- "Compare sales team performance"
- "Which salesperson has the most orders?"

**财务报告：**
- "Give me a financial health report for last quarter"
- "Show revenue vs expenses for the past 6 months"
- "What's my AR aging?"
- "Generate an executive summary for this month"
- "Show me profit & loss statement based on chart of accounts"

**通用查询：**
- "How many orders did we get this month?"
- "Who are the top 10 customers?"
- "Show invoice status for [customer name]"

此技能将：
1. 检查是否存在多家公司并询问使用哪一家
2. 解析你的请求
3. 询问任何缺失的信息
4. 使用分类账分录或直接 RPC 从 Odoo 获取数据
5. 生成图表 + WhatsApp 卡片
6. 通过 WhatsApp 卡片和/或 PDF 交付

## 硬性规则

1. Odoo RPC 输出是事实来源
2. 严格只读（无 create/write/unlink）
3. 除非被请求，否则不主动采取行动
4. 每个数字都包含方法论注释
5. 假设前始终与用户核实
6. **始终包含可视化** - 如果报告能从图表/图形中受益，则无需询问自动包含。报告应在视觉上完整。

## 诊断

```bash
python3 ./skills/odoo/assets/autonomous-cfo/src/tools/cfo_cli.py doctor
```

## 报告主题

- **WhatsApp 卡片：** "Midnight Ledger" — 海军黑（#0a0e1a）、铜色光晕（#cd7f32）
- **PDF 报告：** 简洁白底、铜色点缀、专业版式
