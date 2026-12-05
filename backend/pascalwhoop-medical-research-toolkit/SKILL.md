---
name: medical-research-toolkit
description: |
  查询超过 14 个生物医学数据库，以进行药物再利用、靶点发现、临床试验和文献研究。通过统一的 MCP 端点访问 ChEMBL、PubMed、ClinicalTrials.gov、OpenTargets、OpenFDA、OMIM、Reactome、KEGG、UniProt 等。在研究疾病目标、寻找批准/研究药物、搜索临床证据、发现遗传关联或分析化合物生物活性数据时使用。
description_en: "Query over 14 biomedical databases for drug repurposing, target discovery, clinical trials, and literature research. Access ChEMBL, PubMed, ClinicalTrials.gov, OpenTargets, OpenFDA, OMIM, Reactome, KEGG, UniProt, and more through a unified MCP endpoint. Use when researching disease targets, finding approved/investigational drugs, searching clinical evidence, discovering genetic associations, or analyzing compound bioactivity data."
description_ar: "الاستعلام عن أكثر من 14 قاعدة بيانات طبية حيوية لإعادة توظيف الأدوية واكتشاف الأهداف والتجارب السريرية والبحث في الأدبيات. الوصول إلى ChEMBL وPubMed وClinicalTrials.gov وOpenTargets وOpenFDA وOMIM وReactome وKEGG وUniProt وغيرها عبر نقطة نهاية MCP موحدة. يُستخدم عند دراسة أهداف الأمراض، أو البحث عن أدوية معتمدة/قيد الدراسة، أو البحث عن أدلة سريرية، أو اكتشاف ارتباطات وراثية، أو تحليل بيانات النشاط الحيوي للمركبات."
description_ms: "Query over 14 biomedical databases for drug repurposing, target discovery, clinical trials and literature research. Access ChEMBL, PubMed, ClinicalTrials.gov, OpenTargets, OpenFDA, OMIM, Reactome, KEGG, UniProt and more via a unified MCP endpoint. Use when researching disease targets, finding approved/investigational drugs, searching clinical evidence, discovering genetic associations or analyzing compound bioactivity data."
description_vi: "Truy vấn hơn 14 cơ sở dữ liệu y sinh để tái sử dụng thuốc, phát hiện đích, thử nghiệm lâm sàng và nghiên cứu tài liệu. Truy cập ChEMBL, PubMed, ClinicalTrials.gov, OpenTargets, OpenFDA, OMIM, Reactome, KEGG, UniProt, v.v. qua điểm cuối MCP thống nhất. Sử dụng khi nghiên cứu đích bệnh, tìm thuốc đã phê duyệt/đang nghiên cứu, tìm kiếm bằng chứng lâm sàng, phát hiện liên kết di truyền hoặc phân tích dữ liệu hoạt tính sinh học của hợp chất."

---

# Medical Research Toolkit

Query 14+ biomedical databases for drug repurposing, target discovery, clinical evidence, and literature research — all via a unified MCP endpoint.

## ⚡ 30-Second Start

```bash
# Find drugs for myasthenia gravis
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"chembl_find_drugs_by_indication","arguments":{"indication":"myasthenia gravis","max_results":10}},"id":1}'
```

**That's it!** You now have approved and investigational drugs for the disease.

---

## Quick Recipes

### Find Drugs for a Disease

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"chembl_find_drugs_by_indication","arguments":{"indication":"myasthenia gravis","max_results":20}},"id":1}'
```

Returns: Approved + investigational drugs with max phase reached

### Find Disease Targets

```bash
# First: Find disease ID
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"opentargets_search","arguments":{"query":"myasthenia gravis","entity_type":"disease"}},"id":1}'

# Returns: disease ID (e.g., EFO_0004991)
# Then: Get targets
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"opentargets_get_associations","arguments":{"disease_id":"EFO_0004991","size":20}},"id":2}'
```

Returns: Top disease targets ranked by evidence strength (0-1 score)

### Search Literature

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"pubmed_search_articles","arguments":{"diseases":["myasthenia gravis"],"keywords":["immunotherapy"],"max_results":20}},"id":1}'
```

Returns: PubMed articles on myasthenia gravis immunotherapy

### Find Active Clinical Trials

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"ctg_search_studies","arguments":{"condition":"myasthenia gravis","recruitment_status":"RECRUITING","max_results":20}},"id":1}'
```

Returns: Actively recruiting trials for the disease

### Check Drug Safety

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"openfda_search_adverse_events","arguments":{"drug_name":"eculizumab","limit":50}},"id":1}'
```

Returns: FDA adverse event reports—check for serious outcomes, death, hospitalization

---

## What You Get

**14+ Integrated Databases**

| Database | What's Inside | Use For |
|----------|---------------|---------|
| **ChEMBL** | 2M drugs, bioactivity data | Finding approved/investigational drugs |
| **OpenTargets** | Disease-target links + evidence | Identifying therapeutic targets |
| **PubMed** | 35M+ articles + preprints | Literature review & validation |
| **ClinicalTrials.gov** | 400K+ active trials | Finding ongoing studies |
| **OpenFDA** | Adverse events, drug labels | Safety assessment |
| **OMIM** | Genetic diseases, genes → phenotypes | Understanding disease genetics |
| **Reactome** | Pathways, protein interactions | Mechanism understanding |
| **UniProt** | Protein sequences, annotations | Protein properties |
| **KEGG** | Metabolic & disease pathways | Systems-level view |
| **GWAS Catalog** | Genetic associations | Variant discovery |
| **Pathway Commons** | Integrated pathway data | Network analysis |
| **MyGene.info** | Gene annotations | ID mapping |
| **MyVariant.info** | Variant effects | Variant interpretation |
| + more | | |

---

## Use Cases

### 🧬 Drug Repurposing
Find non-standard-care drugs for rare/complex diseases:
1. Find disease targets (OpenTargets)
2. Search for drugs targeting those genes (ChEMBL)
3. Check ongoing trials (ClinicalTrials)
4. Verify safety (OpenFDA, PubMed)

### 🔬 Target Discovery
Identify novel therapeutic targets:
1. Find disease associations (OpenTargets, GWAS)
2. Get pathway context (Reactome, KEGG)
3. Review literature (PubMed)
4. Check protein properties (UniProt)

### 📋 Clinical Evidence Review
Compile evidence for a hypothesis:
1. Search trials (ClinicalTrials.gov)
2. Find literature (PubMed)
3. Check FDA data (OpenFDA)

### 📊 Literature Mining
Systematically search biomedical research:
1. PubMed: 35M+ articles searchable by gene, disease, drug, chemical
2. Preprints: bioRxiv, medRxiv
3. Filter by keywords, date, study type

---

## API Endpoint

**Production (No setup needed):**
```
https://mcp.cloud.curiloo.com/tools/unified/mcp
```

All 14+ databases unified into one endpoint.

**Running Locally:**
```bash
pip install medical-mcps
medical-mcps
# Available at: http://localhost:8000/tools/unified/mcp
```

---

## Complete References

See detailed guides for each database:

- **[PubMed Guide](./references/pubmed.md)** — Literature search (genes, diseases, keywords)
- **[ClinicalTrials Guide](./references/clinical-trials.md)** — Find active trials
- **[ChEMBL Guide](./references/chembl.md)** — Drug-target data & bioactivity
- **[OpenTargets Guide](./references/opentargets.md)** — Disease-target associations
- **[OpenFDA Guide](./references/openfda.md)** — Drug safety & adverse events
- **[OMIM Guide](./references/omim.md)** — Genetic diseases (requires API key)
- **[Other APIs](./references/other-apis.md)** — Reactome, UniProt, KEGG, GWAS, etc.

---

## Workflow Example

**Complete Drug Repurposing Pipeline:**

See [drug-repurposing-workflow.md](./scripts/drug-repurposing-workflow.md) for step-by-step example with all 8 steps + curl commands.

---

## API Keys

Most APIs are **free, no key required**. Optional keys for higher rate limits:

| Database | Key? | Why | Get Key |
|----------|------|-----|---------|
| ChEMBL | No | Public data | (not needed) |
| OpenTargets | No | Public data | (not needed) |
| PubMed | No | Public data | (not needed) |
| ClinicalTrials | No | Public data | (not needed) |
| **OMIM** | **Yes** | Proprietary data | https://omim.org/api |
| OpenFDA | Optional | Higher rate limits | https://open.fda.gov |
| NCI Clinical Trials | Optional | Higher rate limits | https://clinicaltrialsapi.cancer.gov |

---

## Rate Limits & Caching

- **No authentication** for production endpoint (public)
- **Rate limits**: Generous (~1000+ requests/day per database)
- **Caching**: Automatic 30-day HTTP caching (RFC 9111)
- **Cost**: $0 (all databases public or researcher-accessible)

---

## Common Patterns

### Batch Query Loop

```bash
# Search multiple targets
for gene in CHRNE RAPSN LRP4; do
  curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
    -H "Content-Type: application/json" -H "Accept: application/json" \
    -d "{\"jsonrpc\":\"2.0\",\"method\":\"tools/call\",\"params\":{\"name\":\"chembl_find_drugs_by_target\",\"arguments\":{\"target_name\":\"$gene\",\"max_results\":10}},\"id\":1}"
  sleep 1  # Be nice to the API
done
```

### ID Conversion

Need to convert IDs between databases?

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"nodenorm_get_normalized_nodes","arguments":{"curie":"HGNC:11998"}},"id":1}'
```

Returns: Equivalent IDs in NCBI Gene, Uniprot, Ensembl, MyGene, etc.

---

## Troubleshooting

**No results?**
- Try alternative terms (gene symbol vs protein name)
- Check spelling
- Use standardized IDs (gene symbols, disease names)
- Some APIs use specific ID formats (EFO vs MONDO, etc.)

**Too many results?**
- Add filters (max_results, phase, recruitment status)
- Use `limit` or `size` parameters
- Combine with other databases to narrow focus

**API key errors?**
- OMIM requires API key — get from https://omim.org/api
- Other databases optional — request key if hitting rate limits

---

## Next Steps

1. **Pick a use case** (drug repurposing, target discovery, etc.)
2. **Read the relevant database guide** from References section
3. **Copy a quick recipe** from above
4. **Customize parameters** for your disease/gene/drug
5. **Scale up** — build your full research workflow

---

## Resources

- **Source Code**: https://github.com/pascalwhoop/medical-mcps
- **Author**: Pascal Brockmeyer (@pascalwhoop)
- **Organization**: Every Cure (https://www.everycure.org)
- **License**: MIT

---

## Getting Help

- Database not working? → Check [Troubleshooting](#troubleshooting)
- Want detailed guide? → See [Complete References](#complete-references)
- Need a workflow example? → See [drug-repurposing-workflow.md](./scripts/drug-repurposing-workflow.md)
- Question about OpenClaw? → See [OPENCLAW-USAGE.md](./OPENCLAW-USAGE.md)

---

## 中文说明

# Medical Research Toolkit（医学研究工具包）

查询 14+ 个生物医学数据库，用于药物再利用、靶点发现、临床证据和文献研究——全部通过统一的 MCP 端点完成。

## ⚡ 30 秒上手

```bash
# Find drugs for myasthenia gravis
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"chembl_find_drugs_by_indication","arguments":{"indication":"myasthenia gravis","max_results":10}},"id":1}'
```

**就这么简单！** 你现在已经获得了该疾病的已批准药物和在研药物。

---

## 快速示例

### 查找某疾病的药物

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"chembl_find_drugs_by_indication","arguments":{"indication":"myasthenia gravis","max_results":20}},"id":1}'
```

返回：已批准 + 在研药物，附带其所达到的最高研发阶段（max phase）

### 查找疾病靶点

```bash
# First: Find disease ID
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"opentargets_search","arguments":{"query":"myasthenia gravis","entity_type":"disease"}},"id":1}'

# Returns: disease ID (e.g., EFO_0004991)
# Then: Get targets
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"opentargets_get_associations","arguments":{"disease_id":"EFO_0004991","size":20}},"id":2}'
```

返回：按证据强度排序（0-1 分）的疾病主要靶点

### 检索文献

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"pubmed_search_articles","arguments":{"diseases":["myasthenia gravis"],"keywords":["immunotherapy"],"max_results":20}},"id":1}'
```

返回：关于重症肌无力免疫疗法的 PubMed 文章

### 查找进行中的临床试验

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"ctg_search_studies","arguments":{"condition":"myasthenia gravis","recruitment_status":"RECRUITING","max_results":20}},"id":1}'
```

返回：该疾病正在积极招募中的试验

### 检查药物安全性

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"openfda_search_adverse_events","arguments":{"drug_name":"eculizumab","limit":50}},"id":1}'
```

返回：FDA 不良事件报告——检查是否有严重后果、死亡、住院等情况

---

## 你将获得什么

**14+ 个集成数据库**

| 数据库 | 内含内容 | 用途 |
|----------|---------------|---------|
| **ChEMBL** | 200 万种药物、生物活性数据 | 查找已批准/在研药物 |
| **OpenTargets** | 疾病-靶点关联 + 证据 | 识别治疗靶点 |
| **PubMed** | 3500 万+ 篇文章 + 预印本 | 文献综述与验证 |
| **ClinicalTrials.gov** | 40 万+ 项进行中的试验 | 查找正在进行的研究 |
| **OpenFDA** | 不良事件、药品说明书 | 安全性评估 |
| **OMIM** | 遗传性疾病、基因 → 表型 | 理解疾病遗传学 |
| **Reactome** | 通路、蛋白质相互作用 | 理解作用机制 |
| **UniProt** | 蛋白质序列、注释 | 蛋白质属性 |
| **KEGG** | 代谢与疾病通路 | 系统级视角 |
| **GWAS Catalog** | 遗传关联 | 变异发现 |
| **Pathway Commons** | 集成的通路数据 | 网络分析 |
| **MyGene.info** | 基因注释 | ID 映射 |
| **MyVariant.info** | 变异效应 | 变异解读 |
| + 更多 | | |

---

## 应用场景

### 🧬 药物再利用

为罕见病/复杂疾病寻找非标准治疗药物：
1. 查找疾病靶点（OpenTargets）
2. 搜索靶向这些基因的药物（ChEMBL）
3. 检查正在进行的试验（ClinicalTrials）
4. 验证安全性（OpenFDA、PubMed）

### 🔬 靶点发现

识别新的治疗靶点：
1. 查找疾病关联（OpenTargets、GWAS）
2. 获取通路背景（Reactome、KEGG）
3. 查阅文献（PubMed）
4. 检查蛋白质属性（UniProt）

### 📋 临床证据审查

为某个假设汇总证据：
1. 搜索试验（ClinicalTrials.gov）
2. 查找文献（PubMed）
3. 检查 FDA 数据（OpenFDA）

### 📊 文献挖掘

系统性地检索生物医学研究：
1. PubMed：3500 万+ 篇文章，可按基因、疾病、药物、化合物检索
2. 预印本：bioRxiv、medRxiv
3. 按关键词、日期、研究类型筛选

---

## API 端点

**生产环境（无需设置）：**
```
https://mcp.cloud.curiloo.com/tools/unified/mcp
```

将全部 14+ 个数据库统一到一个端点。

**本地运行：**
```bash
pip install medical-mcps
medical-mcps
# Available at: http://localhost:8000/tools/unified/mcp
```

---

## 完整参考资料

查看每个数据库的详细指南：

- **[PubMed Guide](./references/pubmed.md)** — 文献检索（基因、疾病、关键词）
- **[ClinicalTrials Guide](./references/clinical-trials.md)** — 查找进行中的试验
- **[ChEMBL Guide](./references/chembl.md)** — 药物-靶点数据与生物活性
- **[OpenTargets Guide](./references/opentargets.md)** — 疾病-靶点关联
- **[OpenFDA Guide](./references/openfda.md)** — 药物安全性与不良事件
- **[OMIM Guide](./references/omim.md)** — 遗传性疾病（需要 API key）
- **[Other APIs](./references/other-apis.md)** — Reactome、UniProt、KEGG、GWAS 等

---

## 工作流示例

**完整的药物再利用流程：**

参见 [drug-repurposing-workflow.md](./scripts/drug-repurposing-workflow.md)，其中包含全部 8 个步骤的逐步示例 + curl 命令。

---

## API 密钥

大多数 API **免费、无需密钥**。可选密钥可获得更高的速率限制：

| 数据库 | 需要密钥？ | 原因 | 获取密钥 |
|----------|------|-----|---------|
| ChEMBL | 否 | 公开数据 | （不需要） |
| OpenTargets | 否 | 公开数据 | （不需要） |
| PubMed | 否 | 公开数据 | （不需要） |
| ClinicalTrials | 否 | 公开数据 | （不需要） |
| **OMIM** | **是** | 专有数据 | https://omim.org/api |
| OpenFDA | 可选 | 更高的速率限制 | https://open.fda.gov |
| NCI Clinical Trials | 可选 | 更高的速率限制 | https://clinicaltrialsapi.cancer.gov |

---

## 速率限制与缓存

- 生产端点**无需身份认证**（公开）
- **速率限制**：宽松（每个数据库约 1000+ 次请求/天）
- **缓存**：自动 30 天 HTTP 缓存（RFC 9111）
- **费用**：$0（所有数据库均为公开或研究者可访问）

---

## 常见模式

### 批量查询循环

```bash
# Search multiple targets
for gene in CHRNE RAPSN LRP4; do
  curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
    -H "Content-Type: application/json" -H "Accept: application/json" \
    -d "{\"jsonrpc\":\"2.0\",\"method\":\"tools/call\",\"params\":{\"name\":\"chembl_find_drugs_by_target\",\"arguments\":{\"target_name\":\"$gene\",\"max_results\":10}},\"id\":1}"
  sleep 1  # Be nice to the API
done
```

### ID 转换

需要在数据库之间转换 ID？

```bash
curl -X POST https://mcp.cloud.curiloo.com/tools/unified/mcp \
  -H "Content-Type: application/json" -H "Accept: application/json" \
  -d '{"jsonrpc":"2.0","method":"tools/call","params":{"name":"nodenorm_get_normalized_nodes","arguments":{"curie":"HGNC:11998"}},"id":1}'
```

返回：在 NCBI Gene、Uniprot、Ensembl、MyGene 等中的等价 ID

---

## 故障排查

**没有结果？**
- 尝试替代术语（基因符号 vs 蛋白质名称）
- 检查拼写
- 使用标准化 ID（基因符号、疾病名称）
- 某些 API 使用特定的 ID 格式（EFO vs MONDO 等）

**结果太多？**
- 添加过滤条件（max_results、phase、招募状态）
- 使用 `limit` 或 `size` 参数
- 与其他数据库结合以缩小范围

**API 密钥错误？**
- OMIM 需要 API key——从 https://omim.org/api 获取
- 其他数据库可选——如遇到速率限制，再申请密钥

---

## 后续步骤

1. **选择一个应用场景**（药物再利用、靶点发现等）
2. **阅读相关数据库指南**（参见参考资料部分）
3. **复制上方的快速示例**
4. **自定义参数**以匹配你的疾病/基因/药物
5. **扩大规模**——构建你完整的研究工作流

---

## 资源

- **Source Code**: https://github.com/pascalwhoop/medical-mcps
- **Author**: Pascal Brockmeyer (@pascalwhoop)
- **Organization**: Every Cure (https://www.everycure.org)
- **License**: MIT

---

## 获取帮助

- 数据库无法工作？→ 查看 [Troubleshooting](#troubleshooting)
- 想要详细指南？→ 参见 [Complete References](#complete-references)
- 需要工作流示例？→ 参见 [drug-repurposing-workflow.md](./scripts/drug-repurposing-workflow.md)
- 关于 OpenClaw 的问题？→ 参见 [OPENCLAW-USAGE.md](./OPENCLAW-USAGE.md)
