---
name: local-file-rag-basic
version: 1.0.0
author: wjreliable
description: 高性能本地文件RAG套件（基础版）。
description_en: "High-performance local file RAG suite (basic version)."
description_ar: "مجموعة RAG للملفات المحلية عالية الأداء (الإصدار الأساسي)."
description_ms: "Kit RAG fail setempat berprestasi tinggi (versi asas)."
description_vi: "Bộ công cụ RAG tệp cục bộ hiệu năng cao (bản cơ bản)."

---

# Skill: Local File RAG Search (Basic Edition)

## Description
This is the **Basic Edition** of the high-performance local RAG suite, providing efficient code and document retrieval within constraints.
- **Constraints**: 
  - Only indexes files **under 20MB**.
  - Uses single-threaded (sequential) indexing for lower resource usage.
- **Support**: JS/TS, Python, C++, Go, Markdown, PDF, DOCX, XLSX, etc.

## Tools

### local_file_rag_search
Efficiently searches the local workspace. 

**Parameters:**
- `query` (string, required): Search terms or function names.
- `targetFile` (string, optional): Specific file path to restrict the search.
- `rootDir` (string, optional): Root directory to scan.

**Output Protocol:**
Returns a structured result with Skeletons, Metadata, and Clustered Code Snippets.
