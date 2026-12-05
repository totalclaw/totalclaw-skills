---
name: memory-hygiene
description: 审核、清理和优化 Clawdbot 的矢量内存 (LanceDB)。当内存因垃圾而膨胀、令牌使用率因不相关的自动调用或设置内存维护自动化而很高时使用。
description_en: "Audit, clean, and optimize Clawdbot's vector memory (LanceDB). Use when memory is bloated with garbage, token usage is high due to irrelevant automatic calls, or Settings memory maintenance automation."
description_ar: "تدقيق وتنظيف وتحسين ذاكرة المتجهات الخاصة بـ Clawdbot (LanceDB). يُستخدم عندما تكون الذاكرة متضخمة بالقمامة، أو يكون استخدام الرمز المميز مرتفعًا بسبب المكالمات التلقائية غير ذات الصلة، أو الإعدادات أتمتة صيانة الذاكرة."
description_ms: "Semak, bersihkan dan optimumkan memori vektor Clawdbot (LanceDB). Gunakan apabila memori membengkak dengan sampah, penggunaan token tinggi akibat panggilan automatik tidak berkaitan atau automasi penyelenggaraan memori Tetapan."
description_vi: "Xét duyệt, dọn dẹp và tối ưu bộ nhớ vector (LanceDB) của Clawdbot. Dùng khi bộ nhớ phình to do rác, tỷ lệ dùng token cao do các lần gọi tự động không liên quan hoặc tự động bảo trì bộ nhớ Cài đặt."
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
