---
name: tootoo
description: 同步您的 TooToo 法典并监控代理与您的价值观的一致性
description_en: "Sync your TooToo codex and monitor agents for alignment with your values"
description_ar: "قم بمزامنة مخطوطة TooToo ووكلاء المراقبة للتوافق مع قيمك"
description_ms: "Segerakkan Kanun TooToo anda dan pantau penjajaran ejen dengan nilai anda"
description_vi: "Đồng bộ Bộ luật TooToo của bạn và giám sát mức độ phù hợp của tác nhân với các giá trị của bạn"
version: 1.0.0
user-invocable: true
metadata:
  openclaw:
    requires:
      env: []
    install: null
---

# TooToo

Syncs your personal codex from TooToo and monitors alignment.

## Commands
- `/tootoo setup <username>` — Initial setup: fetch codex, generate SOUL.md
- `/tootoo sync` — Force re-sync codex from TooToo
- `/tootoo report` — Generate alignment report for recent conversations
- `/tootoo status` — Show current alignment stats

## Configuration
Set your TooToo username in openclaw.json:
```json5
{ skills: { entries: { "tootoo": { username: "your-username" } } } }
```
