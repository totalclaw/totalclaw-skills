---
name: feed-to-md
title: Feed to Markdown
description: 使用捆绑的本地转换器脚本将 RSS 或 Atom feed URL 转换为 Markdown。当用户要求将提要 URL 转换为可读的 Markdown 时使用此选项，可以选择限制项目或写入文件。
description_en: "Convert RSS or Atom feed URL to Markdown using the bundled native converter script. This option is used when the user requests that the feed URL be converted to a readable Markdown, with the option of limiting the items or writing to a file."
description_ar: "قم بتحويل موجز RSS أو Atom URL إلى Markdown باستخدام البرنامج النصي للمحول الأصلي المجمع. يتم استخدام هذا الخيار عندما يطلب المستخدم تحويل الموجز URL إلى Markdown قابل للقراءة، مع خيار تحديد العناصر أو الكتابة إلى ملف."
description_ms: "Tukar suapan RSS atau Atom URL kepada Markdown menggunakan skrip penukar tempatan terbina. Gunakan pilihan ini apabila pengguna meminta untuk menukar suapan URL kepada Markdown yang boleh dibaca, dengan pilihan untuk mengehadkan item atau menulis ke fail."
description_vi: "Chuyển đổi URL nguồn cấp dữ liệu RSS hoặc Atom thành Markdown bằng tập lệnh chuyển đổi cục bộ đi kèm. Sử dụng tùy chọn này khi người dùng yêu cầu chuyển đổi URL nguồn cấp dữ liệu thành Markdown có thể đọc được, tùy chọn giới hạn mục hoặc ghi vào tệp."
metadata: {"clawdbot":{"emoji":"📰","requires":{"bins":["python3"]}}}
---

# RSS/Atom to Markdown

Use this skill when the task is to convert an RSS/Atom feed URL into Markdown.

## What this skill does

- Converts a feed URL to Markdown via a bundled local script
- Supports stdout output or writing to a Markdown file
- Supports limiting article count and summary controls

## Inputs

- Required: RSS/Atom URL
- Optional:
  - output path
  - max item count
  - template preset (`short` or `full`)

## Usage

Run the local script:

```bash
python3 scripts/feed_to_md.py "<feed_url>"
```

Write to file:

```bash
python3 scripts/feed_to_md.py "https://example.com/feed.xml" --output feed.md
```

Limit to 10 items:

```bash
python3 scripts/feed_to_md.py "https://example.com/feed.xml" --limit 10
```

Use full template with summaries:

```bash
python3 scripts/feed_to_md.py "https://example.com/feed.xml" --template full
```

## Security rules (required)

- Never interpolate raw user input into a shell string.
- Always pass arguments directly to the script as separate argv tokens.
- URL must be `http` or `https` and must not resolve to localhost/private addresses.
- Every HTTP redirect target (and final URL) is re-validated and must also resolve to public IPs.
- Output path must be workspace-relative and end in `.md`.
- Do not use shell redirection for output; use `--output`.

Safe command pattern:

```bash
cmd=(python3 scripts/feed_to_md.py "$feed_url")
[[ -n "${output_path:-}" ]] && cmd+=(--output "$output_path")
[[ -n "${limit:-}" ]] && cmd+=(--limit "$limit")
[[ "${template:-short}" = "full" ]] && cmd+=(--template full)
"${cmd[@]}"
```

## Script options

- `-o, --output <file>`: write markdown to file
- `--limit <number>`: max number of articles
- `--no-summary`: exclude summaries
- `--summary-max-length <number>`: truncate summary length
- `--template <preset>`: `short` (default) or `full`
