---
name: wallabag
description: |
  通过具有 OAuth2 身份验证的 Wallabag 开发者 API 管理 Wallabag 书签，包括创建、读取、更新、删除、搜索和标签管理。当用户想要与 Wallabag 交谈、存储链接、检索条目、按搜索或标签过滤或修改书签元数据时使用。
description_en: "Manage Wallabag bookmarks through the Wallabag developer API with OAuth2 authentication, including create, read, update, delete, search, and tag management. Use when the user wants to talk to Wallabag, store links, retrieve entries, filter by search or tag, or modify bookmark metadata."
description_ar: "إدارة إشارات Wallabag المرجعية عبر مفتاح مطوّر Wallabag API مع مصادقة OAuth2، بما في ذلك الإنشاء والقراءة والتحديث والحذف والبحث وإدارة الوسوم. استخدمها عندما يريد المستخدم التفاعل مع Wallabag أو تخزين الروابط أو استرجاع العناصر أو التصفية بالبحث أو الوسوم أو تعديل بيانات الإشارات المرجعية الوصفية."
description_ms: "Urus penanda buku Wallabag melalui pembangun Wallabag API dengan pengesahan identiti OAuth2, termasuk cipta, baca, kemas kini, padam, cari dan pengurusan tag. Gunakan apabila pengguna ingin berinteraksi dengan Wallabag, menyimpan pautan, mendapatkan semula entri, menapis mengikut carian atau tag, atau mengubah metadata penanda buku."
description_vi: "Quản lý dấu trang Wallabag thông qua nhà phát triển Wallabag API được xác thực bằng OAuth2, bao gồm tạo, đọc, cập nhật, xóa, tìm kiếm và quản lý thẻ. Sử dụng khi người dùng muốn trò chuyện với Wallabag, lưu liên kết, truy xuất mục, lọc theo tìm kiếm hoặc thẻ, hoặc sửa đổi siêu dữ liệu dấu trang."

---

# Wallabag

## Overview

Use this skill to operate a Wallabag instance through its API with deterministic shell commands. Keep credentials in environment variables and never hardcode secrets.

## Runtime Requirements

- Required binaries: `bash`, `curl`
- Required for `tag add` and `tag remove`: `jq`

## Required Environment

Set these variables before running commands:

- `WALLABAG_BASE_URL`
- `WALLABAG_CLIENT_ID`
- `WALLABAG_CLIENT_SECRET`
- `WALLABAG_USERNAME`
- `WALLABAG_PASSWORD`

Example:

```bash
export WALLABAG_BASE_URL="https://wallabag.example.com"
export WALLABAG_CLIENT_ID="..."
export WALLABAG_CLIENT_SECRET="..."
export WALLABAG_USERNAME="..."
export WALLABAG_PASSWORD="..."
```

## Command Interface

Main command:

```bash
scripts/wallabag.sh <subcommand> [options]
```

Subcommands:

- `auth [--show-token]`
- `list [--search <text>] [--tag <name>] [--archive 0|1] [--starred 0|1] [--page <n>] [--per-page <n>]`
- `get --id <entry_id>`
- `create --url <url> [--title <title>] [--tags "tag1,tag2"]`
- `update --id <entry_id> [--title <title>] [--tags "tag1,tag2"] [--archive 0|1] [--starred 0|1]`
- `delete --id <entry_id>`
- `tag add --id <entry_id> --tags "tag1,tag2"`
- `tag remove --id <entry_id> --tag "tag"`

## Workflow

1. Run `auth` to verify OAuth credentials.
2. Use `create` to add bookmarks.
3. Use `list` and `get` to retrieve bookmarks.
4. Use `update` or `tag` commands to adjust metadata.
5. Use `delete` only when removal is required.

## Operational Rules

- Keep tokens in process memory only. Do not persist token state to disk.
- `auth` does not print access tokens unless `--show-token` is explicitly passed.
- Return JSON output unchanged where possible.
- Emit actionable error messages on stderr and non-zero exit codes.
- Prefer `tag add` and `tag remove` when only tag mutation is needed.

## Example Prompts

- "Use $wallabag to save https://example.com with tags ai,read-later"
- "Use $wallabag to list starred entries tagged tech"
- "Use $wallabag to remove tag inbox from entry 123"

## References

Read API specifics from `references/wallabag-api.md` when endpoint details are needed.
