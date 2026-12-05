---
name: git-commit
description: 'Execute git commit with conventional commit message analysis, intelligent staging, and message generation. Use when user asks to commit changes, create a git commit, or mentions "/commit". Supports: (1) Auto-detecting type and scope from changes, (2) Generating conventional commit messages from diff, (3) Interactive commit with optional type/scope/description overrides, (4) Intelligent file staging for logical grouping'
description_zh: >-
  执行 git commit，包含约定式提交消息分析、智能暂存和消息生成。当用户要求提交更改、创建 git 提交或提到 "/commit" 时使用。支持：(1) 从更改中自动检测类型和范围，(2) 从差异生成约定式提交消息，(3) 交互式提交，可选覆盖类型/范围/描述，(4) 智能文件暂存以实现逻辑分组
description_ar: >-
  نفّذ git commit مع تحليل رسالة الالتزام التقليدية، والتهيئة الذكية، وتوليد الرسالة. استخدمها عندما يطلب المستخدم الالتزام بالتغييرات، أو إنشاء git commit، أو يذكر "/commit". تدعم: (1) الكشف التلقائي عن النوع والنطاق من التغييرات، (2) توليد رسائل التزام تقليدية من الفرق، (3) الالتزام التفاعلي مع تجاوزات اختيارية للنوع/النطاق/الوصف، (4) التهيئة الذكية للملفات للتجميع المنطقي
description_ms: >-
  Laksanakan git commit dengan analisis mesej commit konvensional, pementasan pintar, dan penjanaan mesej. Gunakan apabila pengguna meminta untuk commit perubahan, mencipta git commit, atau menyebut "/commit". Menyokong: (1) Pengesanan automatik jenis dan skop daripada perubahan, (2) Penjanaan mesej commit konvensional daripada diff, (3) Commit interaktif dengan pilihan ganti jenis/skop/penerangan, (4) Pementasan fail pintar untuk pengelompokan logik
description_vi: >-
  Thực thi git commit với phân tích thông điệp commit theo quy ước, staging thông minh và tạo thông điệp. Dùng khi người dùng yêu cầu commit thay đổi, tạo git commit hoặc nhắc đến "/commit". Hỗ trợ: (1) Tự động phát hiện loại và phạm vi từ thay đổi, (2) Tạo thông điệp commit theo quy ước từ diff, (3) Commit tương tác với tùy chọn ghi đè loại/phạm vi/mô tả, (4) Staging tệp thông minh để nhóm hợp lý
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
