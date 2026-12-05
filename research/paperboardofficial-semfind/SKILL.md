---
name: semfind
description: |
  使用嵌入对本地文本文件进行语义搜索。当 grep/ripgrep 由于确切的措辞未知而无法找到相关结果时，或者根据含义而不是模式进行搜索时使用 - 例如，当实际文本显示“容器构建失败”时，在日志中搜索“部署问题”。使用“pip install semfind”安装。非常适合按含义搜索内存文件、项目文档、日志和注释。
description_en: >-
  Semantic search over local text files using embeddings. Use when grep/ripgrep fails to find relevant results because the exact wording is unknown, or when searching by meaning rather than pattern — for example, searching logs for "deployment issue" when the actual text says "container build failed". Install with "pip install semfind". Ideal for searching memory files, project docs, logs, and notes by meaning.
description_ar: >-
  ابحث دلاليًا في ملفات النصوص المحلية باستخدام التضمينات. استخدمه عندما يفشل grep/ripgrep في العثور على نتائج ذات صلة لأن الصياغة الدقيقة غير معروفة، أو عند البحث بالمعنى بدلًا من النمط — مثلًا، البحث عن "مشكلة النشر" في السجلات عندما يقول النص الفعلي "فشل بناء الحاوية". ثبّته باستخدام "pip install semfind". مثالي للبحث بالمعنى في ملفات الذاكرة ووثائق المشروع والسجلات والملاحظات.
description_ms: >-
  Carian semantik fail teks tempatan menggunakan pembenaman. Digunakan apabila grep/ripgrep gagal menemui hasil yang berkaitan kerana frasa tepat tidak diketahui, atau apabila mencari berdasarkan makna dan bukan corak - contohnya, mencari "masalah penggunaan" dalam log apabila teks sebenar menunjukkan "pembinaan kontena gagal". Pasang dengan "pip install semfind". Sangat sesuai untuk mencari fail memori, dokumentasi projek, log dan nota mengikut makna.
description_vi: >-
  Tìm kiếm ngữ nghĩa các tệp văn bản cục bộ bằng embedding. Dùng khi grep/ripgrep không tìm thấy kết quả liên quan do không biết cách diễn đạt chính xác, hoặc khi tìm kiếm theo ý nghĩa thay vì mẫu - ví dụ: tìm "sự cố triển khai" trong nhật ký khi văn bản thực tế ghi "xây dựng container thất bại". Cài đặt bằng "pip install semfind". Rất phù hợp để tìm kiếm theo ý nghĩa trong tệp bộ nhớ, tài liệu dự án, nhật ký và ghi chú.

---

# semfind

Semantic grep for the terminal. Searches files by meaning using local embeddings (BAAI/bge-small-en-v1.5 + FAISS). No API keys needed.

## When to reach for semfind

1. `grep` or `ripgrep` returned no results or irrelevant results
2. You don't know the exact wording of what you're looking for
3. You want to search by concept/meaning rather than exact text

Do NOT use semfind when grep works — grep is instant and has zero overhead.

## Install

```bash
pip install semfind
```

First run downloads a ~65MB model (~10-30s). Subsequent runs use the cached model.

## Usage

```bash
# Basic search
semfind "deployment issue" logs.md

# Search multiple files, top 3 results
semfind "permission error" memory/*.md -k 3

# With context lines
semfind "database migration" notes.md -n 2

# Force re-index after file changes
semfind "query" file.md --reindex

# Minimum similarity threshold
semfind "auth bug" *.md -m 0.5
```

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `-k, --top-k` | Number of results | 5 |
| `-n, --context` | Context lines before/after | 0 |
| `-m, --max-distance` | Minimum similarity score | none |
| `--reindex` | Force re-embed | false |
| `--no-cache` | Skip embedding cache | false |

## Output format

Grep-like with similarity scores:

```
file.md:9: [2026-01-15] Fixed docker build with missing env vars  (0.796)
file.md:3: [2026-01-17] Agent couldn't write to /var/log          (0.689)
```

Higher scores (closer to 1.0) mean stronger semantic match.

## Resource usage

- ~250MB RAM while running, freed immediately on exit
- ~65MB model cached in `/tmp/fastembed_cache/`
- ~2s first query (model load), ~14ms cached queries
- Embedding cache in `~/.cache/semfind/`, auto-invalidates on file changes

## Workflow pattern

```bash
# Step 1: Try grep first
grep "deployment" memory/*.md

# Step 2: If grep fails, use semfind
semfind "something went wrong with the deployment" memory/*.md -k 5
```
