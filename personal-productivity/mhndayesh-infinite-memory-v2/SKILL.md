---
name: infinite-memory
version: 1.0.0
description: "高精度记忆，长上下文回忆准确率 100%。"
description_en: "High accuracy Memory, long context recall accuracy 100%."
description_ar: "دقة عالية الذاكرة، دقة استدعاء السياق الطويل 100%."
description_ms: "Memori berketepatan tinggi, ketepatan ingatan konteks panjang 100%."
description_vi: "Độ chính xác cao Bộ nhớ, độ chính xác hồi tưởng ngữ cảnh dài 100%."
emoji: 🦞
metadata:
  clawdbot:
    requires:
      bins: 
        - python
        - curl
    files:
      - scripts/recall.py
      - scripts/ingest.py
      - engine/memory_engine_parallel_lms.py
      - references/AUTO_INTEGRATION.md
      - memory_service.py
      - requirements.txt
---

# Infinite Memory 🦞

High-precision RAG engine for deep context retrieval (Phase 16 Architecture).

## Tools

### recall_facts
- **Cmd:** `python scripts/recall.py "{{query}}"`
- **Goal:** Search for facts in the historical database.

### memorize_data
- **Cmd:** `python scripts/ingest.py "{{filename}}" "{{text}}"`
- **Goal:** Store new data into the long-term memory.
