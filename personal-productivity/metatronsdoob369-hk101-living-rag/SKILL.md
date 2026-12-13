---
name: "metatronsdoob369-hk101-living-rag"
description: "Simple RAG over local text/markdown."
description_zh: "对本地文本/markdown 进行简单 RAG。"
description_ar: "استرجاع بسيط معزز (RAG) على النصوص/Markdown المحلية."
description_ms: "RAG ringkas untuk teks/markdown tempatan."
description_vi: "RAG đơn giản trên văn bản/markdown cục bộ."
---

# claw-rag
Simple RAG over local text/markdown.

## Inputs
- query (string): question to answer.
- docsPath (string, optional): folder of docs (default ./docs relative to CWD).
- k (number, optional): number of top matches (default 3).

## Output
- answer: synthesized answer from matches.
- matches: [{path, score, snippet}...]

Requires: OPENAI_API_KEY in env.
