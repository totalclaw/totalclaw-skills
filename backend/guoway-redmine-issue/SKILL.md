---
name: redmine-issue
description: 通过具有可配置 URL 和凭据的 REST API 从任何 Redmine 服务器读取 Redmine 问题。当您需要获取单个问题、列出/过滤问题或检查问题字段以进行变更计划时使用；支持通过环境变量部署到不同的Redmine实例。
description_en: "Read Redmine issues from any Redmine server via REST API with configurable URL and credentials. Use when you need to get individual issues, list/filter issues, or check issue fields for change planning; supports deploying to different Redmine instances via environment variables."
description_ar: "اقرأ مشكلات Redmine من أي خادم Redmine عبر REST API مع URL وبيانات الاعتماد القابلة للتكوين. يُستخدم عندما تحتاج إلى الحصول على مشكلات فردية، أو مشكلات القائمة/التصفية، أو التحقق من حقول المشكلات لتخطيط التغيير؛ يدعم النشر إلى مثيلات Redmine المختلفة عبر متغيرات البيئة."
description_ms: "Baca isu Redmine daripada mana-mana pelayan Redmine melalui REST API dengan URL dan kelayakan yang boleh dikonfigurasikan. Gunakan apabila anda perlu mendapatkan satu isu, menyenaraikan/menapis isu atau menyemak medan isu untuk perancangan perubahan; menyokong penggunaan ke instans Redmine berbeza melalui pemboleh ubah persekitaran."
description_vi: "Đọc vấn đề Redmine từ bất kỳ máy chủ Redmine nào thông qua REST API với URL và thông tin xác thực có thể cấu hình. Sử dụng khi bạn cần lấy một vấn đề, liệt kê/lọc vấn đề hoặc kiểm tra trường vấn đề để lập kế hoạch thay đổi; hỗ trợ triển khai đến các phiên bản Redmine khác nhau thông qua biến môi trường."

---

# Redmine Issue

Read Redmine issues through REST API.

## Required environment variables

- `REDMINE_URL` (example: `https://redmine.sylksoft.com`)
- One auth mode:
  - `REDMINE_API_KEY`, or
  - `REDMINE_USERNAME` + `REDMINE_PASSWORD`

## Get one issue

```bash
node {baseDir}/scripts/issues.mjs get --id 123
```

## List issues

```bash
node {baseDir}/scripts/issues.mjs list
node {baseDir}/scripts/issues.mjs list --project-id my-project --status-id open --limit 20 --offset 0
node {baseDir}/scripts/issues.mjs list --assigned-to-id me --sort "updated_on:desc"
```

## Update one issue

```bash
node {baseDir}/scripts/issues.mjs update --id 123 --status-id 2 --notes "開始處理"
node {baseDir}/scripts/issues.mjs update --id 123 --assigned-to-id 6 --priority-id 3
node {baseDir}/scripts/issues.mjs update --id 123 --done-ratio 50 --notes "完成一半"
```

## Notes

- URL and auth are variables by design for cross-environment deployment.
- API responses are output as JSON.
- For automation, prefer `REDMINE_API_KEY` over username/password.
