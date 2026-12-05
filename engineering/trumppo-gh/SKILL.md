---
name: gh
description: 使用 GitHub CLI (gh) 执行核心 GitHub 操作：身份验证状态、存储库创建/克隆/分叉、问题、拉取请求、发布和基本存储库管理。触发使用 gh、管理 GitHub 存储库、PR 或 CLI 问题的请求。
description_en: "Use GitHub CLI (gh) to perform core GitHub operations: authentication status, repository creation/cloning/forking, issues, pull requests, releases, and basic repository management. Trigger a request using gh, manage GitHub repository, PR, or CLI issue."
description_ar: "استخدم GitHub CLI (gh) لتنفيذ عمليات GitHub الأساسية: حالة المصادقة، وإنشاء/استنساخ/تفرع المستودع، والمشكلات، وطلبات السحب، والإصدارات، وإدارة المستودع الأساسية. قم بتشغيل طلب باستخدام gh، أو إدارة مستودع GitHub، أو العلاقات العامة، أو مشكلة CLI."
description_ms: "Gunakan GitHub CLI (gh) untuk melaksanakan operasi GitHub teras: status pengesahan identiti, penciptaan/klon/fork repositori, isu, permintaan tarik, keluaran dan pengurusan repositori asas. Picu permintaan yang menggunakan gh, mengurus repositori GitHub, PR atau isu CLI."
description_vi: "Sử dụng GitHub CLI (gh) để thực hiện các thao tác GitHub cốt lõi: trạng thái xác thực, tạo/nhân bản/phân nhánh kho lưu trữ, issue, pull request, release và quản lý kho lưu trữ cơ bản. Kích hoạt cho các yêu cầu sử dụng gh, quản lý kho lưu trữ GitHub, PR hoặc issue CLI."

---

# GitHub CLI (gh)

## Overview
Use `gh` for authenticated GitHub operations from the terminal. Prefer explicit, idempotent commands and report URLs back to the user.

## Quick checks
- Auth status:
```bash
gh auth status
```
- Current repo context:
```bash
gh repo view --json nameWithOwner,url,defaultBranchRef
```

## Core workflows

### Repo create (private by default)
```bash
gh repo create OWNER/NAME --private --confirm --description "..."
```
If running inside a local repo, use `--source . --remote origin --push`.

### Clone / fork
```bash
gh repo clone OWNER/NAME
```
```bash
gh repo fork OWNER/NAME --clone
```

### Issues
- List:
```bash
gh issue list --limit 20
```
- Create:
```bash
gh issue create --title "..." --body "..."
```
- Comment:
```bash
gh issue comment <num> --body "..."
```

### Pull requests
- Create from current branch:
```bash
gh pr create --title "..." --body "..."
```
- List:
```bash
gh pr list --limit 20
```
- View:
```bash
gh pr view <num> --web
```
- Merge (use explicit method):
```bash
gh pr merge <num> --merge
```

### Releases
```bash
gh release create vX.Y.Z --title "vX.Y.Z" --notes "..."
```

## Safety notes
- Confirm the target repo/owner before destructive actions (delete, force push).
- For private repos, ensure `--private` is set on create.
- Prefer `--confirm` to avoid interactive prompts in automation.
