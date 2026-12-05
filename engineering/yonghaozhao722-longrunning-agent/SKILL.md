---
name: longrunning-agent
description: 使 AI 代理能够跨多个会话处理长期运行的项目。在启动复杂项目、恢复现有项目的工作、管理具有优先级和依赖性的任务列表或逐步跟踪进度时使用。
description_en: "Enables AI agents to handle long-running projects across multiple Session. Use when starting complex projects, resuming work on existing projects, managing task lists with priorities and dependencies, or tracking progress step by step."
description_ar: "يمكّن وكلاء الذكاء الاصطناعي من التعامل مع المشاريع طويلة الأمد عبر جلسة المتعددة. يُستخدم عند بدء مشاريع معقدة، أو استئناف العمل في المشاريع الحالية، أو إدارة قوائم المهام بالأولويات والتبعيات، أو تتبع التقدم خطوة بخطوة."
description_ms: "Membolehkan ejen AI mengendalikan projek jangka panjang merentas berbilang Sesi. Gunakan apabila memulakan projek kompleks, menyambung semula kerja projek sedia ada, mengurus senarai tugas dengan keutamaan dan kebergantungan, atau menjejak kemajuan langkah demi langkah."
description_vi: "Cho phép tác nhân AI xử lý các dự án chạy dài hạn qua nhiều Phiên. Dùng khi khởi động dự án phức tạp, khôi phục công việc của dự án hiện có, quản lý danh sách nhiệm vụ có độ ưu tiên và phụ thuộc, hoặc theo dõi tiến độ từng bước."

---

# OpenClaw Long-Running Agent Skill

This skill enables AI agents to work on long-running projects across multiple sessions.

## Purpose

The longrunning-agent skill provides a structured workflow for:
- Tracking progress across sessions
- Managing task lists with priorities and dependencies
- Making incremental, atomic progress on complex projects
- Ensuring continuity when resuming work

## Installation

1. Copy this skill directory to your OpenClaw skills folder
2. Ensure Claude Code CLI is installed and configured
3. Create a project directory with the workflow files

## Usage

### Initialize a New Project

```bash
# Create project directory
mkdir my-project && cd my-project

# Initialize workflow files
claude -p "Initialize this project using the longrunning-agent workflow"
```

### Workflow Files

The skill expects these files in the project directory:

- `CLAUDE.md` - Project instructions and workflow guide
- `task.json` - Task list with priorities and dependencies
- `progress.txt` - Log of work completed
- `init.sh` - Environment setup script (optional)

### Task Format

```json
{
  "tasks": [
    {
      "id": "task-1",
      "description": "Set up project structure",
      "priority": 1,
      "dependencies": [],
      "passes": false
    },
    {
      "id": "task-2",
      "description": "Implement core features",
      "priority": 2,
      "dependencies": ["task-1"],
      "passes": false
    }
  ]
}
```

### Progress Format

```
[2024-01-15 10:30:00] Started session
[2024-01-15 10:35:00] Completed task: Set up project structure
[2024-01-15 10:40:00] Milestone: Core features implemented
```

## Workflow Steps

1. **Read Progress** - Check `progress.txt` for recent work
2. **Select Task** - Find next `passes: false` task with met dependencies
3. **Initialize** - Run `init.sh` if needed
4. **Implement** - Work on one task incrementally
5. **Test** - Run lint, build, and tests
6. **Document** - Update `progress.txt`
7. **Mark Complete** - Set `passes: true` in `task.json`
8. **Commit** - Make atomic git commit

## Best Practices

- Work on ONE task per session
- Make commits after each task completion
- Keep progress.txt concise but informative
- Use dependencies to manage task order
- Test thoroughly before marking passes: true

## Integration with Web UI

This skill integrates with the Agent Workflow Web App:
- Tasks sync with the web database
- Progress entries are captured
- Session output is logged
- Git commits are tracked

## Templates

Templates for workflow files are in the `templates/` directory:
- `CLAUDE.md.tpl` - Project template
- `task.json.tpl` - Task list template
