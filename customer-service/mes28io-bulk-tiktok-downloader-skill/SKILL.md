---
name: bulk-tiktok-downloader
description: 使用 yt-dlp 从 URL 文本文件批量下载 TikTok 视频。当用户要求一次下载多个 TikTok 视频、处理 URL 列表文件或从本地终端将 TikTok 视频保存到特定文件夹时使用。
description_en: "Use yt-dlp to batch download TikTok videos from URL text files. Used when the user asks to download multiple TikTok videos at once, process URL list files, or save TikTok videos to a specific folder from the local terminal."
description_ar: "استخدم yt-dlp لتنزيل مقاطع فيديو TikTok دفعة واحدة من الملفات النصية URL. يُستخدم عندما يطلب المستخدم تنزيل مقاطع فيديو TikTok متعددة مرة واحدة، أو معالجة ملفات القائمة URL، أو حفظ مقاطع فيديو TikTok في مجلد معين من الجهاز المحلي."
description_ms: "Muat turun video TikTok secara kelompok daripada fail teks URL menggunakan yt-dlp. Gunakan apabila pengguna meminta untuk memuat turun berbilang video TikTok sekali gus, memproses fail senarai URL atau menyimpan video TikTok ke folder tertentu daripada terminal setempat."
description_vi: "Tải hàng loạt video TikTok từ tệp văn bản URL bằng yt-dlp. Dùng khi người dùng yêu cầu tải nhiều video TikTok cùng lúc, xử lý tệp danh sách URL hoặc lưu video TikTok vào thư mục cụ thể từ terminal cục bộ."

---

# bulk TikTok downloader

Use this skill to run a local bulk TikTok downloader safely and reproducibly.

## Safety + legality

- Download only content you are authorized to download.
- Respect platform Terms of Service, local copyright rules, and user privacy.
- Do not bypass paywalls or private/protected content.

## Inputs

- URL list file (one URL per line)
- Optional output directory

Lines starting with `#` are comments and ignored.

## Setup

From workspace root:

```bash
python3 -m pip install --user -r skills/bulk-tiktok-downloader/scripts/requirements.txt
```

## Run

Default (uses `urls.txt` next to script and `downloads/` output):

```bash
python3 skills/bulk-tiktok-downloader/scripts/downloader.py
```

Custom URL file:

```bash
python3 skills/bulk-tiktok-downloader/scripts/downloader.py my_urls.txt
```

Custom URL file + output directory:

```bash
python3 skills/bulk-tiktok-downloader/scripts/downloader.py my_urls.txt my_downloads
```

## Recommended workflow

1. Validate URL list file exists and is non-empty.
2. Run downloader.
3. Report successful vs failed counts.
4. Surface failed URLs and likely reason (private/deleted/region restricted/rate limit).

## Troubleshooting

- `No module named yt_dlp` → install requirements.
- `File not found` → verify URL file path.
- Frequent failures/rate limit → reduce batch size and retry later.

## Upstream reference

See:
- `skills/bulk-tiktok-downloader/references/upstream-readme.md`
