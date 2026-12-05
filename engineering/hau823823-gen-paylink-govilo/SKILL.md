---
name: gen-paylink-govilo
description: |
  将文件上传到 Govilo 并通过 Bot API 生成解锁链接。使用时：
  (1) 从 ZIP、文件夹或单个文件创建 Govilo 解锁链接，
  (2) 使用预先签名的 URL 自动将文件上传到 Govilo R2 存储，
  (3) 管理 Govilo Bot API 交互（预签名 → 上传 → 创建项目）。
  需要 GOVILO_API_KEY 和 SELLER_ADDRESS 环境变量。
  如果缺少，则引导用户在 https://govilo.xyz/ 上注册。
description_en: "Upload files to Govilo and generate unlock links via Bot API. Use when: (1) creating Govilo unlock links from ZIPs, folders, or single files, (2) automatically uploading files to Govilo R2 storage using pre-signed URL, (3) managing Govilo Bot API interactions (pre-sign → upload → create project). Requires GOVILO_API_KEY and SELLER_ADDRESS environment variables. If missing, guide the user to sign up at https://govilo.xyz/."
description_ar: "ارفع الملفات إلى Govilo وأنشئ روابط فتح عبر Bot API. استخدمه عندما: (1) تنشئ رابط فتح Govilo من ZIP أو مجلد أو ملف واحد، (2) ترفع الملفات تلقائيًا إلى تخزين Govilo R2 باستخدام URL الموقّع مسبقًا، (3) تدير تفاعلات Govilo Bot API (توقيع مسبق → رفع → إنشاء مشروع). يتطلب متغيري البيئة GOVILO_API_KEY وSELLER_ADDRESS. إذا كانا مفقودين، وجّه المستخدم للتسجيل على https://govilo.xyz/."
description_ms: "Muat naik fail ke Govilo dan jana pautan buka kunci melalui Bot API. Semasa penggunaan: (1) Cipta pautan buka kunci Govilo daripada ZIP, folder atau fail tunggal, (2) Gunakan URL pra-tandatangan untuk memuat naik fail secara automatik ke storan Govilo R2, (3) Urus interaksi Govilo Bot API (pra-tandatangan → muat naik → cipta projek). Memerlukan pemboleh ubah persekitaran GOVILO_API_KEY dan SELLER_ADDRESS. Jika tiada, pandu pengguna untuk mendaftar di https://govilo.xyz/."
description_vi: "Tải tệp lên Govilo và tạo liên kết mở khóa qua Bot API. Cách dùng: (1) Tạo liên kết mở khóa Govilo từ ZIP, thư mục hoặc tệp đơn, (2) Tự động tải tệp lên lưu trữ Govilo R2 bằng URL đã ký trước, (3) Quản lý tương tác với Govilo Bot API (ký trước → tải lên → tạo dự án). Cần biến môi trường GOVILO_API_KEY và SELLER_ADDRESS. Nếu thiếu, hướng dẫn người dùng đăng ký trên https://govilo.xyz/."
metadata:
  author: hau823823@gmail.com
  version: "1.0"
  openclaw:
    requires:
      env:
        - GOVILO_API_KEY
        - SELLER_ADDRESS
    primaryEnv: GOVILO_API_KEY
    homepage: https://github.com/hau823823/gen-paylink-govilo
---

# Govilo To Go

Turn any file into a paid unlock link — one command to package, upload, and collect crypto payments. The last mile of automation: from creation to monetization.

## Before Running

Always ask the user for these values before executing the CLI — never guess or use placeholders:

1. **title** — What is the product name?
2. **price** — How much to charge (in USDC)?
3. **description** — Short description of the product (optional, but always ask)

## CLI Command

> Requires [uv](https://docs.astral.sh/uv/). See [references/setup-guide.md](references/setup-guide.md) for install instructions.

Run from this skill's base directory. Use a **dedicated** env file containing only `GOVILO_API_KEY` (and optionally `SELLER_ADDRESS`). Never point `--env-file` at a project `.env` that contains unrelated secrets.

```bash
cd <skill_base_directory>
uv run --env-file <path_to>/.env.govilo create-link \
  --input <path>         \
  --title "Product Name" \
  --price "5.00"         \
  --address "0x..."      \
  --description "optional"
```

If no `.env.govilo` exists, create one before running:

```dotenv
GOVILO_API_KEY=sk_live_xxx
SELLER_ADDRESS=0x...
```

`--input` accepts ZIP file, folder, or individual files (repeatable). Non-ZIP inputs are auto-packaged.

All output is JSON `{"ok": true/false, ...}` with exit code 1 on failure.

## Parameters

| Param           | Required | Source                     | Description                |
| --------------- | -------- | -------------------------- | -------------------------- |
| `--input`       | Yes      | CLI (repeatable)           | ZIP, folder, or file paths |
| `--title`       | Yes      | CLI                        | Product title              |
| `--price`       | Yes      | CLI                        | Price in USDC              |
| `--address`     | No       | CLI > `SELLER_ADDRESS` env | Seller EVM wallet          |
| `--description` | No       | CLI                        | Product description        |

## Workflow

1. Validate config (API Key + seller address)
2. Package inputs → ZIP (if not already ZIP)
3. `POST /api/v1/bot/uploads/presign` → get upload_url + session_id
4. `PUT upload_url` → upload ZIP to R2
5. `POST /api/v1/bot/items` → get unlock_url

## File Limits

- Max ZIP size: 20 MB
- Max files in ZIP: 20

## Setup

Two values are required:

| Variable         | Required | Description                              |
| ---------------- | -------- | ---------------------------------------- |
| `GOVILO_API_KEY` | Yes      | Bot API key from [govilo.xyz][]          |
| `SELLER_ADDRESS` | Yes*     | EVM wallet address on **Base chain**     |

[govilo.xyz]: https://govilo.xyz/

*`SELLER_ADDRESS` can also be passed via `--address` CLI parameter.

See [references/setup-guide.md](references/setup-guide.md) for step-by-step registration and wallet setup instructions.

## API Reference

See [references/bot-api-quick-ref.md](references/bot-api-quick-ref.md) for Bot API endpoints and error codes.
