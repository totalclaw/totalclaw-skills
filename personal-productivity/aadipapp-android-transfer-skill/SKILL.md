---
name: android-transfer-secure
description: 通过校验和验证和路径验证，安全地将文件从 macOS 传输到 Android。
description_en: "Securely transfer files from macOS to Android with checksum verification and path verification."
description_ar: "انقل الملفات بأمان من macOS إلى Android من خلال التحقق من المجموع الاختباري والتحقق من المسار."
description_ms: "Pindahkan fail daripada macOS ke Android dengan selamat melalui pengesahan checksum dan pengesahan laluan."
description_vi: "Truyền tệp an toàn từ macOS sang Android với xác minh checksum và xác thực đường dẫn."
author: tempguest
version: 0.1.0
license: MIT
---

# Secure Android File Transfer

This skill allows you to transfer files to an Android device with high security standards:
- **Checksum Verification**: Ensures data integrity by comparing SHA256 hashes.
- **Path Validation**: Prevents directory traversal and unauthorized path access.
- **Overwrite Protection**: Prevents accidental data loss on the device.

## Commands

- `transfer`: Push a file to the connected Android device.
