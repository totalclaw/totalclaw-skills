---
name: snipit
description: 通过 snipit.sh 使用 AES-256 加密安全地共享代码片段和文件。在共享代码、配置、日志、差异或带有密码保护、读后即刻或自动过期的机密时使用。支持 CLI (snipit) 或curl API 回退。
description_en: "Securely share code snippets and files with snipit.sh using AES-256 encryption. Use when sharing code, configurations, logs, diffs, or secrets that are password-protected, instant-on-read, or automatically expired. Supports CLI (snipit) or curl API fallback."
description_ar: "قم بمشاركة مقتطفات التعليمات البرمجية والملفات بشكل آمن مع snipit.sh باستخدام تشفير AES-256. يُستخدم عند مشاركة التعليمات البرمجية أو التكوينات أو السجلات أو الاختلافات أو الأسرار المحمية بكلمة مرور أو التي يمكن قراءتها فورًا أو منتهية الصلاحية تلقائيًا. يدعم CLI (المقص) أو التجعيد API الاحتياطي."
description_ms: "Kongsi coretan kod dan fail dengan selamat menggunakan penyulitan AES-256 melalui snipit.sh. Gunakan semasa berkongsi kod, konfigurasi, log, diff atau rahsia dengan perlindungan kata laluan, baca-sekali atau luput automatik. Menyokong CLI (snipit) atau sandaran curl API."
description_vi: "Chia sẻ đoạn mã và tệp an toàn với mã hóa AES-256 qua snipit.sh. Sử dụng khi chia sẻ mã, cấu hình, nhật ký, diff hoặc bí mật với bảo vệ mật khẩu, đọc một lần hoặc tự động hết hạn. Hỗ trợ CLI (snipit) hoặc dự phòng curl API."
metadata: {"openclaw":{"emoji":"📋","requires":{"anyBins":["snipit","curl"]},"install":[{"id":"npm","kind":"node","package":"snipit-sh","bins":["snipit"],"label":"Install snipit CLI (npm)"}]}}
---

# snipit.sh

Secure code snippet sharing with AES-256 encryption at rest.

## CLI Usage

```bash
# Install
npm install -g snipit-sh

# Create from file
snipit create server.py

# Pipe from stdin
cat code.js | snipit -l javascript

# With options
snipit create .env -t "Config" -p secret -b -e 1h

# Get snippet
snipit get abc123 -p secret
```

## Options

| Flag | Description |
|------|-------------|
| `-t, --title` | Snippet title |
| `-l, --language` | Syntax highlighting |
| `-p, --password` | Password protect |
| `-e, --expires` | 1h, 6h, 1d, 3d, 1w, 2w, never |
| `-b, --burn` | Burn after reading |
| `-c, --copy` | Copy URL to clipboard |

## API Fallback (curl)

```bash
# Create
curl -X POST https://snipit.sh/api/snippets \
  -H "Content-Type: application/json" \
  -d '{"content":"code","language":"python","burnAfterRead":true}'

# Get
curl https://snipit.sh/api/snippets/{id}
```

## Common Patterns

```bash
# Share git diff
git diff | snipit -t "Changes" -l diff

# Share logs (auto-expire 1h)
tail -100 app.log | snipit -e 1h

# Secure config (password + burn)
snipit create .env -p secret123 -b

# Build output
./build.sh 2>&1 | snipit -t "Build log"
```
