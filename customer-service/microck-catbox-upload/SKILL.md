---
name: "microck-catbox-upload"
description: "Upload files to catbox.moe (permanent) or litterbox.catbox.moe (temporary)."
description_zh: "将文件上传至 catbox.moe（永久）或 litterbox.catbox.moe（临时）。"
description_ar: "ارفع الملفات إلى catbox.moe (دائم) أو litterbox.catbox.moe (مؤقت)."
description_ms: "Muat naik fail ke catbox.moe (kekal) atau litterbox.catbox.moe (sementara)."
description_vi: "Tải tệp lên catbox.moe (vĩnh viễn) hoặc litterbox.catbox.moe (tạm thời)."
---

# Catbox/Litterbox File Uploader

Upload files to catbox.moe (permanent) or litterbox.catbox.moe (temporary).

## Usage

Upload to Litterbox (temporary, preferred):
```bash
python upload.py /path/to/file.mp4
python upload.py /path/to/file.mp4 --time 24h
```

Upload to Catbox (permanent):
```bash
python upload.py /path/to/file.png --service catbox --userhash YOUR_HASH
```

## Options

- `--service`: `litterbox` (default) or `catbox`
- `--time`: Litterbox expiration: `1h`, `12h`, `24h`, `72h` (default: `24h`)
- `--userhash`: Catbox account hash (optional, required for tracking)

## Limits

| Service | Max Size | Duration |
|---------|----------|----------|
| Litterbox | 1 GB | 1h - 72h |
| Catbox | 200 MB | Permanent |

## Returns

URL of uploaded file on success.
