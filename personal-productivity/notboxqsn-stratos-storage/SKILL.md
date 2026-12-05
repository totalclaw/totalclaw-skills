---
name: stratos-storage
description: |
  向 Stratos 去中心化存储 (SDS) 网络上传和下载文件。
  当用户想要在 Stratos 上存储文件、从 Stratos 检索文件时使用，
  上传到去中心化存储，或从 SDS 下载。
description_en: "Upload and download files to and from the Stratos Decentralized Storage (SDS) network. Use when the user wants to store files on Stratos, retrieve files from Stratos, upload to decentralized storage, or download from SDS."
description_ar: "ارفع ونزّل الملفات من شبكة Stratos للتخزين اللامركزي (SDS). استخدمه عندما يريد المستخدم تخزين ملفات على Stratos، أو استرداد ملفات من Stratos، أو الرفع إلى تخزين لامركزي، أو التنزيل من SDS."
description_ms: "Muat naik dan muat turun fail ke/daripada rangkaian Stor Desentralisasi Stratos (SDS). Gunakan apabila pengguna ingin menyimpan fail di Stratos, mendapatkan semula fail daripada Stratos, memuat naik ke storan desentralisasi, atau memuat turun daripada SDS."
description_vi: "Tải lên và tải xuống tệp với mạng lưu trữ phi tập trung Stratos (SDS). Dùng khi người dùng muốn lưu tệp trên Stratos, truy xuất tệp từ Stratos, tải lên lưu trữ phi tập trung, hoặc tải xuống từ SDS."
version: 1.0.0
metadata:
  openclaw:
    requires:
      env: [STRATOS_SPFS_GATEWAY, STRATOS_NODE_DIR]
      bins: [curl]
    primaryEnv: STRATOS_SPFS_GATEWAY
---

# Stratos Decentralized Storage

## When to use
- User wants to upload a file to Stratos SDS network
- User wants to download a file from Stratos SDS using file hash or share link
- User mentions "Stratos", "SDS", "SPFS", or "decentralized storage upload/download"

## Steps

### Upload a file
1. Verify ppd or SPFS gateway is available
2. Run the upload script: `bash $SKILL_DIR/scripts/upload.sh <file_path>`
3. Return the file hash (CID) to the user

### Download a file
1. Verify ppd or SPFS gateway is available
2. Run the download script: `bash $SKILL_DIR/scripts/download.sh <file_hash_or_cid> <output_path>`
3. Confirm download success

## Examples

Upload: "Upload /tmp/report.pdf to Stratos"
→ Run: bash scripts/upload.sh /tmp/report.pdf
→ Output: File uploaded. CID: Qm...xxx

Download: "Download file Qm...xxx from Stratos to ~/Downloads/"
→ Run: bash scripts/download.sh Qm...xxx ~/Downloads/report.pdf
→ Output: File downloaded to ~/Downloads/report.pdf

## Constraints
- Always confirm file path with user before uploading
- Never overwrite existing files without user confirmation
- Verify SDS node is running before operations
- Large files may take significant time; inform user of progress
