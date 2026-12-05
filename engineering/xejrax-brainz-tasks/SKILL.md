---
name: tasks
description: 使用“todoist”CLI 管理 Todoist 任务。从命令行添加、列出和完成任务。
description_en: >-
  Use "todoist" CLI to manage Todoist tasks. Add, list, and complete tasks from the command line.
description_ar: >-
  استخدم "todoist" CLI لإدارة مهام Todoist. إضافة المهام وإدراجها وإكمالها من سطر الأوامر.
description_ms: >-
  Gunakan CLI "todoist" untuk mengurus tugas Todoist. Tambah, senaraikan dan selesaikan tugas daripada baris arahan.
description_vi: >-
  Sử dụng CLI "todoist" để quản lý tác vụ Todoist. Thêm, liệt kê và hoàn thành tác vụ từ dòng lệnh.
metadata:
  {
    "openclaw":
      {
        "emoji": "✅",
        "requires": { "bins": ["todoist"] },
        "install":
          [
            {
              "id": "pip",
              "kind": "pip",
              "package": "todoist-api-python",
              "bins": ["todoist"],
              "label": "Install Todoist API (pip)",
            },
          ],
      },
  }
---

# Tasks Skill

Wraps Todoist / Microsoft To-Do APIs to add, list, and complete tasks. Requires `TODOIST_API_TOKEN` or `MSGRAPH_TOKEN` env var.

## Listing Tasks

Show all pending tasks:

```bash
todoist list
```

## Adding Tasks

Create a new task with an optional due date:

```bash
todoist add "Review PR #42" --due "2026-02-05"
```

## Completing Tasks

Mark a task as done:

```bash
todoist complete <task_id>
```

## Install

```bash
pip install todoist-api-python
```
