---
name: "tsiontesfayechromaway-tester"
description: "Fetch GitHub issues, spawn sub-agents to implement fixes, open PRs, and monitor review comments."
description_zh: "获取 GitHub issue，生成子智能体实施修复，提交 PR，并监控审查评论。"
description_ar: "اجلب مشكلات GitHub، وأنشئ وكلاء فرعيين لتنفيذ الإصلاحات، وافتح طلبات السحب، وراقب تعليقات المراجعة."
description_ms: "Ambil isu GitHub, lahirkan sub-ejen untuk melaksanakan pembaikan, buka PR, dan pantau komen semakan."
description_vi: "Lấy các issue trên GitHub, tạo sub-agent để triển khai sửa lỗi, mở PR và theo dõi bình luận đánh giá."
---

# GitHub Issue Manager

Fetch GitHub issues, spawn sub-agents to implement fixes, open PRs, and monitor review comments.

## Overview

This skill enables autonomous issue management on GitHub repositories. It can:
- List and filter issues by labels, milestones, assignees
- Spawn sub-agents to work on fixes
- Create PRs with automated descriptions
- Track PR review status and respond to comments

## Prerequisites

- `gh` CLI must be authenticated (`gh auth status`)
- Repository must be accessible via HTTPS or SSH

## Configuration

```bash
# Optional: Set default repo
export GITHUB_REPO="owner/repo"
export GITHUB_TOKEN="ghp_xxx"  # Or use gh auth
```

## Commands

### List Issues

```bash
# All open issues
gh issue list

# With labels
gh issue list --label "bug" --label "priority"

# Assigned to you
gh issue list --assignee "@me"
```

### Create Issue

```bash
gh issue create --title "Fix login bug" --body "Description..." --label bug
```

### View Issue Details

```bash
gh issue view 123
```

## Usage in Agents

```python
# Spawn agent to fix issue
spawn_subagent(
  task=f"Fix GitHub issue #{issue_number}: {title}. {description}"
)
```

## Notes

- Requires `gh` CLI installed
- Authentication handled via `gh auth`
- Rate limits apply (5000 requests/hour for authenticated users)

---

## 中文说明

# GitHub Issue Manager

获取 GitHub issue，派生子代理来实现修复，开启 PR，并监控审查评论。

## Overview

此技能可在 GitHub 仓库上实现自主的 issue 管理。它可以：
- 按标签、里程碑、指派人列出并筛选 issue
- 派生子代理来处理修复
- 创建带有自动化描述的 PR
- 跟踪 PR 审查状态并回复评论

## Prerequisites

- `gh` CLI 必须已认证（`gh auth status`）
- 仓库必须可通过 HTTPS 或 SSH 访问

## Configuration

```bash
# Optional: Set default repo
export GITHUB_REPO="owner/repo"
export GITHUB_TOKEN="ghp_xxx"  # Or use gh auth
```

## Commands

### List Issues

```bash
# All open issues
gh issue list

# With labels
gh issue list --label "bug" --label "priority"

# Assigned to you
gh issue list --assignee "@me"
```

### Create Issue

```bash
gh issue create --title "Fix login bug" --body "Description..." --label bug
```

### View Issue Details

```bash
gh issue view 123
```

## Usage in Agents

```python
# Spawn agent to fix issue
spawn_subagent(
  task=f"Fix GitHub issue #{issue_number}: {title}. {description}"
)
```

## Notes

- 需要安装 `gh` CLI
- 认证通过 `gh auth` 处理
- 适用速率限制（已认证用户每小时 5000 次请求）
