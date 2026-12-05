---
name: meegle-api
description: |
  Meegle Open API 技能（索引）。阅读您需要的特定技能。顺序：凭证、用户、空间、工作项、设置、注释、视图和测量。
  当所需的凭据（例如 user_key、project_key）丢失时，提醒用户需要哪些凭据以及在哪里获取它们（请参阅 meegle-api-credentials）；不只是报告错误。
description_en: "Meegle Open API skill (index). Read the specific skill you need. Order: credentials, users, spaces, work items, settings, comments, views, and measurements. When required credentials (e.g., user_key, project_key) are missing, remind the user which credentials are needed and where to get them (see meegle-api-credentials); don't just report an error."
description_ar: "مهارة Meegle Open API (الفهرس). اقرأ المهارة المحددة التي تحتاجها. الترتيب: بيانات الاعتماد، المستخدم، المساحة، عناصر العمل، الإعدادات، التعليقات، العروض والقياس. عندما تكون بيانات الاعتماد المطلوبة (مثل user_key وproject_key) مفقودة، ذكّر المستخدم ببيانات الاعتماد المطلوبة وأين يحصل عليها (راجع meegle-api-credentials)؛ لا تكتفِ بالإبلاغ عن خطأ."
description_ms: "Meegle Open API Kemahiran (indeks). Baca Kemahiran tertentu yang anda perlukan. Urutan: kelayakan, pengguna, ruang, item kerja, Tetapan, komen, paparan dan ukuran. Apabila kelayakan yang diperlukan (contohnya user_key, project_key) tiada, ingatkan pengguna kelayakan apa yang diperlukan dan di mana untuk mendapatkannya (rujuk meegle-api-credentials); jangan hanya laporkan ralat."
description_vi: "Meegle Open API Kỹ năng (chỉ mục). Đọc Kỹ năng cụ thể mà bạn cần. Thứ tự: thông tin xác thực, người dùng, không gian, hạng mục công việc, Cài đặt, chú thích, chế độ xem và đo lường. Khi thiếu thông tin xác thực cần thiết (ví dụ user_key, project_key), hãy nhắc người dùng cần những thông tin nào và lấy chúng ở đâu (xem meegle-api-credentials); đừng chỉ báo lỗi."
metadata:
  openclaw: {}
---

# Meegle API (index)

Meegle OpenAPI is split into the following skills. Read **meegle-api-credentials** first for domain, token, context, and request headers; then read the skill that matches your task.

| Order | Sub-skill (path) | When to read |
|-------|------------------|--------------|
| 1 | **meegle-api-credentials/SKILL.md** | Domain, token, context (project_key, user_key), request headers. Read this before any other Meegle API call. |
| 2 | **meegle-api-users/SKILL.md** | User-related OpenAPIs (e.g. user groups, members). |
| 3 | **meegle-api-space/SKILL.md** | Space (project) operations. |
| 4 | **meegle-api-work-items/SKILL.md** | Create, get, update work items (tasks, stories, bugs). |
| 5 | **meegle-api-setting/SKILL.md** | Settings, work item types, fields, process configuration. |
| 6 | **meegle-api-comments/SKILL.md** | Comments on work items or other entities. |
| 7 | **meegle-api-views-measurement/SKILL.md** | Views, kanban, Gantt, charts, measurement. |

Each sub-skill lives under `meegle-api-skill/` (e.g. `meegle-api-users/SKILL.md`). Use the `Read` tool on the relevant path when you need that API area.

---

## 中文说明

# Meegle API（索引）

Meegle OpenAPI 拆分为以下技能。请先阅读 **meegle-api-credentials**，了解域名、令牌、上下文和请求头；然后阅读与你的任务匹配的技能。

| 顺序 | 子技能（路径） | 何时阅读 |
|-------|------------------|--------------|
| 1 | **meegle-api-credentials/SKILL.md** | 域名、令牌、上下文（project_key、user_key）、请求头。在进行任何其他 Meegle API 调用之前阅读此项。 |
| 2 | **meegle-api-users/SKILL.md** | 与用户相关的 OpenAPI（例如用户组、成员）。 |
| 3 | **meegle-api-space/SKILL.md** | 空间（项目）操作。 |
| 4 | **meegle-api-work-items/SKILL.md** | 创建、获取、更新工作项（任务、故事、缺陷）。 |
| 5 | **meegle-api-setting/SKILL.md** | 设置、工作项类型、字段、流程配置。 |
| 6 | **meegle-api-comments/SKILL.md** | 工作项或其他实体上的评论。 |
| 7 | **meegle-api-views-measurement/SKILL.md** | 视图、看板、甘特图、图表、度量。 |

每个子技能都位于 `meegle-api-skill/` 下（例如 `meegle-api-users/SKILL.md`）。当你需要某个 API 领域时，请对相关路径使用 `Read` 工具。
