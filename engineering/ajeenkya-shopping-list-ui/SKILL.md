---
name: shopping-list-ui
version: 1.0.0
description: |
  购物清单技能的 Web UI。向第二大脑添加/购物页面
  具有完整的 CRUD — 查看、添加、编辑、核对和删除项目。需要
  要安装的购物清单技能（共享相同的数据文件）。
description_en: "Web UI for the shopping list skill. Add/shopping page to the Second Brain with full CRUD — view, add, edit, check off, and delete items. Requires the shopping list skill to be installed (shares the same data file)."
description_ar: "واجهة الويب لمهارة قائمة التسوق. صفحة إضافة/تسوق إلى العقل الثاني مع CRUD كامل — عرض وإضافة وتحرير وتحديد وحذف العناصر. تتطلب تثبيت مهارة قائمة التسوق (تشترك في ملف البيانات نفسه)."
description_ms: "Senarai beli-belah Kemahiran UI Web. Halaman tambah/beli-belah pada Otak kedua mempunyai CRUD penuh — lihat, tambah, edit, semak dan padam item. Perlu Senarai beli-belah Kemahiran yang dipasang (berkongsi fail data yang sama)."
description_vi: "Giao diện Web của danh sách mua sắm Kỹ năng. Trang thêm/mua sắm cho mục thứ hai Bộ não có đầy đủ CRUD — xem, thêm, sửa, kiểm tra và xóa mục. Cần cài đặt danh sách mua sắm Kỹ năng (dùng chung tệp dữ liệu)."

---

# Shopping List UI

Web interface for managing the shopping list. Adds a `/shopping` page to the
Second Brain portal with categorized list view and inline editing.

## Prerequisites

- Second Brain portal running (Next.js)
- `shopping-list` skill installed (`clawhub install shopping-list`)

## Files

This skill adds the following files to the Second Brain app:

| File | Purpose |
|------|---------|
| `second-brain/src/lib/shopping.ts` | Data layer — reads/writes shopping-list skill JSON files |
| `second-brain/src/app/api/shopping/route.ts` | GET list + POST add item |
| `second-brain/src/app/api/shopping/[id]/route.ts` | PUT edit, DELETE remove, PATCH check-off |
| `second-brain/src/app/shopping/page.tsx` | Shopping list page with CRUD UI |

Also modifies:
- `second-brain/src/components/Sidebar.tsx` — adds Shopping nav entry
- `second-brain/src/components/SFIcon.tsx` — adds cart.fill icon

## Data

Reads and writes `skills/shopping-list/data/active.json` — the same file used
by the conversational shopping-list CLI skill. Changes made in the web UI are
immediately visible in chat, and vice versa.

User identity for `addedBy` is read from `skills/shopping-list/data/config.json`.
If not set, defaults to "web".
