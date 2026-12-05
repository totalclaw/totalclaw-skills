---
name: afrexai-construction-estimator
description: "完整的建筑估算与成本管理系统。适用于编制项目估算、投标方案、成本明细、价值工程、变更单管理或建筑预算跟踪。涵盖住宅、商业和基础设施项目。当出现 'estimate'、'construction cost'、'bid'、'takeoff'、'cost breakdown'、'change order'、'value engineering'、'construction budget'、'unit pricing'、'RSMeans' 时触发。"
description_en: "A complete construction estimating and cost management system. Use for preparing project estimates, bid proposals, cost breakdowns, value engineering, change order management, or construction budget tracking. Covers residential, commercial, and infrastructure projects. Triggers on 'estimate', 'construction cost', 'bid', 'takeoff', 'cost breakdown', 'change order', 'value engineering', 'construction budget', 'unit pricing', 'RSMeans'."
description_ar: "نظام شامل لتقدير التكاليف وإدارتها في البناء. مناسب لإعداد تقديرات المشاريع وعروض العطاءات وتفصيل التكاليف والهندسة القيمية وإدارة أوامر التغيير وتتبع ميزانيات البناء. يغطي المشاريع السكنية والتجارية والبنية التحتية. يُفعَّل عند ظهور 'estimate' أو 'construction cost' أو 'bid' أو 'takeoff' أو 'cost breakdown' أو 'change order' أو 'value engineering' أو 'construction budget' أو 'unit pricing' أو 'RSMeans'."
description_ms: "Sistem anggaran dan pengurusan kos pembinaan lengkap. Sesuai untuk menyediakan anggaran projek, cadangan tender, pecahan kos, kejuruteraan nilai, pengurusan pesanan perubahan atau penjejakan bajet pembinaan. Merangkumi projek kediaman, komersial dan infrastruktur. Dicetuskan apabila 'estimate', 'construction cost', 'bid', 'takeoff', 'cost breakdown', 'change order', 'value engineering', 'construction budget', 'unit pricing', 'RSMeans' muncul."
description_vi: "Hệ thống quản lý ước tính và chi phí xây dựng toàn diện. Phù hợp để lập ước tính dự án, hồ sơ dự thầu, phân tích chi phí, kỹ thuật giá trị, quản lý lệnh thay đổi hoặc theo dõi ngân sách xây dựng. Bao gồm dự án nhà ở, thương mại và hạ tầng. Kích hoạt khi xuất hiện 'estimate', 'construction cost', 'bid', 'takeoff', 'cost breakdown', 'change order', 'value engineering', 'construction budget', 'unit pricing', 'RSMeans'."
---

# Construction Estimator Pro

> Complete construction estimating methodology — from quantity takeoff to bid submission. Zero dependencies.

---

## Phase 1: Project Classification & Estimate Type

### Estimate Type Decision Matrix

| Project Stage | Estimate Type | Accuracy | Basis | Use Case |
|---|---|---|---|---|
| Concept | Order of Magnitude | -30% to +50% | SF/unit costs | Go/no-go decisions |
| Schematic | Conceptual/Budget | -15% to +30% | Assembly costs | Budget approval |
| Design Dev | Detailed | -10% to +15% | Quantity takeoff | GMP/bid preparation |
| Construction Docs | Definitive/Bid | -5% to +10% | Full QTO + subs | Lump sum bid |
| Construction | Control | Actual costs | Committed + forecast | Cost management |

### Project Brief YAML

```yaml
project:
  name: ""
  number: ""
  type: residential | commercial | industrial | infrastructure | renovation
  delivery: design-bid-build | design-build | CM-at-risk | IPD
  location:
    city: ""
    state: ""
    zip: ""
    location_factor: 1.00  # RSMeans city cost index / national average
  owner: ""
  architect: ""
  
scope:
  gross_sf: 0
  stories: 0
  site_acres: 0
  description: ""
  
schedule:
  bid_date: ""
  construction_start: ""
  substantial_completion: ""
  duration_months: 0
  
estimate:
  type: order-of-magnitude | conceptual | detailed | definitive
  base_date: ""  # Date costs are based on
  escalation_rate: 0.04  # Annual construction cost escalation
  
assumptions:
  - ""
exclusions:
  - ""
allowances:
  - item: ""
    amount: 0
```

### Project Type Quick Reference

| Type | Key Considerations | Typical $/SF Range (2024-2026) |
|---|---|---|
| Single Family Residential | Foundation type, finishes grade, energy code | $150-$400/SF |
| Multi-Family | Unit mix, parking ratio, amenities | $200-$450/SF |
| Office (Class A) | Curtain wall, MEP density, TI allowance | $250-$550/SF |
| Retail | Shell vs TI, storefront, grease traps | $150-$350/SF |
| Healthcare/Hospital | Life safety, med gas, shielding | $400-$900/SF |
| K-12 Education | Prevailing wage, hazmat, phasing | $300-$600/SF |
| Warehouse/Distribution | Clear height, slab flatness, dock count | $80-$180/SF |
| Hotel | Star rating drives finish, FF&E budget | $200-$500/SF |
| Infrastructure (road/mile) | Soil conditions, utilities, traffic control | $2M-$10M/mile |

---

## Phase 2: Quantity Takeoff (QTO)

### CSI MasterFormat Division Structure

Use CSI MasterFormat 2018 for ALL estimates. Every line item maps to a division.

| Division | Name | Typical % of Total |
|---|---|---|
| 01 | General Requirements | 8-12% |
| 02 | Existing Conditions | 1-5% |
| 03 | Concrete | 8-15% |
| 04 | Masonry | 2-6% |
| 05 | Metals (Structural Steel) | 8-15% |
| 06 | Wood, Plastics, Composites | 3-8% |
| 07 | Thermal & Moisture Protection | 4-8% |
| 08 | Openings (Doors/Windows) | 3-7% |
| 09 | Finishes | 8-15% |
| 10 | Specialties | 1-3% |
| 11 | Equipment | 1-5% |
| 12 | Furnishings | 1-5% |
| 13 | Special Construction | 0-3% |
| 14 | Conveying Equipment (Elevators) | 1-4% |
| 21 | Fire Suppression | 2-4% |
| 22 | Plumbing | 4-8% |
| 23 | HVAC | 8-15% |
| 26 | Electrical | 8-15% |
| 27 | Communications | 1-3% |
| 28 | Electronic Safety & Security | 1-3% |
| 31 | Earthwork | 3-8% |
| 32 | Exterior Improvements | 2-6% |
| 33 | Utilities | 2-5% |

### QTO Best Practices

1. **Measure twice, price once** — QTO errors cascade through the entire estimate
2. **Use consistent units** — SF for areas, LF for linear, CY for volume, EA for items
3. **Add waste factors by material:**
   - Concrete: 5-8%
   - Masonry: 3-5%
   - Drywall: 10-12%
   - Roofing: 8-10%
   - Flooring (tile): 10-15%
   - Lumber: 8-10%
   - Rebar: 5-7%
   - Paint: 10-15%
4. **Document measurement methodology** — so anyone can verify
5. **Cross-check totals** — SF of drywall ≈ 2.5-3x floor area (both sides of walls + ceilings)

### QTO Line Item Template

```yaml
line_item:
  division: "03"
  spec_section: "03 30 00"
  description: "Cast-in-Place Concrete - Elevated Slabs"
  quantity: 450
  unit: CY
  unit_cost:
    labor: 85.00
    material: 165.00
    equipment: 25.00
    subcontractor: 0.00
  total_unit_cost: 275.00
  extended_cost: 123750.00
  waste_factor: 0.07
  adjusted_quantity: 481.5
  notes: "4500 PSI, #5 rebar @ 12\" OC EW, 6\" slab"
  source: "Sub quote - ABC Concrete (02/15/2026)"
  confidence: high | medium | low
```

### Quantity Verification Cross-Checks

| Check | Formula | Flag If |
|---|---|---|
| Concrete per SF | Total CY ÷ Building SF | >0.15 CY/SF (unless heavy structure) |
| Steel per SF | Total tons ÷ Building SF | >15 PSF (unless high-rise) |
| Drywall SF | Total drywall SF ÷ Floor SF | <2.0 or >4.0 ratio |
| Electrical per SF | Electrical $ ÷ Building SF | >$35/SF (standard office) |
| Plumbing fixtures | Count vs occupancy | Missing fixtures for code compliance |
| Parking spaces | Per local code requirements | Below minimum ratio |

---

## Phase 3: Pricing & Cost Assembly

### Unit Cost Development

**Cost source hierarchy (most reliable first):**
1. **Subcontractor quotes** (3 minimum per trade) — best for bid estimates
2. **Historical project data** — adjusted for location, time, scope
3. **RSMeans/Gordian data** — industry standard reference
4. **Vendor quotes** — for specific materials/equipment
5. **Published cost guides** — Marshall & Swift, Craftsman

### Labor Cost Build-Up

```yaml
labor_rate_build_up:
  trade: "Carpenter"
  base_wage: 42.50
  fringe_benefits: 18.75   # Health, pension, vacation, training
  payroll_taxes: 8.90      # FICA, FUTA, SUTA, workers comp
  total_burden: 27.65
  burdened_rate: 70.15
  
  productivity_factors:
    weather: 1.00           # 1.0 = normal, 1.15 = winter
    overtime: 1.00          # 1.0 = straight time, 1.5 = OT
    height: 1.00            # 1.0 = ground, 1.10 = >30ft
    congestion: 1.00        # 1.0 = open, 1.15 = tight
    shift: 1.00             # 1.0 = day, 1.10 = swing, 1.15 = night
  adjusted_rate: 70.15
```

### Subcontractor Quote Evaluation

Score each sub quote (use minimum 3 per trade):

| Factor | Weight | 1-5 Score |
|---|---|---|
| Price competitiveness | 30% | |
| Scope completeness (covers all spec sections?) | 25% | |
| Qualifications/exclusions (red flags?) | 20% | |
| Past performance/reputation | 15% | |
| Bond capacity/insurance | 10% | |
| **Weighted Total** | 100% | |

**Red flags in sub quotes:**
- "As needed" or "TBD" line items (scope gap)
- Short validity period (<30 days)
- Unusual exclusions (e.g., electrician excluding wire)
- No reference to spec sections
- Price significantly below others (they missed something)

### Crew Rate Assembly

```
Crew Daily Cost = Σ(Workers × Daily Rate) + Equipment Daily Cost
Crew Daily Output = Units per 8-hour day (from labor standards)
Unit Cost = Crew Daily Cost ÷ Crew Daily Output
```

**Example — Concrete Placement Crew:**
- 1 Foreman @ $75/hr × 8 = $600
- 4 Laborers @ $55/hr × 8 = $1,760
- 1 Vibrator operator @ $60/hr × 8 = $480
- Concrete pump (daily rental) = $1,200
- **Crew Daily Cost = $4,040**
- Daily output: 50 CY
- **Unit Labor+Equipment Cost = $80.80/CY**
- Material (concrete delivered) = $165/CY
- **Total in-place cost = $245.80/CY**

---

## Phase 4: Indirect Costs & Markups

### General Conditions (Division 01) Checklist

| Item | Duration-Based? | Typical Range |
|---|---|---|
| Project Manager | Yes | $12K-$18K/month |
| Superintendent | Yes | $10K-$16K/month |
| Project Engineer | Yes | $8K-$12K/month |
| Field Office (trailer) | Yes | $1K-$3K/month |
| Temporary utilities | Yes | $2K-$5K/month |
| Temporary toilets | Yes | $200-$500/month each |
| Dumpsters/waste removal | Yes | $1K-$4K/month |
| Safety equipment/supplies | Yes | $500-$2K/month |
| Small tools & consumables | Lump | 1-2% of labor |
| Final cleaning | Lump | $0.15-$0.50/SF |
| Permits (building) | Lump | Varies by jurisdiction |
| Insurance (Builder's Risk) | Lump | 0.5-1.5% of cost |
| Performance/Payment Bond | Lump | 1-3% of contract |
| Testing & inspection | Lump | 0.5-1.5% of cost |
| As-built documentation | Lump | $5K-$25K |
| Commissioning support | Lump | $10K-$50K |

**Rule of thumb:** General conditions = 8-15% of direct costs (lower for large projects, higher for small/complex).

### Markup Stack

```yaml
markup_calculation:
  direct_costs: 2500000
  
  general_conditions:
    percentage: 0.10
    amount: 250000
    
  subtotal_1: 2750000
  
  overhead:
    percentage: 0.05     # Home office overhead
    amount: 137500
    
  subtotal_2: 2887500
  
  profit:
    percentage: 0.05     # Varies by market/risk
    amount: 144375
    
  subtotal_3: 3031875
  
  contingency:
    design_contingency: 0.05    # For incomplete drawings
    construction_contingency: 0.03  # For unforeseen conditions
    amount: 242550
    
  bond:
    percentage: 0.015
    amount: 49118
    
  escalation:
    rate: 0.04           # Annual
    months_to_midpoint: 8
    amount: 88536
    
  total_estimate: 3412079
  cost_per_sf: 341.21    # For 10,000 SF building
```

### Contingency Guide

| Estimate Type | Design Contingency | Construction Contingency |
|---|---|---|
| Order of Magnitude | 15-25% | 10-15% |
| Conceptual | 10-15% | 5-10% |
| Detailed | 3-8% | 3-5% |
| Definitive/Bid | 0-3% | 2-3% |

**Contingency is NOT profit padding.** Track and justify every contingency draw.

---

## Phase 5: Bid Preparation & Strategy

### Bid/No-Bid Decision Scorecard

Score 1-5 for each (minimum 30 to bid):

| Factor | Weight | Score |
|---|---|---|
| Project type experience | 3x | |
| Client relationship/history | 2x | |
| Current workload capacity | 3x | |
| Geographic fit | 2x | |
| Profit potential | 3x | |
| Competition level (fewer = better) | 2x | |
| Risk profile (lower = better) | 3x | |
| Schedule feasibility | 2x | |
| Bonding capacity available | 2x | |
| **Weighted Total** | /110 | |

### Bid Day Checklist

**48 hours before:**
- [ ] All sub quotes received (minimum 3 per trade)
- [ ] All material quotes current (check expiration dates)
- [ ] Addenda reviewed and incorporated (ALL of them)
- [ ] Scope gaps identified and plugged
- [ ] Math verified (independent check)

**Day of bid:**
- [ ] Final sub quotes plugged in
- [ ] Markup/profit decision finalized
- [ ] Alternates priced if required
- [ ] Unit prices calculated if required
- [ ] Bid bond secured
- [ ] Bid form completed correctly (every blank filled)
- [ ] Acknowledge ALL addenda on bid form
- [ ] Authorized signature
- [ ] Delivered before deadline (allow 1+ hour buffer)

### Competitive Bid Strategy

**Market conditions affect markup:**
- Hot market (lots of work): Markup 8-12% (O&P combined)
- Normal market: Markup 6-10%
- Slow market: Markup 3-6%
- Must-win/strategic: Markup 2-4% (minimum to cover overhead)

**Bid spread analysis** (track your results):
```
Bid Spread = (Your Bid - Low Bid) ÷ Low Bid × 100
```
- Consistently >10% high → Your costs are inflated or productivity assumptions too conservative
- Consistently <2% from low → You might be leaving money on the table
- Target: Within 3-5% of winning bid

---

## Phase 6: Value Engineering (VE)

### VE Opportunity Matrix

| System | VE Opportunity | Typical Savings | Risk Level |
|---|---|---|---|
| Structural | Steel vs concrete frame | 5-15% of structure | Medium |
| Foundations | Spread vs mat vs piles | 10-30% of foundation | High (geotech dependent) |
| Envelope | Curtain wall vs storefront | 15-30% of facade | Low-Medium |
| Roofing | TPO vs modified bitumen | 10-20% of roofing | Low |
| Mechanical | VAV vs VRF | 10-25% of HVAC | Medium |
| Electrical | LED fixtures, panel optimization | 5-15% of electrical | Low |
| Finishes | Material substitutions | 10-40% of finishes | Low |
| Site | Reduce import/export of soil | 10-30% of sitework | Medium |

### VE Proposal Template

```yaml
ve_item:
  number: VE-001
  description: "Substitute VRF system for conventional VAV"
  division: "23"
  
  original:
    description: "VAV air handling system with ductwork"
    cost: 850000
    
  proposed:
    description: "Variable Refrigerant Flow (VRF) with DOAS"
    cost: 680000
    
  savings: 170000
  savings_pct: 20%
  
  impact:
    schedule: "Reduces mechanical rough-in by 2 weeks"
    quality: "Better zone control, lower operating cost"
    maintenance: "Higher per-unit cost but less ductwork"
    code_compliance: "Meets ASHRAE 90.1, verify local amendments"
    
  risk: medium
  recommendation: accept | reject | modify
  requires_redesign: yes | no
  redesign_cost: 15000
  net_savings: 155000
```

### VE Decision Rules

1. **Never VE life safety** — fire protection, structural integrity, egress
2. **Calculate lifecycle cost** — cheap upfront ≠ cheap over 20 years
3. **Get architect/engineer sign-off** before bidding VE alternates
4. **Document everything** — VE that isn't documented becomes a scope gap
5. **Owner decides** — present options with data, let them choose

---

## Phase 7: Change Order Management

### Change Order Pricing Rules

**Contractor markup on changes (typical):**
| Tier | Self-Performed Work | Subcontractor Work |
|---|---|---|
| Overhead | 10% | 5% |
| Profit | 10% | 5% |
| Bond | Add actual % | Add actual % |

**Time & Material (T&M) documentation requirements:**
- Daily time sheets signed by owner's rep
- Material invoices with delivery tickets
- Equipment logs with hours
- Photos of work in progress

### Change Order YAML Template

```yaml
change_order:
  number: CO-001
  date: ""
  description: ""
  
  reason:
    type: owner-directed | unforeseen-condition | design-error | code-change | scope-clarification
    rfi_number: ""
    
  cost_breakdown:
    labor:
      hours: 0
      rate: 0
      total: 0
    material:
      items: []
      total: 0
    equipment:
      items: []
      total: 0
    subcontractor:
      items: []
      total: 0
    direct_cost: 0
    markup: 0.15
    total_cost: 0
    
  schedule_impact:
    days: 0
    critical_path: yes | no
    explanation: ""
    
  status: pending | approved | rejected | negotiating
```

### Change Order Negotiation Tips

1. **Price it immediately** — delay weakens your position
2. **Submit with backup** — labor rates, material quotes, productivity analysis
3. **Separate time from money** — negotiate schedule impact independently
4. **Track cumulative impact** — 20 small changes = major schedule disruption (even if each is "0 days")
5. **Constructive acceleration** — if owner delays approval but expects same completion, document it
6. **Unit price book** — agree on unit prices at contract start for common change types

---

## Phase 8: Cost Control During Construction

### Earned Value Management (EVM)

```
Budget at Completion (BAC) = Total budget
Planned Value (PV) = Budgeted cost of work scheduled
Earned Value (EV) = Budgeted cost of work performed
Actual Cost (AC) = Actual cost of work performed

Schedule Performance Index (SPI) = EV / PV
  >1.0 = ahead of schedule
  <1.0 = behind schedule

Cost Performance Index (CPI) = EV / AC
  >1.0 = under budget
  <1.0 = over budget

Estimate at Completion (EAC) = BAC / CPI
Variance at Completion (VAC) = BAC - EAC
```

### Monthly Cost Report Template

```yaml
cost_report:
  project: ""
  period: ""
  report_date: ""
  
  summary:
    original_contract: 0
    approved_changes: 0
    pending_changes: 0
    current_budget: 0
    committed_cost: 0      # Subcontracts + POs
    actual_cost_to_date: 0
    forecast_to_complete: 0
    estimate_at_completion: 0
    variance: 0
    contingency_remaining: 0
    
  schedule:
    percent_complete: 0
    spi: 0
    cpi: 0
    days_ahead_behind: 0
    
  cash_flow:
    billed_to_date: 0
    collected_to_date: 0
    retention_held: 0
    
  risk_items:
    - description: ""
      potential_cost: 0
      probability: high | medium | low
      mitigation: ""
```

### Cost Control Red Flags

| Signal | What It Means | Action |
|---|---|---|
| CPI < 0.95 in first 25% | Systemic cost overrun | Root cause analysis NOW |
| Contingency burn > schedule % | Burning contingency too fast | Tighten change management |
| >5 pending COs unsigned | Cash flow risk, scope dispute | Escalate to PM/owner |
| Sub invoices > committed | Sub performing extra work | Verify scope, issue CO or stop work |
| Retainage release requests early | Sub cash flow problems | Monitor closely, check lien waivers |

---

## Phase 9: Specialty Estimate Types

### Renovation/Remodel Estimating

**Add these factors to renovation estimates:**
- Selective demolition: Price item-by-item (never lump sum)
- Hazmat survey: Asbestos ($3-5K), lead paint ($2-4K) — MANDATORY before bid
- Abatement: 2-5x removal cost vs new construction equivalent
- Protection of existing: Dust barriers, floor protection, HVAC isolation
- Working hours: Occupied buildings = nights/weekends = premium labor
- Discovery allowance: 10-15% for hidden conditions behind walls
- Temporary facilities: HVAC, power, restrooms during renovation
- Phasing/sequencing: Adds 15-30% management overhead

### Sitework Estimating

**Critical factors:**
```yaml
sitework_checklist:
  geotechnical:
    - Soil bearing capacity
    - Water table depth  
    - Rock depth (blasting vs mechanical?)
    - Contamination (Phase I/II ESA results)
    
  earthwork:
    cut_cy: 0
    fill_cy: 0
    import_export: 0    # Net CY to haul
    haul_distance_miles: 0
    compaction_required: standard | proctor_95 | proctor_98
    
  utilities:
    water_tap_fee: 0
    sewer_tap_fee: 0
    fire_line: 0
    storm_detention: required | not_required
    
  paving:
    asphalt_sy: 0
    concrete_sy: 0
    curb_lf: 0
    striping_lf: 0
    
  landscape:
    sod_sf: 0
    trees_ea: 0
    irrigation: yes | no
    erosion_control: silt_fence | inlet_protection | retention_pond
```

### MEP (Mechanical/Electrical/Plumbing) Quick Checks

| System | $/SF Benchmark (Commercial Office) | Flag If |
|---|---|---|
| HVAC | $25-$50/SF | >$55 or <$20 |
| Plumbing | $12-$25/SF | >$30 or <$8 |
| Fire Protection | $4-$8/SF | >$10 or <$3 |
| Electrical (power) | $18-$35/SF | >$40 or <$12 |
| Low voltage/data | $5-$12/SF | >$15 or <$3 |
| **Total MEP** | **$64-$130/SF** | **>$150 or <$46** |

---

## Phase 10: Escalation & Location Adjustments

### Construction Cost Escalation

```
Future Cost = Current Cost × (1 + Annual Rate) ^ (Months to Midpoint ÷ 12)
```

**Recent escalation trends (US):**
- 2020-2022: 8-15% annually (pandemic/supply chain)
- 2023-2024: 4-6% annually (normalizing)
- 2025-2026 forecast: 3-5% annually
- Long-term average: 3-4% annually

**Always escalate to the MIDPOINT of construction**, not the start.

### Location Factor Application

```
Local Cost = National Average Cost × City Cost Index
```

**Sample RSMeans City Cost Indices (100 = national average):**

| City | Index | | City | Index |
|---|---|---|---|---|
| New York, NY | 130-145 | | Dallas, TX | 88-95 |
| San Francisco, CA | 125-140 | | Atlanta, GA | 90-97 |
| Boston, MA | 115-130 | | Phoenix, AZ | 88-94 |
| Chicago, IL | 110-120 | | Denver, CO | 95-105 |
| Seattle, WA | 108-118 | | Nashville, TN | 88-95 |
| Washington, DC | 100-110 | | Charlotte, NC | 85-92 |
| Miami, FL | 92-100 | | Houston, TX | 85-93 |
| Minneapolis, MN | 105-112 | | Rural areas | 70-85 |

---

## Phase 11: Estimate Quality Review

### 100-Point Estimate Quality Rubric

| Dimension | Weight | Criteria |
|---|---|---|
| **Scope completeness** | 20 | All spec sections priced, no gaps, exclusions documented |
| **Quantity accuracy** | 20 | QTO verified, cross-checks pass, waste factors applied |
| **Pricing basis** | 15 | 3+ sub quotes per trade, current material prices, documented sources |
| **Indirect costs** | 10 | GCs detailed (not lump), schedule-based items tied to duration |
| **Markup appropriateness** | 10 | Market-competitive, risk-adjusted, contingency justified |
| **Documentation** | 10 | Assumptions listed, basis of estimate narrative, organized by division |
| **Adjustments** | 10 | Location factor applied, escalation to midpoint, seasonal factors |
| **Presentation** | 5 | Professional format, clear summary, alternates separated |

**Grading:** 90+ = Bid-ready | 75-89 = Needs refinement | 60-74 = Major gaps | <60 = Redo

### Peer Review Checklist

- [ ] All addenda acknowledged and incorporated?
- [ ] Spec sections cross-referenced to QTO? (no orphan specs)
- [ ] Sub quotes match scope of work? (read exclusions!)
- [ ] General conditions duration matches schedule?
- [ ] Bond premium calculated on TOTAL including markups?
- [ ] Sales tax applied correctly? (varies by state, some exempt)
- [ ] Prevailing wage rates used if required? (Davis-Bacon, state)
- [ ] Owner-furnished items excluded from pricing?
- [ ] Alternates priced separately and clearly?
- [ ] Math checked independently? (not just formula check — spot-check quantities)

---

## Phase 12: Common Mistakes & Edge Cases

### 10 Estimate-Killing Mistakes

| # | Mistake | Prevention |
|---|---|---|
| 1 | Missing addenda | Checklist: log every addendum, initial when incorporated |
| 2 | Incomplete sub scope | Write scope sheets with inclusions AND exclusions |
| 3 | Wrong labor rates | Verify union vs open shop, prevailing wage, location |
| 4 | No escalation | ALWAYS escalate to construction midpoint |
| 5 | Lump sum general conditions | Detail every line item tied to schedule |
| 6 | Ignoring phasing | Multi-phase = mobilize/demobilize multiple times |
| 7 | Missing temporary work | Shoring, dewatering, winter protection, dust control |
| 8 | Under-priced site conditions | Get geotech report BEFORE estimating foundations |
| 9 | Scope gaps between trades | Who installs the backing for the TV mount? |
| 10 | Not reading the fine print | Liquidated damages, retainage, payment terms |

### Edge Cases

**Occupied building renovation:**
- Work hours restriction → labor premium 15-40%
- Dust/noise control → add $2-5/SF
- Security/escort requirements → add supervision cost
- Existing condition discovery → 10-15% allowance minimum

**Remote/rural project:**
- Travel/per diem for crews → $150-$250/worker/day
- Material delivery premium → 5-15% depending on distance
- Limited sub market → fewer quotes, less competitive pricing
- Equipment mobilization → long haul costs for cranes, excavators

**Fast-track schedule:**
- Overtime premium → plan 20-30% labor cost increase
- Acceleration costs → additional supervision, equipment
- Out-of-sequence work → productivity losses 10-25%
- Premium material delivery → expediting fees

**Public/government work:**
- Prevailing wages → 20-40% labor cost increase
- DBE/MBE/WBE goals → subcontracting requirements, good faith effort
- Buy American/Buy America → material cost premium 10-30%
- Bid protest risk → ensure perfect compliance with ITB

**Design-Build:**
- Design contingency higher (incomplete docs at pricing)
- Self-perform vs sub trade-offs
- Design liability insurance (professional liability)
- Allowances for owner decisions not yet made

---

## Natural Language Commands

| Command | Action |
|---|---|
| "Estimate this project" | Run full estimate workflow from Phase 1 |
| "Price [division/trade]" | Develop unit costs for specific trade |
| "Check my quantities" | Run QTO verification cross-checks |
| "Value engineer [system]" | Generate VE alternatives with savings |
| "Write change order for [scope]" | Generate CO with pricing and backup |
| "Compare sub quotes for [trade]" | Score and compare subcontractor bids |
| "Monthly cost report" | Generate EVM-based cost report |
| "Bid/no-bid analysis for [project]" | Run decision scorecard |
| "Location adjust to [city]" | Apply RSMeans location factor |
| "Escalate costs to [date]" | Calculate escalation to future midpoint |
| "Review my estimate" | Run 100-point quality rubric |
| "Generate bid summary" | Format estimate for bid submission |

---

## 中文说明

# 建筑估算专业版

> 完整的建筑估算方法论——从工程量计算到投标提交。零依赖。

---

## 阶段 1：项目分类与估算类型

### 估算类型决策矩阵

| 项目阶段 | 估算类型 | 精度 | 依据 | 适用场景 |
|---|---|---|---|---|
| Concept | Order of Magnitude | -30% to +50% | SF/单位成本 | 立项/否决决策 |
| Schematic | Conceptual/Budget | -15% to +30% | 装配成本 | 预算批准 |
| Design Dev | Detailed | -10% to +15% | 工程量计算 | GMP/投标准备 |
| Construction Docs | Definitive/Bid | -5% to +10% | 完整 QTO + 分包 | 总价投标 |
| Construction | Control | 实际成本 | 已承诺 + 预测 | 成本管理 |

### 项目简报 YAML

```yaml
project:
  name: ""
  number: ""
  type: residential | commercial | industrial | infrastructure | renovation
  delivery: design-bid-build | design-build | CM-at-risk | IPD
  location:
    city: ""
    state: ""
    zip: ""
    location_factor: 1.00  # RSMeans city cost index / national average
  owner: ""
  architect: ""
  
scope:
  gross_sf: 0
  stories: 0
  site_acres: 0
  description: ""
  
schedule:
  bid_date: ""
  construction_start: ""
  substantial_completion: ""
  duration_months: 0
  
estimate:
  type: order-of-magnitude | conceptual | detailed | definitive
  base_date: ""  # Date costs are based on
  escalation_rate: 0.04  # Annual construction cost escalation
  
assumptions:
  - ""
exclusions:
  - ""
allowances:
  - item: ""
    amount: 0
```

### 项目类型速查

| 类型 | 关键考量 | 典型 $/SF 区间（2024-2026） |
|---|---|---|
| Single Family Residential | 基础类型、装修档次、节能规范 | $150-$400/SF |
| Multi-Family | 户型配比、车位比、配套设施 | $200-$450/SF |
| Office (Class A) | 幕墙、MEP 密度、TI 补贴 | $250-$550/SF |
| Retail | 毛坯 vs TI、店面、隔油池 | $150-$350/SF |
| Healthcare/Hospital | 生命安全、医用气体、屏蔽 | $400-$900/SF |
| K-12 Education | 现行工资、危险品、分期 | $300-$600/SF |
| Warehouse/Distribution | 净高、地坪平整度、装卸口数量 | $80-$180/SF |
| Hotel | 星级决定装修、FF&E 预算 | $200-$500/SF |
| Infrastructure (road/mile) | 土质条件、管线、交通管制 | $2M-$10M/mile |

---

## 阶段 2：工程量计算（QTO）

### CSI MasterFormat 分项结构

所有估算均使用 CSI MasterFormat 2018。每个细目都映射到某个分项。

| Division | 名称 | 典型占总额比例 |
|---|---|---|
| 01 | General Requirements | 8-12% |
| 02 | Existing Conditions | 1-5% |
| 03 | Concrete | 8-15% |
| 04 | Masonry | 2-6% |
| 05 | Metals (Structural Steel) | 8-15% |
| 06 | Wood, Plastics, Composites | 3-8% |
| 07 | Thermal & Moisture Protection | 4-8% |
| 08 | Openings (Doors/Windows) | 3-7% |
| 09 | Finishes | 8-15% |
| 10 | Specialties | 1-3% |
| 11 | Equipment | 1-5% |
| 12 | Furnishings | 1-5% |
| 13 | Special Construction | 0-3% |
| 14 | Conveying Equipment (Elevators) | 1-4% |
| 21 | Fire Suppression | 2-4% |
| 22 | Plumbing | 4-8% |
| 23 | HVAC | 8-15% |
| 26 | Electrical | 8-15% |
| 27 | Communications | 1-3% |
| 28 | Electronic Safety & Security | 1-3% |
| 31 | Earthwork | 3-8% |
| 32 | Exterior Improvements | 2-6% |
| 33 | Utilities | 2-5% |

### QTO 最佳实践

1. **量两遍，报一次价**——QTO 误差会贯穿整份估算层层放大
2. **使用一致的单位**——面积用 SF，线性用 LF，体积用 CY，按件用 EA
3. **按材料添加损耗系数：**
   - 混凝土：5-8%
   - 砌体：3-5%
   - 石膏板：10-12%
   - 屋面：8-10%
   - 地面（瓷砖）：10-15%
   - 木材：8-10%
   - 钢筋：5-7%
   - 涂料：10-15%
4. **记录测量方法**——以便任何人都能复核
5. **交叉核对总量**——石膏板 SF ≈ 楼面面积的 2.5-3 倍（墙两面 + 顶棚）

### QTO 细目模板

```yaml
line_item:
  division: "03"
  spec_section: "03 30 00"
  description: "Cast-in-Place Concrete - Elevated Slabs"
  quantity: 450
  unit: CY
  unit_cost:
    labor: 85.00
    material: 165.00
    equipment: 25.00
    subcontractor: 0.00
  total_unit_cost: 275.00
  extended_cost: 123750.00
  waste_factor: 0.07
  adjusted_quantity: 481.5
  notes: "4500 PSI, #5 rebar @ 12\" OC EW, 6\" slab"
  source: "Sub quote - ABC Concrete (02/15/2026)"
  confidence: high | medium | low
```

### 工程量校验交叉核对

| 核对项 | 公式 | 标记条件 |
|---|---|---|
| 每 SF 混凝土量 | Total CY ÷ Building SF | >0.15 CY/SF（除非重型结构） |
| 每 SF 钢材量 | Total tons ÷ Building SF | >15 PSF（除非高层） |
| 石膏板 SF | Total drywall SF ÷ Floor SF | <2.0 或 >4.0 比值 |
| 每 SF 电气费 | Electrical $ ÷ Building SF | >$35/SF（标准办公） |
| 卫生洁具 | 数量 vs 使用人数 | 缺少满足规范所需洁具 |
| 停车位 | 按当地规范要求 | 低于最低比率 |

---

## 阶段 3：定价与成本累加

### 单位成本编制

**成本来源优先级（最可靠者在前）：**
1. **分包商报价**（每个工种至少 3 家）——最适合投标估算
2. **历史项目数据**——按地点、时间、范围调整
3. **RSMeans/Gordian 数据**——行业标准参考
4. **供应商报价**——针对特定材料/设备
5. **公开成本指南**——Marshall & Swift、Craftsman

### 人工成本累加

```yaml
labor_rate_build_up:
  trade: "Carpenter"
  base_wage: 42.50
  fringe_benefits: 18.75   # Health, pension, vacation, training
  payroll_taxes: 8.90      # FICA, FUTA, SUTA, workers comp
  total_burden: 27.65
  burdened_rate: 70.15
  
  productivity_factors:
    weather: 1.00           # 1.0 = normal, 1.15 = winter
    overtime: 1.00          # 1.0 = straight time, 1.5 = OT
    height: 1.00            # 1.0 = ground, 1.10 = >30ft
    congestion: 1.00        # 1.0 = open, 1.15 = tight
    shift: 1.00             # 1.0 = day, 1.10 = swing, 1.15 = night
  adjusted_rate: 70.15
```

### 分包商报价评估

为每份分包报价打分（每个工种至少用 3 家）：

| 因素 | 权重 | 1-5 分 |
|---|---|---|
| 价格竞争力 | 30% | |
| 范围完整性（是否覆盖所有规范条款？） | 25% | |
| 资格条件/排除项（有无危险信号？） | 20% | |
| 过往业绩/声誉 | 15% | |
| 保证金能力/保险 | 10% | |
| **加权总分** | 100% | |

**分包报价中的危险信号：**
- "As needed" 或 "TBD" 细目（范围缺口）
- 有效期过短（<30 天）
- 异常的排除项（例如电工排除了线缆）
- 未引用规范条款
- 价格明显低于其他家（他们漏算了什么）

### 班组费率组装

```
Crew Daily Cost = Σ(Workers × Daily Rate) + Equipment Daily Cost
Crew Daily Output = Units per 8-hour day (from labor standards)
Unit Cost = Crew Daily Cost ÷ Crew Daily Output
```

**示例 —— 混凝土浇筑班组：**
- 1 Foreman @ $75/hr × 8 = $600
- 4 Laborers @ $55/hr × 8 = $1,760
- 1 Vibrator operator @ $60/hr × 8 = $480
- Concrete pump (daily rental) = $1,200
- **Crew Daily Cost = $4,040**
- 日产出：50 CY
- **Unit Labor+Equipment Cost = $80.80/CY**
- 材料（混凝土送达）= $165/CY
- **Total in-place cost = $245.80/CY**

---

## 阶段 4：间接成本与加价

### 总包条件（Division 01）检查清单

| 项目 | 是否按工期计？ | 典型区间 |
|---|---|---|
| Project Manager | 是 | $12K-$18K/month |
| Superintendent | 是 | $10K-$16K/month |
| Project Engineer | 是 | $8K-$12K/month |
| Field Office (trailer) | 是 | $1K-$3K/month |
| Temporary utilities | 是 | $2K-$5K/month |
| Temporary toilets | 是 | $200-$500/month each |
| Dumpsters/waste removal | 是 | $1K-$4K/month |
| Safety equipment/supplies | 是 | $500-$2K/month |
| Small tools & consumables | 总价 | 人工的 1-2% |
| Final cleaning | 总价 | $0.15-$0.50/SF |
| Permits (building) | 总价 | 因辖区而异 |
| Insurance (Builder's Risk) | 总价 | 成本的 0.5-1.5% |
| Performance/Payment Bond | 总价 | 合同的 1-3% |
| Testing & inspection | 总价 | 成本的 0.5-1.5% |
| As-built documentation | 总价 | $5K-$25K |
| Commissioning support | 总价 | $10K-$50K |

**经验法则：** 总包条件 = 直接成本的 8-15%（大项目偏低，小型/复杂项目偏高）。

### 加价堆叠

```yaml
markup_calculation:
  direct_costs: 2500000
  
  general_conditions:
    percentage: 0.10
    amount: 250000
    
  subtotal_1: 2750000
  
  overhead:
    percentage: 0.05     # Home office overhead
    amount: 137500
    
  subtotal_2: 2887500
  
  profit:
    percentage: 0.05     # Varies by market/risk
    amount: 144375
    
  subtotal_3: 3031875
  
  contingency:
    design_contingency: 0.05    # For incomplete drawings
    construction_contingency: 0.03  # For unforeseen conditions
    amount: 242550
    
  bond:
    percentage: 0.015
    amount: 49118
    
  escalation:
    rate: 0.04           # Annual
    months_to_midpoint: 8
    amount: 88536
    
  total_estimate: 3412079
  cost_per_sf: 341.21    # For 10,000 SF building
```

### 应急费指南

| 估算类型 | 设计应急费 | 施工应急费 |
|---|---|---|
| Order of Magnitude | 15-25% | 10-15% |
| Conceptual | 10-15% | 5-10% |
| Detailed | 3-8% | 3-5% |
| Definitive/Bid | 0-3% | 2-3% |

**应急费不是利润填充。** 跟踪并为每一笔应急费支取提供依据。

---

## 阶段 5：投标准备与策略

### 投标/不投标决策评分卡

每项打 1-5 分（至少 30 分才投标）：

| 因素 | 权重 | 得分 |
|---|---|---|
| 项目类型经验 | 3x | |
| 客户关系/历史 | 2x | |
| 当前工作量承载力 | 3x | |
| 地理契合度 | 2x | |
| 利润潜力 | 3x | |
| 竞争激烈程度（越少越好） | 2x | |
| 风险画像（越低越好） | 3x | |
| 进度可行性 | 2x | |
| 可用的保证金能力 | 2x | |
| **加权总分** | /110 | |

### 投标日检查清单

**提前 48 小时：**
- [ ] 所有分包报价已收齐（每个工种至少 3 家）
- [ ] 所有材料报价均为最新（检查到期日）
- [ ] 补充文件已审阅并纳入（全部）
- [ ] 范围缺口已识别并补齐
- [ ] 计算已核对（独立复核）

**投标当天：**
- [ ] 最终分包报价已填入
- [ ] 加价/利润决策已敲定
- [ ] 如需要，备选方案已计价
- [ ] 如需要，单价已计算
- [ ] 投标保证金已落实
- [ ] 投标表正确填写完毕（每个空格都填了）
- [ ] 在投标表上确认所有补充文件
- [ ] 授权签字
- [ ] 在截止前送达（预留 1 小时以上缓冲）

### 竞争性投标策略

**市场状况影响加价：**
- 火热市场（活儿多）：加价 8-12%（O&P 合计）
- 正常市场：加价 6-10%
- 萧条市场：加价 3-6%
- 志在必得/战略性：加价 2-4%（覆盖间接费的最低限）

**投标价差分析**（跟踪你的结果）：
```
Bid Spread = (Your Bid - Low Bid) ÷ Low Bid × 100
```
- 持续高 >10% → 你的成本虚高，或生产率假设过于保守
- 持续低于最低价 <2% → 你可能把钱留在桌上了
- 目标：在中标价的 3-5% 以内

---

## 阶段 6：价值工程（VE）

### VE 机会矩阵

| 系统 | VE 机会 | 典型节省 | 风险级别 |
|---|---|---|---|
| Structural | 钢结构 vs 混凝土框架 | 结构的 5-15% | 中 |
| Foundations | 独立基础 vs 筏板 vs 桩基 | 基础的 10-30% | 高（取决于岩土） |
| Envelope | 幕墙 vs 店面系统 | 外立面的 15-30% | 低-中 |
| Roofing | TPO vs 改性沥青 | 屋面的 10-20% | 低 |
| Mechanical | VAV vs VRF | HVAC 的 10-25% | 中 |
| Electrical | LED 灯具、配电盘优化 | 电气的 5-15% | 低 |
| Finishes | 材料替换 | 装修的 10-40% | 低 |
| Site | 减少土方进出场 | 场地工程的 10-30% | 中 |

### VE 提案模板

```yaml
ve_item:
  number: VE-001
  description: "Substitute VRF system for conventional VAV"
  division: "23"
  
  original:
    description: "VAV air handling system with ductwork"
    cost: 850000
    
  proposed:
    description: "Variable Refrigerant Flow (VRF) with DOAS"
    cost: 680000
    
  savings: 170000
  savings_pct: 20%
  
  impact:
    schedule: "Reduces mechanical rough-in by 2 weeks"
    quality: "Better zone control, lower operating cost"
    maintenance: "Higher per-unit cost but less ductwork"
    code_compliance: "Meets ASHRAE 90.1, verify local amendments"
    
  risk: medium
  recommendation: accept | reject | modify
  requires_redesign: yes | no
  redesign_cost: 15000
  net_savings: 155000
```

### VE 决策规则

1. **绝不对生命安全做 VE**——消防、结构完整性、疏散通道
2. **计算全生命周期成本**——前期便宜 ≠ 20 年下来便宜
3. **取得建筑师/工程师签字确认**后再为 VE 备选方案投标
4. **凡事留痕**——未记录的 VE 会变成范围缺口
5. **由业主决定**——带数据呈现选项，让他们选择

---

## 阶段 7：变更单管理

### 变更单定价规则

**承包商对变更的加价（典型）：**
| 层级 | 自营工作 | 分包工作 |
|---|---|---|
| Overhead | 10% | 5% |
| Profit | 10% | 5% |
| Bond | 加实际百分比 | 加实际百分比 |

**计时计料（T&M）的记录要求：**
- 由业主代表签字的每日工时单
- 带送货单的材料发票
- 带工时的设备日志
- 施工过程照片

### 变更单 YAML 模板

```yaml
change_order:
  number: CO-001
  date: ""
  description: ""
  
  reason:
    type: owner-directed | unforeseen-condition | design-error | code-change | scope-clarification
    rfi_number: ""
    
  cost_breakdown:
    labor:
      hours: 0
      rate: 0
      total: 0
    material:
      items: []
      total: 0
    equipment:
      items: []
      total: 0
    subcontractor:
      items: []
      total: 0
    direct_cost: 0
    markup: 0.15
    total_cost: 0
    
  schedule_impact:
    days: 0
    critical_path: yes | no
    explanation: ""
    
  status: pending | approved | rejected | negotiating
```

### 变更单谈判技巧

1. **立即定价**——拖延会削弱你的立场
2. **附带证明文件提交**——人工费率、材料报价、生产率分析
3. **把工期与金钱分开**——独立谈判进度影响
4. **跟踪累积影响**——20 个小变更 = 重大进度扰动（即便每个都是 "0 天"）
5. **建设性赶工**——若业主延迟批准却期望同样完工，记录在案
6. **单价手册**——在合同开始时就常见变更类型约定单价

---

## 阶段 8：施工期间的成本控制

### 挣值管理（EVM）

```
Budget at Completion (BAC) = Total budget
Planned Value (PV) = Budgeted cost of work scheduled
Earned Value (EV) = Budgeted cost of work performed
Actual Cost (AC) = Actual cost of work performed

Schedule Performance Index (SPI) = EV / PV
  >1.0 = ahead of schedule
  <1.0 = behind schedule

Cost Performance Index (CPI) = EV / AC
  >1.0 = under budget
  <1.0 = over budget

Estimate at Completion (EAC) = BAC / CPI
Variance at Completion (VAC) = BAC - EAC
```

### 月度成本报告模板

```yaml
cost_report:
  project: ""
  period: ""
  report_date: ""
  
  summary:
    original_contract: 0
    approved_changes: 0
    pending_changes: 0
    current_budget: 0
    committed_cost: 0      # Subcontracts + POs
    actual_cost_to_date: 0
    forecast_to_complete: 0
    estimate_at_completion: 0
    variance: 0
    contingency_remaining: 0
    
  schedule:
    percent_complete: 0
    spi: 0
    cpi: 0
    days_ahead_behind: 0
    
  cash_flow:
    billed_to_date: 0
    collected_to_date: 0
    retention_held: 0
    
  risk_items:
    - description: ""
      potential_cost: 0
      probability: high | medium | low
      mitigation: ""
```

### 成本控制危险信号

| 信号 | 含义 | 行动 |
|---|---|---|
| 前 25% 阶段 CPI < 0.95 | 系统性成本超支 | 立即做根因分析 |
| 应急费消耗 > 进度百分比 | 应急费烧得太快 | 收紧变更管理 |
| >5 个待签的变更单 | 现金流风险、范围争议 | 上报 PM/业主 |
| 分包发票 > 已承诺金额 | 分包在做额外工作 | 核实范围，发变更单或停工 |
| 提前申请释放质保金 | 分包现金流有问题 | 密切监控，核查留置权弃权书 |

---

## 阶段 9：专项估算类型

### 翻新/改造估算

**为翻新估算添加以下因素：**
- 选择性拆除：逐项计价（绝不一口价）
- 危险品调查：石棉（$3-5K）、含铅涂料（$2-4K）——投标前强制进行
- 治理处置：相比同等新建，为清除成本的 2-5 倍
- 现有保护：防尘隔离、地面保护、HVAC 隔离
- 工作时间：占用中的建筑 = 夜间/周末 = 人工溢价
- 发现性补贴：墙后隐蔽情况留 10-15%
- 临时设施：翻新期间的 HVAC、电力、卫生间
- 分期/工序：增加 15-30% 的管理间接费

### 场地工程估算

**关键因素：**
```yaml
sitework_checklist:
  geotechnical:
    - Soil bearing capacity
    - Water table depth  
    - Rock depth (blasting vs mechanical?)
    - Contamination (Phase I/II ESA results)
    
  earthwork:
    cut_cy: 0
    fill_cy: 0
    import_export: 0    # Net CY to haul
    haul_distance_miles: 0
    compaction_required: standard | proctor_95 | proctor_98
    
  utilities:
    water_tap_fee: 0
    sewer_tap_fee: 0
    fire_line: 0
    storm_detention: required | not_required
    
  paving:
    asphalt_sy: 0
    concrete_sy: 0
    curb_lf: 0
    striping_lf: 0
    
  landscape:
    sod_sf: 0
    trees_ea: 0
    irrigation: yes | no
    erosion_control: silt_fence | inlet_protection | retention_pond
```

### MEP（机械/电气/给排水）快速核对

| 系统 | $/SF 基准（商业办公） | 标记条件 |
|---|---|---|
| HVAC | $25-$50/SF | >$55 或 <$20 |
| Plumbing | $12-$25/SF | >$30 或 <$8 |
| Fire Protection | $4-$8/SF | >$10 或 <$3 |
| Electrical (power) | $18-$35/SF | >$40 或 <$12 |
| Low voltage/data | $5-$12/SF | >$15 或 <$3 |
| **Total MEP** | **$64-$130/SF** | **>$150 或 <$46** |

---

## 阶段 10：涨价与地域调整

### 建筑成本涨价

```
Future Cost = Current Cost × (1 + Annual Rate) ^ (Months to Midpoint ÷ 12)
```

**近期涨价趋势（美国）：**
- 2020-2022：年化 8-15%（疫情/供应链）
- 2023-2024：年化 4-6%（趋于正常）
- 2025-2026 预测：年化 3-5%
- 长期平均：年化 3-4%

**始终涨价到施工的中点**，而非起点。

### 地域系数应用

```
Local Cost = National Average Cost × City Cost Index
```

**RSMeans 城市成本指数示例（100 = 全国平均）：**

| 城市 | 指数 | | 城市 | 指数 |
|---|---|---|---|---|
| New York, NY | 130-145 | | Dallas, TX | 88-95 |
| San Francisco, CA | 125-140 | | Atlanta, GA | 90-97 |
| Boston, MA | 115-130 | | Phoenix, AZ | 88-94 |
| Chicago, IL | 110-120 | | Denver, CO | 95-105 |
| Seattle, WA | 108-118 | | Nashville, TN | 88-95 |
| Washington, DC | 100-110 | | Charlotte, NC | 85-92 |
| Miami, FL | 92-100 | | Houston, TX | 85-93 |
| Minneapolis, MN | 105-112 | | Rural areas | 70-85 |

---

## 阶段 11：估算质量评审

### 100 分估算质量量表

| 维度 | 权重 | 标准 |
|---|---|---|
| **范围完整性** | 20 | 所有规范条款已计价、无缺口、排除项已记录 |
| **工程量准确性** | 20 | QTO 已校验、交叉核对通过、损耗系数已应用 |
| **定价依据** | 15 | 每个工种 3+ 家分包报价、当前材料价格、来源已记录 |
| **间接成本** | 10 | 总包条件已细化（非一口价）、按工期计的项与工期挂钩 |
| **加价合理性** | 10 | 市场有竞争力、风险已调整、应急费有依据 |
| **文档** | 10 | 列出假设、估算依据说明、按分项组织 |
| **调整** | 10 | 已应用地域系数、涨价到中点、季节因素 |
| **呈现** | 5 | 专业格式、清晰摘要、备选项分列 |

**评级：** 90+ = 可投标 | 75-89 = 需细化 | 60-74 = 重大缺口 | <60 = 重做

### 同行评审检查清单

- [ ] 所有补充文件已确认并纳入？
- [ ] 规范条款已与 QTO 交叉引用？（无孤立的规范条款）
- [ ] 分包报价匹配工作范围？（读排除项！）
- [ ] 总包条件工期与进度一致？
- [ ] 保证金费用是基于含加价的总额计算的？
- [ ] 销售税正确应用？（因州而异，部分免税）
- [ ] 如需要，是否采用现行工资费率？（Davis-Bacon、州级）
- [ ] 业主提供的物项已从计价中排除？
- [ ] 备选项是否单独且清晰地计价？
- [ ] 计算已独立复核？（不只是公式检查——抽查工程量）

---

## 阶段 12：常见错误与边界情况

### 10 个致命估算错误

| # | 错误 | 预防 |
|---|---|---|
| 1 | 漏掉补充文件 | 清单：记录每份补充文件，纳入时签字 |
| 2 | 分包范围不完整 | 编写含纳入项 AND 排除项的范围表 |
| 3 | 人工费率错误 | 核实工会 vs 非工会、现行工资、地点 |
| 4 | 无涨价 | 始终涨价到施工中点 |
| 5 | 一口价总包条件 | 细化每个与进度挂钩的细目 |
| 6 | 忽视分期 | 多分期 = 多次进场/退场 |
| 7 | 漏掉临时工程 | 支护、降水、冬季防护、防尘 |
| 8 | 场地条件计价过低 | 在估算基础前先取得岩土报告 |
| 9 | 工种间的范围缺口 | 电视挂架的衬底由谁安装？ |
| 10 | 不读小字条款 | 误期赔偿金、质保金、付款条件 |

### 边界情况

**占用中的建筑翻新：**
- 工作时间限制 → 人工溢价 15-40%
- 防尘/噪声控制 → 加 $2-5/SF
- 安保/陪同要求 → 增加监理成本
- 现有情况发现 → 至少 10-15% 补贴

**偏远/乡村项目：**
- 班组差旅/出差补贴 → $150-$250/工人/天
- 材料运送溢价 → 视距离 5-15%
- 分包市场有限 → 报价更少、定价竞争力更弱
- 设备进场 → 起重机、挖掘机的长途运输费

**赶工进度：**
- 加班溢价 → 计划增加 20-30% 人工成本
- 赶工成本 → 额外监理、设备
- 工序错乱 → 生产率损失 10-25%
- 加急材料送达 → 加急费

**公共/政府工程：**
- 现行工资 → 人工成本增加 20-40%
- DBE/MBE/WBE 目标 → 分包要求、善意努力
- Buy American/Buy America → 材料成本溢价 10-30%
- 投标质疑风险 → 确保对 ITB 完全合规

**设计-建造：**
- 设计应急费更高（定价时图纸不完整）
- 自营 vs 分包的权衡
- 设计责任保险（职业责任险）
- 为业主尚未做出的决定预留补贴

---

## 自然语言命令

| 命令 | 行动 |
|---|---|
| "Estimate this project" | 从阶段 1 运行完整估算流程 |
| "Price [division/trade]" | 为特定工种编制单位成本 |
| "Check my quantities" | 运行 QTO 校验交叉核对 |
| "Value engineer [system]" | 生成带节省的 VE 备选方案 |
| "Write change order for [scope]" | 生成带定价和证明的变更单 |
| "Compare sub quotes for [trade]" | 为分包商投标打分并对比 |
| "Monthly cost report" | 生成基于 EVM 的成本报告 |
| "Bid/no-bid analysis for [project]" | 运行决策评分卡 |
| "Location adjust to [city]" | 应用 RSMeans 地域系数 |
| "Escalate costs to [date]" | 计算涨价到未来中点 |
| "Review my estimate" | 运行 100 分质量量表 |
| "Generate bid summary" | 格式化估算以供投标提交 |
