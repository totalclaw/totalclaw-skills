---
name: google-tag-manager
description: |
  通过 GTM API v2 管理 Google 跟踪代码管理器容器、标签、触发器、变量和版本。
  当用户想要列出、创建、更新、删除或检查 GTM 标签、触发器、变量、
  内置变量、工作区或版本。也可用于发布容器版本、审核
  GTM 设置、创建转化标签、设置跨域跟踪或管理数据层事件。
  涵盖：“GTM”、“标签管理器”、“容器标签”、“转化标签”、“触发器”、“GTM 变量”、
  “发布 GTM”、“GTM 工作区”、“dataLayer”、“Google Ads 代码”、“GA4 代码”、“跨域跟踪”。
description_en: >-
  Manage Google Tag Manager containers, tags, triggers, variables and versions via GTM API v2. Use when users want to list, create, update, delete or inspect GTM tags, triggers, variables, built-in variables, workspaces or versions. Also for publishing container versions, auditing GTM setup, creating conversion tags, setting up cross-domain tracking or managing data layer events. Covers: "GTM", "Tag Manager", "container tags", "conversion tags", "triggers", "GTM variables", "publish GTM", "GTM workspace", "dataLayer", "Google Ads tag", "GA4 tag", "cross-domain tracking".
description_ar: >-
  إدارة حاويات Google Tag Manager والوسوم والمحفزات والمتغيرات والإصدارات عبر GTM API v2. استخدمها عندما يريد المستخدم إدراج أو إنشاء أو تحديث أو حذف أو فحص وسوم GTM أو المحفزات أو المتغيرات أو المتغيرات المدمجة أو مساحات العمل أو الإصدارات. تُستخدم أيضًا لنشر إصدارات الحاويات، أو تدقيق إعدادات GTM، أو إنشاء وسوم التحويل، أو إعداد التتبع عبر النطاقات، أو إدارة أحداث طبقة البيانات. تغطي: "GTM"، "مدير الوسوم"، "وسوم الحاوية"، "وسوم التحويل"، "المحفزات"، "متغيرات GTM"، "نشر GTM"، "مساحة عمل GTM"، "dataLayer"، "كود Google Ads"، "كود GA4"، "التتبع عبر النطاقات".
description_ms: >-
  Urus kontena, tag, pencetus, pemboleh ubah dan versi Google Tag Manager melalui GTM API v2. Gunakan apabila pengguna ingin menyenaraikan, mencipta, mengemas kini, memadam atau memeriksa tag GTM, pencetus, pemboleh ubah, pemboleh ubah terbina dalam, Ruang Kerja atau versi. Juga boleh digunakan untuk menerbitkan versi kontena, menyemak Tetapan GTM, mencipta tag penukaran, Tetapan penjejakan merentas domain atau mengurus peristiwa lapisan data. Merangkumi: "GTM", "Pengurus Tag", "Tag kontena", "Tag penukaran", "Pencetus", "Pemboleh ubah GTM", "Terbitkan GTM", "Ruang Kerja GTM", "dataLayer", "Kod Google Ads", "Kod GA4", "Penjejakan merentas domain".
description_vi: >-
  Quản lý vùng chứa, thẻ, trình kích hoạt, biến và phiên bản Google Tag Manager qua GTM API v2. Dùng khi người dùng muốn liệt kê, tạo, cập nhật, xóa hoặc kiểm tra thẻ GTM, trình kích hoạt, biến, biến tích hợp, Không gian làm việc hoặc phiên bản. Cũng dùng để xuất bản phiên bản vùng chứa, kiểm tra GTM Cài đặt, tạo thẻ chuyển đổi, Cài đặt theo dõi chéo miền hoặc quản lý sự kiện lớp dữ liệu. Bao gồm: "GTM", "Tag Manager", "thẻ vùng chứa", "thẻ chuyển đổi", "trình kích hoạt", "biến GTM", "xuất bản GTM", "GTM Không gian làm việc", "dataLayer", "mã Google Ads", "mã GA4", "theo dõi chéo miền".
metadata:
  env:
    - GTM_ACCOUNT_ID: GTM account ID (numeric). Find at tagmanager.google.com.
    - GTM_CONTAINER_ID: GTM container ID (numeric).
    - GOOGLE_APPLICATION_CREDENTIALS: Path to service account JSON key file with Tag Manager API access.
---

# Google Tag Manager Skill

Interact with the GTM API v2 to manage containers, workspaces, tags, triggers, variables, and versions.

## Authentication

The GTM API uses OAuth2 via a Google Cloud service account.

### Setup
1. Enable **Tag Manager API** in Google Cloud Console
2. Create a service account with key (JSON)
3. Grant the service account access in GTM (Admin → User Management → add service account email)
4. Set env vars:
   - `GOOGLE_APPLICATION_CREDENTIALS=/path/to/service-account.json`
   - `GTM_ACCOUNT_ID=123456`
   - `GTM_CONTAINER_ID=789012`

## Script

All operations use `scripts/gtm.sh`. Run without args to see usage:

```bash
scripts/gtm.sh <command> [args...]
```

### Commands

| Command | Description |
|---------|-------------|
| `accounts` | List all GTM accounts |
| `containers [accountId]` | List containers in account |
| `workspaces` | List workspaces in container |
| `tags [workspaceId]` | List tags in workspace (default: latest) |
| `tag <tagId> [workspaceId]` | Get a specific tag |
| `create-tag <jsonFile> [workspaceId]` | Create a tag from JSON |
| `update-tag <tagId> <jsonFile> [workspaceId]` | Update a tag |
| `delete-tag <tagId> [workspaceId]` | Delete a tag |
| `triggers [workspaceId]` | List triggers |
| `trigger <triggerId> [workspaceId]` | Get a specific trigger |
| `create-trigger <jsonFile> [workspaceId]` | Create a trigger from JSON |
| `update-trigger <triggerId> <jsonFile> [workspaceId]` | Update a trigger |
| `delete-trigger <triggerId> [workspaceId]` | Delete a trigger |
| `variables [workspaceId]` | List variables |
| `variable <variableId> [workspaceId]` | Get a specific variable |
| `create-variable <jsonFile> [workspaceId]` | Create a variable from JSON |
| `update-variable <variableId> <jsonFile> [workspaceId]` | Update a variable |
| `delete-variable <variableId> [workspaceId]` | Delete a variable |
| `built-in-vars [workspaceId]` | List enabled built-in variables |
| `enable-built-in <type,...> [workspaceId]` | Enable built-in variable(s) |
| `versions` | List container version headers |
| `version <versionId>` | Get a specific version |
| `version-live` | Get the live (published) version |
| `create-version [workspaceId] [name] [notes]` | Create version from workspace |
| `publish <versionId>` | Publish a container version |

### Workspace Resolution

Most commands accept an optional `workspaceId`. If omitted, the script auto-resolves to the **Default Workspace** (the first workspace returned by the API — typically "Default Workspace").

## Common Recipes

### Create a Google Ads Conversion Tag

See `references/recipes.md` for JSON templates for:
- Google Ads Conversion Tracking tag
- GA4 Event tag
- Custom Event trigger (dataLayer)
- Cross-domain tracking linker

### Workflow: Add Tag → Create Version → Publish

```bash
# 1. Create trigger
scripts/gtm.sh create-trigger trigger.json

# 2. Create tag referencing the trigger
scripts/gtm.sh create-tag tag.json

# 3. Create version from workspace
scripts/gtm.sh create-version "" "v1.2 - Added conversion tag"

# 4. Publish
scripts/gtm.sh publish <versionId>
```

## API Reference

For full resource schemas and trigger types, see `references/api-reference.md`.
