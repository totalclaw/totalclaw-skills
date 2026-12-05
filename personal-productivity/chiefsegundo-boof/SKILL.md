---
name: boof
description: |
  将 PDF 和文档转换为 Markdown，在本地索引它们以进行 RAG 检索，并高效地分析它们。当要求执行以下操作时使用：读取/分析/总结 PDF、处理文档、删除文件、从论文/甲板/NOFO 中提取信息，或者需要在不填充上下文窗口的情况下处理大型文档时。支持批处理和跨文档查询。
description_en: "Convert PDFs and documents into Markdown, index them locally for RAG retrieval, and analyze them efficiently. Use when asked to: read/analyze/summarize PDFs, process documents, delete files, extract information from papers/decks/NOFOs, or when you need to handle large documents without filling the context window. Supports batch processing and cross-document queries."
description_ar: "تحويل ملفات PDF والمستندات إلى Markdown، وفهرستها محليًا لاسترجاع RAG، وتحليلها بكفاءة. استخدمها عند الطلب لـ: قراءة/تحليل/تلخيص PDF، أو معالجة المستندات، أو حذف الملفات، أو استخراج المعلومات من الأوراق/العروض/NOFO، أو عند الحاجة لمعالجة مستندات كبيرة دون ملء نافذة السياق. تدعم المعالجة الدفعية والاستعلام عبر المستندات."
description_ms: "Tukar PDF dan dokumen kepada Markdown, indeks secara tempatan untuk pengambilan RAG, dan analisis dengan cekap. Gunakan apabila diminta untuk: membaca/menganalisis/merumus PDF, memproses dokumen, memadam fail, mengekstrak maklumat daripada kertas/dek/NOFO, atau apabila perlu memproses dokumen besar tanpa memenuhi tetingkap konteks. Menyokong pemprosesan kelompok dan pertanyaan merentas dokumen."
description_vi: "Chuyển đổi PDF và tài liệu thành Markdown, lập chỉ mục cục bộ để truy xuất RAG và phân tích chúng hiệu quả. Sử dụng khi được yêu cầu: đọc/phân tích/tóm tắt PDF, xử lý tài liệu, xóa tệp, trích xuất thông tin từ bài báo/bộ trình chiếu/NOFO, hoặc khi cần xử lý tài liệu lớn mà không làm đầy cửa sổ ngữ cảnh. Hỗ trợ xử lý hàng loạt và truy vấn xuyên tài liệu."

---

# Boof 🍑

Local-first document processing: PDF → markdown → RAG index → token-efficient analysis.

Documents stay local. Only relevant chunks go to the LLM. Maximum knowledge absorption, minimum token burn.

Powered by [opendataloader-pdf](https://github.com/opendataloader-project/opendataloader-pdf) — #1 in PDF parsing benchmarks (0.90 overall, 0.93 table accuracy). CPU-only, no GPU required.

## Quick Reference

### Convert + index a document
```bash
bash {SKILL_DIR}/scripts/boof.sh /path/to/document.pdf
```

### Convert with custom collection name
```bash
bash {SKILL_DIR}/scripts/boof.sh /path/to/document.pdf --collection my-project
```

### Query indexed content
```bash
qmd query "your question" -c collection-name
```

## Core Workflow

1. **Boof it:** Run `boof.sh` on a PDF. This converts it to markdown via opendataloader-pdf (local Java engine, no API, no GPU) and indexes it into QMD for semantic search.

2. **Query it:** Use `qmd query` to retrieve only the relevant chunks. Send those chunks to the LLM — not the entire document.

3. **Analyze it:** The LLM sees focused, relevant excerpts. No wasted tokens, no lost-in-the-middle problems.

## When to Use Each Approach

**"Analyze this specific aspect of the paper"** → Boof + query (cheapest, most focused)

**"Summarize this entire document"** → Boof, then read the markdown section by section. Summarize each section individually, then merge summaries. See [advanced-usage.md](references/advanced-usage.md).

**"Compare findings across multiple papers"** → Boof all papers into one collection, then query across them.

**"Find where the paper discusses X"** → `qmd search "X" -c collection` for exact match, `qmd query "X" -c collection` for semantic match.

## Output Location

Converted markdown files are saved to `knowledge/boofed/` by default (override with `--output-dir`).

## Setup

If `boof.sh` reports missing dependencies, see [setup-guide.md](references/setup-guide.md) for installation instructions (Java + opendataloader-pdf + QMD).

## Environment

- `ODL_ENV` — Path to opendataloader-pdf Python venv (default: `~/.openclaw/tools/odl-env`)
- `QMD_BIN` — Path to qmd binary (default: `~/.bun/bin/qmd`)
- `BOOF_OUTPUT_DIR` — Default output directory (default: `~/.openclaw/workspace/knowledge/boofed`)
