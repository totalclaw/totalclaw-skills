---
name: hxxra
description: |
  研究助理工作流程技能，包含五个核心命令：搜索论文、下载 PDF、分析内容、生成报告以及保存到 Zotero。入口点是一个Python脚本，位于scripts/hxxra.py并通过stdin/stdout（OpenClaw集成）调用。搜索使用 Google Scholar 和 arXiv API 的爬虫；下载使用Python请求或arXiv API；分析使用法学硕士；报告从analysis.json文件生成Markdown摘要；保存使用 Zotero API。
description_en: "Research assistant workflow skill with five core commands: search papers, download PDFs, analyze content, generate reports, and save to Zotero. The entry point is a Python script at scripts/hxxra.py, invoked via stdin/stdout (OpenClaw integration). Search uses Google Scholar and arXiv API crawlers; download uses Python requests or arXiv API; analysis uses an LLM; reports generate a Markdown summary from the analysis.json file; saving uses the Zotero API."
description_ar: "مهارة سير عمل مساعد البحث، وتشمل خمسة أوامر أساسية: البحث عن الأوراق، تنزيل PDF، تحليل المحتوى، إنشاء التقارير، والحفظ في Zotero. نقطة الدخول هي سكربت Python موجود في scripts/hxxra.py ويُستدعى عبر stdin/stdout (تكامل OpenClaw). يستخدم البحث زواحف Google Scholar وarXiv API؛ ويستخدم التنزيل طلبات Python أو arXiv API؛ ويستخدم التحليل نموذج لغوي كبير؛ وتُولَّد التقارير من ملف analysis.json كملخص Markdown؛ ويستخدم الحفظ API Zotero."
description_ms: "Kemahiran aliran kerja pembantu penyelidikan, mengandungi lima arahan teras: cari kertas, muat turun PDF, analisis kandungan, jana laporan dan simpan ke Zotero. Titik masuk ialah skrip Python yang terletak di scripts/hxxra.py dan dipanggil melalui stdin/stdout (integrasi OpenClaw). Carian menggunakan crawler Google Scholar dan arXiv API; muat turun menggunakan permintaan Python atau arXiv API; analisis menggunakan LLM; laporan dijana daripada fail analysis.json sebagai ringkasan Markdown; penyimpanan menggunakan Zotero API."
description_vi: "Trợ lý nghiên cứu Quy trình trình Kỹ năng, bao gồm năm lệnh cốt lõi: tìm kiếm bài báo, tải PDF, phân tích nội dung, tạo báo cáo và lưu vào Zotero. Điểm vào là một script Python nằm tại scripts/hxxra.py và được gọi qua stdin/stdout (tích hợp OpenClaw). Tìm kiếm dùng trình thu thập của Google Scholar và arXiv API; tải xuống dùng yêu cầu Python hoặc arXiv API; phân tích dùng LLM; báo cáo được tạo từ tệp analysis.json thành tóm tắt Markdown; lưu dùng Zotero API."

---

# hxxra

This skill is a Research Assistant that helps users search, download, analyze, report, and save research papers.

## Recommended Directory Structure

For better organization, it is recommended to create a dedicated workspace for `hxxra` under your OpenClaw working directory:

```
📁 workspace/                              # OpenClaw current working directory
└── 📁 hxxra/
    ├── 📁 searches/                       # Stores all search result JSON files
        ├── 2025-03-07_neural_radiance_fields_arxiv.json
        ├── 2025-03-07_transformer_architectures_scholar.json
        └── ...
    ├── 📁 papers/                           # Stores downloaded PDF files and per-paper analysis results (each as a subfolder)
        ├── papers_report.md                # Generated Markdown report summarizing all analyzed papers
        ├── 2023_Smith_NeRF_Explained/      # Folder named after the PDF (without extension)
          ├── 2023_Smith_NeRF_Explained.pdf
          ├── analysis.json                 # Structured output from LLM analysis
          └── notes.md                      # (Optional) User-added notes
        ├── 2024_Zhang_Transformer_Survey/
          ├── 2024_Zhang_Transformer_Survey.pdf
          ├── analysis.json
          └── ...
        └── ...
    └── 📁 logs/ # Stores execution logs
        └── hxxra_2025-03-07.log
```

This structure keeps all related files organized and easily accessible for review and further processing.

## Core Commands

### 1. **hxxra search** - Search for research papers

**Dependencies**: `pip install scholarly`

**Purpose**: Search for papers using Google Scholar and arXiv APIs

**Academic Note**: To account for the distinct characteristics of each data source, the tool adopts a differentiated sorting strategy—**arXiv results are ordered by submission date in descending order**, prioritizing the timeliness of recent research; **Google Scholar results retain the source's default relevance ranking**, ensuring strong alignment with the query keywords while appropriately weighing influential or classical literature.

**Parameters**:

- `-q, --query <string>` (Required): Search keywords
- `-s, --source <string>` (Optional): Data source: `arxiv` (default), `scholar`
- `-l, --limit <number>` (Optional): Number of results (default: 10)
- `-o, --output <path>` (Optional): JSON output file (default: `{workspace}/hxxra/searches/search_results.json`)

**Input Examples**:

```json
{"command": "search", "query": "neural radiance fields", "source": "arxiv", "limit": 10, "output": "results.json"} | python scripts/hxxra.py
{"command": "search", "query": "transformer architecture", "source": "scholar", "limit": 15} | python scripts/hxxra.py
```

**Output Structure**:

```json
{
  "ok": true,
  "command": "search",
  "query": "<query>",
  "source": "<source>",
  "results": [
    {
      "id": "1",
      "title": "Paper Title",
      "authors": ["Author1", "Author2"],
      "year": "2023",
      "source": "arxiv",
      "abstract": "Abstract text...",
      "url": "https://arxiv.org/abs/xxxx.xxxxx",
      "pdf_url": "https://arxiv.org/pdf/xxxx.xxxxx.pdf",
      "citations": 123
    }
  ],
  "total": 10,
  "output_file": "/path/to/results.json"
}
```

------

### 2. **hxxra download** - Download PDF files

**Purpose**: Download PDFs for specified papers

**Parameters**:

- `-f, --from-file <path>` (Required): JSON file with search results
- `-i, --ids <list>` (Optional): Paper IDs (comma-separated or range)
- `-d, --dir <path>` (Optional): Download directory (default: `{workspace}/hxxra/papers/`)

**Input Examples**:

```json
{"command": "download", "from-file": "results.json", "ids": ["1", "3", "5"], "dir": "./downloads"} | python scripts/hxxra.py
{"command": "download", "from-file": "results.json", "dir": "./downloads"} | python scripts/hxxra.py
```

**Output Structure**:

```json
{
  "ok": true,
  "command": "download",
  "downloaded": [
    {
      "id": "1",
      "title": "Paper Title",
      "status": "success",
      "pdf_path": "{workspace}/hxxra/papers/2023_Smith_NeRF_Explained/2023_Smith_NeRF_Explained.pdf",
      "size_bytes": 1234567,
      "url": "https://arxiv.org/pdf/xxxx.xxxxx.pdf"
    }
  ],
  "failed": [],
  "total": 3,
  "successful": 3,
  "download_dir": "{workspace}/hxxra/papers"
}
```

------

### 3. **hxxra analyze** - Analyze PDF content

**Dependencies**: `pip install pymupdf pdfplumber openai`

**Purpose**: Analyze paper content using LLM

**Parameters**:

- `-p, --pdf <path>` (Optional*): Single PDF file to analyze
- `-d, --directory <path>` (Optional*): Directory with multiple PDFs
- `-o, --output <path>` (Optional): Output directory. If not specified, analysis results will be saved in the same subfolder as the PDF (default: `{workspace}/hxxra/papers/{paper_title}/analysis.json`)

** Note: Either `--pdf` or `--directory` must be provided, but not both*

**Input Examples**:

```json
{"command": "analyze", "pdf": "paper.pdf", "output": "./analysis/"} | python scripts/hxxra.py
{"command": "analyze", "directory": "hxxra/papers/"} | python scripts/hxxra.py
```

**Output Structure**:

```json
{
  "ok": true,
  "command": "analyze",
  "analyzed": [
    {
      "id": "paper_1",
      "original_file": "paper.pdf",
      "analysis_file": "{workspace}/hxxra/papers/2023_Smith_NeRF_Explained/analysis.json",
      "metadata": {
        "title": "Paper Title",
        "authors": ["Author1", "Author2"],
        "year": "2023",
        "abstract": "Abstract text..."
      },
      "analysis": {
        "background": "Problem background...",
        "methodology": "Proposed method...",
        "results": "Experimental results...",
        "conclusions": "Conclusions..."
      },
      "status": "success"
    }
  ],
  "summary": {
    "total": 1,
    "successful": 1,
    "failed": 0
  }
}
```

------

### 4. **hxxra report** - Generate Markdown report

**Purpose**: Generate a comprehensive Markdown report from all `analysis.json` files in a directory

**Parameters**:

- `-d, --directory <path>` (Required): Directory containing paper folders with `analysis.json` files
- `-o, --output <path>` (Optional): Output Markdown file path (default: `{directory}/report.md`)
- `-t, --title <string>` (Optional): Report title (default: "Research Papers Report")
- `-s, --sort <string>` (Optional): Sort by: `year` (default, descending), `title`, or `author`

**Input Examples**:

```json
{"command": "report", "directory": "hxxra/papers/", "output": "hxxra/papers/report.md", "title": "My Research Papers", "sort": "year"} | python scripts/hxxra.py
{"command": "report", "directory": "hxxra/papers/"} | python scripts/hxxra.py
```

**Output Structure**:

```json
{
  "ok": true,
  "command": "report",
  "total_papers": 10,
  "output_file": "/path/to/hxxra/papers/report.md"
}
```

**Generated Markdown Format**:

The generated report includes:
- **Header**: Title, generation date, total papers, data source
- **Keywords Table**: Top 15 most frequent keywords across all papers
- **Overview Table**: Quick summary of all papers (title, author, year, keywords)
- **Detailed Content**: For each paper:
  - Title, authors, year, keywords, code link (if available)
  - Abstract
  - Research background
  - Methodology
  - Main results
  - Conclusions
  - Limitations
  - Impact
  - Source folder path

**Note**: The report command recursively scans all subdirectories for `analysis.json` files and only includes papers with `status: "success"`.

------

### 5. **hxxra save** - Save to Zotero

**Purpose**: Save papers to Zotero collection

**Parameters**:

- `-f, --from-file <path>` (Required): JSON file with search results (e.g., `hxxra/searches/search_results.json`)
- `-i, --ids <list>` (Optional): Paper IDs to save
- `-c, --collection <string>` (Required): Zotero collection name

**Input Examples**:

```json
{"command": "save", "from-file": "hxxra/searches/search_results.json", "ids": ["1", "2", "3"], "collection": "AI Research"} | python scripts/hxxra.py
{"command": "save", "from-file": "hxxra/searches/search_results.json", "collection": "My Collection"} | python scripts/hxxra.py
```

**Output Structure**:

```json
{
  "ok": true,
  "command": "save",
  "collection": "AI Research",
  "saved_items": [
    {
      "id": "1",
      "title": "Paper Title",
      "zotero_key": "ABCD1234",
      "url": "https://www.zotero.org/items/ABCD1234",
      "status": "success"
    }
  ],
  "failed_items": [],
  "total": 3,
  "successful": 3,
  "zotero_collection": "ABCD5678"
}
```

------

## Workflow Examples

### Complete Workflow

```bash
# 1. Search for papers
{"command": "search", "query": "graph neural networks", "source": "arxiv", "limit": 10, "output": "hxxra/searches/gnn_arxiv.json"} | python scripts/hxxra.py

# 2. Download papers
{"command": "download", "from-file": "hxxra/searches/gnn_arxiv.json", "dir": "hxxra/papers"} | python scripts/hxxra.py

# 3. Analyze downloaded papers
{"command": "analyze", "directory": "hxxra/papers/"} | python scripts/hxxra.py

# 4. Generate comprehensive report
{"command": "report", "directory": "hxxra/papers/", "output": "hxxra/papers/report.md", "sort": "year"} | python scripts/hxxra.py

# 5. Save to Zotero
{"command": "save", "from-file": "hxxra/searches/gnn_arxiv.json", "collection": "GNN Papers"} | python scripts/hxxra.py
```

### Single Command Examples

```bash
# Search with scholar
{"command": "search", "query": "reinforcement learning", "source": "scholar", "limit": 15} | python scripts/hxxra.py

# Download specific papers
{"command": "download", "from-file": "hxxra/searches/search_results.json", "ids": ["2", "4", "6"], "dir": "hxxra/papers"} | python scripts/hxxra.py

# Analyze single PDF in detail
{"command": "analyze", "pdf": "hxxra/papers/2024_Zhang_Transformer_Survey/2024_Zhang_Transformer_Survey.pdf"} | python scripts/hxxra.py

# Generate report sorted by title
{"command": "report", "directory": "hxxra/papers/", "sort": "title", "output": "hxxra/papers/report_by_title.md"} | python scripts/hxxra.py

# Save with custom notes
{"command": "save", "from-file": "hxxra/searches/search_results.json", "ids": ["1"], "collection": "To Read"} | python scripts/hxxra.py
```

## Configuration Requirements

### API Credentials(config.json)

1. **arXiv API**: No key required for basic access

2. **Google Scholar**: May require authentication for large queries

3. **Zotero API**: Required credentials:

   ```json
   {
     "api_key": "YOUR_ZOTERO_API_KEY", # Create at https://www.zotero.org/settings/keys/new
     "user_id": "YOUR_ZOTERO_USER_ID", # Found on the same page (numeric, not username)
     "library_type": "user"  # or "group"
   }
   ```

4. **LLM API**: OpenAI or compatible API key for analysis

## Notes

- All commands are executed via stdin/stdout JSON communication
- Error handling returns `{"ok": false, "error": "Error message"}`
- Large operations support progress reporting via intermediate messages
- Configuration is loaded from `config.json` or environment variables
- Concurrent operations have configurable limits to avoid rate limiting

## Error Handling

Each command returns standard error format:

```json
{
  "ok": false,
  "command": "<command>",
  "error": "Error description",
  "error_code": "ERROR_TYPE",
  "suggestion": "How to fix it"
}
```

## Development Status

### Current Version: v1.2.0 (2026/3/8)

### Version History

**v1.2.0 · 2026/3/8**

- Added `report` command to generate comprehensive Markdown reports from all `analysis.json` files
- Report includes keyword statistics, overview table, and detailed content for each paper
- Supports sorting by year (default), title, or author
- Generates clean, readable Markdown format with tables, headers, and structured content
- Updated documentation to include the new report command in workflows and examples

**v1.1.1 · 2026/3/7**

- Added `sanitize_filename()` function to unify filename and folder name handling for downloaded papers.
- Modified `handle_download` function to use the new sanitization function for author names and titles.
- Improved filename safety: now only allows letters, numbers, and underscores; multiple consecutive underscores are merged; length limited to 50 characters.

**v1.1.0 · 2026/3/7**

- Added a recommended directory structure for optimal organization of search results, papers, analysis, and logs.
- Updated all examples and default output locations to align with the new `{workspace}/hxxra/` folder layout.
- Clarified file storage practices: each downloaded paper now has its own subfolder containing the PDF and analysis files.
- Improved documentation for command parameters and outputs to reflect the directory structure changes.
- Enhanced clarity of workflow steps, making it easier to manage, locate, and share research outputs.
- Fixed ids data handling: improved ID matching logic to support both string and numeric ID comparisons in download and save commands.
- Fixed analyze output parameter: output directory is now only created when explicitly specified, otherwise analysis results are saved in the same subfolder as the PDF.
- Fixed Zotero API "400 Bad Request" error: changed data format from object to array (`[item_data]`) to comply with Zotero API requirements

**v1.0.2 · 2026/3/6**

- Modified hxxra.py script to add fix_proxy_env() function call, resolving the issue where ALL_PROXY and all_proxy are reset to socks://127.0.0.1:7897/ in new OpenClaw sessions, causing search failures

**v1.0.1 · 2026/3/6**

- Added academic note clarifying that arXiv search results are sorted by most recent submission date, while Google Scholar results use the source's default relevance ranking
- No changes to command structure, parameters, or output formats

**v1.0.0 · 2026/2/9**

Initial release of hxxra – a research assistant tool for searching, downloading, analyzing, and saving research papers.

- Introduces four core JSON-based commands: search, download, analyze, save
- Supports searching papers via Google Scholar and arXiv, with flexible parameters and output structure
- Enables PDF downloads using search results, with fine-grained ID selection and status reporting
- Integrates LLM-driven PDF content analysis, providing structured output for one or many papers
- Allows saving papers to Zotero collections, requiring user API credentials
- Features robust parameter validation, error handling, and documentation with usage examples

---

## 中文说明

# hxxra

该技能是一个研究助理，帮助用户搜索、下载、分析、生成报告并保存研究论文。

## 推荐目录结构

为了更好地组织文件，建议在你的 OpenClaw 工作目录下为 `hxxra` 创建一个专用工作区：

```
📁 workspace/                              # OpenClaw current working directory
└── 📁 hxxra/
    ├── 📁 searches/                       # Stores all search result JSON files
        ├── 2025-03-07_neural_radiance_fields_arxiv.json
        ├── 2025-03-07_transformer_architectures_scholar.json
        └── ...
    ├── 📁 papers/                           # Stores downloaded PDF files and per-paper analysis results (each as a subfolder)
        ├── papers_report.md                # Generated Markdown report summarizing all analyzed papers
        ├── 2023_Smith_NeRF_Explained/      # Folder named after the PDF (without extension)
          ├── 2023_Smith_NeRF_Explained.pdf
          ├── analysis.json                 # Structured output from LLM analysis
          └── notes.md                      # (Optional) User-added notes
        ├── 2024_Zhang_Transformer_Survey/
          ├── 2024_Zhang_Transformer_Survey.pdf
          ├── analysis.json
          └── ...
        └── ...
    └── 📁 logs/ # Stores execution logs
        └── hxxra_2025-03-07.log
```

这种结构使所有相关文件井然有序、易于查阅和进一步处理。

## 核心命令

### 1. **hxxra search** - 搜索研究论文

**依赖**：`pip install scholarly`

**用途**：使用 Google Scholar 和 arXiv API 搜索论文

**学术说明**：为了兼顾各数据源的不同特性，该工具采用了差异化的排序策略——**arXiv 结果按提交日期降序排列**，优先体现近期研究的时效性；**Google Scholar 结果保留来源的默认相关性排序**，在确保与查询关键词高度契合的同时，适当兼顾有影响力或经典的文献。

**参数**：

- `-q, --query <string>`（必填）：搜索关键词
- `-s, --source <string>`（可选）：数据源：`arxiv`（默认）、`scholar`
- `-l, --limit <number>`（可选）：结果数量（默认：10）
- `-o, --output <path>`（可选）：JSON 输出文件（默认：`{workspace}/hxxra/searches/search_results.json`）

**输入示例**：

```json
{"command": "search", "query": "neural radiance fields", "source": "arxiv", "limit": 10, "output": "results.json"} | python scripts/hxxra.py
{"command": "search", "query": "transformer architecture", "source": "scholar", "limit": 15} | python scripts/hxxra.py
```

**输出结构**：

```json
{
  "ok": true,
  "command": "search",
  "query": "<query>",
  "source": "<source>",
  "results": [
    {
      "id": "1",
      "title": "Paper Title",
      "authors": ["Author1", "Author2"],
      "year": "2023",
      "source": "arxiv",
      "abstract": "Abstract text...",
      "url": "https://arxiv.org/abs/xxxx.xxxxx",
      "pdf_url": "https://arxiv.org/pdf/xxxx.xxxxx.pdf",
      "citations": 123
    }
  ],
  "total": 10,
  "output_file": "/path/to/results.json"
}
```

------

### 2. **hxxra download** - 下载 PDF 文件

**用途**：为指定论文下载 PDF

**参数**：

- `-f, --from-file <path>`（必填）：包含搜索结果的 JSON 文件
- `-i, --ids <list>`（可选）：论文 ID（逗号分隔或范围）
- `-d, --dir <path>`（可选）：下载目录（默认：`{workspace}/hxxra/papers/`）

**输入示例**：

```json
{"command": "download", "from-file": "results.json", "ids": ["1", "3", "5"], "dir": "./downloads"} | python scripts/hxxra.py
{"command": "download", "from-file": "results.json", "dir": "./downloads"} | python scripts/hxxra.py
```

**输出结构**：

```json
{
  "ok": true,
  "command": "download",
  "downloaded": [
    {
      "id": "1",
      "title": "Paper Title",
      "status": "success",
      "pdf_path": "{workspace}/hxxra/papers/2023_Smith_NeRF_Explained/2023_Smith_NeRF_Explained.pdf",
      "size_bytes": 1234567,
      "url": "https://arxiv.org/pdf/xxxx.xxxxx.pdf"
    }
  ],
  "failed": [],
  "total": 3,
  "successful": 3,
  "download_dir": "{workspace}/hxxra/papers"
}
```

------

### 3. **hxxra analyze** - 分析 PDF 内容

**依赖**：`pip install pymupdf pdfplumber openai`

**用途**：使用 LLM 分析论文内容

**参数**：

- `-p, --pdf <path>`（可选*）：要分析的单个 PDF 文件
- `-d, --directory <path>`（可选*）：包含多个 PDF 的目录
- `-o, --output <path>`（可选）：输出目录。若未指定，分析结果将保存在与 PDF 相同的子文件夹中（默认：`{workspace}/hxxra/papers/{paper_title}/analysis.json`）

** 注：必须提供 `--pdf` 或 `--directory` 二者之一，但不能同时提供*

**输入示例**：

```json
{"command": "analyze", "pdf": "paper.pdf", "output": "./analysis/"} | python scripts/hxxra.py
{"command": "analyze", "directory": "hxxra/papers/"} | python scripts/hxxra.py
```

**输出结构**：

```json
{
  "ok": true,
  "command": "analyze",
  "analyzed": [
    {
      "id": "paper_1",
      "original_file": "paper.pdf",
      "analysis_file": "{workspace}/hxxra/papers/2023_Smith_NeRF_Explained/analysis.json",
      "metadata": {
        "title": "Paper Title",
        "authors": ["Author1", "Author2"],
        "year": "2023",
        "abstract": "Abstract text..."
      },
      "analysis": {
        "background": "Problem background...",
        "methodology": "Proposed method...",
        "results": "Experimental results...",
        "conclusions": "Conclusions..."
      },
      "status": "success"
    }
  ],
  "summary": {
    "total": 1,
    "successful": 1,
    "failed": 0
  }
}
```

------

### 4. **hxxra report** - 生成 Markdown 报告

**用途**：从目录中所有 `analysis.json` 文件生成一份完整的 Markdown 报告

**参数**：

- `-d, --directory <path>`（必填）：包含带 `analysis.json` 文件的论文文件夹的目录
- `-o, --output <path>`（可选）：输出 Markdown 文件路径（默认：`{directory}/report.md`）
- `-t, --title <string>`（可选）：报告标题（默认："Research Papers Report"）
- `-s, --sort <string>`（可选）：排序方式：`year`（默认，降序）、`title` 或 `author`

**输入示例**：

```json
{"command": "report", "directory": "hxxra/papers/", "output": "hxxra/papers/report.md", "title": "My Research Papers", "sort": "year"} | python scripts/hxxra.py
{"command": "report", "directory": "hxxra/papers/"} | python scripts/hxxra.py
```

**输出结构**：

```json
{
  "ok": true,
  "command": "report",
  "total_papers": 10,
  "output_file": "/path/to/hxxra/papers/report.md"
}
```

**生成的 Markdown 格式**：

生成的报告包含：
- **页头**：标题、生成日期、论文总数、数据源
- **关键词表**：所有论文中出现频率最高的前 15 个关键词
- **概览表**：所有论文的快速摘要（标题、作者、年份、关键词）
- **详细内容**：对每篇论文：
  - 标题、作者、年份、关键词、代码链接（如有）
  - 摘要
  - 研究背景
  - 方法论
  - 主要结果
  - 结论
  - 局限性
  - 影响
  - 源文件夹路径

**注**：report 命令会递归扫描所有子目录中的 `analysis.json` 文件，且仅包含 `status: "success"` 的论文。

------

### 5. **hxxra save** - 保存到 Zotero

**用途**：将论文保存到 Zotero 集合

**参数**：

- `-f, --from-file <path>`（必填）：包含搜索结果的 JSON 文件（例如 `hxxra/searches/search_results.json`）
- `-i, --ids <list>`（可选）：要保存的论文 ID
- `-c, --collection <string>`（必填）：Zotero 集合名称

**输入示例**：

```json
{"command": "save", "from-file": "hxxra/searches/search_results.json", "ids": ["1", "2", "3"], "collection": "AI Research"} | python scripts/hxxra.py
{"command": "save", "from-file": "hxxra/searches/search_results.json", "collection": "My Collection"} | python scripts/hxxra.py
```

**输出结构**：

```json
{
  "ok": true,
  "command": "save",
  "collection": "AI Research",
  "saved_items": [
    {
      "id": "1",
      "title": "Paper Title",
      "zotero_key": "ABCD1234",
      "url": "https://www.zotero.org/items/ABCD1234",
      "status": "success"
    }
  ],
  "failed_items": [],
  "total": 3,
  "successful": 3,
  "zotero_collection": "ABCD5678"
}
```

------

## 工作流示例

### 完整工作流

```bash
# 1. Search for papers
{"command": "search", "query": "graph neural networks", "source": "arxiv", "limit": 10, "output": "hxxra/searches/gnn_arxiv.json"} | python scripts/hxxra.py

# 2. Download papers
{"command": "download", "from-file": "hxxra/searches/gnn_arxiv.json", "dir": "hxxra/papers"} | python scripts/hxxra.py

# 3. Analyze downloaded papers
{"command": "analyze", "directory": "hxxra/papers/"} | python scripts/hxxra.py

# 4. Generate comprehensive report
{"command": "report", "directory": "hxxra/papers/", "output": "hxxra/papers/report.md", "sort": "year"} | python scripts/hxxra.py

# 5. Save to Zotero
{"command": "save", "from-file": "hxxra/searches/gnn_arxiv.json", "collection": "GNN Papers"} | python scripts/hxxra.py
```

### 单命令示例

```bash
# Search with scholar
{"command": "search", "query": "reinforcement learning", "source": "scholar", "limit": 15} | python scripts/hxxra.py

# Download specific papers
{"command": "download", "from-file": "hxxra/searches/search_results.json", "ids": ["2", "4", "6"], "dir": "hxxra/papers"} | python scripts/hxxra.py

# Analyze single PDF in detail
{"command": "analyze", "pdf": "hxxra/papers/2024_Zhang_Transformer_Survey/2024_Zhang_Transformer_Survey.pdf"} | python scripts/hxxra.py

# Generate report sorted by title
{"command": "report", "directory": "hxxra/papers/", "sort": "title", "output": "hxxra/papers/report_by_title.md"} | python scripts/hxxra.py

# Save with custom notes
{"command": "save", "from-file": "hxxra/searches/search_results.json", "ids": ["1"], "collection": "To Read"} | python scripts/hxxra.py
```

## 配置要求

### API 凭据（config.json）

1. **arXiv API**：基本访问无需密钥

2. **Google Scholar**：大量查询可能需要身份验证

3. **Zotero API**：所需凭据：

   ```json
   {
     "api_key": "YOUR_ZOTERO_API_KEY", # Create at https://www.zotero.org/settings/keys/new
     "user_id": "YOUR_ZOTERO_USER_ID", # Found on the same page (numeric, not username)
     "library_type": "user"  # or "group"
   }
   ```

4. **LLM API**：用于分析的 OpenAI 或兼容 API 密钥

## 说明

- 所有命令均通过 stdin/stdout JSON 通信执行
- 错误处理返回 `{"ok": false, "error": "Error message"}`
- 大型操作支持通过中间消息进行进度报告
- 配置从 `config.json` 或环境变量加载
- 并发操作具有可配置的上限，以避免触发速率限制

## 错误处理

每个命令返回标准的错误格式：

```json
{
  "ok": false,
  "command": "<command>",
  "error": "Error description",
  "error_code": "ERROR_TYPE",
  "suggestion": "How to fix it"
}
```

## 开发状态

### 当前版本：v1.2.0 (2026/3/8)

### 版本历史

**v1.2.0 · 2026/3/8**

- 新增 `report` 命令，可从所有 `analysis.json` 文件生成完整的 Markdown 报告
- 报告包含关键词统计、概览表以及每篇论文的详细内容
- 支持按年份（默认）、标题或作者排序
- 生成整洁、易读的 Markdown 格式，包含表格、标题和结构化内容
- 更新文档，在工作流和示例中纳入新的 report 命令

**v1.1.1 · 2026/3/7**

- 新增 `sanitize_filename()` 函数，统一处理已下载论文的文件名和文件夹名。
- 修改 `handle_download` 函数，使用新的清理函数处理作者名和标题。
- 提升文件名安全性：现仅允许字母、数字和下划线；多个连续下划线会被合并；长度限制为 50 个字符。

**v1.1.0 · 2026/3/7**

- 新增推荐目录结构，以最佳方式组织搜索结果、论文、分析和日志。
- 更新所有示例和默认输出位置，以契合新的 `{workspace}/hxxra/` 文件夹布局。
- 明确了文件存储规范：每篇下载的论文现在都有自己的子文件夹，包含 PDF 和分析文件。
- 改进了命令参数和输出的文档，以反映目录结构的变化。
- 增强了工作流步骤的清晰度，使研究成果的管理、定位和分享更加便捷。
- 修复了 ids 数据处理：改进了 ID 匹配逻辑，使 download 和 save 命令同时支持字符串和数字 ID 的比较。
- 修复了 analyze 输出参数：仅在显式指定时才创建输出目录，否则分析结果保存在与 PDF 相同的子文件夹中。
- 修复了 Zotero API 的 "400 Bad Request" 错误：将数据格式从对象改为数组（`[item_data]`）以符合 Zotero API 的要求

**v1.0.2 · 2026/3/6**

- 修改 hxxra.py 脚本，新增 fix_proxy_env() 函数调用，解决在新 OpenClaw 会话中 ALL_PROXY 和 all_proxy 被重置为 socks://127.0.0.1:7897/ 而导致搜索失败的问题

**v1.0.1 · 2026/3/6**

- 新增学术说明，阐明 arXiv 搜索结果按最近提交日期排序，而 Google Scholar 结果使用来源的默认相关性排序
- 命令结构、参数或输出格式均无变更

**v1.0.0 · 2026/2/9**

hxxra 首次发布——一款用于搜索、下载、分析和保存研究论文的研究助理工具。

- 引入四个基于 JSON 的核心命令：search、download、analyze、save
- 支持通过 Google Scholar 和 arXiv 搜索论文，参数和输出结构灵活
- 支持基于搜索结果下载 PDF，提供细粒度的 ID 选择和状态报告
- 集成 LLM 驱动的 PDF 内容分析，为一篇或多篇论文提供结构化输出
- 允许将论文保存到 Zotero 集合，需要用户的 API 凭据
- 具备健全的参数校验、错误处理以及带使用示例的文档