---
name: memory-hygiene
description: Audit, clean, and optimize Clawdbot's vector memory (LanceDB). Use when memory is bloated with junk, token usage is high from irrelevant auto-recalls, or setting up memory maintenance automation.
description_zh: "审计、清理和优化 Clawdbot 的向量记忆（LanceDB）。当记忆被垃圾数据膨胀、无关的自动召回导致 token 使用量过高，或设置记忆维护自动化时使用。"
description_ar: "دقّق ذاكرة Clawdbot المتجهية (LanceDB) ونظّفها وحسّنها. استخدمها عندما تكون الذاكرة مثقلة بالمخلفات أو يكون استخدام الرموز مرتفعًا بسبب الاستدعاءات التلقائية غير ذات الصلة أو عند إعداد أتمتة صيانة الذاكرة."
description_ms: "Audit, bersihkan dan optimumkan memori vektor Clawdbot (LanceDB). Gunakan apabila memori penuh dengan sampah, penggunaan token tinggi akibat panggilan semula automatik yang tidak relevan, atau menyediakan automasi penyelenggaraan memori."
description_vi: "Kiểm tra, dọn dẹp và tối ưu bộ nhớ vector (LanceDB) của Clawdbot. Dùng khi bộ nhớ đầy rác, mức dùng token cao do tự động gợi nhớ không liên quan hoặc khi thiết lập tự động bảo trì bộ nhớ."
homepage: https://github.com/xdylanbaker/memory-hygiene
---

# Memory Hygiene

Keep vector memory lean. Prevent token waste from junk memories.

## Quick Commands

**Audit:** Check what's in memory
```
memory_recall query="*" limit=50
```

**Wipe:** Clear all vector memory
```bash
rm -rf ~/.clawdbot/memory/lancedb/
```
Then restart gateway: `clawdbot gateway restart`

**Reseed:** After wipe, store key facts from MEMORY.md
```
memory_store text="<fact>" category="preference|fact|decision" importance=0.9
```

## Config: Disable Auto-Capture

The main source of junk is `autoCapture: true`. Disable it:

```json
{
  "plugins": {
    "entries": {
      "memory-lancedb": {
        "config": {
          "autoCapture": false,
          "autoRecall": true
        }
      }
    }
  }
}
```

Use `gateway action=config.patch` to apply.

## What to Store (Intentionally)

✅ Store:
- User preferences (tools, workflows, communication style)
- Key decisions (project choices, architecture)
- Important facts (accounts, credentials locations, contacts)
- Lessons learned

❌ Never store:
- Heartbeat status ("HEARTBEAT_OK", "No new messages")
- Transient info (current time, temp states)
- Raw message logs (already in files)
- OAuth URLs or tokens

## Monthly Maintenance Cron

Set up a monthly wipe + reseed:

```
cron action=add job={
  "name": "memory-maintenance",
  "schedule": "0 4 1 * *",
  "text": "Monthly memory maintenance: 1) Wipe ~/.clawdbot/memory/lancedb/ 2) Parse MEMORY.md 3) Store key facts to fresh LanceDB 4) Report completion"
}
```

## Storage Guidelines

When using memory_store:
- Keep text concise (<100 words)
- Use appropriate category
- Set importance 0.7-1.0 for valuable info
- One concept per memory entry
