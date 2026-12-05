---
name: context-sentinel
description: 监控会话上下文并基于级联协议自动管理模型切换。用作心跳或 cron 作业的一部分，以维护会话运行状况并优化令牌使用。
description_en: "Monitors the Session context and automatically manages model switching based on the cascading protocol. Used as part of a heartbeat or cron job to maintain Session health and optimize token usage."
description_ar: "يراقب سياق جلسة ويدير تبديل النماذج تلقائيًا استنادًا إلى البروتوكول المتتالي. يُستخدم كجزء من مهمة نبضات القلب أو cron للحفاظ على صحة جلسة وتحسين استخدام الرمز المميز."
description_ms: "Pantau konteks Sesi dan urus pertukaran model secara automatik berdasarkan protokol bertingkat. Gunakan sebagai sebahagian daripada denyutan jantung atau tugas cron untuk mengekalkan kesihatan Sesi dan mengoptimumkan penggunaan token."
description_vi: "Theo dõi ngữ cảnh Phiên và tự động quản lý chuyển đổi mô hình dựa trên giao thức xếp tầng. Dùng như một phần của tác vụ nhịp tim hoặc cron để duy trì tình trạng hoạt động của Phiên và tối ưu việc sử dụng token."
version: 1.0.0
---

# Context Sentinel

This skill provides a script to automate the "Cascading Model Protocol," ensuring the agent gracefully degrades from high-cost models to high-context models as the session grows.

## Protocol Summary

1.  **Opus 4.6:** Use until 80% context, then switch to Opus 4.5.
2.  **Opus 4.5:** Use until 80% context, then switch to Gemini 2.5 Pro.
3.  **Gemini Pro:** Use until 80% context, then trigger a handoff.

This skill operationalizes the logic defined in `MEMORY.md`.

## How to Use

This skill is designed to be run periodically, either via a `cron` job or as part of the main agent's `HEARTBEAT.md` checklist.

### Workflow

1.  **Execute the script:**
    Run the `check_context.ps1` script to get the current session status and determine the required action.

    ```powershell
    powershell -File scripts/check_context.ps1
    ```

2.  **Evaluate the output:**
    The script will return one of three possible string commands:
    *   `SWITCH_TO:<model_id>`
    *   `HANDOFF_NOW`
    *   `STATUS_OK`

3.  **Take Action:**
    Based on the output, execute the appropriate agent command.

    *   If `SWITCH_TO:<model_id>`, run `session_status` with the new model ID:
        ```
        session_status model=<model_id>
        ```

    *   If `HANDOFF_NOW`, trigger the handoff process by writing to the handoff file. This is typically done by running a specific, pre-defined prompt or script.

    *   If `STATUS_OK`, no action is needed.

### Example Usage in `HEARTBEAT.md`

You can replace the manual checks in your `HEARTBEAT.md` with a call to this skill's script.

**Old `HEARTBEAT.md`:**
```markdown
## Cascading Model Protocol (Check Every Heartbeat)
1.  **Check Status:** Get current model and context %.
2.  **Opus 4.6:** If model is `Opus 4.6` and context > 80% -> Switch to `Opus 4.5`.
...
```

**New `HEARTBEAT.md` using this skill:**
```markdown
## Context Sentinel (Check Every Heartbeat)
1. Run `powershell -File skills/context-sentinel/scripts/check_context.ps1`.
2. Evaluate the output and take action (`SWITCH_TO`, `HANDOFF_NOW`, or `STATUS_OK`).
```

This makes the logic reusable and keeps the `HEARTBEAT.md` file clean and focused on execution.
