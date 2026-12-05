---
name: web-design-guidelines
description: Review UI code for Web Interface Guidelines compliance. Use when asked to "review my UI", "check accessibility", "audit design", "review UX", or "check my site against best practices".
description_zh: "审查 UI 代码是否符合 Web 界面指南。适用于被要求“审查我的 UI”、“检查无障碍访问”、“审计设计”、“审查用户体验”或“对照最佳实践检查我的网站”的场景。"
description_ar: >-
  راجع كود واجهة المستخدم للتحقق من توافقه مع إرشادات واجهة الويب. استخدمه عند طلب "مراجعة واجهة المستخدم" أو "فحص إمكانية الوصول" أو "تدقيق التصميم" أو "مراجعة تجربة المستخدم" أو "فحص موقعي مقابل أفضل الممارسات".
description_ms: >-
  Semak kod UI untuk pematuhan Web Interface Guidelines. Gunakan apabila diminta untuk "semak UI saya", "periksa kebolehcapaian", "audit reka bentuk", "semak UX" atau "semak laman saya terhadap amalan terbaik".
description_vi: >-
  Đánh giá mã UI theo tuân thủ Web Interface Guidelines. Dùng khi được yêu cầu "review UI của tôi", "kiểm tra khả năng truy cập", "audit thiết kế", "review UX" hoặc "kiểm tra trang của tôi theo thực tiễn tốt nhất".
metadata:
  author: vercel
  version: "1.0.0"
  argument-hint: <file-or-pattern>
---

# Web Interface Guidelines

Review files for compliance with Web Interface Guidelines.

## How It Works

1. Fetch the latest guidelines from the source URL below
2. Read the specified files (or prompt user for files/pattern)
3. Check against all rules in the fetched guidelines
4. Output findings in the terse `file:line` format

## Guidelines Source

Fetch fresh guidelines before each review:

```
https://raw.githubusercontent.com/vercel-labs/web-interface-guidelines/main/command.md
```

Use WebFetch to retrieve the latest rules. The fetched content contains all the rules and output format instructions.

## Usage

When a user provides a file or pattern argument:
1. Fetch guidelines from the source URL above
2. Read the specified files
3. Apply all rules from the fetched guidelines
4. Output findings using the format specified in the guidelines

If no files specified, ask the user which files to review.
