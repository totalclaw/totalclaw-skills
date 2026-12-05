---
name: immich-api
description: |
  Immich 照片管理 API 桥。用于通过 REST API 与自托管 Immich 实例交互。
  在以下情况下触发：(1) 用户想要管理 Immich 中的照片、相册或资产，(2) 围绕照片备份构建自动化， 
  (3) 搜索或组织媒体，(4) Immich 中的用户管理，(5) 通过 API 上传/下载照片， 
  (6) 获取相册或库信息，(7) 使用 Immich 作业/队列，(8) 任何与 Immich 相关的照片任务
description_en: "Immich photo management API bridge. Use to interact with a self-hosted Immich instance via the REST API. Trigger when: (1) the user wants to manage photos, albums, or assets in Immich, (2) building automation around photo backup, (3) searching or organizing media, (4) user management in Immich, (5) uploading/downloading photos via API, (6) getting album or library info, (7) using Immich jobs/queues, (8) any Immich-related photo task."
description_ar: "جسر API لإدارة صور Immich. يُستخدم للتفاعل مع نسخة Immich ذاتية الاستضافة عبر REST API. يُفعَّل في الحالات التالية: (1) يريد المستخدم إدارة الصور أو الألبومات أو الأصول في Immich، (2) بناء أتمتة حول النسخ الاحتياطي للصور، (3) البحث عن الوسائط أو تنظيمها، (4) إدارة المستخدمين في Immich، (5) رفع/تنزيل الصور عبر API، (6) الحصول على معلومات الألبوم أو المكتبة، (7) استخدام مهام/قوائم انتظار Immich، (8) أي مهمة صور متعلقة بـ Immich"
description_ms: "Jambatan API pengurusan foto Immich. Untuk berinteraksi dengan instans Immich yang dihoskan sendiri melalui REST API. Dicetuskan apabila: (1) pengguna ingin mengurus foto, album atau aset dalam Immich, (2) membina automasi sekitar sandaran foto, (3) mencari atau menyusun media, (4) pengurusan pengguna dalam Immich, (5) memuat naik/memuat turun foto melalui API, (6) mendapatkan maklumat album atau pustaka, (7) menggunakan kerja/baris gilir Immich, (8) sebarang tugas foto berkaitan Immich"
description_vi: "Cầu nối API quản lý ảnh Immich. Dùng để tương tác với phiên bản Immich tự lưu trữ qua REST API. Kích hoạt khi: (1) người dùng muốn quản lý ảnh, album hoặc tài sản trong Immich, (2) xây dựng tự động hóa sao lưu ảnh, (3) tìm kiếm hoặc sắp xếp phương tiện, (4) quản lý người dùng trong Immich, (5) tải lên/tải xuống ảnh qua API, (6) lấy thông tin album hoặc thư viện, (7) dùng tác vụ/hàng đợi Immich, (8) bất kỳ tác vụ ảnh nào liên quan đến Immich"

---

# Immich API Bridge

## Configuration

### Option 1: Environment Variables

**Windows (PowerShell):**
```powershell
$env:IMMICH_URL = "https://your-immich-instance.com"
$env:IMMICH_API_KEY = "your-api-key-here"
```

**Linux/macOS (bash):**
```bash
export IMMICH_URL="https://your-immich-instance.com"
export IMMICH_API_KEY="your-api-key-here"
```

**Generate API Key in Immich:** User Profile → API Keys → Create API Key

### Option 2: CLI Arguments
```bash
python scripts/upload_photos.py --url "https://your-immich.com" --api-key "your-key" --folder ./photos
python scripts/download_album.py --url "https://your-immich.com" --api-key "your-key" --album-id "abc123" --output ./downloads
```

## Quick Start

### Authentication
```bash
# Test connection
curl -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/server-info/ping"
```

### Base URL
```
{IMMICH_URL}/api
```

## Common Operations

### Albums
```bash
# List albums
curl -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/albums"

# Create album
curl -X POST -H "x-api-key: $IMMICH_API_KEY" -H "Content-Type: application/json" \
  -d '{"albumName":"My Album"}' "$IMMICH_URL/api/albums"

# Get album assets
curl -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/albums/{albumId}"
```

### Assets
```bash
# Get all assets (paginated)
curl -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/assets?limit=100"

# Upload asset
curl -X POST -H "x-api-key: $IMMICH_API_KEY" \
  -F "file=@/path/to/photo.jpg" \
  "$IMMICH_URL/api/assets"

# Get thumbnail
curl -H "x-api-key: $IMMICH_API_KEY" \
  "$IMMICH_URL/api/assets/{assetId}/thumbnail?format=jpeg" -o thumb.jpg

# Get original file
curl -H "x-api-key: $IMMICH_API_KEY" \
  "$IMMICH_URL/api/assets/{assetId}/original" -o original.jpg
```

### Users
```bash
# List users
curl -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/users"

# Get current user
curl -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/user/me"
```

### Search
```bash
# Search assets
curl -X POST -H "x-api-key: $IMMICH_API_KEY" -H "Content-Type: application/json" \
  -d '{"query":"beach","take":10}' "$IMMICH_URL/api/search/assets"
```

### Libraries
```bash
# List libraries
curl -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/libraries"

# Scan library
curl -X POST -H "x-api-key: $IMMICH_API_KEY" \
  "$IMMICH_URL/api/libraries/{libraryId}/scan"
```

### Jobs
```bash
# Get job statuses
curl -H "x-api-key: $IMMICH_API_KEY" "$IMMICH_URL/api/jobs"

# Trigger job (e.g., thumbnail generation)
curl -X POST -H "x-api-key: $IMMICH_API_KEY" -H "Content-Type: application/json" \
  -d '{"jobName":"thumbnail-generation","force":true}' "$IMMICH_URL/api/jobs"
```

## Script Usage

Use the bundled scripts in `scripts/` for complex operations:
- `upload_photos.py` - Bulk upload photos
- `download_album.py` - Download entire album
- `sync_library.py` - Sync external library

See `references/api-endpoints.md` for complete endpoint reference.
