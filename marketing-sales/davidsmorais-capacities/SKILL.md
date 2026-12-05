---
name: capacities
description: 管理容量注释、每日条目和网络链接。
description_en: "Manage capacity notes, daily entries and web links."
description_ar: "إدارة ملاحظات القدرات والإدخالات اليومية وروابط الويب."
description_ms: "Mengurus anotasi kapasiti, entri harian dan pautan rangkaian."
description_vi: "Quản lý chú thích dung lượng, mục hàng ngày và liên kết mạng."
metadata:
  {
    "openclaw":
      {
        "emoji": "🧠",
        "requires": { "env": ["CAPACITIES_API_TOKEN"] },
        "primaryEnv": "CAPACITIES_API_TOKEN",
      },
  }
---

# Capacities Skill

Use this skill to interact with your Capacities "Second Brain".

## Requirements
- `CAPACITIES_API_TOKEN`: Obtain from Settings > Capacities API in the desktop app.
- `CAPACITIES_SPACE_ID`: (Optional) If not provided, the first available space will be used.

## Usage

### Daily Notes
To add a thought, task, or note to today's daily note:
`curl -X POST https://api.capacities.io/save-to-daily-note -H "Authorization: Bearer $CAPACITIES_API_TOKEN" -H "Content-Type: application/json" -d '{"spaceId": "$CAPACITIES_SPACE_ID", "mdText": "Your note here"}'`

### Web Links
To save a URL to your space:
`curl -X POST https://api.capacities.io/save-weblink -H "Authorization: Bearer $CAPACITIES_API_TOKEN" -H "Content-Type: application/json" -d '{"spaceId": "$CAPACITIES_SPACE_ID", "url": "https://example.com"}'`

### Search / Lookup
To find an object's ID:
`curl -X POST https://api.capacities.io/lookup -H "Authorization: Bearer $CAPACITIES_API_TOKEN" -H "Content-Type: application/json" -d '{"spaceId": "$CAPACITIES_SPACE_ID", "searchTerm": "My Note"}'`

### Space Info
To get all object types and structures:
`curl -X GET "https://api.capacities.io/space-info?spaceid=$CAPACITIES_SPACE_ID" -H "Authorization: Bearer $CAPACITIES_API_TOKEN"`

---

## 中文说明

# Capacities Skill

使用此技能与你的 Capacities "第二大脑"（Second Brain）进行交互。

## 要求
- `CAPACITIES_API_TOKEN`：在桌面应用中通过 Settings > Capacities API 获取。
- `CAPACITIES_SPACE_ID`：（可选）如果未提供，将使用第一个可用的空间。

## 用法

### 每日笔记（Daily Notes）
要将一个想法、任务或笔记添加到今天的每日笔记中：
`curl -X POST https://api.capacities.io/save-to-daily-note -H "Authorization: Bearer $CAPACITIES_API_TOKEN" -H "Content-Type: application/json" -d '{"spaceId": "$CAPACITIES_SPACE_ID", "mdText": "Your note here"}'`

### 网络链接（Web Links）
要将一个 URL 保存到你的空间：
`curl -X POST https://api.capacities.io/save-weblink -H "Authorization: Bearer $CAPACITIES_API_TOKEN" -H "Content-Type: application/json" -d '{"spaceId": "$CAPACITIES_SPACE_ID", "url": "https://example.com"}'`

### 搜索 / 查找（Search / Lookup）
要查找某个对象的 ID：
`curl -X POST https://api.capacities.io/lookup -H "Authorization: Bearer $CAPACITIES_API_TOKEN" -H "Content-Type: application/json" -d '{"spaceId": "$CAPACITIES_SPACE_ID", "searchTerm": "My Note"}'`

### 空间信息（Space Info）
要获取所有对象类型和结构：
`curl -X GET "https://api.capacities.io/space-info?spaceid=$CAPACITIES_SPACE_ID" -H "Authorization: Bearer $CAPACITIES_API_TOKEN"`
