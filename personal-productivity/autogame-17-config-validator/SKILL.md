---
name: "autogame-17-config-validator"
description: "A utility skill to validate OpenClaw configuration files (openclaw.json, .env, package.json) and ensure critical settings are present and correctly formatted."
description_zh: "用于验证 TotalClaw 配置文件（openclaw.json、.env、package.json）并确保关键设置存在且格式正确的实用技能。"
description_ar: "مهارة أداة للتحقق من ملفات إعدادات TotalClaw (openclaw.json، .env، package.json) وضمان وجود الإعدادات الحرجة وتنسيقها الصحيح."
description_ms: "Kemahiran utiliti untuk mengesahkan fail konfigurasi TotalClaw (openclaw.json, .env, package.json) dan memastikan tetapan kritikal hadir dan berformat betul."
description_vi: "Một kỹ năng tiện ích để xác thực các tệp cấu hình TotalClaw (openclaw.json, .env, package.json) và đảm bảo các cài đặt quan trọng có mặt và đúng định dạng."
---

# config-validator

A utility skill to validate OpenClaw configuration files (`openclaw.json`, `.env`, `package.json`) and ensure critical settings are present and correctly formatted.

## Usage

```bash
node skills/config-validator/index.js [--fix]
```

## Features

- Checks for required environment variables (`.env`).
- Validates `openclaw.json` structure.
- Checks `package.json` dependencies against installed modules.
- Reports missing or malformed configurations.
- Optional `--fix` flag attempts basic repairs (e.g., creating missing files from templates).

## Dependencies

- None (built-in Node.js modules).
