---
name: stealthy-google-search
description: |
  通过 Scrapling 的 StealthyFetcher/StealthySession 进行 Google 搜索。用于运行 Google 查询并返回干净的顶级结果标题 + 链接（纯文本或 JSON）。包括一个确定性安装脚本，用于设置本地 venv 并安装 Scrapling fetchers + 浏览器。
description_en: "Search Google via Scrapling's StealthyFetcher/StealthySession. Use to run Google queries and return clean top-level result titles + links (plain text or JSON). Includes a deterministic install script to set up a local venv and install Scrapling fetchers + browser."
description_ar: "البحث في Google عبر StealthyFetcher/StealthySession من Scrapling. يُستخدم لتشغيل استعلامات Google وإرجاع عناوين وروابط أفضل النتائج النظيفة (نص عادي أو JSON). يتضمن سكريبت تثبيت حتمي لإعداد venv محلي وتثبيت جامعي Scrapling + المتصفح."
description_ms: "Carian Google melalui StealthyFetcher/StealthySession Scrapling. Digunakan untuk menjalankan pertanyaan Google dan mengembalikan tajuk + pautan hasil teratas yang bersih (teks biasa atau JSON). Termasuk skrip pemasangan deterministik untuk Tetapan venv tempatan dan memasang fetcher Scrapling + pelayar."
description_vi: "Tìm kiếm Google qua StealthyFetcher/StealthySession của Scrapling. Dùng để chạy truy vấn Google và trả về tiêu đề + liên kết kết quả hàng đầu sạch (văn bản thuần hoặc JSON). Bao gồm tập lệnh cài đặt tất định để Cài đặt venv cục bộ và cài đặt Scrapling fetchers + trình duyệt."
metadata: {"openclaw":{"homepage":"https://github.com/D4Vinci/Scrapling","requires":{"bins":["python3"]}}}
---

# Stealthy Google Search (Scrapling)

This skill provides **one job**: do Google searches reliably and return the top result titles + URLs.

It ships two scripts:
- `{baseDir}/scripts/install.sh` → installs dependencies into a local venv (recommended).
- `{baseDir}/scripts/google_search.py` → runs the search and prints results.

## Install (recommended)

Run:

```bash
bash {baseDir}/scripts/install.sh
```

What it does:
- Creates a venv at `{baseDir}/.venv`
- Installs `scrapling[fetchers]`
- Runs `scrapling install` (downloads Playwright browsers + system deps)

## Usage (plain text)

```bash
{baseDir}/.venv/bin/python {baseDir}/scripts/google_search.py \
  --query "Top Indian universities" \
  --top 10 \
  --hl en \
  --gl in
```

## Usage (JSON)

```bash
{baseDir}/.venv/bin/python {baseDir}/scripts/google_search.py \
  --query "Top Indian universities" \
  --top 10 \
  --hl en \
  --gl in \
  --json
```

## Requirements / gotchas

- Python **3.10+**
- Disk space for Playwright browsers (the install step downloads them)
- Some environments require `sudo` for Playwright **system** dependencies. The installer will attempt `sudo` if available.
- Google can rate-limit/block; this skill uses Scrapling’s stealth browser fetcher, but no scraper is 100% unblockable.
