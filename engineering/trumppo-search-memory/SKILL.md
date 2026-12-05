---
name: search-memory
description: Openclaw 的本地优先内存搜索和索引。当您需要 (1) 索引内存文件、(2) 从 CLI 搜索内存或 (3) 连接斜线命令进行内存查找时使用。
description_en: "Local-first in-memory search and indexing for Openclaw. Use when you need to (1) index a memory file, (2) search memory from CLI, or (3) concatenate slash commands for a memory lookup."
description_ar: "البحث المحلي الأول في الذاكرة والفهرسة لـ Openclaw. يُستخدم عندما تحتاج إلى (1) فهرسة ملف ذاكرة، أو (2) البحث في الذاكرة من CLI، أو (3) تسلسل أوامر الشرطة المائلة للبحث عن الذاكرة."
description_ms: "Carian dan pengindeksan memori tempatan-utama Openclaw. Gunakan apabila anda perlu (1) mengindeks fail memori, (2) mencari memori daripada CLI atau (3) menyambung arahan slash untuk carian memori."
description_vi: "Tìm kiếm và lập chỉ mục bộ nhớ ưu tiên cục bộ của Openclaw. Sử dụng khi bạn cần (1) lập chỉ mục tệp bộ nhớ, (2) tìm kiếm bộ nhớ từ CLI hoặc (3) kết nối lệnh gạch chéo để tra cứu bộ nhớ."

---

# Search Memory

## Overview

Index local memory files and run fast keyword search with recency boost.

## Quick Start

1) Build/update index (incremental cache):
```bash
scripts/index-memory.py
```

2) Search the index:
```bash
scripts/search-memory.py "your query" --top 5
```

## Notes

- Index includes `MEMORY.md` plus `memory/**/*.md`.
- Cache lives under `memory/cache/`.
- Search uses keyword scoring + recency boost (last 30/90 days).
