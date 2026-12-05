---
name: react-doctor
description: Run after making React changes to catch issues early. Use when reviewing code, finishing a feature, or fixing bugs in a React project.
description_zh: "在修改 React 代码后运行，以便尽早发现问题。适用于审查代码、完成功能或修复 React 项目中的缺陷。"
description_ar: "شغّله بعد إجراء تغييرات React لاكتشاف المشكلات مبكرًا. استخدمه عند مراجعة الشيفرة، أو إنجاز ميزة، أو إصلاح أخطاء في مشروع React."
description_ms: "Jalankan selepas membuat perubahan React untuk menangkap isu lebih awal. Gunakan semasa menyemak kod, menyiapkan ciri atau membaiki pepijat dalam projek React."
description_vi: "Chạy sau khi thực hiện thay đổi React để phát hiện sớm các vấn đề. Dùng khi đánh giá mã, hoàn thiện tính năng hoặc sửa lỗi trong dự án React."
version: 1.0.0
---

# React Doctor

Scans your React codebase for security, performance, correctness, and architecture issues. Outputs a 0-100 score with actionable diagnostics.

## Usage

```bash
npx -y react-doctor@latest . --verbose --diff
```

## Workflow

Run after making changes to catch issues early. Fix errors first, then re-run to verify the score improved.
