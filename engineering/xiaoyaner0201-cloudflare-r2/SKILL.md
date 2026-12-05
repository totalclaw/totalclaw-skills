---
name: cloudflare-r2
description: |
  使用 Wrangler CLI 将文件上传到 Cloudflare R2 存储。当需要将图像、视频或文件上传到 R2 以进行 CDN 托管或管理 R2 存储桶内容时使用。在“上传到 R2”、“上传到 Cloudflare”、“上传到 R2”、“存到 CDN”时触发。
description_en: >-
  Upload files to Cloudflare R2 storage with the Wrangler CLI. Use when you need to upload images, videos, or files to R2 for CDN hosting or to manage R2 bucket contents. Triggers on "upload to R2", "upload to Cloudflare", "upload to R2", "save to CDN".
description_ar: >-
  استخدم Wrangler CLI لتحميل الملفات إلى تخزين Cloudflare R2. استخدمه عندما تحتاج إلى تحميل صور أو فيديوهات أو ملفات إلى R2 لاستضافة CDN أو إدارة محتويات حزم R2. يُشغّل عند "تحميل إلى R2" أو "تحميل إلى Cloudflare" أو "تحميل إلى R2" أو "حفظ في CDN".
description_ms: >-
  Gunakan Wrangler CLI untuk memuat naik fail ke storan Cloudflare R2. Gunakan apabila perlu memuat naik imej, video atau fail ke R2 untuk pengehosan CDN atau mengurus kandungan baldi R2. Dicetuskan pada "Muat naik ke R2", "Muat naik ke Cloudflare", "Muat naik ke R2", "Simpan ke CDN".
description_vi: >-
  Sử dụng Wrangler CLI để tải tệp lên lưu trữ Cloudflare R2. Dùng khi cần tải hình ảnh, video hoặc tệp lên R2 để lưu trữ CDN hoặc quản lý nội dung bucket R2. Kích hoạt khi "Tải lên R2", "Tải lên Cloudflare", "Tải lên R2", "Lưu vào CDN".
metadata:
  {"openclaw": {"requires": {"bins": ["wrangler"]}, "install": [{"id": "node", "kind": "node", "package": "wrangler", "bins": ["wrangler"], "label": "Install Wrangler CLI (npm)"}]}}
---

# Cloudflare R2

Upload and manage files in Cloudflare R2 storage buckets.

## Prerequisites

- `wrangler` CLI: `npm install -g wrangler`
- R2 config at `~/.config/cloudflare/r2.json`

## Config Format

```json
{
  "bucket": "your-bucket-name",
  "accountId": "your-account-id",
  "publicDomain": "pub-xxx.r2.dev",
  "apiToken": "your-api-token"
}
```

## Quick Upload

Single file:
```bash
scripts/r2-upload.sh <local-file> [remote-path]
```

Batch upload:
```bash
scripts/r2-upload.sh <directory> <remote-prefix>
```

## Manual Commands

```bash
# Set credentials
export CLOUDFLARE_ACCOUNT_ID="$(jq -r .accountId ~/.config/cloudflare/r2.json)"
export CLOUDFLARE_API_TOKEN="$(jq -r .apiToken ~/.config/cloudflare/r2.json)"
BUCKET=$(jq -r .bucket ~/.config/cloudflare/r2.json)

# Upload
wrangler r2 object put "$BUCKET/path/to/file.png" --file local.png --remote

# List objects
wrangler r2 object list $BUCKET --prefix "path/" --remote

# Delete
wrangler r2 object delete "$BUCKET/path/to/file.png" --remote
```

## Public URL

After upload, files are accessible at:
```
https://<publicDomain>/<remote-path>
```

Example: `https://pub-xxx.r2.dev/article/image.png`
