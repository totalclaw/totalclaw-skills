---
name: adme-property-predictor
description: 使用化学信息学模型和分子描述符预测候选药物的 ADME（吸收、分布、代谢、排泄）性质。
  评估类药性、生物利用度和药代动力学特征，以指导药物发现中的先导化合物优化和候选物筛选。
description_en: "Predict ADME (absorption, distribution, metabolism, excretion) properties for drug candidates using cheminformatics models and molecular descriptors. Evaluates drug-likeness, bioavailability, and pharmacokinetic profile to guide lead optimization and candidate selection in drug discovery."
description_ar: "توقع خصائص ADME (الامتصاص والتوزيع والاستقلاب والإخراج) للمرشحين الدوائيين باستخدام نماذج المعلوماتية الكيميائية والواصفات الجزيئية. يقيّم قابلية الدواء للاستخدام والتوافر الحيوي والملف الحركي الدوائي لتوجيه تحسين المركبات الرائدة واختيار المرشحين في اكتشاف الأدوية."
description_ms: "Meramal sifat ADME (penyerapan, taburan, metabolisme, perkumuhan) calon ubat menggunakan model kimioinformatik dan deskriptor molekul. Menilai keserupaan ubat, bioketersediaan dan profil farmakokinetik untuk membimbing pengoptimuman plumbum dan pemilihan calon dalam penemuan ubat."
description_vi: "Dự đoán đặc tính ADME (hấp thu, phân bố, chuyển hóa, thải trừ) của ứng viên thuốc bằng mô hình tin học hóa học và mô tả phân tử. Đánh giá khả năng giống thuốc, sinh khả dụng và đặc tính dược động học để hướng dẫn tối ưu hóa hợp chất dẫn đầu và lựa chọn ứng viên trong khám phá thuốc."
allowed-tools: [Read, Write, Bash, Edit]
license: MIT
metadata:
    skill-author: AIPOCH
---

# ADME Property Predictor

## Overview

Comprehensive pharmacokinetic prediction tool that assesses drug-likeness and ADME properties of small molecules using validated cheminformatics models, molecular descriptors, and structure-property relationships.

**Key Capabilities:**
- **Multi-Property Prediction**: Absorption, Distribution, Metabolism, Excretion
- **Drug-Likeness Scoring**: Lipinski's Rule of 5, Veber rules, QED score
- **Batch Processing**: Analyze compound libraries efficiently
- **Structure-Based Insights**: Identify liability hotspots and optimization opportunities
- **Comparative Analysis**: Rank candidates by predicted PK profile

## When to Use

**✅ Use this skill when:**
- Screening compound libraries for drug-like properties in early discovery
- Prioritizing lead compounds for advancement based on predicted PK
- Identifying ADME liabilities requiring structural optimization
- Comparing analogs to select candidates with optimal ADME profiles
- Filtering virtual screening hits before synthesis
- Generating ADME data for regulatory pre-submission packages
- Teaching pharmacokinetics and drug design principles

**❌ Do NOT use when:**
- Exact PK parameters needed for dosing → Use experimental PK studies
- Biologics (antibodies, proteins) → Use `antibody-pk-predictor`
- Natural products with complex structures → Models trained on synthetic small molecules
- Prodrugs requiring metabolic activation → Use `prodrug-activation-predictor`
- Prediction for clinical dosing decisions → **CRITICAL**: Experimental validation required
- Assessing toxicity or safety → Use `toxicity-structure-alert` or `admetox-predictor`

**Related Skills:**
- **上游**: `chemical-structure-converter` (structure preparation), `lipinski-rule-filter` (rule-based filtering)
- **下游**: `drug-candidate-evaluator` (integrated scoring), `molecular-dynamics-sim` (detailed binding)

## Integration with Other Skills

**Upstream Skills:**
- `chemical-structure-converter`: Convert between SMILES, InChI, MOL formats
- `lipinski-rule-filter`: Initial rule-based drug-likeness screening
- `chemical-structure-converter`: Generate 3D conformers for structure-based predictions
- `smiles-de-salter`: Remove salt counterions before analysis

**Downstream Skills:**
- `drug-candidate-evaluator`: Multi-parameter optimization including ADME
- `toxicity-structure-alert`: Assess safety alongside ADME
- `target-novelty-scorer`: Evaluate target uniqueness for selected candidates
- `biotech-pitch-deck-narrative`: Create investor materials with PK data

**Complete Workflow:**
```
Chemical Structure Converter (prepare structures) → 
  Lipinski Rule Filter (initial filtering) → 
    ADME Property Predictor (this skill, detailed PK) → 
      Drug Candidate Evaluator (integrated scoring) → 
        Toxicity Structure Alert (safety check)
```

## Core Capabilities

### 1. Absorption (A) Prediction

Predict intestinal absorption, solubility, and permeability:

```python
from scripts.adme_predictor import ADMEPredictor

predictor = ADMEPredictor()

# Predict absorption properties
absorption = predictor.predict_absorption(
    smiles="CC(=O)Oc1ccccc1C(=O)O",  # Aspirin
    properties=["all"]  # or specific: ["hia", "caco2", "solubility"]
)

print(absorption.summary())
```

**Predicted Properties:**
| Property | Model | Units | Interpretation |
|----------|-------|-------|----------------|
| **HIA** | ML + physicochemical | % | Human intestinal absorption; >80% good |
| **Caco-2** | QSPR | 10⁻⁶ cm/s | Permeability; >70 high, <25 low |
| **Solubility** | QSPR | mg/mL | Aqueous solubility; >0.1 mg/mL acceptable |
| **LogS** | QSPR | unitless | Intrinsic solubility; >-4 acceptable |
| **Lipinski Pass** | Rule-based | boolean | Passes all 5 rules |
| **Veber Pass** | Rule-based | boolean | PSA <140, rotatable bonds <10 |

**Best Practices:**
- ✅ Consider HIA and solubility together (high HIA but low solubility = dissolution-limited)
- ✅ Caco-2 good for oral absorption prediction; poor for BBB penetration
- ✅ Use both rule-based (Lipinski) and ML-based predictions for consensus
- ✅ Check solubility at physiological pH (not just intrinsic)

**Common Issues and Solutions:**

**Issue: Lipinski pass but poor solubility**
- Symptom: "Passes Rule of 5 but LogS = -5"
- Solution: Lipinski checks MW and LogP, not solubility directly; use explicit solubility prediction

**Issue: Caco-2 predicts high absorption but HIA low**
- Symptom: "Caco-2 = 85 (high) but HIA = 60%"
- Solution: Models have different training sets; Caco-2 is in vitro, HIA in vivo; HIA generally more reliable

### 2. Distribution (D) Prediction

Predict tissue distribution, protein binding, and brain penetration:

```python
# Predict distribution properties
distribution = predictor.predict_distribution(
    smiles="CC(=O)Oc1ccccc1C(=O)O",
    properties=["vd", "ppb", "bbb"]
)

# Access specific predictions
vd = distribution.volume_of_distribution
bbb = distribution.blood_brain_barrier
ppb = distribution.plasma_protein_binding
```

**Predicted Properties:**
| Property | Model | Units | Interpretation |
|----------|-------|-------|----------------|
| **Vd** | QSPR | L/kg | Volume of distribution; 0.1-10 typical |
| **PPB** | ML | % | Plasma protein binding; >90% high, <50% low |
| **BBB** | LogBB | unitless | Brain penetration; >0.3 penetrant |
| **fu** | Calculated | fraction | Free (unbound) fraction; 1 - PPB/100 |

**Best Practices:**
- ✅ High PPB (>90%) may require higher doses but longer half-life
- ✅ Low Vd (<0.3) = mainly in plasma; high Vd (>3) = extensive tissue distribution
- ✅ BBB penetration critical for CNS drugs; avoid for peripherally-acting drugs
- ✅ fu (free fraction) drives pharmacological activity, not total concentration

**Common Issues and Solutions:**

**Issue: BBB predictions unreliable for certain chemotypes**
- Symptom: "BBB model gives conflicting predictions for peptides"
- Solution: Models trained on small molecules; use specialized BBB predictors for peptides, macrocycles

**Issue: PPB overestimated for acidic drugs**
- Symptom: "PPB predicted 95% but experimental is 70%"
- Solution: Some models biased toward neutral/basic compounds; check model training set overlap

### 3. Metabolism (M) Prediction

Predict metabolic stability, CYP interactions, and liability sites:

```python
# Predict metabolism properties
metabolism = predictor.predict_metabolism(
    smiles="CC(=O)Oc1ccccc1C(=O)O",
    include_site_prediction=True
)

# Check CYP interactions
cyp_profile = metabolism.cyp_profile
stability = metabolism.metabolic_stability
```

**Predicted Properties:**
| Property | Model | Output | Interpretation |
|----------|-------|--------|----------------|
| **CYP Inhibition** | ML | IC50 or class | Potential DDI; <1 μM high risk |
| **CYP Substrate** | Classification | Boolean/Probability | Metabolized by specific CYP |
| **Stability** | ML | T1/2 or class | Microsomal/ hepatocyte stability |
| **Liability Sites** | Reactivity models | Atom indices | Soft spots for metabolism |
| **MAO Substrate** | Classification | Boolean | Monoamine oxidase substrate |

**Best Practices:**
- ✅ Screen for CYP3A4 inhibition early (most common DDI)
- ✅ Check if compound is CYP substrate (for polymorphism concerns)
- ✅ Identify metabolic hotspots for structural blocking
- ✅ Consider species differences (human vs rodent metabolism)

**Common Issues and Solutions:**

**Issue: False negatives for time-dependent inhibition (TDI)**
- Symptom: "No CYP inhibition predicted but TDI observed experimentally"
- Solution: Standard models predict reversible inhibition; use specialized TDI predictors

**Issue: Metabolic site prediction shows multiple hotspots**
- Symptom: "5 different atoms flagged as metabolic liabilities"
- Solution: Prioritize by reactivity score; consider blocking highest-risk site first

### 4. Excretion (E) Prediction

Predict clearance routes and elimination kinetics:

```python
# Predict excretion properties
excretion = predictor.predict_excretion(
    smiles="CC(=O)Oc1ccccc1C(=O)O",
    properties=["clearance", "half_life", "route"]
)

# Access predictions
clearance = excretion.clearance_ml_min_kg
t12 = excretion.half_life_hours
route = excretion.primary_route
```

**Predicted Properties:**
| Property | Model | Units | Interpretation |
|----------|-------|-------|----------------|
| **CL** | QSPR | mL/min/kg | Clearance; <5 low, 5-15 moderate, >15 high |
| **T1/2** | QSPR | hours | Half-life; 2-8h typical for oral drugs |
| **Route** | Classification | renal/biliary/mixed | Primary excretion pathway |
| **LogD** | QSPR | unitless | Distribution coefficient; affects clearance |

**Best Practices:**
- ✅ Half-life determines dosing frequency (T1/2 × 5 = time to steady state)
- ✅ Renal clearance predictable for polar compounds; hepatic less predictable
- ✅ High clearance (>15) may require high doses or prodrug approach
- ✅ Very long T1/2 (>24h) good for adherence but risk accumulation

**Common Issues and Solutions:**

**Issue: Clearance predictions highly variable**
- Symptom: "Same compound, different models give CL = 5 vs 20 mL/min/kg"
- Solution: Allometry-based methods unreliable for novel scaffolds; use average of multiple models

**Issue: Route prediction contradicts structure**
- Symptom: "Highly polar compound predicted biliary, expected renal"
- Solution: Check LogP/LogD; polar compounds (<0) usually renal; neutral/lipophilic (>1) usually hepatic

### 5. Integrated Drug-Likeness Scoring

Overall assessment combining all ADME properties:

```python
# Generate comprehensive drug-likeness score
druglikeness = predictor.calculate_druglikeness(
    smiles="CC(=O)Oc1ccccc1C(=O)O",
    methods=["qed", "muegge", "golden_triangle"]
)

# Multi-parameter optimization
mpo_score = predictor.mpo_score(
    smiles="CC(=O)Oc1ccccc1C(=O)O",
    target_profile={"hia": >80, "bbb": <0.3, "t12": "2-8h"}
)
```

**Scoring Methods:**
| Method | Description | Range | Good Score |
|--------|-------------|-------|------------|
| **QED** | Quantitative Estimation of Drug-likeness | 0-1 | >0.6 |
| **Muegge** | Bioavailability score | 0-6 | >4 |
| **MPO** | Multi-Parameter Optimization | 0-10 | >6 |

**Best Practices:**
- ✅ Use QED as quick overall metric; MPO for property-weighted scoring
- ✅ Don't rely solely on drug-likeness; efficacy and safety equally important
- ✅ Compare to marketed drugs in same class for context
- ✅ Track drug-likeness trends during optimization (should improve)

**Common Issues and Solutions:**

**Issue: Drug-likeness score conflicts with project needs**
- Symptom: "CNS drug has low QED (0.5) because high LogP needed for BBB"
- Solution: Drug-likeness rules biased toward oral drugs; use category-specific models (CNS, oncology, etc.)

### 6. Batch Processing and Library Screening

Analyze compound libraries efficiently:

```python
# Batch process library
results = predictor.batch_predict(
    input_file="library.smi",  # SMILES file
    properties=["all"],
    output_format="csv",
    n_workers=4  # Parallel processing
)

# Filter by criteria
filtered = results.filter(
    lipinski_pass=True,
    hia__gt=80,
    t12__between=(2, 8)
)

# Rank by multi-parameter score
ranked = results.rank(by="mpo_score", ascending=False)
```

**Best Practices:**
- ✅ Process in batches of 1000-10000 for memory efficiency
- ✅ Save intermediate results (crash recovery)
- ✅ Apply filters sequentially (Lipinski first, then detailed ADME)
- ✅ Check property distributions to identify outliers

**Common Issues and Solutions:**

**Issue: Batch processing runs out of memory**
- Symptom: "Killed: Out of memory" with 50K compounds
- Solution: Process in chunks; use generators instead of loading all into RAM

**Issue: Some compounds fail prediction**
- Symptom: "30% of library returns NaN"
- Solution: Check for invalid SMILES, unusual atoms, or molecules outside training set domain

## Complete Workflow Example

**From SMILES to prioritized candidates:**

```bash
# Step 1: Predict ADME for single compound
python scripts/main.py \
  --smiles "CC(=O)Oc1ccccc1C(=O)O" \
  --properties all \
  --output aspirin_adme.json

# Step 2: Batch process compound library
python scripts/main.py \
  --input library.smi \
  --properties absorption,distribution \
  --format csv \
  --output library_adme.csv

# Step 3: Filter and rank
python scripts/main.py \
  --input library_adme.csv \
  --filter "lipinski_pass=True,hia>80" \
  --rank-by qed \
  --top-n 100 \
  --output top_candidates.csv

```

**Python API Usage:**

```python
from scripts.adme_predictor import ADMEPredictor
from scripts.batch_processor import BatchProcessor

# Initialize
predictor = ADMEPredictor()
batch = BatchProcessor()

# Single compound analysis
aspirin = predictor.predict_all("CC(=O)Oc1ccccc1C(=O)O")
print(f"HIA: {aspirin.absorption.hia}%")
print(f"Half-life: {aspirin.excretion.t12} hours")

# Batch screening
results = batch.process(
    input_file="library.smi",
    predictor=predictor,
    properties=["absorption", "distribution"],
    n_workers=4
)

# Filter good candidates
good_candidates = results[
    (results.lipinski_pass == True) &
    (results.hia > 80) &
    (results.bbb < 0.3) &
    (results.t12.between(2, 8))
]
```

**Expected Output Files:**
```
output/
├── aspirin_adme.json           # Single compound detailed results
├── library_adme.csv            # Batch screening results
├── top_candidates.csv          # Filtered and ranked candidates
```

## Quality Checklist

**Pre-Prediction Checks:**
- [ ] SMILES string is valid and canonical
- [ ] Salt forms removed (if analyzing parent compound)
- [ ] Tautomeric state appropriate for physiological pH
- [ ] Stereochemistry specified (if relevant for activity)

**During Prediction:**
- [ ] Compound within model applicability domain (check similarity to training set)
- [ ] No unusual atoms or functional groups (models trained on typical drug-like space)
- [ ] MW in range 100-800 Da (outside range predictions less reliable)
- [ ] Predictions complete (no missing values for critical properties)

**Post-Prediction Verification:**
- [ ] Drug-likeness scores in reasonable range (sanity check)
- [ ] Individual properties internally consistent (e.g., high LogP predicts low solubility)
- [ ] **CRITICAL**: Comparison to experimental data if available (validate model for chemotype)
- [ ] Rankings align with medicinal chemistry intuition

**Before Making Decisions:**
- [ ] **CRITICAL**: Predictions are NOT experimental data; use for prioritization only
- [ ] Multiple orthogonal models give consistent results
- [ ] Structural alerts checked (toxicity, reactivity)
- [ ] Top candidates selected for experimental validation
- [ ] Documentation of model versions and confidence intervals

**For Regulatory Submissions:**
- [ ] Model validation documented (training set, test set performance)
- [ ] Applicability domain clearly defined
- [ ] Prediction uncertainty quantified
- [ ] Experimental confirmation for key predictions

## Common Pitfalls

**Over-Reliance Issues:**
- ❌ **Treating predictions as experimental facts** → Poor decision making
  - ✅ Use predictions for prioritization; experimental validation required for lead optimization

- ❌ **Single model dependency** → Miss model-specific biases
  - ✅ Compare multiple models; consensus predictions more reliable

- ❌ **Ignoring prediction confidence** → False sense of certainty
  - ✅ Check confidence intervals; low confidence predictions need higher scrutiny

**Input Issues:**
- ❌ **Invalid or non-canonical SMILES** → Wrong compound analyzed
  - ✅ Validate SMILES before prediction; use canonical forms

- ❌ **Analyzing salt forms** → Properties skewed by counterion
  - ✅ Remove salts using `smiles-de-salter`; analyze free base/acid

- ❌ **Ignoring stereochemistry** → Inaccurate predictions for chiral drugs
  - ✅ Specify stereochemistry explicitly; use 3D descriptors if available

**Interpretation Issues:**
- ❌ **Focusing on single property** → Miss overall profile
  - ✅ Consider all ADME properties; use integrated scores like QED or MPO

- ❌ **Rigid cutoff application** → Discard good candidates
  - ✅ Use cutoffs as guidelines; consider project-specific needs

- ❌ **Ignoring property correlations** → Unrealistic optimization
  - ✅ Recognize trade-offs (e.g., increasing LogP improves BBB but reduces solubility)

**Domain Issues:**
- ❌ **Applying to biologics** → Completely inappropriate
  - ✅ These models for small molecules only; use specialized tools for biologics

- ❌ **Extrapolating beyond training set** → Unreliable predictions
  - ✅ Check applicability domain; novel scaffolds need experimental validation

**Workflow Issues:**
- ❌ **No experimental validation** → Continue with false leads
  - ✅ Always validate top predictions experimentally

- ❌ **Not documenting model versions** → Irreproducible results
  - ✅ Record software version, model versions, prediction dates

## Troubleshooting

**Problem: All predictions show "out of domain" warning**
- Symptoms: "Compound outside training set" for entire library
- Causes: Library contains unusual chemotypes (peptidomimetics, macrocycles, etc.)
- Solutions:
  - Use specialized models for non-traditional chemotypes
  - Check if input format correct (SMILES vs InChI)
  - Verify no strange atoms (metals, silicon, etc.)

**Problem: Extreme predictions (negative solubility, >100% absorption)**
- Symptoms: "LogS = -15" or "HIA = 150%"
- Causes: Model extrapolation errors; invalid input structures
- Solutions:
  - Check input structure validity
  - Cap extreme values at physiologically plausible limits
  - Flag for manual review if outside typical ranges

**Problem: Batch processing extremely slow**
- Symptoms: "100 compounds taking 30 minutes"
- Causes: Single-threaded execution; complex models
- Solutions:
  - Enable parallel processing (--n-workers 4)
  - Use faster models for initial screening (QSAR vs ML)
  - Pre-filter with rule-based methods (Lipinski) before detailed ADME

**Problem: Inconsistent predictions across runs**
- Symptoms: "Same compound, different predictions on re-run"
- Causes: Random seed issues; stochastic models
- Solutions:
  - Set random seeds for reproducibility
  - Use deterministic models when consistency critical
  - Average multiple predictions if stochastic models necessary

**Problem: Properties contradict each other**
- Symptoms: "High LogP (4.5) but predicted very soluble"
- Causes: Model inconsistencies; prediction errors
- Solutions:
  - Check input structure (tautomeric form matters for both)
  - Lipophilic compounds (LogP > 3) typically have poor solubility
  - Use thermodynamic cycle checks if available

**Problem: Cannot process certain file formats**
- Symptoms: "Error: Unsupported format" for SDF or MOL files
- Causes: Format limitations; parser issues
- Solutions:
  - Convert to SMILES using `chemical-structure-converter`
  - Check file encoding (UTF-8 vs Latin-1)
  - Verify structure validity with external tools

## References

Available in `references/` directory:

- `lipinski_rules.md` - Detailed explanation of Rule of 5 and variants
- `qsar_models.md` - Technical documentation of predictive models
- `adme_databases.md` - Experimental ADME data sources for validation
- `property_ranges.md` - Acceptable ranges for marketed drugs by class
- `model_validation.md` - Validation statistics and applicability domains
- `cheminformatics_basics.md` - Introduction to molecular descriptors

## Scripts

Located in `scripts/` directory:

- `main.py` - CLI interface for ADME prediction
- `adme_predictor.py` - Core prediction engine
- `absorption.py` - Absorption property models
- `distribution.py` - Distribution property models
- `metabolism.py` - Metabolism prediction models
- `excretion.py` - Excretion and clearance models
- `druglikeness.py` - QED, MPO, and other scoring functions
- `batch_processor.py` - Library screening and parallel processing
- `validator.py` - Input validation and applicability domain checking

## Performance and Resources

**Prediction Speed:**
| Task | Time | Hardware |
|------|------|----------|
| Single compound | 0.5-2 sec | CPU |
| 100 compounds | 30-60 sec | CPU |
| 1000 compounds | 5-10 min | CPU |
| 1000 compounds | 2-3 min | 4-core parallel |
| 10,000 compounds | 30-60 min | 4-core parallel |

**System Requirements:**
- **RAM**: 4 GB minimum; 8 GB for large libraries (>10K compounds)
- **Storage**: 100 MB for models and dependencies
- **CPU**: Multi-core recommended for batch processing
- **No GPU required**: All models CPU-based

**Optimization Tips:**
- Process libraries in batches of 5000-10000
- Use rule-based filters (Lipinski) before expensive ML predictions
- Cache results to avoid re-prediction
- Parallel processing scales nearly linearly up to 8 cores

## Limitations

- **Small Molecules Only**: Models trained on drugs with MW 100-800 Da; unreliable for larger compounds
- **pH 7.4 Assumption**: Most models predict properties at physiological pH
- **Human-Specific**: Predictions for human PK; animal models may differ
- **Healthy Subject Assumption**: Does not account for disease states, drug interactions
- **Single Compound**: Does not predict formulation effects, salt form impact
- **Static Models**: Do not account for induction, inhibition, or time-dependent changes
- **Training Set Bias**: Underperforms for novel scaffolds not in training data
- **Qualitative Only**: For Go/No-Go decisions; not for precise quantitative predictions
- **No Toxicity**: ADME only; use separate tools for safety assessment

**Model Accuracy (Typical):**
- LogP: R² = 0.85-0.95 (very good)
- Solubility: R² = 0.65-0.80 (moderate)
- HIA: Accuracy = 75-85% (good)
- BBB: Accuracy = 70-80% (moderate)
- Metabolic stability: R² = 0.60-0.75 (moderate)
- T1/2: R² = 0.50-0.65 (challenging)

## Version History

- **v1.0.0** (Current): Initial release with 20+ ADME endpoints, QED scoring, batch processing
- Planned: Integration with PK simulation, population variability modeling, formulation effects

---

**⚠️ CRITICAL DISCLAIMER: These predictions are computational estimates for prioritization and guidance only. They do NOT replace experimental ADME studies required for regulatory submissions or clinical decision-making. Always validate predictions with appropriate in vitro and in vivo assays before advancing compounds.**

## Parameters

| Parameter | Type | Default | Description |
|-----------|------|---------|-------------|
| `--smiles` | str | Required | SMILES string of the molecule |
| `--properties` | str | ["all"] | Specific properties to calculate |
| `--format` | str | "json" | Output format |
| `--input` | str | Required | Input CSV file with SMILES column |
| `--output` | str | Required | Output file for results |

---

## 中文说明

# ADME 性质预测器

## 概述

一款全面的药代动力学预测工具，使用经过验证的化学信息学模型、分子描述符和结构-性质关系来评估小分子的类药性和 ADME 性质。

**核心能力：**
- **多性质预测**：吸收、分布、代谢、排泄
- **类药性评分**：Lipinski 五规则、Veber 规则、QED 评分
- **批量处理**：高效分析化合物库
- **基于结构的洞见**：识别风险热点和优化机会
- **比较分析**：按预测的 PK 特征对候选物排序

## 适用场景

**✅ 在以下情况使用本技能：**
- 在早期发现阶段筛选化合物库的类药性质
- 基于预测的 PK 为先导化合物的推进排定优先级
- 识别需要结构优化的 ADME 风险
- 比较类似物以选出 ADME 特征最佳的候选物
- 在合成前过滤虚拟筛选命中物
- 为监管预提交资料包生成 ADME 数据
- 教授药代动力学和药物设计原理

**❌ 在以下情况请勿使用：**
- 给药需要精确 PK 参数 → 使用实验 PK 研究
- 生物制剂（抗体、蛋白质）→ 使用 `antibody-pk-predictor`
- 结构复杂的天然产物 → 模型基于合成小分子训练
- 需要代谢激活的前药 → 使用 `prodrug-activation-predictor`
- 用于临床给药决策的预测 → **关键**：需要实验验证
- 评估毒性或安全性 → 使用 `toxicity-structure-alert` 或 `admetox-predictor`

**相关技能：**
- **上游**：`chemical-structure-converter`（结构准备）、`lipinski-rule-filter`（基于规则的过滤）
- **下游**：`drug-candidate-evaluator`（综合评分）、`molecular-dynamics-sim`（详细结合）

## 与其他技能的集成

**上游技能：**
- `chemical-structure-converter`：在 SMILES、InChI、MOL 格式之间转换
- `lipinski-rule-filter`：初始的基于规则的类药性筛选
- `chemical-structure-converter`：为基于结构的预测生成 3D 构象
- `smiles-de-salter`：在分析前移除盐的反离子

**下游技能：**
- `drug-candidate-evaluator`：包含 ADME 的多参数优化
- `toxicity-structure-alert`：在 ADME 之外评估安全性
- `target-novelty-scorer`：为选中的候选物评估靶点独特性
- `biotech-pitch-deck-narrative`：用 PK 数据制作投资人材料

**完整工作流：**
```
Chemical Structure Converter (prepare structures) → 
  Lipinski Rule Filter (initial filtering) → 
    ADME Property Predictor (this skill, detailed PK) → 
      Drug Candidate Evaluator (integrated scoring) → 
        Toxicity Structure Alert (safety check)
```

## 核心能力

### 1. 吸收（A）预测

预测肠道吸收、溶解度和渗透性：

（参见上文 Python 代码块）

**预测性质：**
| 性质 | 模型 | 单位 | 解读 |
|----------|-------|-------|----------------|
| **HIA** | ML + 理化性质 | % | 人体肠道吸收；>80% 良好 |
| **Caco-2** | QSPR | 10⁻⁶ cm/s | 渗透性；>70 高，<25 低 |
| **Solubility** | QSPR | mg/mL | 水溶解度；>0.1 mg/mL 可接受 |
| **LogS** | QSPR | 无量纲 | 本征溶解度；>-4 可接受 |
| **Lipinski Pass** | 基于规则 | boolean | 通过全部 5 条规则 |
| **Veber Pass** | 基于规则 | boolean | PSA <140，可旋转键 <10 |

**最佳实践：**
- ✅ 同时考量 HIA 与溶解度（HIA 高但溶解度低 = 溶出受限）
- ✅ Caco-2 适合口服吸收预测；不适合血脑屏障穿透
- ✅ 同时使用基于规则（Lipinski）和基于 ML 的预测以取得共识
- ✅ 检查生理 pH 下的溶解度（而非仅本征溶解度）

**常见问题与解决方案：**

**问题：通过 Lipinski 但溶解度差**
- 症状："通过五规则但 LogS = -5"
- 解决方案：Lipinski 检查 MW 和 LogP，不直接检查溶解度；使用显式的溶解度预测

**问题：Caco-2 预测高吸收但 HIA 低**
- 症状："Caco-2 = 85（高）但 HIA = 60%"
- 解决方案：模型训练集不同；Caco-2 为体外，HIA 为体内；HIA 通常更可靠

### 2. 分布（D）预测

预测组织分布、蛋白结合和脑穿透：

（参见上文 Python 代码块）

**预测性质：**
| 性质 | 模型 | 单位 | 解读 |
|----------|-------|-------|----------------|
| **Vd** | QSPR | L/kg | 分布容积；典型 0.1-10 |
| **PPB** | ML | % | 血浆蛋白结合；>90% 高，<50% 低 |
| **BBB** | LogBB | 无量纲 | 脑穿透；>0.3 可穿透 |
| **fu** | 计算值 | 分数 | 游离（未结合）分数；1 - PPB/100 |

**最佳实践：**
- ✅ 高 PPB（>90%）可能需要更高剂量但半衰期更长
- ✅ 低 Vd（<0.3）= 主要在血浆中；高 Vd（>3）= 广泛组织分布
- ✅ 脑穿透对 CNS 药物至关重要；外周作用药物应避免
- ✅ 驱动药理活性的是 fu（游离分数），而非总浓度

**常见问题与解决方案：**

**问题：某些化学类型的 BBB 预测不可靠**
- 症状："BBB 模型对肽类给出相互矛盾的预测"
- 解决方案：模型基于小分子训练；对肽类、大环类使用专门的 BBB 预测器

**问题：酸性药物的 PPB 被高估**
- 症状："PPB 预测 95% 但实验值为 70%"
- 解决方案：某些模型偏向中性/碱性化合物；检查模型训练集的重叠情况

### 3. 代谢（M）预测

预测代谢稳定性、CYP 相互作用和风险位点：

（参见上文 Python 代码块）

**预测性质：**
| 性质 | 模型 | 输出 | 解读 |
|----------|-------|--------|----------------|
| **CYP Inhibition** | ML | IC50 或类别 | 潜在 DDI；<1 μM 高风险 |
| **CYP Substrate** | 分类 | Boolean/概率 | 被特定 CYP 代谢 |
| **Stability** | ML | T1/2 或类别 | 微粒体/肝细胞稳定性 |
| **Liability Sites** | 反应性模型 | 原子索引 | 代谢易感点 |
| **MAO Substrate** | 分类 | Boolean | 单胺氧化酶底物 |

**最佳实践：**
- ✅ 尽早筛查 CYP3A4 抑制（最常见的 DDI）
- ✅ 检查化合物是否为 CYP 底物（针对多态性顾虑）
- ✅ 识别代谢热点以进行结构封闭
- ✅ 考虑物种差异（人 vs 啮齿类代谢）

**常见问题与解决方案：**

**问题：时间依赖性抑制（TDI）的假阴性**
- 症状："未预测出 CYP 抑制但实验观察到 TDI"
- 解决方案：标准模型预测可逆抑制；使用专门的 TDI 预测器

**问题：代谢位点预测显示多个热点**
- 症状："5 个不同原子被标记为代谢风险"
- 解决方案：按反应性评分排定优先级；考虑先封闭风险最高的位点

### 4. 排泄（E）预测

预测清除途径和消除动力学：

（参见上文 Python 代码块）

**预测性质：**
| 性质 | 模型 | 单位 | 解读 |
|----------|-------|-------|----------------|
| **CL** | QSPR | mL/min/kg | 清除率；<5 低，5-15 中，>15 高 |
| **T1/2** | QSPR | hours | 半衰期；口服药典型 2-8h |
| **Route** | 分类 | renal/biliary/mixed | 主要排泄途径 |
| **LogD** | QSPR | 无量纲 | 分配系数；影响清除率 |

**最佳实践：**
- ✅ 半衰期决定给药频率（T1/2 × 5 = 达稳态时间）
- ✅ 极性化合物的肾清除可预测；肝清除较难预测
- ✅ 高清除率（>15）可能需要高剂量或前药策略
- ✅ 极长的 T1/2（>24h）有利于依从性但有蓄积风险

**常见问题与解决方案：**

**问题：清除率预测高度可变**
- 症状："同一化合物，不同模型给出 CL = 5 vs 20 mL/min/kg"
- 解决方案：基于异速生长的方法对新颖骨架不可靠；使用多个模型的平均值

**问题：途径预测与结构矛盾**
- 症状："高极性化合物预测为胆汁排泄，预期为肾排泄"
- 解决方案：检查 LogP/LogD；极性化合物（<0）通常经肾；中性/亲脂（>1）通常经肝

### 5. 综合类药性评分

结合所有 ADME 性质的整体评估：

（参见上文 Python 代码块）

**评分方法：**
| 方法 | 描述 | 范围 | 良好分数 |
|--------|-------------|-------|------------|
| **QED** | 类药性定量估计 | 0-1 | >0.6 |
| **Muegge** | 生物利用度评分 | 0-6 | >4 |
| **MPO** | 多参数优化 | 0-10 | >6 |

**最佳实践：**
- ✅ 用 QED 作为快速的整体指标；用 MPO 进行按性质加权的评分
- ✅ 不要仅依赖类药性；疗效和安全性同等重要
- ✅ 与同类已上市药物比较以获得参照
- ✅ 在优化过程中跟踪类药性趋势（应当改善）

**常见问题与解决方案：**

**问题：类药性评分与项目需求冲突**
- 症状："CNS 药物 QED 低（0.5），因为穿过 BBB 需要高 LogP"
- 解决方案：类药性规则偏向口服药；使用特定类别的模型（CNS、肿瘤学等）

### 6. 批量处理与化合物库筛选

高效分析化合物库：

（参见上文 Python 代码块）

**最佳实践：**
- ✅ 以 1000-10000 为批次处理以提高内存效率
- ✅ 保存中间结果（崩溃恢复）
- ✅ 顺序应用过滤器（先 Lipinski，再详细 ADME）
- ✅ 检查性质分布以识别离群值

**常见问题与解决方案：**

**问题：批量处理内存耗尽**
- 症状：5 万个化合物时 "Killed: Out of memory"
- 解决方案：分块处理；使用生成器而非将全部加载到 RAM

**问题：部分化合物预测失败**
- 症状："30% 的库返回 NaN"
- 解决方案：检查无效 SMILES、异常原子或超出训练集域的分子

## 完整工作流示例

**从 SMILES 到排定优先级的候选物：**

（参见上文 bash 代码块）

**Python API 用法：**

（参见上文 Python 代码块）

**预期输出文件：**
```
output/
├── aspirin_adme.json           # Single compound detailed results
├── library_adme.csv            # Batch screening results
├── top_candidates.csv          # Filtered and ranked candidates
```

## 质量检查清单

**预测前检查：**
- [ ] SMILES 字符串有效且为规范形式
- [ ] 已移除盐形式（若分析母体化合物）
- [ ] 互变异构态适合生理 pH
- [ ] 已指定立体化学（若与活性相关）

**预测过程中：**
- [ ] 化合物在模型适用域内（检查与训练集的相似度）
- [ ] 无异常原子或官能团（模型基于典型类药空间训练）
- [ ] MW 在 100-800 Da 范围内（超出范围预测较不可靠）
- [ ] 预测完整（关键性质无缺失值）

**预测后验证：**
- [ ] 类药性评分在合理范围内（合理性检查）
- [ ] 各项性质内部一致（例如高 LogP 预测低溶解度）
- [ ] **关键**：若有实验数据则进行比较（针对该化学类型验证模型）
- [ ] 排序与药物化学直觉一致

**做决策前：**
- [ ] **关键**：预测不是实验数据；仅用于排定优先级
- [ ] 多个正交模型给出一致结果
- [ ] 已检查结构警示（毒性、反应性）
- [ ] 已选出顶级候选物进行实验验证
- [ ] 记录模型版本和置信区间

**用于监管提交：**
- [ ] 记录模型验证（训练集、测试集表现）
- [ ] 明确定义适用域
- [ ] 量化预测不确定性
- [ ] 对关键预测进行实验确认

## 常见陷阱

**过度依赖问题：**
- ❌ **将预测视为实验事实** → 决策不当
  - ✅ 用预测排定优先级；先导化合物优化需要实验验证

- ❌ **依赖单一模型** → 漏掉模型特有的偏差
  - ✅ 比较多个模型；共识预测更可靠

- ❌ **忽略预测置信度** → 错误的确定感
  - ✅ 检查置信区间；低置信度预测需要更高审视

**输入问题：**
- ❌ **无效或非规范的 SMILES** → 分析了错误的化合物
  - ✅ 预测前验证 SMILES；使用规范形式

- ❌ **分析盐形式** → 性质被反离子扭曲
  - ✅ 用 `smiles-de-salter` 移除盐；分析游离碱/酸

- ❌ **忽略立体化学** → 对手性药物预测不准
  - ✅ 显式指定立体化学；若可用则使用 3D 描述符

**解读问题：**
- ❌ **只关注单一性质** → 漏掉整体特征
  - ✅ 考虑所有 ADME 性质；使用 QED 或 MPO 等综合评分

- ❌ **僵化套用阈值** → 丢弃了好的候选物
  - ✅ 把阈值当作指引；考虑项目特定需求

- ❌ **忽略性质相关性** → 不切实际的优化
  - ✅ 认清权衡（例如提高 LogP 改善 BBB 但降低溶解度）

**适用域问题：**
- ❌ **应用于生物制剂** → 完全不适用
  - ✅ 这些模型仅适用于小分子；生物制剂请用专门工具

- ❌ **外推到训练集之外** → 预测不可靠
  - ✅ 检查适用域；新颖骨架需要实验验证

**工作流问题：**
- ❌ **无实验验证** → 继续追逐错误的先导物
  - ✅ 始终对顶级预测进行实验验证

- ❌ **不记录模型版本** → 结果不可复现
  - ✅ 记录软件版本、模型版本、预测日期

## 故障排查

**问题：所有预测都显示"超出域"警告**
- 症状：整个库都提示"化合物超出训练集"
- 原因：库中含有异常化学类型（拟肽、大环等）
- 解决方案：
  - 对非传统化学类型使用专门模型
  - 检查输入格式是否正确（SMILES vs InChI）
  - 确认无奇怪原子（金属、硅等）

**问题：极端预测（负溶解度、>100% 吸收）**
- 症状："LogS = -15" 或 "HIA = 150%"
- 原因：模型外推错误；输入结构无效
- 解决方案：
  - 检查输入结构有效性
  - 将极端值上限设为生理上合理的界限
  - 若超出典型范围则标记为人工复核

**问题：批量处理极慢**
- 症状："100 个化合物耗时 30 分钟"
- 原因：单线程执行；模型复杂
- 解决方案：
  - 启用并行处理（--n-workers 4）
  - 初筛使用更快的模型（QSAR vs ML）
  - 在详细 ADME 之前用基于规则的方法（Lipinski）预过滤

**问题：多次运行预测结果不一致**
- 症状："同一化合物，重跑得到不同预测"
- 原因：随机种子问题；随机性模型
- 解决方案：
  - 设置随机种子以保证可复现性
  - 一致性关键时使用确定性模型
  - 若必须使用随机性模型，则对多次预测取平均

**问题：性质相互矛盾**
- 症状："高 LogP（4.5）但预测高溶解度"
- 原因：模型不一致；预测错误
- 解决方案：
  - 检查输入结构（互变异构形式对二者都有影响）
  - 亲脂化合物（LogP > 3）通常溶解度差
  - 若可用则使用热力学循环检查

**问题：无法处理某些文件格式**
- 症状：对 SDF 或 MOL 文件提示 "Error: Unsupported format"
- 原因：格式限制；解析器问题
- 解决方案：
  - 用 `chemical-structure-converter` 转换为 SMILES
  - 检查文件编码（UTF-8 vs Latin-1）
  - 用外部工具验证结构有效性

## 参考资料

位于 `references/` 目录：

- `lipinski_rules.md` - 五规则及其变体的详细说明
- `qsar_models.md` - 预测模型的技术文档
- `adme_databases.md` - 用于验证的实验 ADME 数据来源
- `property_ranges.md` - 按类别划分的已上市药物可接受范围
- `model_validation.md` - 验证统计数据和适用域
- `cheminformatics_basics.md` - 分子描述符入门

## 脚本

位于 `scripts/` 目录：

- `main.py` - ADME 预测的 CLI 接口
- `adme_predictor.py` - 核心预测引擎
- `absorption.py` - 吸收性质模型
- `distribution.py` - 分布性质模型
- `metabolism.py` - 代谢预测模型
- `excretion.py` - 排泄与清除模型
- `druglikeness.py` - QED、MPO 及其他评分函数
- `batch_processor.py` - 化合物库筛选与并行处理
- `validator.py` - 输入校验与适用域检查

## 性能与资源

**预测速度：**
| 任务 | 时间 | 硬件 |
|------|------|----------|
| 单个化合物 | 0.5-2 秒 | CPU |
| 100 个化合物 | 30-60 秒 | CPU |
| 1000 个化合物 | 5-10 分钟 | CPU |
| 1000 个化合物 | 2-3 分钟 | 4 核并行 |
| 10,000 个化合物 | 30-60 分钟 | 4 核并行 |

**系统要求：**
- **RAM**：最低 4 GB；大型库（>1 万化合物）需 8 GB
- **存储**：模型和依赖项需 100 MB
- **CPU**：批量处理建议多核
- **无需 GPU**：所有模型基于 CPU

**优化建议：**
- 以 5000-10000 为批次处理化合物库
- 在昂贵的 ML 预测前使用基于规则的过滤器（Lipinski）
- 缓存结果以避免重复预测
- 并行处理在 8 核以内近乎线性扩展

## 局限性

- **仅限小分子**：模型基于 MW 100-800 Da 的药物训练；对更大化合物不可靠
- **pH 7.4 假设**：大多数模型在生理 pH 下预测性质
- **特定于人体**：预测针对人体 PK；动物模型可能不同
- **健康受试者假设**：不考虑疾病状态、药物相互作用
- **单一化合物**：不预测制剂效应、盐形式影响
- **静态模型**：不考虑诱导、抑制或时间依赖性变化
- **训练集偏差**：对不在训练数据中的新颖骨架表现不佳
- **仅定性**：用于 Go/No-Go 决策；不用于精确定量预测
- **不含毒性**：仅 ADME；安全性评估请用单独工具

**模型准确度（典型）：**
- LogP：R² = 0.85-0.95（很好）
- 溶解度：R² = 0.65-0.80（中等）
- HIA：准确度 = 75-85%（良好）
- BBB：准确度 = 70-80%（中等）
- 代谢稳定性：R² = 0.60-0.75（中等）
- T1/2：R² = 0.50-0.65（有挑战）

## 版本历史

- **v1.0.0**（当前）：首个版本，含 20+ 个 ADME 端点、QED 评分、批量处理
- 计划中：与 PK 模拟集成、群体变异性建模、制剂效应

---

**⚠️ 关键免责声明：这些预测仅为用于排定优先级和指导的计算估计。它们不能替代监管提交或临床决策所需的实验 ADME 研究。在推进化合物之前，务必通过适当的体外和体内试验验证预测结果。**

## 参数

| 参数 | 类型 | 默认值 | 描述 |
|-----------|------|---------|-------------|
| `--smiles` | str | 必填 | 分子的 SMILES 字符串 |
| `--properties` | str | ["all"] | 要计算的特定性质 |
| `--format` | str | "json" | 输出格式 |
| `--input` | str | 必填 | 含 SMILES 列的输入 CSV 文件 |
| `--output` | str | 必填 | 结果的输出文件 |
