---
name: linear
description: 通过 Linear GraphQL API 查询和管理 Linear 问题、项目、周期和团队。当您需要列出或创建问题、检查周期状态、管理项目或在工作区中搜索时使用。直接调用 api.linear.app，无需第三方代理。
description_en: "Query and manage Linear issues, projects, cycles, and teams with Linear GraphQL API. Use when you need to list or create issues, check cycle status, manage projects, or search in Workspace. Call api.linear.app directly, no third-party proxy required."
description_ar: "يمكنك الاستعلام عن المشكلات والمشاريع والدورات والفرق الخطية وإدارتها باستخدام Linear GraphQL API. استخدمه عندما تحتاج إلى سرد المشكلات أو إنشائها، أو التحقق من حالة الدورة، أو إدارة المشاريع، أو البحث في مساحة العمل. اتصل بـ api.linear.app مباشرة، دون الحاجة إلى وكيل خارجي."
description_ms: "Tanya dan urus isu, projek, kitaran dan pasukan Linear melalui Linear GraphQL API. Digunakan apabila anda perlu menyenaraikan atau mencipta isu, menyemak status kitaran, mengurus projek atau mencari dalam Ruang Kerja. Panggil api.linear.app secara terus, tanpa proksi pihak ketiga."
description_vi: "Truy vấn và quản lý vấn đề, dự án, chu kỳ và nhóm Linear qua Linear GraphQL API. Dùng khi bạn cần liệt kê hoặc tạo vấn đề, kiểm tra trạng thái chu kỳ, quản lý dự án hoặc tìm kiếm trong Không gian làm việc. Gọi trực tiếp api.linear.app, không cần proxy bên thứ ba."
metadata:
  openclaw:
    requires:
      env:
        - LINEAR_API_KEY
      bins:
        - python3
    primaryEnv: LINEAR_API_KEY
    files:
      - "scripts/*"
---

# Linear

Interact with Linear directly via the Linear GraphQL API (`api.linear.app/graphql`).

## Setup (one-time)

1. Go to Linear → Settings → Account → Security & Access → API keys
2. Create a new key
3. Set environment variable:
   ```
   LINEAR_API_KEY=lin_api_...
   ```

## Usage

### List your teams
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py teams
```

### List issues assigned to you
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py my-issues
python3 /mnt/skills/user/linear/scripts/linear_query.py my-issues --state "In Progress"
```

### List issues for a team
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py issues --team "Engineering"
python3 /mnt/skills/user/linear/scripts/linear_query.py issues --team "Engineering" --state "Todo" --limit 20
```

### Get a specific issue
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py issue ENG-123
```

### Search issues
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py search "authentication bug"
```

### Create an issue
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py create --team "Engineering" --title "Fix login bug" --description "Users can't log in on Safari"
python3 /mnt/skills/user/linear/scripts/linear_query.py create --team "Engineering" --title "Add dark mode" --priority 2
```

### Update an issue
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py update ENG-123 --state "Done"
python3 /mnt/skills/user/linear/scripts/linear_query.py update ENG-123 --priority 1 --title "New title"
```

### List projects
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py projects
python3 /mnt/skills/user/linear/scripts/linear_query.py projects --team "Engineering"
```

### List cycles (sprints)
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py cycles --team "Engineering"
```

### List workflow states for a team
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py states --team "Engineering"
```

## Priority levels
- 0 = No priority
- 1 = Urgent
- 2 = High
- 3 = Normal
- 4 = Low

---

## 中文说明

# Linear

通过 Linear GraphQL API（`api.linear.app/graphql`）直接与 Linear 交互。

## Setup (one-time)

1. 前往 Linear → Settings → Account → Security & Access → API keys
2. 创建一个新密钥
3. 设置环境变量：
   ```
   LINEAR_API_KEY=lin_api_...
   ```

## Usage

### List your teams
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py teams
```

### List issues assigned to you
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py my-issues
python3 /mnt/skills/user/linear/scripts/linear_query.py my-issues --state "In Progress"
```

### List issues for a team
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py issues --team "Engineering"
python3 /mnt/skills/user/linear/scripts/linear_query.py issues --team "Engineering" --state "Todo" --limit 20
```

### Get a specific issue
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py issue ENG-123
```

### Search issues
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py search "authentication bug"
```

### Create an issue
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py create --team "Engineering" --title "Fix login bug" --description "Users can't log in on Safari"
python3 /mnt/skills/user/linear/scripts/linear_query.py create --team "Engineering" --title "Add dark mode" --priority 2
```

### Update an issue
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py update ENG-123 --state "Done"
python3 /mnt/skills/user/linear/scripts/linear_query.py update ENG-123 --priority 1 --title "New title"
```

### List projects
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py projects
python3 /mnt/skills/user/linear/scripts/linear_query.py projects --team "Engineering"
```

### List cycles (sprints)
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py cycles --team "Engineering"
```

### List workflow states for a team
```bash
python3 /mnt/skills/user/linear/scripts/linear_query.py states --team "Engineering"
```

## Priority levels
- 0 = 无优先级
- 1 = 紧急
- 2 = 高
- 3 = 普通
- 4 = 低
