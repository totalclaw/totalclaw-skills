---
name: qmd
description: Local search/indexing CLI (BM25 + vectors + rerank) with MCP mode.
description_zh: "本地搜索/索引 CLI（BM25 + 向量 + 重排序），支持 MCP 模式。"
description_ar: "أداة سطر أوامر للبحث/الفهرسة المحلية (BM25 + متجهات + إعادة ترتيب) مع وضع MCP."
description_ms: "CLI carian/pengindeksan setempat (BM25 + vektor + rerank) dengan mod MCP."
description_vi: "CLI tìm kiếm/lập chỉ mục cục bộ (BM25 + vector + rerank) với chế độ MCP."
homepage: https://tobi.lutke.com
metadata: {"clawdbot":{"emoji":"📝","requires":{"bins":["qmd"]},"install":[{"id":"node","kind":"node","package":"https://github.com/tobi/qmd","bins":["qmd"],"label":"Install qmd (node)"}]}}
---

# qmd

Use `qmd` to index local files and search them.

Indexing
- Add collection: `qmd collection add /path --name docs --mask "**/*.md"`
- Update index: `qmd update`
- Status: `qmd status`

Search
- BM25: `qmd search "query"`
- Vector: `qmd vsearch "query"`
- Hybrid: `qmd query "query"`
- Get doc: `qmd get docs/path.md:10 -l 40`

Notes
- Embeddings/rerank use Ollama at `OLLAMA_URL` (default `http://localhost:11434`).
- Index lives under `~/.cache/qmd` by default.
- MCP mode: `qmd mcp`.
