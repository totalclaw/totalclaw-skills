---
name: things-mac
description: Manage Things 3 via the `things` CLI on macOS (add/update projects+todos via URL scheme; read/search/list from the local Things database). Use when a user asks Clawdbot to add a task to Things, list inbox/today/upcoming, search tasks, or inspect projects/areas/tags.
description_zh: "在 macOS 上通过 `things` CLI 管理 Things 3（通过 URL scheme 添加/更新项目与待办；从本地 Things 数据库读取/搜索/列出）。当用户要求 Clawdbot 向 Things 添加任务、列出收件箱/今天/即将到来、搜索任务，或查看项目/领域/标签时使用。"
description_ar: "إدارة Things 3 عبر واجهة `things` الطرفية على macOS (إضافة/تحديث المشاريع والمهام عبر مخطط URL؛ القراءة والبحث والسرد من قاعدة بيانات Things المحلية). استخدمها عندما يطلب المستخدم من Clawdbot إضافة مهمة إلى Things، أو سرد صندوق الوارد/اليوم/القادم، أو البحث عن مهام، أو فحص المشاريع/المناطق/الوسوم."
description_ms: "Urus Things 3 melalui CLI `things` pada macOS (tambah/kemas kini projek+todo melalui skema URL; baca/cari/senaraikan daripada pangkalan data Things setempat). Guna apabila pengguna meminta Clawdbot menambah tugasan ke Things, menyenaraikan peti masuk/hari ini/akan datang, mencari tugasan, atau memeriksa projek/kawasan/tag."
description_vi: "Quản lý Things 3 qua CLI `things` trên macOS (thêm/cập nhật dự án và việc cần làm qua URL scheme; đọc/tìm kiếm/liệt kê từ cơ sở dữ liệu Things cục bộ). Dùng khi người dùng yêu cầu Clawdbot thêm tác vụ vào Things, liệt kê hộp thư đến/hôm nay/sắp tới, tìm kiếm tác vụ hoặc xem dự án/khu vực/thẻ."
homepage: https://github.com/ossianhempel/things3-cli
metadata: {"clawdbot":{"emoji":"✅","os":["darwin"],"requires":{"bins":["things"]},"install":[{"id":"go","kind":"go","module":"github.com/ossianhempel/things3-cli/cmd/things@latest","bins":["things"],"label":"Install things3-cli (go)"}]}}
---

# Things 3 CLI

Use `things` to read your local Things database (inbox/today/search/projects/areas/tags) and to add/update todos via the Things URL scheme.

Setup
- Install (recommended, Apple Silicon): `GOBIN=/opt/homebrew/bin go install github.com/ossianhempel/things3-cli/cmd/things@latest`
- If DB reads fail: grant **Full Disk Access** to the calling app (Terminal for manual runs; `Clawdbot.app` for gateway runs).
- Optional: set `THINGSDB` (or pass `--db`) to point at your `ThingsData-*` folder.
- Optional: set `THINGS_AUTH_TOKEN` to avoid passing `--auth-token` for update ops.

Read-only (DB)
- `things inbox --limit 50`
- `things today`
- `things upcoming`
- `things search "query"`
- `things projects` / `things areas` / `things tags`

Write (URL scheme)
- Prefer safe preview: `things --dry-run add "Title"`
- Add: `things add "Title" --notes "..." --when today --deadline 2026-01-02`
- Bring Things to front: `things --foreground add "Title"`

Examples: add a todo
- Basic: `things add "Buy milk"`
- With notes: `things add "Buy milk" --notes "2% + bananas"`
- Into a project/area: `things add "Book flights" --list "Travel"`
- Into a project heading: `things add "Pack charger" --list "Travel" --heading "Before"`
- With tags: `things add "Call dentist" --tags "health,phone"`
- Checklist: `things add "Trip prep" --checklist-item "Passport" --checklist-item "Tickets"`
- From STDIN (multi-line => title + notes):
  - `cat <<'EOF' | things add -`
  - `Title line`
  - `Notes line 1`
  - `Notes line 2`
  - `EOF`

Examples: modify a todo (needs auth token)
- First: get the ID (UUID column): `things search "milk" --limit 5`
- Auth: set `THINGS_AUTH_TOKEN` or pass `--auth-token <TOKEN>`
- Title: `things update --id <UUID> --auth-token <TOKEN> "New title"`
- Notes replace: `things update --id <UUID> --auth-token <TOKEN> --notes "New notes"`
- Notes append/prepend: `things update --id <UUID> --auth-token <TOKEN> --append-notes "..."` / `--prepend-notes "..."`
- Move lists: `things update --id <UUID> --auth-token <TOKEN> --list "Travel" --heading "Before"`
- Tags replace/add: `things update --id <UUID> --auth-token <TOKEN> --tags "a,b"` / `things update --id <UUID> --auth-token <TOKEN> --add-tags "a,b"`
- Complete/cancel (soft-delete-ish): `things update --id <UUID> --auth-token <TOKEN> --completed` / `--canceled`
- Safe preview: `things --dry-run update --id <UUID> --auth-token <TOKEN> --completed`

Delete a todo?
- Not supported by `things3-cli` right now (no “delete/move-to-trash” write command; `things trash` is read-only listing).
- Options: use Things UI to delete/trash, or mark as `--completed` / `--canceled` via `things update`.

Notes
- macOS-only.
- `--dry-run` prints the URL and does not open Things.
