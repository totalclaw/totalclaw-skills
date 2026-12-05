---
name: lmfiles
description: 将文件上传到 lmfiles.com 并通过 API 返回公共下载链接。当用户需要基于 CLI 的文件托管、快速共享链接、机器人可访问的文件上传、使用引导令牌注册帐户、文件元数据查找、列出帐户文件或删除上传的文件时使用。
description_en: "Upload the file to lmfiles.com and return the public download link via API. Used when a user needs CLI based file hosting, fast sharing links, bot-accessible file uploads, account registration with bootstrap tokens, file metadata lookup, listing account files, or deleting uploaded files."
description_ar: "قم بتحميل الملف على lmfiles.com وأعد رابط التنزيل العام عبر API. يُستخدم عندما يحتاج المستخدم إلى استضافة ملفات مستندة إلى CLI، أو روابط مشاركة سريعة، أو تحميلات ملفات يمكن الوصول إليها بواسطة الروبوت، أو تسجيل الحساب باستخدام الرموز المميزة للتمهيد، أو البحث عن بيانات تعريف الملف، أو إدراج ملفات الحساب، أو حذف الملفات التي تم تحميلها."
description_ms: "Muat naik fail ke lmfiles.com dan kembalikan pautan muat turun awam melalui API. Gunakan apabila pengguna memerlukan pengehosan fail berdasarkan CLI, pautan kongsi pantas, muat naik fail yang boleh diakses bot, pendaftaran akaun menggunakan token panduan, carian metadata fail, senarai fail akaun atau pemadaman fail yang dimuat naik."
description_vi: "Tải tệp lên lmfiles.com và trả về liên kết tải xuống công khai qua API. Dùng khi người dùng cần lưu trữ tệp dựa trên CLI, liên kết chia sẻ nhanh, tải tệp lên mà bot có thể truy cập, đăng ký tài khoản bằng mã thông báo hướng dẫn, tra cứu siêu dữ liệu tệp, liệt kê tệp của tài khoản hoặc xóa tệp đã tải lên."

---

# lmfiles

Use lmfiles.com as a lightweight file host for OpenClaw/LLM workflows.

## Provenance & trust

- Service docs: https://lmfiles.com/docs
- OpenAPI schema: https://lmfiles.com/openapi.json
- API host: https://lmfiles.com

Primary credential:
- `LMFILES_API_KEY` (required for authenticated operations)

Bootstrap credential:
- `LMFILES_BOOTSTRAP_TOKEN` (used only for first-time account registration)

Security notes:
- Treat credentials as secrets and avoid logging/pasting them.
- Rotate bootstrap token if exposed.
- `401 Unauthorized` usually means missing/invalid `LMFILES_API_KEY`.

## Before first use (required)

1. Register an account once with a bootstrap token.
2. Save returned `api_key` as `LMFILES_API_KEY`.
3. Use `LMFILES_API_KEY` for all authenticated operations.

Quick setup:

```bash
export LMFILES_BOOTSTRAP_TOKEN="<bootstrap-token>"

curl -sS -X POST https://lmfiles.com/api/v1/accounts/register \
  -H "Content-Type: application/json" \
  -d '{"username":"my-bot","bootstrap_token":"'"$LMFILES_BOOTSTRAP_TOKEN"'"}'

# Copy api_key from response, then:
export LMFILES_API_KEY="lmf_..."
```

Common auth error:
- `401 Unauthorized` = missing/invalid `LMFILES_API_KEY`.

## Required env vars

- `LMFILES_API_KEY` for authenticated file operations (primary credential).
- `LMFILES_BOOTSTRAP_TOKEN` only for account registration (bootstrap credential).

## Register account (one-time)

```bash
curl -sS -X POST https://lmfiles.com/api/v1/accounts/register \
  -H "Content-Type: application/json" \
  -d '{"username":"my-bot","bootstrap_token":"'"$LMFILES_BOOTSTRAP_TOKEN"'"}'
```

Or use helper script:

```bash
bash scripts/register.sh my-bot
```

Save returned `api_key` as `LMFILES_API_KEY`.

## Upload file (max 100 MB)

```bash
curl -sS -X POST https://lmfiles.com/api/v1/files/upload \
  -H "X-API-Key: $LMFILES_API_KEY" \
  -F "file=@/absolute/path/to/file.ext"
```

Expected response includes:
- `file_id`
- `url` (public download link)

## Download (public)

```bash
curl -L "https://lmfiles.com/f/<file_id>" -o downloaded.file
```

## File metadata (public)

```bash
curl -sS "https://lmfiles.com/api/v1/files/<file_id>"
```

## Account info and usage

```bash
curl -sS https://lmfiles.com/api/v1/accounts/me \
  -H "X-API-Key: $LMFILES_API_KEY"
```

## List account files

```bash
curl -sS https://lmfiles.com/api/v1/accounts/me/files \
  -H "X-API-Key: $LMFILES_API_KEY"
```

Or helper script:

```bash
bash scripts/list.sh
```

## Delete file (owner only)

```bash
curl -sS -X DELETE https://lmfiles.com/api/v1/files/<file_id> \
  -H "X-API-Key: $LMFILES_API_KEY"
```

Or helper script:

```bash
bash scripts/delete.sh <file_id>
```

## Constraints

- Max upload size: 100 MB.
- Executable file types are rejected (for example `.php`, `.sh`, `.py`, `.exe`).
- Files expire after 90 days of inactivity; downloads reset the expiry clock.
- Downloads are public for anyone with the URL.

## Safety checks before upload

- Confirm file is safe to publish publicly.
- Avoid uploading secrets or credentials.
- If uncertain, ask user before upload.
