---
name: devrev
description: |
  与 DevRev 交互以创建/更新问题和票证，以及搜索/查询作品和零件。当要求创建 DevRev 问题或票证、更新现有工作项、搜索问题或票证、列出开放/已关闭的工作、按 ID 获取有关特定工作项的详细信息或执行任何 DevRev API 操作时使用。需要 DEVREV_TOKEN 环境变量。
description_en: "Interact with DevRev to create/update issues and tickets, and search/query works and parts. Use when asked to create DevRev issues or tickets, update existing work items, search issues or tickets, list open/closed works, get details about a specific work item by ID, or perform any DevRev API operation. Requires the DEVREV_TOKEN environment variable."
description_ar: "التفاعل مع DevRev لإنشاء/تحديث المشكلات والتذاكر، والبحث/الاستعلام عن الأعمال والأجزاء. يُستخدم عند طلب إنشاء مشكلة أو تذكرة DevRev، أو تحديث عنصر عمل موجود، أو البحث عن مشكلات أو تذاكر، أو سرد الأعمال المفتوحة/المغلقة، أو الحصول على تفاصيل عن عنصر عمل محدد بواسطة المعرّف، أو تنفيذ أي عملية API في DevRev. يتطلب متغير البيئة DEVREV_TOKEN."
description_ms: "Berinteraksi dengan DevRev untuk mencipta/mengemas kini isu dan tiket, serta mencari/pertanyaan kerja dan bahagian. Digunakan apabila diminta mencipta isu atau tiket DevRev, mengemas kini item kerja sedia ada, mencari isu atau tiket, menyenaraikan kerja terbuka/tertutup, mendapatkan butiran tentang item kerja tertentu mengikut ID atau melaksanakan sebarang operasi API DevRev. Memerlukan pemboleh ubah persekitaran DEVREV_TOKEN."
description_vi: "Tương tác với DevRev để tạo/cập nhật issue và ticket, cũng như tìm kiếm/truy vấn work và part. Dùng khi được yêu cầu tạo issue hoặc ticket DevRev, cập nhật mục công việc hiện có, tìm kiếm issue hoặc ticket, liệt kê công việc đang mở/đã đóng, lấy chi tiết về một mục công việc cụ thể theo ID hoặc thực hiện bất kỳ thao tác API DevRev nào. Cần biến môi trường DEVREV_TOKEN."

---

# DevRev Skill

Interact with DevRev via its REST API to manage issues, tickets, and parts.

## Setup

Requires a DevRev PAT token. Read from env var `DEVREV_TOKEN` or ask the user to provide it.

```bash
export DEVREV_TOKEN=<your-pat-token>
```

Base URL: `https://api.devrev.ai`
Auth header: `Authorization: <token>` (no "Bearer" prefix needed)

## Common Operations

### List Works (issues + tickets)
```bash
curl -s "https://api.devrev.ai/works.list" \
  -H "Authorization: $DEVREV_TOKEN" | python3 -m json.tool
```

Filter by type:
```bash
# Only issues
curl -s "https://api.devrev.ai/works.list?type[]=issue" \
  -H "Authorization: $DEVREV_TOKEN"

# Only tickets  
curl -s "https://api.devrev.ai/works.list?type[]=ticket" \
  -H "Authorization: $DEVREV_TOKEN"
```

### Get a Specific Work Item
```bash
# Get by DON ID
curl -s -X POST "https://api.devrev.ai/works.get" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{"id": "don:core:dvrv-us-1:devo/XXXX:issue/72"}'
```

### Create an Issue
```bash
curl -s -X POST "https://api.devrev.ai/works.create" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "issue",
    "title": "Issue title",
    "body": "Description here",
    "applies_to_part": "don:core:...:product/X",
    "owned_by": ["don:identity:...:devu/1"]
  }'
```

### Create a Ticket
```bash
curl -s -X POST "https://api.devrev.ai/works.create" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": "ticket",
    "title": "Ticket title",
    "body": "Description here",
    "applies_to_part": "don:core:...:product/X",
    "severity": "medium"
  }'
```

Severity options: `blocker`, `high`, `medium`, `low`

### Update a Work Item
```bash
curl -s -X POST "https://api.devrev.ai/works.update" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "id": "don:core:...:issue/72",
    "title": "Updated title",
    "body": "Updated description"
  }'
```

### Search Works
```bash
curl -s -X POST "https://api.devrev.ai/works.list" \
  -H "Authorization: $DEVREV_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "type": ["issue"],
    "stage": {"name": ["triage", "in_development"]}
  }'
```

### List Parts (products, features, enhancements)
```bash
curl -s "https://api.devrev.ai/parts.list" \
  -H "Authorization: $DEVREV_TOKEN"
```

## Key Data Structures

See `references/api.md` for full field details and DON ID format.

## Tips

- **DON IDs** are the full `don:core:...` identifiers used for all references
- **display_id** (e.g. `ISS-72`, `TKT-29`) is human-readable but use the DON ID for API calls
- To get parts (products) for creating works, call `parts.list` first
- Priority for issues: `p0` (critical) → `p1` → `p2` → `p3`
- Stage names for issues: `triage`, `in_development`, `completed`
- Stage names for tickets: `queued`, `work_in_progress`, `resolved`
