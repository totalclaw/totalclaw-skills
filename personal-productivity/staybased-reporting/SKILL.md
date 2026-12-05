---
name: reporting
description: |
  定期报告、系统审计、收入跟踪和进度日志的标准化模板。
  所有输出都转到workspace/artifacts/目录。
  使用场合：生成定期报告、系统审计、绩效审查、收入跟踪、
  每周回顾、每日进度日志、完整的工作空间审核。
  不要在以下情况下使用：聊天中的临时状态更新、Discord 中的快速摘要、
  对“进展如何？”的一次性回答，实时仪表板。
  反面例子：
  - “给我一个快速更新” → 不需要。只需在聊天中回答即可。
  - “天气怎么样？” → 否。这适用于结构化报告。
  - “向 Discord 发布状态”→ 不用。只需发送一条消息即可。
  边缘情况：
  - 请求周中报告 → 使用每周模板，但记下部分周。
  - 请求对单个子系统进行审核 → 使用完整的审核模板，将其他部分标记为 N/A。
  - 收入为 0 美元的收入快照 → 仍然生成它。零是数据。
description_en: >-
  Standardized templates for periodic reports, system audits, revenue tracking, and progress logs. All output goes to the workspace/artifacts/ directory. Use cases: generating periodic reports, system audits, performance reviews, revenue tracking, weekly reviews, daily progress logs, full workspace audits. Do not use for: ad-hoc status updates in chat, quick summaries in Discord, one-off answers to "how's it going?", live dashboards. Counter-examples: - "Give me a quick update" → not needed. Just answer in chat. - "How's the weather?" → no. This is for structured reports. - "Post status to Discord" → no. Just send a message. Edge cases: - Mid-week report requested → use the weekly template but note the partial week. - Audit of a single subsystem requested → use the full audit template, mark other sections as N/A. - Revenue snapshot with $0 revenue → still generate it. Zero is data.
description_ar: >-
  قوالب موحدة للتقارير الدورية وتدقيق الأنظمة وتتبع الإيرادات وسجلات التقدم. تذهب جميع المخرجات إلى دليل workspace/artifacts/. حالات الاستخدام: إنشاء تقارير دورية، تدقيق أنظمة، مراجعات أداء، تتبع إيرادات، مراجعات أسبوعية، سجلات تقدم يومية، تدقيق كامل لمساحة العمل. لا تستخدم عندما: تحديثات حالة عابرة في الدردشة، ملخصات سريعة في Discord، إجابات لمرة واحدة على "كيف يسير الأمر؟"، لوحات معلومات فورية. أمثلة مضادة: - "أعطني تحديثًا سريعًا" → غير مطلوب. أجب في الدردشة فقط. - "كيف الطقس؟" → لا. هذا مخصص للتقارير المنظمة. - "انشر الحالة إلى Discord" → لا. أرسل رسالة فقط. حالات حدية: - طلب تقرير منتصف الأسبوع → استخدم قالب الأسبوع، لكن دوّن أن الأسبوع جزئي. - طلب تدقيق لنظام فرعي واحد → استخدم قالب التدقيق الكامل، وعلّم الأقسام الأخرى بـ N/A. - لقطة إيرادات بقيمة 0 دولار → أنشئها رغم ذلك. الصفر بيانات.
description_ms: >-
  Templat piawai untuk laporan berkala, audit sistem, penjejakan hasil dan log kemajuan. Semua output disalurkan ke direktori workspace/artifacts/. Bila hendak digunakan: menjana laporan berkala, audit sistem, semakan prestasi, penjejakan hasil, semakan mingguan, log kemajuan harian, audit ruang kerja penuh. Jangan gunakan dalam keadaan berikut: kemas kini status sementara dalam sembang, ringkasan pantas dalam Discord, jawapan sekali sahaja kepada "bagaimana kemajuan?", papan pemuka masa nyata. Contoh negatif: - "Beri saya kemas kini pantas" → tidak perlu. Jawab sahaja dalam sembang. - "Bagaimana cuaca?" → tidak. Ini untuk laporan berstruktur. - "Terbitkan status ke Discord" → tidak perlu. Hantar satu mesej sahaja. Kes tepi: - Permintaan laporan pertengahan minggu → gunakan templat mingguan, tetapi catat minggu separa. - Permintaan audit satu subsistem → gunakan templat audit penuh, tandakan bahagian lain sebagai N/A. - Snapshot hasil dengan hasil $0 → tetap jana. Sifar ialah data.
description_vi: >-
  Mẫu chuẩn hóa cho báo cáo định kỳ, kiểm toán hệ thống, theo dõi doanh thu và nhật ký tiến độ. Mọi đầu ra đều chuyển vào thư mục workspace/artifacts/. Dùng khi: tạo báo cáo định kỳ, kiểm toán hệ thống, đánh giá hiệu suất, theo dõi doanh thu, đánh giá hàng tuần, nhật ký tiến độ hàng ngày, rà soát toàn bộ không gian làm việc. Không dùng khi: cập nhật trạng thái tạm thời trong trò chuyện, tóm tắt nhanh trong Discord, trả lời một lần cho "tiến độ thế nào?", bảng điều khiển thời gian thực. Ví dụ phản diện: - "Cho tôi cập nhật nhanh" → không cần. Chỉ trả lời trong trò chuyện. - "Thời tiết thế nào?" → không. Cái này dành cho báo cáo có cấu trúc. - "Đăng trạng thái lên Discord" → không. Chỉ cần gửi một tin nhắn. Trường hợp biên: - Yêu cầu báo cáo giữa tuần → dùng mẫu hàng tuần, nhưng ghi chú tuần chưa đủ. - Yêu cầu kiểm toán một hệ thống con → dùng mẫu kiểm toán đầy đủ, đánh dấu các phần khác là N/A. - Ảnh chụp doanh thu 0 đô → vẫn tạo. Số không cũng là dữ liệu.
version: "1.0"
---

# Reporting — Standardized Report Templates

All reports output to `workspace/artifacts/` with naming convention:
`{type}-{YYYY-MM-DD}.md`

---

## Report Types

### 1. Weekly Retrospective

**File:** `artifacts/weekly-retro-YYYY-MM-DD.md`
**Cadence:** Sunday evening
**Template:** `templates/weekly-retro.md`

Covers: revenue, agent economy, what shipped, what stalled, service uptime, next week priorities.

### 2. Full System Audit

**File:** `artifacts/full-audit-YYYY-MM-DD.md`
**Cadence:** Monthly or on-demand
**Template:** `templates/full-audit.md`

Covers: executive summary, revenue pipeline, workflow gaps, agent utilization, infrastructure efficiency, tool inventory, cron effectiveness, strategy assessment, content status, recommendations.

### 3. Daily Progress Log

**File:** `artifacts/daily-log-YYYY-MM-DD.md`
**Cadence:** End of day
**Template:** `templates/daily-log.md`

Covers: tasks completed, decisions made, blockers, tomorrow's priorities.

### 4. Revenue Snapshot

**File:** `artifacts/revenue-YYYY-MM-DD.md`
**Cadence:** Weekly or on-demand
**Template:** `templates/revenue-snapshot.md`

Covers: income by stream, expenses, net P&L, progress toward goals, trading performance.

---

## Templates

See `templates/` directory for each template file. All use `{{PLACEHOLDER}}` syntax for variable substitution.

---

## Output Standards

- All reports go to `workspace/artifacts/`
- Use ISO dates in filenames
- Include generation timestamp and author at bottom
- Include "Executive Summary" at top for reports >1 page
- Link to source data where possible
