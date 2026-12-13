---
name: "makkzone-task-todo"
description: "A task management agent skill that provides persistent task storage and management using SQLite database. This skill enables AI agents to create, read, update, delete, and query tasks with status tracking and priority management."
description_zh: "一个任务管理代理技能，使用 SQLite 数据库提供持久化任务存储和管理。此技能使 AI 代理能够创建、读取、更新、删除和查询任务，并支持状态跟踪和优先级管理。"
description_ar: "مهارة وكيل لإدارة المهام توفر تخزينًا وإدارة دائمين للمهام باستخدام قاعدة بيانات SQLite. تتيح هذه المهارة لوكلاء الذكاء الاصطناعي إنشاء المهام وقراءتها وتحديثها وحذفها والاستعلام عنها مع تتبع الحالة وإدارة الأولويات."
description_ms: "Kemahiran ejen pengurusan tugas yang menyediakan penyimpanan dan pengurusan tugas berterusan menggunakan pangkalan data SQLite. Kemahiran ini membolehkan ejen AI mencipta, membaca, mengemas kini, memadam dan membuat pertanyaan tugas dengan penjejakan status dan pengurusan keutamaan."
description_vi: "Kỹ năng tác nhân quản lý nhiệm vụ cung cấp lưu trữ và quản lý nhiệm vụ bền vững bằng cơ sở dữ liệu SQLite. Kỹ năng này cho phép tác nhân AI tạo, đọc, cập nhật, xóa và truy vấn nhiệm vụ với theo dõi trạng thái và quản lý mức ưu tiên."
---

# Task-Todo Agent Skill

## Overview

A task management agent skill that provides persistent task storage and management using SQLite database. This skill enables AI agents to create, read, update, delete, and query tasks with status tracking and priority management.

## Capabilities

- **Task Creation**: Add new tasks with title, description, status, and priority
- **Task Retrieval**: Get single tasks or list all tasks
- **Task Filtering**: Filter tasks by status or priority
- **Task Updates**: Modify any task field (title, description, status, priority)
- **Task Deletion**: Remove tasks from the database
- **Persistent Storage**: All tasks stored in SQLite database with automatic timestamps

## Usage

### Command Line Interface

```bash
# Add task
python task_skill.py add "Task title" "Description" --status pending --priority high

# List all tasks
python task_skill.py list

# Filter by status
python task_skill.py list --status in_progress

# Filter by priority
python task_skill.py list --priority urgent

# Get task details
python task_skill.py get 1

# Update task
python task_skill.py update 1 --status completed --priority low

# Delete task
python task_skill.py delete 1
```

## Data Model

### Task Fields

| Field | Type | Description | Required | Default |
|-------|------|-------------|----------|---------|
| id | INTEGER | Auto-generated task ID | Auto | - |
| title | TEXT | Task title | Yes | - |
| description | TEXT | Task description | No | "" |
| status | TEXT | Task status | Yes | "pending" |
| priority | TEXT | Task priority | Yes | "medium" |
| created_at | TIMESTAMP | Creation timestamp | Auto | Current time |
| updated_at | TIMESTAMP | Last update timestamp | Auto | Current time |

### Status Values

- `pending` - Task is pending and not started
- `in_progress` - Task is currently being worked on
- `completed` - Task is finished
- `blocked` - Task is blocked and cannot proceed

### Priority Values

- `low` - Low priority task
- `medium` - Medium priority task (default)
- `high` - High priority task
- `urgent` - Urgent task requiring immediate attention

## Response Format

All agent methods return a dictionary with a `success` field:

### Successful Add
```python
{
    "success": True,
    "task_id": 1,
    "message": "Task created with ID: 1"
}
```

### Successful List
```python
{
    "success": True,
    "tasks": [
        {
            "id": 1,
            "title": "Task title",
            "description": "Task description",
            "status": "pending",
            "priority": "medium",
            "created_at": "2026-02-11T10:30:00",
            "updated_at": "2026-02-11T10:30:00"
        }
    ],
    "count": 1
}
```

### Successful Get
```python
{
    "success": True,
    "task": {
        "id": 1,
        "title": "Task title",
        "description": "Task description",
        "status": "pending",
        "priority": "medium",
        "created_at": "2026-02-11T10:30:00",
        "updated_at": "2026-02-11T10:30:00"
    }
}
```

### Failed Operation
```python
{
    "success": False,
    "message": "Task 1 not found"
}
```

## Database

- **Database File**: `tasks.db` (created automatically in current directory)
- **Database Type**: SQLite3
- **Schema Constraints**: Status and priority values are validated at database level
- **Timestamps**: Automatically managed by the database

## Dependencies

None - uses Python's built-in `sqlite3` module.

## Use Cases

1. **Task Tracking**: Track personal or project tasks with status and priority
2. **TODO Management**: Maintain a persistent TODO list
3. **Workflow Automation**: Integrate task management into automated workflows
4. **Project Management**: Simple project task tracking
5. **Agent Memory**: Provide AI agents with persistent task storage

## Notes

- The database connection is persistent across operations
- Always call `agent.close()` when finished to properly close the database
- Use context manager pattern for automatic cleanup:
  ```python
  with TaskAgent() as agent:
      agent.add_task("Task", "Description")
  ```
- Task IDs are auto-incrementing integers starting from 1
- All timestamps are in ISO 8601 format

---

## 中文说明

# Task-Todo 代理技能

## 概述

一个任务管理代理技能，使用 SQLite 数据库提供持久化的任务存储与管理。该技能使 AI 代理能够创建、读取、更新、删除和查询任务，并支持状态跟踪和优先级管理。

## 能力

- **任务创建**：添加带有标题、描述、状态和优先级的新任务
- **任务检索**：获取单个任务或列出所有任务
- **任务过滤**：按状态或优先级过滤任务
- **任务更新**：修改任务的任意字段（标题、描述、状态、优先级）
- **任务删除**：从数据库中移除任务
- **持久化存储**：所有任务存储在 SQLite 数据库中，并自动记录时间戳

## 用法

### 命令行界面

```bash
# Add task
python task_skill.py add "Task title" "Description" --status pending --priority high

# List all tasks
python task_skill.py list

# Filter by status
python task_skill.py list --status in_progress

# Filter by priority
python task_skill.py list --priority urgent

# Get task details
python task_skill.py get 1

# Update task
python task_skill.py update 1 --status completed --priority low

# Delete task
python task_skill.py delete 1
```

## 数据模型

### 任务字段

| 字段 | 类型 | 说明 | 必填 | 默认值 |
|-------|------|-------------|----------|---------|
| id | INTEGER | 自动生成的任务 ID | 自动 | - |
| title | TEXT | 任务标题 | 是 | - |
| description | TEXT | 任务描述 | 否 | "" |
| status | TEXT | 任务状态 | 是 | "pending" |
| priority | TEXT | 任务优先级 | 是 | "medium" |
| created_at | TIMESTAMP | 创建时间戳 | 自动 | 当前时间 |
| updated_at | TIMESTAMP | 最后更新时间戳 | 自动 | 当前时间 |

### 状态值

- `pending` - 任务待处理且尚未开始
- `in_progress` - 任务正在进行中
- `completed` - 任务已完成
- `blocked` - 任务被阻塞，无法推进

### 优先级值

- `low` - 低优先级任务
- `medium` - 中优先级任务（默认）
- `high` - 高优先级任务
- `urgent` - 需立即处理的紧急任务

## 响应格式

所有代理方法都返回一个带有 `success` 字段的字典：

### 添加成功
```python
{
    "success": True,
    "task_id": 1,
    "message": "Task created with ID: 1"
}
```

### 列表成功
```python
{
    "success": True,
    "tasks": [
        {
            "id": 1,
            "title": "Task title",
            "description": "Task description",
            "status": "pending",
            "priority": "medium",
            "created_at": "2026-02-11T10:30:00",
            "updated_at": "2026-02-11T10:30:00"
        }
    ],
    "count": 1
}
```

### 获取成功
```python
{
    "success": True,
    "task": {
        "id": 1,
        "title": "Task title",
        "description": "Task description",
        "status": "pending",
        "priority": "medium",
        "created_at": "2026-02-11T10:30:00",
        "updated_at": "2026-02-11T10:30:00"
    }
}
```

### 操作失败
```python
{
    "success": False,
    "message": "Task 1 not found"
}
```

## 数据库

- **数据库文件**：`tasks.db`（在当前目录中自动创建）
- **数据库类型**：SQLite3
- **架构约束**：状态和优先级的取值在数据库层面进行校验
- **时间戳**：由数据库自动管理

## 依赖

无 —— 使用 Python 内置的 `sqlite3` 模块。

## 使用场景

1. **任务跟踪**：跟踪带有状态和优先级的个人或项目任务
2. **TODO 管理**：维护一份持久化的 TODO 列表
3. **工作流自动化**：将任务管理集成到自动化工作流中
4. **项目管理**：简单的项目任务跟踪
5. **代理记忆**：为 AI 代理提供持久化的任务存储

## 注意事项

- 数据库连接在多次操作之间保持持久
- 完成后务必调用 `agent.close()` 以正确关闭数据库
- 使用上下文管理器模式实现自动清理：
  ```python
  with TaskAgent() as agent:
      agent.add_task("Task", "Description")
  ```
- 任务 ID 为从 1 开始自增的整数
- 所有时间戳均采用 ISO 8601 格式
