---
name: benos-memory-core
description: |
  BenOS 代理环境的核心运行时/易失性内存模块。
  用于：在运行时存储和检索活动会话状态、开环、决策和草稿笔记。
description_en: "Core runtime/volatile memory module for the BenOS agent environment. Use for: storing and retrieving active session state, open loops, decisions, and draft notes at runtime."
description_ar: "وحدة وقت التشغيل الأساسية/الذاكرة المتطايرة لبيئة وكيل BenOS. تُستخدم لتخزين حالة الجلسة النشطة والقوائم المفتوحة والقرارات والملاحظات المسودة واسترجاعها أثناء وقت التشغيل."
description_ms: "Modul memori teras masa jalan/meruap untuk persekitaran ejen BenOS. Digunakan untuk: menyimpan dan mendapatkan semula keadaan Sesi aktif, gelung terbuka, keputusan dan nota draf semasa masa jalan."
description_vi: "Mô-đun bộ nhớ khả biến/thời gian chạy cốt lõi của môi trường tác nhân BenOS. Dùng để: lưu trữ và truy xuất trạng thái Phiên hoạt động, vòng lặp mở, quyết định và ghi chú nháp trong thời gian chạy."

---

# BenOS Memory Core

**Purpose:**
- Interface for runtime/volatile memory for BenOS agents and submodules.
- Store session info, open loops, decisions, and notes through index.js commands or direct file edits.

**State/storage location:**
- Default: `~/.openclaw/workspace/benos/runtime/state.json`
- Convention: Also supports related runtime and session files under `benos/runtime/`.

**Usage:**
- Use skill commands for agent-controlled read/write.
- Edit files directly for manual repairs or migration as needed.

**Schema v1:**
- schemaVersion: number
- lastHydratedAt: ISO8601 or null
- lastSessionRef: string or null
- activeInitiatives: array
- openLoops: array
- recentDecisions: array
- notes: array

**Extension:**
Add new fields via additional versioned schemas or skill upgrades as needed.