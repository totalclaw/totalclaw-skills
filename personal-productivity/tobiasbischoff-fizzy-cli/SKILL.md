---
name: fizzy-cli
description: 使用 fizzy-cli 工具从命令行验证和管理 Fizzy 看板、卡片、评论、标签、列、用户和通知。当您需要列出、创建、更新或删除 Fizzy 资源或编写 Fizzy 工作流程脚本时，请应用此技能。
description_en: "Verify and manage Fizzy boards, cards, comments, tags, columns, users and notifications from the command line using the fizzy-cli tool. Apply this when you need to list, create, update, or delete Fizzy resources or script Fizzy Workflow processes."
description_ar: "يمكنك التحقق من اللوحات والبطاقات والتعليقات والعلامات والأعمدة والمستخدمين والإشعارات وإدارتها من سطر الأوامر باستخدام أداة fizzy-cli. قم بتطبيق ذلك عندما تحتاج إلى سرد الموارد Fizzy أو إنشائها أو تحديثها أو حذفها أو عمليات البرنامج النصي Fizzy سير العمل."
description_ms: "Sahkan dan urus papan, kad, komen, tag, lajur, pengguna dan pemberitahuan Fizzy dari baris arahan menggunakan alat fizzy-cli. Gunakan ini apabila anda perlu menyenaraikan, mencipta, mengemas kini atau memadam sumber Fizzy atau menulis skrip aliran Fizzy Aliran Kerja."
description_vi: "Sử dụng công cụ fizzy-cli để xác thực và quản lý bảng, thẻ, bình luận, thẻ tag, cột, người dùng và thông báo của Fizzy từ dòng lệnh. Áp dụng quy trình này khi bạn cần liệt kê, tạo, cập nhật hoặc xóa tài nguyên Fizzy hoặc viết script quy trình Fizzy Quy trình."
metadata:
  author: tobiasbischoff
  version: "1.0"
---

# Fizzy CLI Skill

Use this skill to operate the Fizzy kanban board via the `fizzy-cli` command. It covers authentication, configuration, and common CRUD workflows.

## Quick Start

1) Authenticate
- Token:
  - `fizzy-cli auth login --token $FIZZY_TOKEN`
- Magic link:
  - `fizzy-cli auth login --email user@example.com`
  - If non-interactive, pass `--code ABC123`.

2) Set defaults
- Account only: `fizzy-cli account set 897362094`
- Persist base URL + account: `fizzy-cli config set --base-url https://app.fizzy.do --account 897362094`

3) Verify access
- `fizzy-cli auth status`
- `fizzy-cli account list`

## Common Tasks

### Boards
- List: `fizzy-cli board list`
- Create: `fizzy-cli board create --name "Roadmap"`
- Update: `fizzy-cli board update <board-id> --name "New name"`
- Delete: `fizzy-cli board delete <board-id>`

### Cards
- List cards on a board:
  - `fizzy-cli card list --board-id <board-id>`
- Create card:
  - `fizzy-cli card create --board-id <board-id> --title "Add dark mode" --description "Switch theme"`
- Upload image:
  - `fizzy-cli card create --board-id <board-id> --title "Add hero" --image ./hero.png`
- Update card:
  - `fizzy-cli card update <card-number> --title "Updated" --tag-id <tag-id>`
- Move to Not Now:
  - `fizzy-cli card not-now <card-number>`
- Close / reopen:
  - `fizzy-cli card close <card-number>`
  - `fizzy-cli card reopen <card-number>`
- Triage / untriage:
  - `fizzy-cli card triage <card-number> --column-id <column-id>`
  - `fizzy-cli card untriage <card-number>`

### Comments
- List comments:
  - `fizzy-cli comment list <card-number>`
- Create comment:
  - `fizzy-cli comment create <card-number> --body "Looks good"`

### Tags, Columns, Users, Notifications
- Tags: `fizzy-cli tag list`
- Columns: `fizzy-cli column list --board-id <board-id>`
- Users: `fizzy-cli user list`
- Notifications: `fizzy-cli notification list --unread`

## Output Modes
- Default: human-readable tables.
- Machine output:
  - `--json` for raw API JSON.
  - `--plain` for stable line-based output.

## Config & Auth Notes
- Config file: `~/.config/fizzy/config.json`.
- Env vars: `FIZZY_BASE_URL`, `FIZZY_TOKEN`, `FIZZY_ACCOUNT`, `FIZZY_CONFIG`.
- Precedence: flags > env > config file > defaults.

## Troubleshooting
- If requests fail with auth errors, run `fizzy-cli auth status` and re-login.
- If account is missing, set it via `fizzy-cli account set <slug>` or `fizzy-cli config set --account <slug>`.
- Use `fizzy-cli --help` or `fizzy-cli help <command>` for full usage.
