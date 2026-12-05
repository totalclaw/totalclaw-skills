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

---

## 中文说明

# 技能：本地文件 RAG 搜索（基础版）

## 描述
这是高性能本地 RAG 套件的**基础版**，在一定约束条件下提供高效的代码和文档检索。
- **约束条件**：
  - 仅索引**小于 20MB** 的文件。
  - 采用单线程（顺序）索引以降低资源占用。
- **支持格式**：JS/TS、Python、C++、Go、Markdown、PDF、DOCX、XLSX 等。

## 工具

### local_file_rag_search
高效搜索本地工作区。

**参数：**
- `query`（string，必填）：搜索词或函数名。
- `targetFile`（string，可选）：用于限定搜索范围的具体文件路径。
- `rootDir`（string，可选）：要扫描的根目录。

**输出协议：**
返回包含骨架（Skeletons）、元数据（Metadata）和聚类代码片段（Clustered Code Snippets）的结构化结果。
