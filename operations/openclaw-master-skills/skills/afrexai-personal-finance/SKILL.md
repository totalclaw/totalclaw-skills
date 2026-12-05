---
name: afrexai-personal-finance
description: 完整的个人理财系统——预算编制、债务偿还、投资、税务优化、净资产追踪以及财务独立规划。适用于管理资金、积累财富、偿还债务、规划退休或优化税务时使用。零依赖。
description_en: "The complete personal finance system — budgeting, debt payoff, investing, tax optimization, net worth tracking, and financial independence planning. Use when managing money, building wealth, paying off debt, planning for retirement, or optimizing taxes. Zero dependencies."
description_ar: "نظام كامل للتمويل الشخصي — إعداد الميزانية وسداد الديون والاستثمار والتحسين الضريبي وتتبع صافي الثروة والتخطيط للاستقلال المالي. يُستخدم عند إدارة الأموال أو بناء الثروة أو سداد الديون أو التخطيط للتقاعد أو تحسين الضرائب. بدون أي اعتماديات."
description_ms: "Sistem kewangan peribadi lengkap — belanjawan, pembayaran hutang, pelaburan, pengoptimuman cukai, penjejakan nilai bersih dan perancangan kebebasan kewangan. Sesuai digunakan semasa mengurus wang, mengumpul kekayaan, membayar hutang, merancang persaraan atau mengoptimumkan cukai. Sifar kebergantungan."
description_vi: "Hệ thống tài chính cá nhân hoàn chỉnh — lập ngân sách, trả nợ, đầu tư, tối ưu thuế, theo dõi tài sản ròng và lập kế hoạch độc lập tài chính. Dùng khi quản lý tiền, tích lũy tài sản, trả nợ, lập kế hoạch nghỉ hưu hoặc tối ưu thuế. Không phụ thuộc."
---

# Personal Finance Mastery

Complete personal finance system covering budgeting, debt elimination, investing, tax optimization, insurance, estate planning, and financial independence. Works for any income level, any country.

---

## Quick Financial Health Check

Run `/finance-check` to score current financial health:

| Signal | Healthy | Warning | Critical |
|--------|---------|---------|----------|
| Emergency fund | 3-6 months expenses | 1-3 months | < 1 month |
| Savings rate | > 20% | 10-20% | < 10% |
| Debt-to-income | < 36% | 36-50% | > 50% |
| Housing cost | < 28% of gross | 28-35% | > 35% |
| Net worth trend | Growing quarterly | Flat | Declining |
| Insurance coverage | All critical covered | Gaps exist | Major gaps |
| Investment allocation | Age-appropriate | Slightly off | Way off |
| Tax optimization | Using all vehicles | Some unused | None used |

Score: /16. Below 10 = immediate action needed.

---

## Phase 1: Financial Snapshot

### Net Worth Statement

```yaml
net_worth:
  date: "YYYY-MM-DD"
  assets:
    liquid:
      checking: 0
      savings: 0
      money_market: 0
    investments:
      retirement_401k: 0
      retirement_ira: 0
      brokerage: 0
      hsa: 0
      crypto: 0
    property:
      home_value: 0
      vehicles: 0
      other: 0
  liabilities:
    mortgage: 0
    student_loans: 0
    auto_loans: 0
    credit_cards: 0
    personal_loans: 0
    other_debt: 0
  net_worth: 0  # assets - liabilities
  monthly_income_gross: 0
  monthly_income_net: 0
  monthly_expenses: 0
  savings_rate: 0  # (income_net - expenses) / income_net
  debt_to_income: 0  # total_debt_payments / gross_income
```

### Income Inventory

Document ALL income sources:

| Source | Type | Monthly Amount | Stability | Growth Potential |
|--------|------|---------------|-----------|-----------------|
| Primary job | W-2/salary | | High | Moderate |
| Side business | 1099/self-emp | | Variable | High |
| Investments | Dividends/interest | | Moderate | Moderate |
| Rental income | Passive | | Moderate | Moderate |
| Other | | | | |

### Monthly Cash Flow Map

```
INCOME (net take-home)
├── Fixed Expenses (needs) — target: ≤50%
│   ├── Housing (rent/mortgage + insurance + tax)
│   ├── Utilities (electric, water, gas, internet, phone)
│   ├── Transportation (car payment, insurance, fuel, transit)
│   ├── Insurance (health, life, disability)
│   ├── Minimum debt payments
│   └── Groceries (baseline)
├── Financial Goals (savings/investing) — target: ≥20%
│   ├── Emergency fund
│   ├── Retirement contributions
│   ├── Investment contributions
│   ├── Debt extra payments
│   └── Specific savings goals
└── Lifestyle (wants) — target: ≤30%
    ├── Dining out
    ├── Entertainment/subscriptions
    ├── Shopping/clothing
    ├── Travel
    ├── Hobbies
    └── Personal care
```

This is the **50/30/20 framework** — adjust ratios to your situation but track against these benchmarks.

---

## Phase 2: Emergency Fund

### Priority #1 — Before Investing

| Stage | Target | Timeline | Where to Keep |
|-------|--------|----------|---------------|
| Starter | $1,000 (or 1 month) | 1-3 months | High-yield savings |
| Basic | 3 months expenses | 3-6 months | High-yield savings |
| Full | 6 months expenses | 6-12 months | HYSA + money market |
| Enhanced | 12 months expenses | Optional | HYSA + I-bonds + money market |

### When to Use Emergency Fund

**YES — True emergencies:**
- Job loss
- Medical emergency
- Essential home/car repair
- Urgent family situation

**NO — Not emergencies:**
- Vacations
- Sales/deals
- Predictable expenses (insurance premiums, taxes)
- Lifestyle upgrades

### Replenishment Rules

- After any withdrawal, replenish becomes priority #1
- Redirect all non-essential spending until restored
- Set automatic transfer to rebuild over 3-6 months

---

## Phase 3: Debt Elimination

### Debt Inventory

```yaml
debt_inventory:
  - name: "Credit Card A"
    balance: 0
    interest_rate: 0
    minimum_payment: 0
    type: "revolving"
    tax_deductible: false
  - name: "Student Loan"
    balance: 0
    interest_rate: 0
    minimum_payment: 0
    type: "installment"
    tax_deductible: true
```

### Strategy Selection

| Method | How It Works | Best For | Psychology |
|--------|-------------|----------|------------|
| **Avalanche** | Pay highest interest first | Mathematically optimal, saves most money | Disciplined people |
| **Snowball** | Pay smallest balance first | Fastest "wins", builds momentum | Need motivation |
| **Hybrid** | Pay any debt < $500 first, then avalanche | Quick wins + math optimization | Most people |

### Debt Priority Order

1. **Payday loans / title loans** (300%+ APR) — eliminate immediately, even if it means selling things
2. **Credit cards** (15-30% APR) — aggressive payoff
3. **Personal loans** (8-15% APR) — steady payoff
4. **Auto loans** (4-8% APR) — pay minimum unless rate > 6%
5. **Student loans** (3-7% APR) — pay minimum, invest the difference if rate < 5%
6. **Mortgage** (3-7% APR) — usually don't accelerate, invest instead

### The Crossover Rule

**If debt interest rate > expected investment return (historically ~7-10% stocks):**
→ Pay off debt first

**If debt interest rate < expected investment return:**
→ Pay minimum on debt, invest the difference

**Grey zone (4-7%):**
→ Split extra money 50/50 between debt payoff and investing

### Debt Payoff Accelerators

1. **Balance transfer** — 0% APR cards (watch transfer fees, 3-5%)
2. **Refinance** — lower rate on student loans, mortgage, auto
3. **Consolidation** — single payment, potentially lower rate
4. **Income boost** — side income dedicated 100% to debt
5. **Expense audit** — cancel subscriptions, negotiate bills
6. **Sell assets** — unused items → debt payoff

### Credit Score Management

| Factor | Weight | How to Optimize |
|--------|--------|----------------|
| Payment history | 35% | Never miss a payment — automate minimums |
| Credit utilization | 30% | Keep below 30%, ideally below 10% |
| Length of history | 15% | Don't close old cards |
| Credit mix | 10% | Installment + revolving is good |
| New credit | 10% | Limit hard inquiries |

---

## Phase 4: Budgeting System

### Budget Template

```yaml
monthly_budget:
  month: "YYYY-MM"
  income:
    salary_net: 0
    side_income: 0
    other: 0
    total: 0
  
  fixed_expenses:  # ≤50% of income
    housing: 0
    utilities: 0
    transportation: 0
    insurance: 0
    debt_minimums: 0
    groceries: 0
    childcare: 0
    subscriptions_essential: 0
    subtotal: 0
    percent_of_income: 0
  
  financial_goals:  # ≥20% of income
    emergency_fund: 0
    retirement: 0
    investments: 0
    debt_extra: 0
    savings_goals: 0
    subtotal: 0
    percent_of_income: 0
  
  lifestyle:  # ≤30% of income
    dining_out: 0
    entertainment: 0
    shopping: 0
    travel_fund: 0
    hobbies: 0
    personal_care: 0
    gifts: 0
    subscriptions_fun: 0
    subtotal: 0
    percent_of_income: 0
  
  variance: 0  # income - all expenses (should be ≥ 0)
```

### Expense Tracking Methods

| Method | Effort | Best For |
|--------|--------|----------|
| **Envelope system** | High | Cash-heavy, needs discipline |
| **App tracking** (YNAB, Mint) | Low | Tech-savvy, automated |
| **Spreadsheet** | Medium | Control-oriented, custom |
| **Agent-tracked** | Low | Let AI categorize + alert |
| **Reverse budgeting** | Lowest | Auto-transfer savings first, spend rest |

### Reverse Budgeting (Recommended)

The simplest effective system:

1. **Day 1 of month**: Auto-transfer savings/investment target to separate accounts
2. **Day 1 of month**: Auto-pay all fixed bills
3. **Remaining**: Spend freely — guilt-free because goals are already funded
4. **Monthly**: Review if remaining amount felt tight or generous → adjust

### Subscription Audit

Run quarterly:
- List every recurring charge
- Score each 1-5 (value received)
- Cancel anything scoring ≤ 2
- Downgrade anything scoring 3
- Keep 4-5s
- **Common waste**: streaming services (how many do you actually watch?), gym memberships (do you go?), software trials, news subscriptions

### Annual Expenses Calendar

Don't let irregular expenses surprise you:

| Month | Expense | Amount | Funded? |
|-------|---------|--------|---------|
| Jan | Insurance renewal | | |
| Mar | Tax preparation | | |
| Apr | Tax payment (if owed) | | |
| Jun | Car registration | | |
| Aug | Back to school | | |
| Nov | Holiday gifts | | |
| Dec | Annual subscriptions | | |

**Sinking fund**: Divide annual expenses by 12, save monthly. No surprises.

---

## Phase 5: Investing

### Investment Priority Order

Follow this exact sequence:

1. **Employer 401(k) match** — FREE money, always max this first (typically 3-6% match)
2. **High-interest debt payoff** — anything > 7% APR
3. **Emergency fund** — 3-6 months
4. **HSA** (if eligible) — triple tax advantage ($4,150 individual / $8,300 family, 2024)
5. **Roth IRA** — $7,000/year ($8,000 if 50+), tax-free growth
6. **401(k) beyond match** — up to $23,000/year ($30,500 if 50+)
7. **Taxable brokerage** — no limits, more flexibility
8. **529 plan** (if kids) — tax-free education growth
9. **Real estate / alternatives** — only after 1-8 are solid

### Asset Allocation by Age

Simple rule: **Age in bonds, rest in stocks** (adjust for risk tolerance)

| Age Range | Stocks | Bonds | Alternatives | Risk Level |
|-----------|--------|-------|-------------|------------|
| 20-35 | 90% | 10% | 0% | Aggressive |
| 35-45 | 80% | 15% | 5% | Growth |
| 45-55 | 70% | 25% | 5% | Moderate |
| 55-65 | 60% | 35% | 5% | Conservative |
| 65+ | 40-50% | 40-50% | 0-10% | Preservation |

### Simple Portfolio Models

**3-Fund Portfolio** (Bogleheads recommended):
- US Total Stock Market (VTI/VTSAX) — 60%
- International Stock Market (VXUS/VTIAX) — 30%
- US Total Bond Market (BND/VBTLX) — 10%

**2-Fund Portfolio** (even simpler):
- Target Date Fund (e.g., Vanguard 2055) — 100%
- Adjust nothing until retirement

**Income Portfolio** (retirees):
- Dividend stocks (VYM/SCHD) — 30%
- Bonds (BND/AGG) — 40%
- REITs (VNQ) — 15%
- Cash/money market — 15%

### Investment Rules

1. **Never invest money you need within 5 years** — use HYSA/CDs for short-term
2. **Dollar-cost average** — invest consistently regardless of market conditions
3. **Don't time the market** — time IN the market beats timing THE market
4. **Keep fees below 0.2%** — index funds, not active management
5. **Rebalance annually** — sell winners, buy losers (back to target allocation)
6. **Ignore daily market news** — check portfolio quarterly at most
7. **Tax-loss harvest** in taxable accounts — offset gains with losses
8. **Never panic sell** — downturns are buying opportunities

### Compound Growth Reference

$500/month invested at 7% average return:

| Years | Contributed | Portfolio Value | Growth |
|-------|------------|-----------------|--------|
| 5 | $30,000 | $35,800 | $5,800 |
| 10 | $60,000 | $86,500 | $26,500 |
| 20 | $120,000 | $260,500 | $140,500 |
| 30 | $180,000 | $607,000 | $427,000 |
| 40 | $240,000 | $1,320,000 | $1,080,000 |

**The message**: Start early. Time is the biggest factor.

---

## Phase 6: Tax Optimization

### Tax-Advantaged Account Summary

| Account | Contribution Limit (2024) | Tax Treatment | Best For |
|---------|--------------------------|---------------|----------|
| Traditional 401(k) | $23,000 ($30,500 50+) | Pre-tax in, taxed out | High earners now |
| Roth 401(k) | $23,000 ($30,500 50+) | After-tax in, tax-free out | Expect higher tax later |
| Traditional IRA | $7,000 ($8,000 50+) | Pre-tax in, taxed out | No employer plan |
| Roth IRA | $7,000 ($8,000 50+) | After-tax in, tax-free out | Under income limits |
| HSA | $4,150/$8,300 | Pre-tax in, tax-free out | Triple tax advantage |
| 529 Plan | Varies by state | After-tax in, tax-free for education | Kids' college |
| Mega Backdoor Roth | Up to $69,000 total | After-tax → Roth conversion | High earners |

### Tax Reduction Strategies

**For employees:**
1. Max 401(k) contributions — reduces taxable income
2. Use FSA/HSA for medical expenses
3. Itemize deductions if > standard deduction ($14,600 single / $29,200 married, 2024)
4. Charitable donations — donor-advised fund for bunching
5. State/local tax (SALT) deduction — up to $10,000

**For self-employed:**
1. SEP IRA or Solo 401(k) — up to $69,000/year
2. Qualified Business Income deduction — 20% of QBI
3. Home office deduction — dedicated space required
4. Business expenses — equipment, software, travel, meals (50%)
5. Health insurance premium deduction
6. Retirement plan contributions
7. Vehicle expenses — mileage or actual costs

**For investors:**
1. Hold investments > 1 year — long-term capital gains rate (0/15/20% vs ordinary income)
2. Tax-loss harvesting — sell losers to offset gains
3. Asset location — bonds in tax-advantaged, stocks in taxable
4. Qualified dividends — taxed at capital gains rate
5. Roth conversion ladder — convert in low-income years
6. Donate appreciated stock — avoid capital gains + get deduction
7. Opportunity Zones — defer and reduce capital gains

### Tax Planning Calendar

| Month | Action |
|-------|--------|
| January | Gather W-2s, 1099s, receipts |
| February | Estimate tax liability |
| March | File or extend (April 15 deadline) |
| April | Q1 estimated tax payment (if self-employed) |
| June | Q2 estimated tax payment |
| September | Q3 estimated tax payment |
| October | Extended filing deadline |
| November | Tax-loss harvesting review |
| December | Max retirement contributions, charitable donations, Roth conversions |
| January | Q4 estimated tax payment |

---

## Phase 7: Insurance & Protection

### Essential Coverage Checklist

| Insurance | Need Level | Notes |
|-----------|-----------|-------|
| Health insurance | **Critical** | ACA marketplace if no employer plan |
| Auto insurance | **Critical** (if driving) | Liability + collision/comprehensive |
| Renters/homeowners | **Critical** | Covers belongings + liability |
| Life insurance | **Critical** (if dependents) | Term life = 10-12x annual income |
| Disability insurance | **Important** | 60-70% income replacement |
| Umbrella liability | **Important** (high net worth) | $1M+ coverage, cheap |
| Long-term care | **Consider** (age 50+) | Protect retirement assets |

### Life Insurance Decision Tree

```
Do you have dependents who rely on your income?
├── YES → Buy term life insurance
│   ├── Coverage: 10-12x annual income
│   ├── Term: until youngest child is 25 or mortgage is paid
│   └── Type: TERM (not whole life — invest the difference)
└── NO → Skip for now, reassess when situation changes
```

**Rule**: Never buy whole life insurance as an investment. Buy term, invest the difference.

### Insurance Optimization

1. **Bundle policies** — same insurer for home + auto = 10-25% discount
2. **Raise deductibles** — $500 → $1,000 deductible saves 15-30% on premiums
3. **Shop annually** — rates vary wildly between insurers
4. **Review coverage yearly** — life changes mean coverage changes
5. **Don't over-insure** — match coverage to actual risk and assets

---

## Phase 8: Major Purchase Planning

### Home Buying Readiness

| Factor | Ready | Not Ready |
|--------|-------|-----------|
| Emergency fund | 3-6 months AFTER down payment | Drained by purchase |
| Down payment | 20% (avoids PMI) | < 10% |
| Debt-to-income | < 36% with mortgage | > 43% |
| Credit score | 740+ (best rates) | < 680 |
| Job stability | 2+ years steady income | Recent job change |
| Plan to stay | 5+ years | < 3 years (rent instead) |
| Monthly cost | < 28% of gross income | > 35% |

### Rent vs Buy Decision

**Monthly cost comparison:**
- Renting: rent + renters insurance
- Buying: mortgage + property tax + insurance + HOA + maintenance (1-3% of value/year) + opportunity cost of down payment

**Buy if**: staying 5+ years AND total ownership cost < rent AND you want the stability.
**Rent if**: < 5 years OR high mobility OR local market is overpriced (price-to-rent > 20x).

### Car Buying Rules

1. **Total vehicle cost < 35% of annual income** (purchase price)
2. **Buy used** (2-4 years old) — avoid 30-40% depreciation
3. **Pay cash if possible** — if financing, keep loan < 48 months
4. **Total transportation < 15% of take-home** (payment + insurance + fuel + maintenance)
5. **Never lease** unless business write-off justifies it

---

## Phase 9: Financial Independence (FI)

### FI Number Calculation

```
FI Number = Annual Expenses × 25
```

Based on the 4% rule (Trinity Study — 4% withdrawal rate has historically survived 30-year retirements).

| Annual Expenses | FI Number | Monthly Savings Needed (25 years at 7%) |
|----------------|-----------|----------------------------------------|
| $30,000 | $750,000 | $940/month |
| $50,000 | $1,250,000 | $1,567/month |
| $75,000 | $1,875,000 | $2,350/month |
| $100,000 | $2,500,000 | $3,134/month |

### FI Stages

| Stage | Description | What Changes |
|-------|-------------|-------------|
| **Coast FI** | Enough invested that compound growth alone will fund retirement by 65 | Can take lower-paying fulfilling work |
| **Barista FI** | Investments cover most expenses, need small income | Part-time work for insurance/extras |
| **Lean FI** | 25x minimal expenses saved | Can stop working, frugal lifestyle |
| **FI** | 25x comfortable expenses saved | Full financial independence |
| **Fat FI** | 25x generous expenses saved | Independence with luxury |

### FI Tracking Dashboard

```yaml
fi_tracker:
  date: "YYYY-MM-DD"
  annual_expenses: 0
  fi_number: 0  # expenses × 25
  current_invested: 0
  fi_percentage: 0  # invested / fi_number × 100
  monthly_savings: 0
  savings_rate: 0
  years_to_fi: 0  # calculated from savings rate
  coast_fi_number: 0  # what you need now to coast to 65
  coast_fi_reached: false
```

### Savings Rate → Years to FI

| Savings Rate | Years to FI |
|-------------|-------------|
| 10% | 51 years |
| 20% | 37 years |
| 30% | 28 years |
| 40% | 22 years |
| 50% | 17 years |
| 60% | 12.5 years |
| 70% | 8.5 years |
| 80% | 5.5 years |

**The lever**: Cutting expenses is 2x as powerful as earning more (reduces FI number AND increases savings).

### Safe Withdrawal Strategies

| Strategy | Rate | Best For |
|----------|------|----------|
| **Fixed 4%** | 4% of initial portfolio, adjusted for inflation | Simple, traditional |
| **Variable %** | 3-5% based on market conditions | Adapts to market |
| **Guardrails** | 4% base, increase/decrease if portfolio deviates 20% | Balanced |
| **Bucket strategy** | 2 years cash + 5 years bonds + rest stocks | Sequence risk protection |

---

## Phase 10: Estate Planning Essentials

### Documents Everyone Needs

| Document | What It Does | Priority |
|----------|-------------|----------|
| **Will** | Distributes assets, names guardian for children | Critical |
| **Power of Attorney** | Someone manages finances if incapacitated | Critical |
| **Healthcare Directive** | Medical wishes if you can't communicate | Critical |
| **Beneficiary designations** | Override will for 401k, IRA, life insurance | Critical |
| **Trust** (optional) | Avoids probate, privacy, control | Important if assets > $500K |

### Digital Estate Checklist

- [ ] Password manager shared with trusted person
- [ ] List of all financial accounts and institutions
- [ ] Crypto wallet recovery phrases stored securely
- [ ] Social media legacy contacts set
- [ ] Email account recovery instructions
- [ ] Insurance policies documented and locatable
- [ ] Safe deposit box key location documented

---

## Phase 11: Financial Review Cadence

### Weekly (5 minutes)

- Check bank/credit card for unauthorized charges
- Log any large or unusual expenses
- Verify automated transfers went through

### Monthly (30 minutes)

```yaml
monthly_review:
  month: "YYYY-MM"
  income_actual: 0
  expenses_actual: 0
  savings_actual: 0
  savings_rate_actual: 0
  budget_variances:
    over_budget: []
    under_budget: []
  net_worth_change: 0
  debt_paid_this_month: 0
  investments_contributed: 0
  action_items: []
```

### Quarterly (1 hour)

- Update net worth statement
- Review investment allocation (rebalance if > 5% drift)
- Subscription audit
- Insurance coverage check
- Update financial goals progress

### Annually (half day)

- Full financial plan review
- Tax planning for next year
- Insurance shopping/comparison
- Beneficiary designation review
- Will/estate document review
- Set next year's financial goals
- Negotiate bills (insurance, phone, internet, subscriptions)

---

## Financial Scoring Rubric (0-100)

| Dimension | Weight | 0-25 | 50 | 75 | 100 |
|-----------|--------|------|-----|-----|------|
| Emergency fund | 15% | < 1 month | 1-3 months | 3-6 months | 6+ months |
| Debt management | 15% | High-interest debt, no plan | Plan exists | Only low-interest | Debt-free |
| Savings rate | 15% | < 5% | 10-15% | 15-25% | > 25% |
| Investment strategy | 15% | Not investing | Investing but no plan | Diversified + tax-optimized | Full optimization |
| Insurance coverage | 10% | Major gaps | Basic coverage | Solid coverage | Fully optimized |
| Tax optimization | 10% | No tax planning | Using some accounts | Maxing accounts | Full strategy |
| Net worth growth | 10% | Declining | Flat | Growing | Accelerating |
| Estate planning | 10% | Nothing | Basic will | Will + POA + directive | Complete plan |

### Scoring Guide

- **90-100**: Financial mastery — maintain and optimize
- **70-89**: Strong foundation — optimize tax and estate
- **50-69**: Building — focus on savings rate and debt
- **30-49**: Getting started — emergency fund + debt payoff
- **0-29**: Crisis mode — stabilize cash flow, minimum debt payments

---

## Common Mistakes

| Mistake | Why It Hurts | Fix |
|---------|-------------|-----|
| No emergency fund | One crisis = debt spiral | Build $1K starter, then 3 months |
| Lifestyle inflation | Raises never turn into wealth | Save 50%+ of every raise |
| Paying minimums on high-interest debt | Interest compounds against you | Avalanche or snowball method |
| Not investing early | Missing compound growth | Start with $50/month today |
| Timing the market | Miss best days = miss most gains | Dollar-cost average, always |
| Whole life insurance | Expensive, bad returns | Buy term, invest the difference |
| No tax planning | Leaving thousands on the table | Max tax-advantaged accounts |
| Ignoring insurance | One event = financial ruin | Cover the catastrophic risks |
| Emotional spending | Budget-busting | 48-hour rule for purchases > $100 |
| Keeping up with others | Comparison drives overspending | Track YOUR net worth, ignore others |

---

## Edge Cases

### Irregular Income (Freelance / Commission)

- Budget based on lowest 3-month average from past year
- In good months, build buffer to 3 months ahead
- Separate business and personal accounts
- Set aside 25-30% for taxes immediately (estimated payments quarterly)
- Variable expenses flex, fixed expenses stay locked

### Dual Income / Couples

- Decide: fully joint, fully separate, or hybrid (joint for shared + separate for personal)
- Hybrid recommended: joint account for bills/goals + personal "fun money" accounts
- Monthly money meeting — review budget, goals, upcoming expenses together
- Life insurance on BOTH incomes
- Estate planning is critical — both wills, beneficiaries aligned

### High Income ($200K+)

- Max ALL tax-advantaged accounts (401k, backdoor Roth, HSA, mega backdoor if available)
- Donor-advised fund for charitable giving
- Umbrella liability insurance ($1-2M)
- Estate planning with trusts
- Consider tax diversification: pre-tax + Roth + taxable + real estate
- Beware lifestyle creep — savings rate matters more than income

### Fresh Start (Post-Bankruptcy / Major Setback)

- Secured credit card to rebuild credit
- Budget with zero-based budgeting (every dollar assigned)
- Emergency fund is priority #1 (even $500 helps)
- No new debt until existing is managed
- Focus on income growth — skills, certifications, side income

### International / Multi-Currency

- Track in primary currency, note exchange rates for foreign accounts
- Understand tax obligations in BOTH countries (US citizens taxed on worldwide income)
- FBAR filing if foreign accounts > $10K aggregate
- FATCA reporting for foreign financial assets
- Currency hedging for large foreign holdings

---

## Agent Automation

### Daily
- Categorize new transactions
- Flag unusual spending (> 2x category average)
- Check account balances

### Weekly
- Generate spending summary by category
- Compare actual vs budget
- Alert if any category > 90% of monthly budget

### Monthly
- Generate full budget report with variances
- Update net worth tracking
- Calculate savings rate
- Debt payoff progress update
- Investment contribution tracking

### Quarterly
- Net worth trend chart
- FI percentage update
- Insurance review reminder
- Rebalancing check (portfolio drift > 5%)

### Annually
- Full financial health score (0-100)
- Year-over-year net worth comparison
- Tax optimization review
- Estate document review reminder
- Goal setting for next year

---

## File Structure

```
finance/
├── net-worth-YYYY-MM.yaml      # Monthly net worth snapshots
├── budget-YYYY-MM.yaml         # Monthly budgets
├── debt-tracker.yaml           # Debt inventory and payoff progress
├── investment-allocation.yaml  # Current portfolio allocation
├── fi-tracker.yaml             # Financial independence progress
├── annual-expenses.yaml        # Sinking fund calendar
├── insurance-coverage.yaml     # All policies
├── estate-checklist.yaml       # Documents and beneficiaries
└── reviews/
    ├── monthly-YYYY-MM.md      # Monthly review notes
    └── annual-YYYY.md          # Annual review
```

---

## Natural Language Commands

- "What's my net worth?" → Calculate from latest snapshot
- "How's my budget this month?" → Compare actual vs plan
- "When will I be debt-free?" → Calculate based on current payoff rate
- "Am I on track for FI?" → Show FI percentage and years remaining
- "Score my finances" → Run 0-100 scoring rubric
- "What should I do with an extra $500?" → Apply to priority order
- "Review my subscriptions" → List all recurring charges with value scores
- "Tax optimization check" → Review which accounts are maxed
- "How much house can I afford?" → Calculate based on income and debts
- "Compare my spending this month vs last" → Category-by-category comparison
- "Rebalance check" → Compare current allocation to target
- "Set a savings goal" → Create goal with timeline and monthly amount

---

## 中文说明

# 个人理财精通

完整的个人理财系统，涵盖预算编制、债务消除、投资、税务优化、保险、遗产规划以及财务独立。适用于任何收入水平、任何国家。

---

## 快速财务健康检查

运行 `/finance-check` 为当前财务健康状况打分：

| 指标 | 健康 | 警告 | 危急 |
|--------|---------|---------|----------|
| 应急基金 | 3-6 个月支出 | 1-3 个月 | < 1 个月 |
| 储蓄率 | > 20% | 10-20% | < 10% |
| 债务收入比 | < 36% | 36-50% | > 50% |
| 住房成本 | < 28% 的税前收入 | 28-35% | > 35% |
| 净资产趋势 | 季度增长 | 持平 | 下降 |
| 保险覆盖 | 所有关键项已覆盖 | 存在缺口 | 重大缺口 |
| 投资配置 | 与年龄相称 | 略有偏差 | 严重偏差 |
| 税务优化 | 使用所有工具 | 部分未用 | 完全未用 |

得分：/16。低于 10 = 需要立即行动。

---

## 阶段 1：财务快照

### 净资产报表

```yaml
net_worth:
  date: "YYYY-MM-DD"
  assets:
    liquid:
      checking: 0
      savings: 0
      money_market: 0
    investments:
      retirement_401k: 0
      retirement_ira: 0
      brokerage: 0
      hsa: 0
      crypto: 0
    property:
      home_value: 0
      vehicles: 0
      other: 0
  liabilities:
    mortgage: 0
    student_loans: 0
    auto_loans: 0
    credit_cards: 0
    personal_loans: 0
    other_debt: 0
  net_worth: 0  # assets - liabilities
  monthly_income_gross: 0
  monthly_income_net: 0
  monthly_expenses: 0
  savings_rate: 0  # (income_net - expenses) / income_net
  debt_to_income: 0  # total_debt_payments / gross_income
```

### 收入清单

记录所有收入来源：

| 来源 | 类型 | 每月金额 | 稳定性 | 增长潜力 |
|--------|------|---------------|-----------|-----------------|
| 主要工作 | W-2/工资 | | 高 | 中等 |
| 副业 | 1099/自雇 | | 不定 | 高 |
| 投资 | 股息/利息 | | 中等 | 中等 |
| 租金收入 | 被动 | | 中等 | 中等 |
| 其他 | | | | |

### 月度现金流图

```
INCOME (net take-home)
├── Fixed Expenses (needs) — target: ≤50%
│   ├── Housing (rent/mortgage + insurance + tax)
│   ├── Utilities (electric, water, gas, internet, phone)
│   ├── Transportation (car payment, insurance, fuel, transit)
│   ├── Insurance (health, life, disability)
│   ├── Minimum debt payments
│   └── Groceries (baseline)
├── Financial Goals (savings/investing) — target: ≥20%
│   ├── Emergency fund
│   ├── Retirement contributions
│   ├── Investment contributions
│   ├── Debt extra payments
│   └── Specific savings goals
└── Lifestyle (wants) — target: ≤30%
    ├── Dining out
    ├── Entertainment/subscriptions
    ├── Shopping/clothing
    ├── Travel
    ├── Hobbies
    └── Personal care
```

这就是 **50/30/20 框架**——根据你的情况调整比例，但要对照这些基准进行追踪。

---

## 阶段 2：应急基金

### 优先级 #1——先于投资

| 阶段 | 目标 | 时间线 | 存放位置 |
|-------|--------|----------|---------------|
| 起步 | $1,000（或 1 个月） | 1-3 个月 | 高收益储蓄账户 |
| 基础 | 3 个月支出 | 3-6 个月 | 高收益储蓄账户 |
| 完整 | 6 个月支出 | 6-12 个月 | HYSA + 货币市场 |
| 增强 | 12 个月支出 | 可选 | HYSA + I-bonds + 货币市场 |

### 何时动用应急基金

**是——真正的紧急情况：**
- 失业
- 医疗紧急情况
- 必要的房屋/汽车维修
- 紧急家庭状况

**否——不属于紧急情况：**
- 度假
- 促销/优惠
- 可预见的支出（保险费、税款）
- 生活方式升级

### 补充规则

- 任何取款后，补充成为优先级 #1
- 重新分配所有非必要支出，直至恢复
- 设置自动转账，在 3-6 个月内重建

---

## 阶段 3：债务消除

### 债务清单

```yaml
debt_inventory:
  - name: "Credit Card A"
    balance: 0
    interest_rate: 0
    minimum_payment: 0
    type: "revolving"
    tax_deductible: false
  - name: "Student Loan"
    balance: 0
    interest_rate: 0
    minimum_payment: 0
    type: "installment"
    tax_deductible: true
```

### 策略选择

| 方法 | 工作原理 | 最适合 | 心理 |
|--------|-------------|----------|------------|
| **雪崩法** | 先还最高利率 | 数学上最优，省钱最多 | 自律的人 |
| **雪球法** | 先还最小余额 | 最快获得"成就感"，建立势头 | 需要动力 |
| **混合法** | 先还任何 < $500 的债务，然后用雪崩法 | 快速成就 + 数学优化 | 大多数人 |

### 债务优先级顺序

1. **发薪日贷款/抵押贷款**（300%+ 年利率）——立即消除，即便意味着变卖物品
2. **信用卡**（15-30% 年利率）——激进偿还
3. **个人贷款**（8-15% 年利率）——稳步偿还
4. **汽车贷款**（4-8% 年利率）——除非利率 > 6%，否则只还最低额
5. **学生贷款**（3-7% 年利率）——只还最低额，若利率 < 5% 则将差额用于投资
6. **房贷**（3-7% 年利率）——通常不加速偿还，转而投资

### 交叉规则

**如果债务利率 > 预期投资回报（历史上股票约 7-10%）：**
→ 先还清债务

**如果债务利率 < 预期投资回报：**
→ 债务还最低额，将差额用于投资

**灰色地带（4-7%）：**
→ 将额外资金 50/50 分配于还债和投资

### 债务偿还加速器

1. **余额转移**——0% 年利率信用卡（注意 3-5% 的转移手续费）
2. **再融资**——降低学生贷款、房贷、汽车贷款利率
3. **整合**——单笔还款，利率可能更低
4. **增加收入**——副业收入 100% 用于还债
5. **支出审计**——取消订阅，协商账单
6. **变卖资产**——闲置物品 → 用于还债

### 信用评分管理

| 因素 | 权重 | 如何优化 |
|--------|--------|----------------|
| 还款历史 | 35% | 绝不漏还——自动化最低还款 |
| 信用使用率 | 30% | 保持低于 30%，理想低于 10% |
| 历史长度 | 15% | 不要关闭旧卡 |
| 信用组合 | 10% | 分期 + 循环是好的 |
| 新增信用 | 10% | 限制硬查询 |

---

## 阶段 4：预算系统

### 预算模板

```yaml
monthly_budget:
  month: "YYYY-MM"
  income:
    salary_net: 0
    side_income: 0
    other: 0
    total: 0
  
  fixed_expenses:  # ≤50% of income
    housing: 0
    utilities: 0
    transportation: 0
    insurance: 0
    debt_minimums: 0
    groceries: 0
    childcare: 0
    subscriptions_essential: 0
    subtotal: 0
    percent_of_income: 0
  
  financial_goals:  # ≥20% of income
    emergency_fund: 0
    retirement: 0
    investments: 0
    debt_extra: 0
    savings_goals: 0
    subtotal: 0
    percent_of_income: 0
  
  lifestyle:  # ≤30% of income
    dining_out: 0
    entertainment: 0
    shopping: 0
    travel_fund: 0
    hobbies: 0
    personal_care: 0
    gifts: 0
    subscriptions_fun: 0
    subtotal: 0
    percent_of_income: 0
  
  variance: 0  # income - all expenses (should be ≥ 0)
```

### 支出追踪方法

| 方法 | 投入精力 | 最适合 |
|--------|--------|----------|
| **信封系统** | 高 | 现金为主，需要自律 |
| **App 追踪**（YNAB、Mint） | 低 | 懂技术、自动化 |
| **电子表格** | 中 | 偏好掌控、自定义 |
| **代理追踪** | 低 | 让 AI 分类 + 提醒 |
| **反向预算** | 最低 | 先自动转储蓄，剩余随意花 |

### 反向预算（推荐）

最简单有效的系统：

1. **每月第 1 天**：自动将储蓄/投资目标转入独立账户
2. **每月第 1 天**：自动支付所有固定账单
3. **剩余部分**：随意消费——无负罪感，因为目标已先行拨付
4. **每月**：回顾剩余金额是紧张还是宽裕 → 调整

### 订阅审计

每季度运行：
- 列出每一笔周期性扣费
- 为每项打 1-5 分（获得的价值）
- 取消任何得分 ≤ 2 的
- 降级任何得分 3 的
- 保留 4-5 分的
- **常见浪费**：流媒体服务（你实际看几个？）、健身房会员（你去吗？）、软件试用、新闻订阅

### 年度支出日历

不要让不规律的支出让你措手不及：

| 月份 | 支出 | 金额 | 已拨付？ |
|-------|---------|--------|---------|
| 1月 | 保险续保 | | |
| 3月 | 税务准备 | | |
| 4月 | 税款支付（若有欠款） | | |
| 6月 | 车辆注册 | | |
| 8月 | 返校 | | |
| 11月 | 节日礼物 | | |
| 12月 | 年度订阅 | | |

**储备基金**：将年度支出除以 12，按月储蓄。没有意外。

---

## 阶段 5：投资

### 投资优先级顺序

严格遵循此顺序：

1. **雇主 401(k) 匹配**——免费的钱，始终先最大化这一项（通常 3-6% 匹配）
2. **高息债务偿还**——任何 > 7% 年利率的
3. **应急基金**——3-6 个月
4. **HSA**（如符合条件）——三重税收优惠（2024 年个人 $4,150 / 家庭 $8,300）
5. **Roth IRA**——每年 $7,000（50 岁以上 $8,000），免税增长
6. **超出匹配的 401(k)**——每年最多 $23,000（50 岁以上 $30,500）
7. **应税经纪账户**——无上限，更灵活
8. **529 计划**（若有孩子）——免税教育增长
9. **房地产/另类投资**——仅在 1-8 项稳固后

### 按年龄的资产配置

简单规则：**债券占比等于年龄，其余配股票**（根据风险承受能力调整）

| 年龄段 | 股票 | 债券 | 另类 | 风险水平 |
|-----------|--------|-------|-------------|------------|
| 20-35 | 90% | 10% | 0% | 激进 |
| 35-45 | 80% | 15% | 5% | 增长 |
| 45-55 | 70% | 25% | 5% | 中等 |
| 55-65 | 60% | 35% | 5% | 保守 |
| 65+ | 40-50% | 40-50% | 0-10% | 保值 |

### 简单投资组合模型

**三基金组合**（Bogleheads 推荐）：
- 美国全市场股票（VTI/VTSAX）——60%
- 国际股票市场（VXUS/VTIAX）——30%
- 美国全债券市场（BND/VBTLX）——10%

**两基金组合**（更简单）：
- 目标日期基金（如 Vanguard 2055）——100%
- 退休前什么都不调整

**收入组合**（退休者）：
- 股息股票（VYM/SCHD）——30%
- 债券（BND/AGG）——40%
- REITs（VNQ）——15%
- 现金/货币市场——15%

### 投资规则

1. **绝不投资 5 年内需要用的钱**——短期用 HYSA/CD
2. **定额定投**——无论市场状况如何持续投资
3. **不要择时入市**——在市场中的时间胜过对市场的择时
4. **保持费用低于 0.2%**——指数基金，而非主动管理
5. **每年再平衡**——卖出涨的、买入跌的（回到目标配置）
6. **忽略每日市场新闻**——最多每季度查看一次投资组合
7. 在应税账户中**进行税务亏损收割**——用亏损抵销盈利
8. **绝不恐慌性抛售**——下跌是买入机会

### 复利增长参考

每月投资 $500，按 7% 平均回报：

| 年数 | 已投入 | 组合价值 | 增长 |
|-------|------------|-----------------|--------|
| 5 | $30,000 | $35,800 | $5,800 |
| 10 | $60,000 | $86,500 | $26,500 |
| 20 | $120,000 | $260,500 | $140,500 |
| 30 | $180,000 | $607,000 | $427,000 |
| 40 | $240,000 | $1,320,000 | $1,080,000 |

**寓意**：尽早开始。时间是最大的因素。

---

## 阶段 6：税务优化

### 税收优惠账户摘要

| 账户 | 缴款上限（2024） | 税务处理 | 最适合 |
|---------|--------------------------|---------------|----------|
| 传统 401(k) | $23,000（50+ 为 $30,500） | 税前存入，取出时纳税 | 当前高收入者 |
| Roth 401(k) | $23,000（50+ 为 $30,500） | 税后存入，免税取出 | 预期未来税率更高者 |
| 传统 IRA | $7,000（50+ 为 $8,000） | 税前存入，取出时纳税 | 无雇主计划者 |
| Roth IRA | $7,000（50+ 为 $8,000） | 税后存入，免税取出 | 收入在限额以下者 |
| HSA | $4,150/$8,300 | 税前存入，免税取出 | 三重税收优惠 |
| 529 计划 | 各州不同 | 税后存入，教育用途免税 | 子女大学 |
| 大后门 Roth | 总计最多 $69,000 | 税后 → Roth 转换 | 高收入者 |

### 减税策略

**对于雇员：**
1. 最大化 401(k) 缴款——降低应税收入
2. 用 FSA/HSA 支付医疗费用
3. 若超过标准扣除额则逐项扣除（2024 年单身 $14,600 / 已婚 $29,200）
4. 慈善捐赠——用捐赠者建议基金集中捐赠
5. 州/地方税（SALT）扣除——最多 $10,000

**对于自雇者：**
1. SEP IRA 或 Solo 401(k)——每年最多 $69,000
2. 合格业务收入扣除——QBI 的 20%
3. 家庭办公扣除——需有专用空间
4. 业务支出——设备、软件、差旅、餐饮（50%）
5. 健康保险费扣除
6. 退休计划缴款
7. 车辆费用——里程或实际成本

**对于投资者：**
1. 持有投资 > 1 年——长期资本利得税率（0/15/20% 对比普通所得）
2. 税务亏损收割——卖出亏损项以抵销盈利
3. 资产摆放——债券放税收优惠账户，股票放应税账户
4. 合格股息——按资本利得税率纳税
5. Roth 转换阶梯——在低收入年份转换
6. 捐赠增值股票——避免资本利得 + 获得扣除
7. 机会区——递延并减少资本利得

### 税务规划日历

| 月份 | 行动 |
|-------|--------|
| 1月 | 收集 W-2、1099、收据 |
| 2月 | 估算税负 |
| 3月 | 申报或延期（4 月 15 日截止） |
| 4月 | Q1 预估税款支付（若自雇） |
| 6月 | Q2 预估税款支付 |
| 9月 | Q3 预估税款支付 |
| 10月 | 延期申报截止 |
| 11月 | 税务亏损收割审查 |
| 12月 | 最大化退休缴款、慈善捐赠、Roth 转换 |
| 1月 | Q4 预估税款支付 |

---

## 阶段 7：保险与保障

### 必要保障清单

| 保险 | 需求级别 | 备注 |
|-----------|-----------|-------|
| 健康保险 | **关键** | 无雇主计划时用 ACA 市场 |
| 汽车保险 | **关键**（若驾驶） | 责任险 + 碰撞/综合险 |
| 租客/房主险 | **关键** | 涵盖财物 + 责任 |
| 人寿保险 | **关键**（若有受抚养人） | 定期寿险 = 年收入的 10-12 倍 |
| 伤残保险 | **重要** | 60-70% 收入替代 |
| 伞式责任险 | **重要**（高净值） | $1M+ 保额，便宜 |
| 长期护理 | **考虑**（50 岁以上） | 保护退休资产 |

### 人寿保险决策树

```
Do you have dependents who rely on your income?
├── YES → Buy term life insurance
│   ├── Coverage: 10-12x annual income
│   ├── Term: until youngest child is 25 or mortgage is paid
│   └── Type: TERM (not whole life — invest the difference)
└── NO → Skip for now, reassess when situation changes
```

**规则**：绝不把终身寿险当作投资。买定期险，将差额用于投资。

### 保险优化

1. **打包保单**——同一保险公司承保房屋 + 汽车 = 10-25% 折扣
2. **提高免赔额**——$500 → $1,000 免赔额可省 15-30% 保费
3. **每年比价**——不同保险公司费率差异巨大
4. **每年审查保障**——生活变化意味着保障变化
5. **不要过度投保**——保障与实际风险和资产相匹配

---

## 阶段 8：大额购买规划

### 购房准备度

| 因素 | 准备好 | 未准备好 |
|--------|-------|-----------|
| 应急基金 | 首付后仍有 3-6 个月 | 因购买而耗尽 |
| 首付 | 20%（避免 PMI） | < 10% |
| 债务收入比 | 含房贷 < 36% | > 43% |
| 信用评分 | 740+（最佳利率） | < 680 |
| 工作稳定性 | 2 年以上稳定收入 | 近期换工作 |
| 居住计划 | 5 年以上 | < 3 年（改为租房） |
| 月度成本 | < 税前收入的 28% | > 35% |

### 租房 vs 买房决策

**月度成本比较：**
- 租房：租金 + 租客保险
- 买房：房贷 + 房产税 + 保险 + HOA + 维护（每年房产价值的 1-3%）+ 首付的机会成本

**买房如果**：居住 5 年以上 且 总持有成本 < 租金 且 你想要稳定性。
**租房如果**：< 5 年 或 高流动性 或 当地市场定价过高（房价租金比 > 20 倍）。

### 购车规则

1. **车辆总成本 < 年收入的 35%**（购买价格）
2. **买二手**（2-4 年车龄）——避免 30-40% 折旧
3. **尽可能现金支付**——若贷款，期限 < 48 个月
4. **总交通成本 < 实得收入的 15%**（还款 + 保险 + 油费 + 维护）
5. **绝不租赁**，除非商业抵税理由充分

---

## 阶段 9：财务独立（FI）

### FI 数字计算

```
FI Number = Annual Expenses × 25
```

基于 4% 规则（Trinity 研究——4% 提取率在历史上能维持 30 年退休生活）。

| 年度支出 | FI 数字 | 所需每月储蓄（25 年，7%） |
|----------------|-----------|----------------------------------------|
| $30,000 | $750,000 | $940/月 |
| $50,000 | $1,250,000 | $1,567/月 |
| $75,000 | $1,875,000 | $2,350/月 |
| $100,000 | $2,500,000 | $3,134/月 |

### FI 阶段

| 阶段 | 描述 | 改变了什么 |
|-------|-------------|-------------|
| **Coast FI** | 投资足够多，仅靠复利增长就能在 65 岁前供养退休 | 可以从事薪水较低但有成就感的工作 |
| **Barista FI** | 投资覆盖大部分支出，需少量收入 | 兼职工作以获取保险/额外开支 |
| **Lean FI** | 已储蓄 25 倍最低支出 | 可停止工作，节俭生活 |
| **FI** | 已储蓄 25 倍舒适支出 | 完全财务独立 |
| **Fat FI** | 已储蓄 25 倍宽裕支出 | 带奢侈的独立 |

### FI 追踪面板

```yaml
fi_tracker:
  date: "YYYY-MM-DD"
  annual_expenses: 0
  fi_number: 0  # expenses × 25
  current_invested: 0
  fi_percentage: 0  # invested / fi_number × 100
  monthly_savings: 0
  savings_rate: 0
  years_to_fi: 0  # calculated from savings rate
  coast_fi_number: 0  # what you need now to coast to 65
  coast_fi_reached: false
```

### 储蓄率 → 至 FI 的年数

| 储蓄率 | 至 FI 年数 |
|-------------|-------------|
| 10% | 51 年 |
| 20% | 37 年 |
| 30% | 28 年 |
| 40% | 22 年 |
| 50% | 17 年 |
| 60% | 12.5 年 |
| 70% | 8.5 年 |
| 80% | 5.5 年 |

**杠杆点**：削减支出的威力是增加收入的 2 倍（既降低 FI 数字 又 提高储蓄）。

### 安全提取策略

| 策略 | 比率 | 最适合 |
|----------|------|----------|
| **固定 4%** | 初始组合的 4%，随通胀调整 | 简单、传统 |
| **可变 %** | 根据市场状况 3-5% | 适应市场 |
| **护栏法** | 4% 基础，组合偏离 20% 时增减 | 平衡 |
| **分桶策略** | 2 年现金 + 5 年债券 + 其余股票 | 序列风险保护 |

---

## 阶段 10：遗产规划要点

### 每个人都需要的文件

| 文件 | 作用 | 优先级 |
|----------|-------------|----------|
| **遗嘱** | 分配资产，为子女指定监护人 | 关键 |
| **授权委托书** | 失能时有人管理财务 | 关键 |
| **医疗指示** | 无法沟通时的医疗意愿 | 关键 |
| **受益人指定** | 覆盖 401k、IRA、人寿保险中的遗嘱 | 关键 |
| **信托**（可选） | 避免遗嘱认证、隐私、掌控 | 资产 > $500K 时重要 |

### 数字遗产清单

- [ ] 与可信赖之人共享密码管理器
- [ ] 所有金融账户和机构清单
- [ ] 加密钱包恢复短语安全存储
- [ ] 社交媒体遗产联系人已设置
- [ ] 邮箱账户恢复说明
- [ ] 保险保单已记录且可查找
- [ ] 保险箱钥匙位置已记录

---

## 阶段 11：财务审查节奏

### 每周（5 分钟）

- 检查银行/信用卡是否有未授权扣费
- 记录任何大额或异常支出
- 确认自动转账已完成

### 每月（30 分钟）

```yaml
monthly_review:
  month: "YYYY-MM"
  income_actual: 0
  expenses_actual: 0
  savings_actual: 0
  savings_rate_actual: 0
  budget_variances:
    over_budget: []
    under_budget: []
  net_worth_change: 0
  debt_paid_this_month: 0
  investments_contributed: 0
  action_items: []
```

### 每季度（1 小时）

- 更新净资产报表
- 审查投资配置（偏移 > 5% 则再平衡）
- 订阅审计
- 保险覆盖检查
- 更新财务目标进度

### 每年（半天）

- 完整财务计划审查
- 来年税务规划
- 保险比价
- 受益人指定审查
- 遗嘱/遗产文件审查
- 设定来年财务目标
- 协商账单（保险、电话、网络、订阅）

---

## 财务评分细则（0-100）

| 维度 | 权重 | 0-25 | 50 | 75 | 100 |
|-----------|--------|------|-----|-----|------|
| 应急基金 | 15% | < 1 个月 | 1-3 个月 | 3-6 个月 | 6+ 个月 |
| 债务管理 | 15% | 高息债务，无计划 | 有计划 | 仅低息 | 无债务 |
| 储蓄率 | 15% | < 5% | 10-15% | 15-25% | > 25% |
| 投资策略 | 15% | 未投资 | 投资但无计划 | 多元化 + 税务优化 | 全面优化 |
| 保险覆盖 | 10% | 重大缺口 | 基本覆盖 | 稳固覆盖 | 完全优化 |
| 税务优化 | 10% | 无税务规划 | 使用部分账户 | 最大化账户 | 完整策略 |
| 净资产增长 | 10% | 下降 | 持平 | 增长 | 加速 |
| 遗产规划 | 10% | 无 | 基本遗嘱 | 遗嘱 + POA + 指示 | 完整计划 |

### 评分指南

- **90-100**：财务精通——保持并优化
- **70-89**：根基稳固——优化税务与遗产
- **50-69**：建设中——专注储蓄率和债务
- **30-49**：起步——应急基金 + 还债
- **0-29**：危机模式——稳定现金流，最低债务还款

---

## 常见错误

| 错误 | 为何有害 | 修正 |
|---------|-------------|-----|
| 无应急基金 | 一次危机 = 债务螺旋 | 先建 $1K 起步金，再到 3 个月 |
| 生活方式膨胀 | 涨薪从未转化为财富 | 每次涨薪储蓄 50%+ |
| 高息债务只还最低额 | 利息复利反噬你 | 雪崩法或雪球法 |
| 不尽早投资 | 错过复利增长 | 今天就从每月 $50 开始 |
| 择时入市 | 错过最佳交易日 = 错过大部分收益 | 始终定额定投 |
| 终身寿险 | 昂贵、回报差 | 买定期险，将差额投资 |
| 无税务规划 | 白白损失数千 | 最大化税收优惠账户 |
| 忽视保险 | 一次事件 = 财务毁灭 | 覆盖灾难性风险 |
| 情绪化消费 | 破坏预算 | 超过 $100 的购买采用 48 小时规则 |
| 攀比他人 | 攀比驱动超支 | 追踪你自己的净资产，忽略他人 |

---

## 边界情况

### 不规律收入（自由职业/佣金）

- 基于过去一年中最低 3 个月平均值编制预算
- 在景气月份，把缓冲累积到提前 3 个月
- 区分企业和个人账户
- 立即预留 25-30% 用于税款（每季度预缴）
- 可变支出灵活调整，固定支出保持锁定

### 双收入/夫妻

- 决定：完全共有、完全分开，或混合（共有用于共同 + 分开用于个人）
- 推荐混合：共有账户用于账单/目标 + 个人"娱乐资金"账户
- 每月财务会议——一起回顾预算、目标、即将到来的支出
- 双方收入都买人寿保险
- 遗产规划至关重要——双方遗嘱、受益人一致

### 高收入（$200K+）

- 最大化所有税收优惠账户（401k、后门 Roth、HSA、若可行的大后门）
- 用捐赠者建议基金进行慈善捐赠
- 伞式责任险（$1-2M）
- 含信托的遗产规划
- 考虑税务多元化：税前 + Roth + 应税 + 房地产
- 警惕生活方式膨胀——储蓄率比收入更重要

### 重新开始（破产后/重大挫折后）

- 用担保信用卡重建信用
- 用零基预算（每一块钱都有去向）
- 应急基金是优先级 #1（哪怕 $500 也有帮助）
- 在现有债务管理好之前不增加新债
- 专注收入增长——技能、证书、副业收入

### 国际/多币种

- 以主要货币追踪，记录外币账户汇率
- 了解两国的纳税义务（美国公民按全球收入纳税）
- 若外国账户合计 > $10K 需提交 FBAR
- 外国金融资产需进行 FATCA 报告
- 对大额外币持仓进行货币对冲

---

## 代理自动化

### 每日
- 为新交易分类
- 标记异常支出（> 类别平均的 2 倍）
- 检查账户余额

### 每周
- 按类别生成支出摘要
- 对比实际与预算
- 若任一类别 > 月度预算的 90% 则提醒

### 每月
- 生成含差异的完整预算报告
- 更新净资产追踪
- 计算储蓄率
- 债务偿还进度更新
- 投资缴款追踪

### 每季度
- 净资产趋势图
- FI 百分比更新
- 保险审查提醒
- 再平衡检查（组合偏移 > 5%）

### 每年
- 完整财务健康评分（0-100）
- 同比净资产对比
- 税务优化审查
- 遗产文件审查提醒
- 来年目标设定

---

## 文件结构

```
finance/
├── net-worth-YYYY-MM.yaml      # Monthly net worth snapshots
├── budget-YYYY-MM.yaml         # Monthly budgets
├── debt-tracker.yaml           # Debt inventory and payoff progress
├── investment-allocation.yaml  # Current portfolio allocation
├── fi-tracker.yaml             # Financial independence progress
├── annual-expenses.yaml        # Sinking fund calendar
├── insurance-coverage.yaml     # All policies
├── estate-checklist.yaml       # Documents and beneficiaries
└── reviews/
    ├── monthly-YYYY-MM.md      # Monthly review notes
    └── annual-YYYY.md          # Annual review
```

---

## 自然语言命令

- "我的净资产是多少？" → 从最新快照计算
- "这个月预算如何？" → 对比实际与计划
- "我什么时候能无债务？" → 基于当前偿还速率计算
- "我在 FI 的轨道上吗？" → 显示 FI 百分比和剩余年数
- "为我的财务打分" → 运行 0-100 评分细则
- "多出的 $500 该怎么用？" → 按优先级顺序应用
- "审查我的订阅" → 列出所有周期性扣费及价值评分
- "税务优化检查" → 审查哪些账户已最大化
- "我能负担多大的房子？" → 基于收入和债务计算
- "对比本月与上月的支出" → 逐类别比较
- "再平衡检查" → 对比当前配置与目标
- "设定一个储蓄目标" → 创建带时间线和每月金额的目标
