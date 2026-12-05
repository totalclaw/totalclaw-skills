---
name: monday
description: 直接通过 Monday.com GraphQL API 读取和查询 Monday.com 版块、项目、工作区和用户。当您需要项目/任务数据、看板内容或团队信息时使用。直接调用 api.monday.com，无需第三方代理。
description_en: "Read and query Monday.com sections, projects, Workspace and users directly through Monday.com GraphQL API. Use when you need project/task data, Kanban board content, or team information. Call api.monday.com directly, no third-party proxy required."
description_ar: "اقرأ واستفسر عن أقسام موقع Monday.com ومشاريعه ومساحة العمل والمستخدمين مباشرة من خلال Monday.com GraphQL API. يُستخدم عندما تحتاج إلى بيانات المشروع/المهمة، أو محتوى لوحة كانبان، أو معلومات الفريق. اتصل بـ api.monday.com مباشرة، دون الحاجة إلى وكيل خارجي."
description_ms: "Baca dan query papan, projek, Ruang Kerja dan pengguna Monday.com terus melalui API GraphQL Monday.com. Gunakan apabila anda perlukan data projek/tugasan, kandungan papan atau maklumat pasukan. Panggil api.monday.com terus, tanpa proksi pihak ketiga."
description_vi: "Đọc và truy vấn trực tiếp bảng, dự án, Không gian làm việc và người dùng Monday.com qua Monday.com GraphQL API. Dùng khi bạn cần dữ liệu dự án/nhiệm vụ, nội dung bảng công việc hoặc thông tin nhóm. Gọi thẳng api.monday.com, không cần proxy bên thứ ba."
metadata:
  openclaw:
    requires:
      env:
        - MONDAY_API_TOKEN
      bins:
        - python3
    primaryEnv: MONDAY_API_TOKEN
    files:
      - "scripts/*"
---

# Monday.com

Read boards, items, and workspaces directly via `api.monday.com` (GraphQL).

## Setup (one-time)

1. In Monday.com, click your **profile picture** (top right)
2. Select **Developers** — this opens the Developer Center
3. Click **API token → Show**
4. Copy your personal token
5. Set the environment variable:
   ```
   MONDAY_API_TOKEN=your_token_here
   ```

## Commands

### Get your account info
```bash
python3 /mnt/skills/user/monday/scripts/monday.py me
```

### List all boards
```bash
python3 /mnt/skills/user/monday/scripts/monday.py list-boards
python3 /mnt/skills/user/monday/scripts/monday.py list-boards --limit 50
```

### Get board details (columns, groups)
```bash
python3 /mnt/skills/user/monday/scripts/monday.py get-board <board_id>
```

### List items on a board
```bash
python3 /mnt/skills/user/monday/scripts/monday.py list-items <board_id>
python3 /mnt/skills/user/monday/scripts/monday.py list-items <board_id> --limit 50
```

### List workspaces
```bash
python3 /mnt/skills/user/monday/scripts/monday.py list-workspaces
```

### List users
```bash
python3 /mnt/skills/user/monday/scripts/monday.py list-users
```

## Notes

- Free plan: 2 seats, unlimited boards. API access works on free.
- Board IDs are numeric — find them in the board URL or via `list-boards`.
- Monday uses GraphQL only (single endpoint). No REST API.
- API version pinned to `2024-04`.
