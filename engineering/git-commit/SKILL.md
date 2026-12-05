---
name: git-commit
description: |
  通过传统的提交消息分析、智能暂存和消息生成来执行 git commit。当用户要求提交更改、创建 git 提交或提及“/commit”时使用。支持：(1) 自动检测更改的类型和范围，(2) 根据差异生成常规提交消息，(3) 具有可选类型/范围/描述覆盖的交互式提交，(4) 用于逻辑分组的智能文件分段
description_en: >-
  Perform git commits via conventional commit message analysis, smart staging and message generation. Use when the user asks to commit changes, create a git commit, or mentions "/commit". Supports: (1) automatic detection of change type and scope, (2) generating conventional commit messages from the diff, (3) interactive commits with optional type/scope/description overrides, (4) smart file segmentation for logical grouping.
description_ar: >-
  تنفيذ git commit عبر تحليل رسائل الالتزام التقليدية والتحضير الذكي وتوليد الرسائل. استخدمها عندما يطلب المستخدم إيداع التغييرات أو إنشاء التزام git أو يذكر "/commit". تدعم: (1) الكشف التلقائي عن نوع ونطاق التغييرات، (2) توليد رسائل التزام تقليدية بناءً على الفروقات، (3) الالتزام التفاعلي مع تجاوز اختياري للنوع/النطاق/الوصف، (4) التقسيم الذكي للملفات للتجميع المنطقي
description_ms: >-
  Laksanakan git commit melalui analisis mesej commit tradisional, pentas pintar dan penjanaan mesej. Digunakan apabila pengguna meminta untuk commit perubahan, mencipta git commit atau menyebut "/commit". Menyokong: (1) pengesanan automatik jenis dan skop perubahan, (2) penjanaan mesej commit konvensional berdasarkan diff, (3) commit interaktif dengan pilihan ganti jenis/skop/keterangan, (4) pemecahan fail pintar untuk pengelompokan logik
description_vi: >-
  Thực hiện git commit thông qua phân tích commit message truyền thống, staging thông minh và tạo message. Dùng khi người dùng yêu cầu commit thay đổi, tạo git commit hoặc nhắc đến "/commit". Hỗ trợ: (1) tự động phát hiện loại và phạm vi thay đổi, (2) tạo commit message thông thường dựa trên diff, (3) commit tương tác với tùy chọn ghi đè type/scope/description, (4) phân đoạn tệp thông minh để nhóm logic
license: MIT
allowed-tools: Bash
---

# Git Commit with Conventional Commits

## Overview

Create standardized, semantic git commits using the Conventional Commits specification. Analyze the actual diff to determine appropriate type, scope, and message.

## Conventional Commit Format

```
<type>[optional scope]: <description>

[optional body]

[optional footer(s)]
```

## Commit Types

| Type       | Purpose                        |
| ---------- | ------------------------------ |
| `feat`     | New feature                    |
| `fix`      | Bug fix                        |
| `docs`     | Documentation only             |
| `style`    | Formatting/style (no logic)    |
| `refactor` | Code refactor (no feature/fix) |
| `perf`     | Performance improvement        |
| `test`     | Add/update tests               |
| `build`    | Build system/dependencies      |
| `ci`       | CI/config changes              |
| `chore`    | Maintenance/misc               |
| `revert`   | Revert commit                  |

## Breaking Changes

```
# Exclamation mark after type/scope
feat!: remove deprecated endpoint

# BREAKING CHANGE footer
feat: allow config to extend other configs

BREAKING CHANGE: `extends` key behavior changed
```

## Workflow

### 1. Analyze Diff

```bash
# If files are staged, use staged diff
git diff --staged

# If nothing staged, use working tree diff
git diff

# Also check status
git status --porcelain
```

### 2. Stage Files (if needed)

If nothing is staged or you want to group changes differently:

```bash
# Stage specific files
git add path/to/file1 path/to/file2

# Stage by pattern
git add *.test.*
git add src/components/*

# Interactive staging
git add -p
```

**Never commit secrets** (.env, credentials.json, private keys).

### 3. Generate Commit Message

Analyze the diff to determine:

- **Type**: What kind of change is this?
- **Scope**: What area/module is affected?
- **Description**: One-line summary of what changed (present tense, imperative mood, <72 chars)

### 4. Execute Commit

```bash
# Single line
git commit -m "<type>[scope]: <description>"

# Multi-line with body/footer
git commit -m "$(cat <<'EOF'
<type>[scope]: <description>

<optional body>

<optional footer>
EOF
)"
```

## Best Practices

- One logical change per commit
- Present tense: "add" not "added"
- Imperative mood: "fix bug" not "fixes bug"
- Reference issues: `Closes #123`, `Refs #456`
- Keep description under 72 characters

## Git Safety Protocol

- NEVER update git config
- NEVER run destructive commands (--force, hard reset) without explicit request
- NEVER skip hooks (--no-verify) unless user asks
- NEVER force push to main/master
- If commit fails due to hooks, fix and create NEW commit (don't amend)
