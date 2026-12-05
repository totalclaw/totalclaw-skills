---
name: checksum
description: 用于生成和验证加密文件校验和（MD5、SHA1、SHA256）的 CLI 实用程序。支持递归目录哈希和文件验证。
description_en: "CLI utility for generating and verifying encrypted file checksums (MD5, SHA1, SHA256). Supports recursive directory hashing and file verification."
description_ar: "أداة CLI لإنشاء المجاميع الاختبارية للملفات المشفرة والتحقق منها (MD5، SHA1، SHA256). يدعم تجزئة الدليل العودي والتحقق من الملف."
description_ms: "CLI utiliti untuk menjana dan mengesahkan checksum fail kripto (MD5, SHA1, SHA256). Menyokong pencincangan direktori rekursif dan pengesahan fail."
description_vi: "Tiện ích CLI để tạo và xác minh checksum tệp mã hóa (MD5, SHA1, SHA256). Hỗ trợ băm thư mục đệ quy và xác minh tệp."

---

# Checksum Utility

A dedicated CLI tool for ensuring file integrity. Use this skill to verify downloads, check for changes in files, or generate checksums for release artifacts.

## Features

- **Multi-Algorithm:** Supports `md5` (default), `sha1`, `sha256`, `sha512`.
- **Recursive Hashing:** Generates checksums for entire directories.
- **Verification:** (Planned) Validate files against a checksum list.
- **JSON Output:** Machine-readable output for integration scripts.

## Usage

### Calculate File Checksum

```bash
node skills/checksum/index.js --file <path> [--algo <md5|sha1|sha256>]
```

Example:
```bash
node skills/checksum/index.js --file package.json --algo sha256
# Output: e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855  package.json
```

### Recursive Directory Checksum

```bash
node skills/checksum/index.js --dir <path> [--algo <md5|sha1|sha256>] [--json]
```

Example:
```bash
node skills/checksum/index.js --dir src/ --algo sha1 --json > checksums.json
```

## Why use this instead of `md5sum`?

- **Cross-Platform:** Works on any OS with Node.js (Linux, macOS, Windows).
- **No System Deps:** Doesn't rely on `coreutils` being installed.
- **JSON Support:** Easy to parse in other scripts.
