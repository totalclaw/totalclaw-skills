---
name: engram
description: 人工智能代理的持久语义记忆——本地、快速、免费。当代理需要回忆过去的决策、存储新的事实/偏好、搜索对话历史记录或维护跨会话的上下文时使用。
description_en: "Persistent semantic memory for AI agents—local, fast, and free. Used when the agent needs to recall past decisions, store new facts/preferences, search chat history, or maintain context across sessions."
description_ar: "ذاكرة دلالية دائمة لوكلاء الذكاء الاصطناعي—محلية وسريعة ومجانية. يُستخدم عندما يحتاج الوكيل إلى تذكر القرارات السابقة، أو تخزين حقائق/تفضيلات جديدة، أو البحث في سجل المحادثة، أو الحفاظ على السياق عبر الجلسات."
description_ms: "Memori semantik kekal untuk ejen AI — setempat, pantas, percuma. Gunakan apabila ejen perlu mengingat keputusan lalu, menyimpan fakta/keutamaan baharu, mencari sejarah Sembang atau mengekalkan konteks merentas Sesi."
description_vi: "Bộ nhớ ngữ nghĩa bền vững Bộ nhớ cho tác nhân AI — cục bộ, nhanh, miễn phí. Sử dụng khi tác nhân cần nhớ lại các quyết định trong quá khứ, lưu trữ sự kiện/sở thích mới, tìm kiếm lịch sử Trò chuyện hoặc duy trì ngữ cảnh qua các Phiên."
metadata:
  openclaw:
    emoji: "🧠"
    requires:
      bins: ["engram"]
    install:
      - id: node
        kind: node
        package: engram-memory
        bins: ["engram"]
        label: "Install Engram (npm)"
---

# Engram — Agent Memory

Local semantic memory with biological decay, typed memories, and relationship graphs. No API keys. No cloud.

## Boot Sequence

```bash
engram search "<current task or context>" --limit 10
```

Always recall before working. Accessed memories get salience-boosted.

## Storing

```bash
engram add "Client uses React with TypeScript" --type fact --tags react,client
engram add "We decided to pause ads" --type decision --tags ads
echo "Raw conversation text" | engram ingest
```

Types: fact, decision, preference, event, relationship

## Searching

```bash
engram search "what tech stack"
engram search "pricing decisions" --type decision
engram search "client status" --agent client-agent
```

## Relationships

```bash
engram relate <src> <tgt> --type supports
engram auto-relate <id>
engram relations <id>
```

Types: related_to, supports, contradicts, caused_by, supersedes, part_of, references

## Key Concepts

- **Decay**: Unused memories lose salience daily. Recalled ones get boosted.
- **Types**: Filter by fact, decision, preference, event, relationship.
- **Scoping**: global, agent, private, shared.
- **Dedup**: >92% similarity auto-merges.

## Quick Reference

```bash
engram stats
engram recall --limit 10
engram export > backup.json
engram import backup.json
```
