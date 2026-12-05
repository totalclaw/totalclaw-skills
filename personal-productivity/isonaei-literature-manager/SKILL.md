---
name: literature-manager
description: 搜索、下载、转换、组织和审核学术文献集。当被要求查找论文、建立文献库、将论文添加到参考文献、下载 PDF、将论文转换为 Markdown、按类别组织参考文献、审核参考文献集或收集论文中提到的工具的代码/数据集链接时使用。
description_en: "Search, download, convert, organize and review scholarly literature collections. Use when asked to find a paper, build a bibliography, add a paper to references, download a PDF, convert a paper to Markdown, organize references by category, review a reference set, or collect code/dataset links for tools mentioned in the paper."
description_ar: "بحث وتنزيل وتحويل وتنظيم ومراجعة مجموعات الأدب العلمي. استخدمه عند مطالبتك بالعثور على مستند، أو إنشاء قائمة مراجع، أو إضافة مستند إلى المراجع، أو تنزيل ملف PDF، أو تحويل مستند إلى Markdown، أو تنظيم المراجع حسب الفئة، أو مراجعة مجموعة مرجعية، أو جمع روابط التعليمات البرمجية/مجموعة البيانات للأدوات المذكورة في المستند."
description_ms: "Cari, muat turun, tukar, susun dan semak koleksi literatur akademik. Gunakan apabila diminta untuk mencari kertas, membina pustaka rujukan, menambah kertas ke rujukan, memuat turun PDF, menukar kertas kepada Markdown, menyusun rujukan mengikut kategori, menyemak set rujukan atau mengumpul pautan kod/dataset alat yang disebut dalam kertas."
description_vi: "Tìm kiếm, tải xuống, chuyển đổi, tổ chức và xem xét bộ tài liệu học thuật. Sử dụng khi được yêu cầu tìm bài báo, xây dựng thư viện tài liệu, thêm bài báo vào tài liệu tham khảo, tải xuống PDF, chuyển đổi bài báo sang Markdown, tổ chức tài liệu tham khảo theo danh mục, xem xét bộ tài liệu tham khảo hoặc thu thập liên kết mã/dữ liệu của các công cụ được đề cập trong bài báo."

---

# Literature Manager

Manage academic literature collections: search → download → convert → organize → verify.

## Dependencies

- `pdftotext` (poppler-utils) — PDF text extraction
- `curl` — downloading
- `python3` — JSON processing in audit
- `file` (coreutils) — PDF validation
- `uvx markitdown[pdf]` (optional) — fallback PDF→MD converter (note: plain `uvx markitdown` does NOT work for PDFs — must use `uvx markitdown[pdf]`)

## Quick Start

```bash
# Download a single paper by DOI
bash scripts/download.sh "10.1038/s41592-024-02200-1" output_dir/

# Convert PDF to markdown
bash scripts/convert.sh paper.pdf output.md

# Verify a single PDF+MD pair
bash scripts/verify.sh paper.pdf paper.md

# Full audit of a references/ folder
bash scripts/audit.sh /path/to/references/
```

## Workflow

### 1. Search

Use `web_fetch` on Google Scholar:
```
https://scholar.google.com/scholar?q=QUERY&as_ylo=YEAR
```
Extract: title, authors, year, journal, DOI, PDF links.

For each result, identify the best open-access PDF source (see Download Strategy).

### 2. Download

Run `scripts/download.sh <DOI_or_URL> <output_dir/>` per paper. The script tries sources in order:
1. Direct publisher PDF (Nature, eLife, Frontiers, PNAS, bioRxiv, arXiv)
2. EuropePMC (`PMC_ID` → PDF)
3. bioRxiv/arXiv preprint
4. **Sci-Hub** — `https://sci-hub.box/<DOI>` (use when publisher is paywalled)

```bash
# Sci-Hub download example:
curl -L "https://sci-hub.box/10.1038/nature12345" -o paper.pdf
```

> ⚠️ **Legal note:** Sci-Hub may violate publisher terms of service or copyright law in some jurisdictions. Use only if you understand and accept the legal implications in your context.

If all sources fail (including Sci-Hub), flag as permanent paywall. Provide the user with the DOI and ask for manual download.

### 3. Convert

Run `scripts/convert.sh <input.pdf> <output.md>`. Uses `pdftotext` (reliable) with `uvx markitdown[pdf]` as fallback.

```bash
# Correct markitdown command for PDFs:
uvx markitdown[pdf] input.pdf > output.md

# ⚠️ The following will NOT work for PDFs (missing [pdf] extra):
# uvx markitdown input.pdf
```

Prefer `uvx markitdown[pdf]` over `pdftotext` when full fidelity (tables, figures captions) matters.

### 4. Organize

Standard folder structure:
```
references/
├── README.md              # Human index (summaries per category)
├── index.json             # Machine index (structured metadata)
├── RESOURCES.md           # Code repos + datasets
├── resources.json         # Structured version
├── <category-1>/
│   ├── papers/            # PDFs
│   └── markdown/          # Converted text
└── <category-N>/
    ├── papers/
    └── markdown/
```

Categories are user-defined. Number-prefix for sort order (e.g., `01-theoretical-frameworks/`).

#### index.json schema per paper
```json
{
  "id": "short_id",
  "title": "Full title",
  "authors": ["Author1", "Author2"],
  "year": 2024,
  "journal": "Journal Name",
  "doi": "10.xxxx/...",
  "category": "category_name",
  "subcategory": "optional",
  "pdf_path": "category/papers/filename.pdf",
  "markdown_path": "category/markdown/filename.md",
  "tags": ["tag1", "tag2"],
  "one_line_summary": "English one-liner",
  "key_concepts": ["concept1"],
  "relevance_to_project": "English description"
}
```

#### README.md pattern
Per category section, per paper: title, authors, year, journal, DOI, short summary in user's language.

### 4b. DOI-Based Filenames & Path Mapping

Downloaded files are often named using DOI format rather than `AuthorYear`:
```
10-1038_ncomms3018.md        # DOI: 10.1038/ncomms3018
10-1016_j-neuron-2015-03-034.md
```

When `markdown_path` entries in `index.json` become stale (e.g., after folder reorganization), maintain a separate mapping file:

```json
// temp/paper_md_mapping.json
{
  "author2024_keyword": "references/new-downloads/10-1038_s41592-024-02200-1.md",
  ...
}
```

To build this mapping: cross-reference each paper's DOI in `index.json` against actual files on disk. Use `find` + Python to automate.

#### index.json Known Pitfalls

- **`id: null` corruption**: If many entries have `id=null` and share the same `pdf_path`, the index was likely corrupted during a batch write. Rebuild from actual files on disk.
- **DOI errors**: Verify DOIs resolve correctly — typos in DOI fields are common (e.g., wrong suffix digits). Always cross-check with publisher page.
- **Dead `markdown_path`**: After restructuring folders, `markdown_path` in index.json often points to old locations. Use the mapping file above as the source of truth.

### 5. Verify

Run `scripts/audit.sh <references_dir/>` for full verification:
- Every PDF is valid (`file -b` = PDF)
- Every PDF title matches filename (`pdftotext | head`)
- Every PDF has matching markdown (and vice versa)
- index.json is valid, complete, paths exist, no duplicate IDs
- README.md stats match actual counts

### 6. Collect Resources

For tool/method papers, find GitHub repos and public datasets. Store in `RESOURCES.md` + `resources.json`.

## Sub-agent Strategy

For large batches, parallelize:
- **Download**: 1 sub-agent per batch of ~5-8 papers
- **Organize**: 1 sub-agent to build indexes
- **Verify**: 1 independent sub-agent (never the same as organizer)

Always use a separate sub-agent for verification (QC should not self-grade).

### ⚠️ Sub-agent Rules (Learned from Practice)

1. **One batch at a time** — do not spawn multiple note-writing batches simultaneously; LLM rate limits will cause silent failures
2. **Set a cron monitor whenever spawning long-running agents** — agents can fail silently without triggering auto-announce; cron catches this
3. **Cron monitor pattern:**
   ```
   1. Spawn agent(s)
   2. Immediately set a cron job (every 10-15 min, isolated agentTurn)
      → Check if expected output files exist
      → Re-spawn failed agents
      → When all complete: announce + delete cron
   3. After task finishes, confirm cron was removed
   ```

## Adding Papers Incrementally

To add papers to an existing collection:
1. Download + convert new papers into correct category folder
2. Append entries to index.json
3. Update README.md stats
4. Run audit to verify consistency

---

## 中文说明

# Literature Manager

管理学术文献集：搜索 → 下载 → 转换 → 组织 → 验证。

## 依赖项

- `pdftotext`（poppler-utils）— PDF 文本提取
- `curl` — 下载
- `python3` — 审核中的 JSON 处理
- `file`（coreutils）— PDF 校验
- `uvx markitdown[pdf]`（可选）— 备用 PDF→MD 转换器（注意：纯 `uvx markitdown` 对 PDF 不起作用——必须使用 `uvx markitdown[pdf]`）

## 快速开始

```bash
# Download a single paper by DOI
bash scripts/download.sh "10.1038/s41592-024-02200-1" output_dir/

# Convert PDF to markdown
bash scripts/convert.sh paper.pdf output.md

# Verify a single PDF+MD pair
bash scripts/verify.sh paper.pdf paper.md

# Full audit of a references/ folder
bash scripts/audit.sh /path/to/references/
```

## 工作流

### 1. 搜索

在 Google Scholar 上使用 `web_fetch`：
```
https://scholar.google.com/scholar?q=QUERY&as_ylo=YEAR
```
提取：标题、作者、年份、期刊、DOI、PDF 链接。

对于每个结果，确定最佳的开放获取 PDF 来源（参见 Download Strategy）。

### 2. 下载

对每篇论文运行 `scripts/download.sh <DOI_or_URL> <output_dir/>`。脚本按以下顺序尝试来源：
1. 出版商直接 PDF（Nature、eLife、Frontiers、PNAS、bioRxiv、arXiv）
2. EuropePMC（`PMC_ID` → PDF）
3. bioRxiv/arXiv 预印本
4. **Sci-Hub** — `https://sci-hub.box/<DOI>`（当出版商有付费墙时使用）

```bash
# Sci-Hub download example:
curl -L "https://sci-hub.box/10.1038/nature12345" -o paper.pdf
```

> ⚠️ **法律说明：** Sci-Hub 在某些司法管辖区可能违反出版商服务条款或版权法。仅在你理解并接受所处情境下的法律后果时使用。

如果所有来源都失败（包括 Sci-Hub），将其标记为永久付费墙。向用户提供 DOI 并请求手动下载。

### 3. 转换

运行 `scripts/convert.sh <input.pdf> <output.md>`。使用 `pdftotext`（可靠），并以 `uvx markitdown[pdf]` 作为备用。

```bash
# Correct markitdown command for PDFs:
uvx markitdown[pdf] input.pdf > output.md

# ⚠️ The following will NOT work for PDFs (missing [pdf] extra):
# uvx markitdown input.pdf
```

当需要完整保真度（表格、图注）时，优先使用 `uvx markitdown[pdf]` 而非 `pdftotext`。

### 4. 组织

标准文件夹结构：
```
references/
├── README.md              # Human index (summaries per category)
├── index.json             # Machine index (structured metadata)
├── RESOURCES.md           # Code repos + datasets
├── resources.json         # Structured version
├── <category-1>/
│   ├── papers/            # PDFs
│   └── markdown/          # Converted text
└── <category-N>/
    ├── papers/
    └── markdown/
```

类别由用户自定义。使用数字前缀以确定排序顺序（例如 `01-theoretical-frameworks/`）。

#### 每篇论文的 index.json schema
```json
{
  "id": "short_id",
  "title": "Full title",
  "authors": ["Author1", "Author2"],
  "year": 2024,
  "journal": "Journal Name",
  "doi": "10.xxxx/...",
  "category": "category_name",
  "subcategory": "optional",
  "pdf_path": "category/papers/filename.pdf",
  "markdown_path": "category/markdown/filename.md",
  "tags": ["tag1", "tag2"],
  "one_line_summary": "English one-liner",
  "key_concepts": ["concept1"],
  "relevance_to_project": "English description"
}
```

#### README.md 范式
按类别分节，每篇论文包含：标题、作者、年份、期刊、DOI，以及用户所用语言的简短摘要。

### 4b. 基于 DOI 的文件名与路径映射

下载的文件通常采用 DOI 格式而非 `AuthorYear` 命名：
```
10-1038_ncomms3018.md        # DOI: 10.1038/ncomms3018
10-1016_j-neuron-2015-03-034.md
```

当 `index.json` 中的 `markdown_path` 条目失效时（例如文件夹重组后），维护一个独立的映射文件：

```json
// temp/paper_md_mapping.json
{
  "author2024_keyword": "references/new-downloads/10-1038_s41592-024-02200-1.md",
  ...
}
```

构建此映射的方法：将 `index.json` 中每篇论文的 DOI 与磁盘上的实际文件交叉比对。使用 `find` + Python 自动化处理。

#### index.json 已知陷阱

- **`id: null` 损坏**：如果许多条目的 `id=null` 且共用相同的 `pdf_path`，则索引很可能在批量写入时被损坏。请从磁盘上的实际文件重建。
- **DOI 错误**：验证 DOI 能正确解析——DOI 字段中的拼写错误很常见（例如后缀数字错误）。务必与出版商页面交叉核对。
- **失效的 `markdown_path`**：在重构文件夹后，index.json 中的 `markdown_path` 常指向旧位置。请将上述映射文件作为真实来源。

### 5. 验证

运行 `scripts/audit.sh <references_dir/>` 进行完整验证：
- 每个 PDF 有效（`file -b` = PDF）
- 每个 PDF 标题与文件名匹配（`pdftotext | head`）
- 每个 PDF 都有对应的 markdown（反之亦然）
- index.json 有效、完整、路径存在、无重复 ID
- README.md 的统计数据与实际数量相符

### 6. 收集资源

对于工具/方法类论文，查找 GitHub 仓库和公开数据集。存储于 `RESOURCES.md` + `resources.json`。

## 子智能体策略

对于大批量任务，并行处理：
- **下载**：每批约 5-8 篇论文配 1 个子智能体
- **组织**：1 个子智能体负责构建索引
- **验证**：1 个独立子智能体（绝不与组织者相同）

验证始终使用独立的子智能体（质检不应自我评分）。

### ⚠️ 子智能体规则（实践经验总结）

1. **一次只处理一批** — 不要同时启动多个写笔记的批次；LLM 速率限制会导致静默失败
2. **每当启动长时间运行的智能体时设置 cron 监控** — 智能体可能在不触发自动通报的情况下静默失败；cron 可捕获此情况
3. **Cron 监控模式：**
   ```
   1. Spawn agent(s)
   2. Immediately set a cron job (every 10-15 min, isolated agentTurn)
      → Check if expected output files exist
      → Re-spawn failed agents
      → When all complete: announce + delete cron
   3. After task finishes, confirm cron was removed
   ```

## 增量添加论文

要向现有文献集添加论文：
1. 将新论文下载并转换到正确的类别文件夹中
2. 将条目追加到 index.json
3. 更新 README.md 的统计数据
4. 运行审核以验证一致性
