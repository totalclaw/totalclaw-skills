---
name: session-wrap-up
version: 1.0.0
description: 会话结束自动化，提交未推送的工作、提取学习内容、检测模式并保留规则。使用 gpt-4o-mini 进行模式检测。在会话结束时或按需运行。
description_en: "Session End automation, submit unpushed work, extract learning content, detect patterns and retain rules. Pattern detection using gpt-4o-mini. Run at the end of Session or on demand."
description_ar: "جلسة إنهاء الأتمتة وإرسال العمل غير المدفوع واستخراج محتوى التعلم واكتشاف الأنماط والاحتفاظ بالقواعد. كشف الأنماط باستخدام gpt-4o-mini. قم بالتشغيل في نهاية جلسة أو عند الطلب."
description_ms: "Automasi tamat sesi, komit kerja yang belum dipush, ekstrak kandungan pembelajaran, kesan corak dan kekalkan peraturan. Gunakan gpt-4o-mini untuk pengesanan corak. Jalankan pada penghujung sesi atau atas permintaan."
description_vi: "Tự động hóa khi kết thúc phiên, gửi công việc chưa đẩy, trích xuất nội dung học, phát hiện mẫu và giữ quy tắc. Dùng gpt-4o-mini để phát hiện mẫu. Chạy khi phiên kết thúc hoặc theo yêu cầu."

---

# Session Wrap-Up

## When to Run

- **On-demand**: User says "wrap up" or "session wrap-up"
- **Automatic**: End of significant work session (optional)

## What It Does (4 Phases)

### Phase 1: Ship It
- Check for unstaged/uncommitted files in workspace
- Commit with auto-generated message
- Push to remote

### Phase 2: Extract Learnings
- Scan session conversation for key decisions
- Pull from recent memory file entries
- Identify what worked / what didn't

### Phase 3: Pattern Detect (gpt-4o-mini)
- Analyze extracted learnings
- Find repeated mistakes or requests
- Identify automation opportunities

### Phase 4: Persist & Evolve
- Write learnings to memory/YYYY-MM-DD.md
- Update AGENTS.md / MEMORY.md if new patterns found
- Flag items worth publishing/sharing

## Model

- **Pattern detection**: gpt-4o-mini (via OpenRouter or OpenAI)
- **All other phases**: local shell/file operations

## Output

- Commit confirmation
- Learnings summary (1-3 bullets)
- Patterns detected (if any)
- Files updated (if any)

## Example Output

```
=== Session Wrap-Up ===

📦 Ship It:
  ✓ 3 files committed
  ✓ Pushed to origin

📝 Extract Learnings:
  - Backup script now handles D: mount checks
  - gog OAuth requires re-auth every ~7 days in Testing mode

🔍 Pattern Detect:
  • You asked "how to mount D:" twice this week
    → Suggest adding D: auto-mount to WSL config

💾 Persist:
  → Updated memory/2026-02-21.md
  → Updated AGENTS.md (added D: mount note)
```
