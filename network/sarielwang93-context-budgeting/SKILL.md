---
name: context-budgeting
description: "通过分区、预压缩检查点和信息生命周期管理来管理和优化 OpenClaw 上下文窗口的使用。当会话上下文接近其限制 (>80%)、代理在压缩后经历“内存丢失”或旨在减少长时间运行任务的令牌成本和延迟时使用。"
description_en: >-
  Manage and optimize OpenClaw context window usage through partitioning, pre-compressed checkpointing, and information lifecycle management. Use when the Session context is approaching its limit (>80%), the agent experiences "memory loss" after compaction, or is intended to reduce token cost and latency for long-running tasks.
description_ar: >-
  إدارة وتحسين استخدام نافذة السياق OpenClaw من خلال التقسيم ونقاط التفتيش المضغوطة مسبقًا وإدارة دورة حياة المعلومات. يُستخدم عندما يقترب سياق جلسة من الحد الأقصى (> 80%)، أو يواجه الوكيل "فقدان الذاكرة" بعد الضغط، أو يهدف إلى تقليل تكلفة الرمز المميز وزمن الوصول للمهام طويلة التشغيل.
description_ms: >-
  Urus dan optimumkan penggunaan tetingkap konteks OpenClaw melalui pembahagian, titik semak pra-mampat dan pengurusan kitaran hayat maklumat. Gunakan apabila konteks Sesi menghampiri hadnya (>80%), ejen mengalami "kehilangan memori" selepas pemampatan, atau bertujuan mengurangkan kos token dan kependaman tugas jangka panjang.
description_vi: >-
  Quản lý và tối ưu hóa việc sử dụng cửa sổ ngữ cảnh OpenClaw thông qua phân vùng, điểm kiểm tra nén trước và quản lý vòng đời thông tin. Sử dụng khi ngữ cảnh Phiên gần giới hạn (>80%), tác nhân gặp "mất trí nhớ" sau khi nén hoặc nhằm giảm chi phí token và độ trễ của tác vụ chạy dài.

---

# Context Budgeting Skill

This skill provides a systematic framework for managing the finite context window (RAM) of an OpenClaw agent.

## Core Concepts

### 1. Information Partitioning
- **Objective/Goal (10%)**: Core task instructions and active constraints.
- **Short-term History (40%)**: Recent 5-10 turns of raw dialogue.
- **Decision Logs (20%)**: Summarized outcomes of past steps ("Tried X, failed because Y").
- **Background/Knowledge (20%)**: High-relevance snippets from MEMORY.md.

### 2. Pre-compression Checkpointing (Mandatory)
Before any compaction (manual or automatic), the agent MUST:
1.  **Generate Checkpoint**: Update `memory/hot/HOT_MEMORY.md` with:
    - **Status**: Current task progress.
    - **Key Decision**: Significant choices made.
    - **Next Step**: Immediate action required.
2.  **Run Automation**: Execute `scripts/gc_and_checkpoint.sh` to trigger the physical cleanup.

## Automation Tool: `gc_and_checkpoint.sh`
Located at: `skills/context-budgeting/scripts/gc_and_checkpoint.sh`

**Usage**: 
- Run this script after updating `HOT_MEMORY.md` to finalize the compaction process without restarting the session.

## Integration with Heartbeat
Heartbeat (every 30m) acts as the Garbage Collector (GC):
1.  Check `/status`. If Context > 80%, trigger the **Checkpointing** procedure.
2.  Clear raw data (e.g., multi-megabyte JSON outputs) once the summary is extracted.
