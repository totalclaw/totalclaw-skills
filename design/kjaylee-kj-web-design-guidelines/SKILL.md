---
name: web-design-guidelines
description: 检查 UI 代码是否符合 Web 界面指南。当被要求“检查我的 UI”、“检查可访问性”、“审核设计”、“检查 UX”或“根据最佳实践检查我的网站”时使用。
description_en: >-
  Check that UI code complies with web interface guidelines. Use when asked to "Check my UI," "Check accessibility," "Review design," "Check UX," or "Check my site against best practices."
description_ar: >-
  تأكد من أن رمز واجهة المستخدم يتوافق مع إرشادات واجهة الويب. استخدمه عندما يُطلب منك "التحقق من واجهة المستخدم الخاصة بي" أو "التحقق من إمكانية الوصول" أو "مراجعة التصميم" أو "التحقق من تجربة المستخدم" أو "التحقق من موقعي مقابل أفضل الممارسات".
description_ms: >-
  Semak sama ada kod UI mematuhi garis panduan antara muka Web. Guna apabila diminta "semak UI saya", "semak kebolehcapaian", "audit reka bentuk", "semak UX" atau "semak laman web saya mengikut amalan terbaik".
description_vi: >-
  Kiểm tra mã UI có tuân thủ hướng dẫn giao diện web không. Dùng khi được yêu cầu "kiểm tra UI của tôi", "kiểm tra khả năng truy cập", "đánh giá thiết kế", "kiểm tra UX" hoặc "kiểm tra trang web của tôi theo thực tiễn tốt nhất".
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
