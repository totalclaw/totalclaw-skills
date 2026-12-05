---
name: mindgardener
description: 自主代理的本地优先长期记忆。专为 OpenClaw 打造。从对话中创建 wiki 知识图，对事件进行意外评分，检测冲突，并组装令牌预算上下文。补充 OpenClaw 的内置内存搜索。
description_en: "Local-first long-term Memory for autonomous agents. Built specifically for OpenClaw. Create a wiki knowledge graph from Chat, score events by surprise, detect conflicts, and assemble token budget context. Added built-in memory search for OpenClaw."
description_ar: "ذاكرة طويلة المدى محلية أولًا للوكلاء المستقلين. مصممة خصيصًا لـ OpenClaw. قم بإنشاء رسم بياني معرفي لـ wiki من المحادثة، وقيّم الأحداث حسب درجة المفاجأة، واكتشف التعارضات، وقم بتجميع سياق ميزانية الرمز المميز. يكمّل بحث الذاكرة المدمج في OpenClaw."
description_ms: "Memori jangka panjang tempatan-utama untuk ejen autonomi. Dibina khas untuk OpenClaw. Cipta graf pengetahuan wiki daripada Sembang, nilai kejutan peristiwa, kesan percanggahan dan himpun konteks belanjawan token. Melengkapi carian memori terbina dalam OpenClaw."
description_vi: "Bộ nhớ dài hạn ưu tiên cục bộ cho đại lý tự chủ. Được xây dựng cho OpenClaw. Tạo đồ thị tri thức wiki từ Trò chuyện, chấm điểm bất ngờ cho sự kiện, phát hiện xung đột và lắp ráp ngữ cảnh ngân sách token. Bổ sung tìm kiếm bộ nhớ tích hợp của OpenClaw."
metadata:
  clawdbot:
    requires:
      bins: ["garden"]
    install:
      - id: mindgardener
        kind: pip
        package: mindgardener
        bins: ["garden"]
        label: "Install MindGardener CLI (pip)"
---

# MindGardener 🌱

**Your agents forget everything. This fixes it.**

*Built for OpenClaw. Complements the built-in `memory_search` tool.*

## How It Complements OpenClaw

| OpenClaw built-in | MindGardener adds |
|-------------------|-------------------|
| Search existing memory | **Create** memory from conversations |
| Manual MEMORY.md edits | **Auto-extract** entities → wiki pages |
| Flat text search | **Knowledge graph** (triplets + wikilinks) |
| — | **Surprise scoring** (unexpected = important) |
| — | **Conflict detection** (new info vs old) |
| — | **Multi-agent sync** |

## Features (v1.1)

- 🔍 **Provenance tracking** — know where every fact came from
- ⚔️ **Conflict detection** — flags when new info contradicts old
- 🚀 **Auto-injection** — context ready at session start
- ⏰ **Temporal decay** — old facts fade unless reinforced
- 🔒 **Concurrency** — file locks for multi-agent safety
- 🔮 **Associative recall** — follow wikilinks + graph traversal
- 📊 **Confidence levels** — not all facts are equally reliable
- 🤝 **Multi-agent sync** — merge per-agent memories to shared

## Quick Start

```bash
pip install mindgardener
garden init
```

Add to your nightly cron:
```bash
garden extract && garden surprise && garden consolidate
```

Add to session start (BOOTSTRAP.md or heartbeat):
```bash
garden inject --output RECALL-CONTEXT.md
```

## What Changes From Default OpenClaw?

- New folder: `memory/entities/` (wiki pages)
- New file: `graph.jsonl` (knowledge triplets)
- New file: `RECALL-CONTEXT.md` (auto-generated context)
- New file: `garden.yaml` (configuration)

Everything is markdown files. No database. Works offline.

## Requirements

- Python 3.10+
- No external APIs required
- For fully local: use `garden init --provider ollama`

## Links

- [GitHub](https://github.com/widingmarcus-cyber/mindgardener)
- [PyPI](https://pypi.org/project/mindgardener/)
- 172 tests passing
