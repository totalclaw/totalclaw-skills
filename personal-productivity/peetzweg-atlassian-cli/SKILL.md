---
name: acli
description: |
  Atlassian CLI (acli) 的参考指南 - 用于与 Jira Cloud 和 Atlassian 组织管理交互的命令行工具。当用户想要执行 Jira 操作（创建/编辑/搜索/转换工作项、管理项目、看板、冲刺、过滤器、仪表板）、管理 Atlassian 组织（管理用户、身份验证）或从终端自动化 Atlassian 工作流程时，请使用此技能。涵盖所有 acli 命令，包括：jira workitem（创建、编辑、搜索、分配、转换、注释、克隆、链接、存档）、jira 项目（创建、列表、更新、存档）、jira board/sprint、jira 过滤器/仪表板、admin 用户管理和 rovodev（Rovo Dev AI 代理）。需要系统上已安装经过身份验证的 acli 二进制文件。
description_en: "Reference guide for Atlassian CLI (acli) — a command-line tool for interacting with Jira Cloud and Atlassian organization administration. Use this skill when the user wants to perform Jira operations (create/edit/search/transition work items, manage projects, boards, sprints, filters, dashboards), manage the Atlassian organization (manage users, authentication), or automate Atlassian workflows from the terminal. Covers all acli commands, including: jira workitem (create, edit, search, assign, transition, comment, clone, link, archive), jira project (create, list, update, archive), jira board/sprint, jira filter/dashboard, admin user management, and rovodev (Rovo Dev AI agent). Requires an authenticated acli binary installed on the system."
description_ar: "دليل مرجعي لـ Atlassian CLI (acli) — أداة سطر أوامر للتفاعل مع Jira Cloud وإدارة مؤسسة Atlassian. استخدم هذه المهارة عندما يريد المستخدم تنفيذ عمليات Jira (إنشاء/تعديل/بحث/تحويل عناصر العمل، إدارة المشاريع ولوحات Scrum والسبرنتات والفلاتر ولوحات المعلومات)، أو إدارة مؤسسة Atlassian (إدارة المستخدمين والمصادقة)، أو أتمتة سير عمل Atlassian من الطرفية. تغطي جميع أوامر acli، بما في ذلك: jira workitem (إنشاء، تعديل، بحث، إسناد، تحويل، تعليق، استنساخ، ربط، أرشفة)، jira project (إنشاء، سرد، تحديث، أرشفة)، jira board/sprint، jira filter/dashboard، إدارة مستخدمي admin وrovodev (وكيل Rovo Dev AI). يتطلب تثبيت ثنائي acli موثّق على النظام."
description_ms: "Panduan rujukan untuk Atlassian CLI (acli) - alat baris arahan untuk berinteraksi dengan Jira Cloud dan pengurusan organisasi Atlassian. Gunakan Kemahiran ini apabila pengguna ingin melakukan operasi Jira (cipta/sunting/cari/peralihan item kerja, urus projek, papan, sprint, penapis, papan pemuka), mengurus organisasi Atlassian (urus pengguna, pengesahan) atau mengautomasikan aliran kerja Atlassian dari terminal. Merangkumi semua arahan acli, termasuk: jira workitem (cipta, sunting, cari, tugaskan, peralihan, komen, klon, paut, arkib), projek jira (cipta, senarai, kemas kini, arkib), jira board/sprint, penapis/papan pemuka jira, pengurusan pengguna admin dan rovodev (ejen AI Rovo Dev). Memerlukan binari acli yang telah disahkan dipasang pada sistem."
description_vi: "Hướng dẫn tham khảo cho Atlassian CLI (acli) - công cụ dòng lệnh để tương tác với Jira Cloud và quản lý tổ chức Atlassian. Sử dụng Kỹ năng này khi người dùng muốn thực hiện các thao tác Jira (tạo/chỉnh sửa/tìm kiếm/chuyển đổi mục công việc, quản lý dự án, bảng, sprint, bộ lọc, bảng điều khiển), quản lý tổ chức Atlassian (quản lý người dùng, xác thực) hoặc tự động hóa quy trình Atlassian Quy trình từ terminal. Bao gồm tất cả các lệnh acli, gồm: jira workitem (tạo, chỉnh sửa, tìm kiếm, gán, chuyển đổi, bình luận, nhân bản, liên kết, lưu trữ), jira project (tạo, liệt kê, cập nhật, lưu trữ), jira board/sprint, jira filter/dashboard, quản lý người dùng admin và rovodev (đại lý AI Rovo Dev). Yêu cầu đã cài đặt tệp nhị phân acli đã xác thực trên hệ thống."
required_tools:
  - acli
env_vars:
  - name: API_TOKEN
    description: "Atlassian API token for non-interactive Jira authentication (optional — only needed for CI/automation, not for interactive OAuth login)"
    required: false
  - name: API_KEY
    description: "Atlassian Admin API key for organization administration commands (optional — only needed for admin commands)"
    required: false
---

# Atlassian CLI (acli) Reference

## Prerequisites

This skill requires `acli` to be installed and authenticated. The binary is NOT bundled with this skill.

If acli is not installed, guide the user to: https://developer.atlassian.com/cloud/acli/guides/install-acli/

Verify availability:
```bash
acli --help
```

## Authentication

Check auth status before running commands:
```bash
acli jira auth status
acli admin auth status
```

If not authenticated, there are three methods:

**OAuth (interactive, recommended for users):**
```bash
acli jira auth login --web
```

**API Token (non-interactive, recommended for CI/automation):**
```bash
echo "$API_TOKEN" | acli jira auth login --site "mysite.atlassian.net" --email "user@atlassian.com" --token
```

**Admin API Key (for admin commands only):**
```bash
echo "$API_KEY" | acli admin auth login --email "admin@atlassian.com" --token
```

Switch between accounts:
```bash
acli jira auth switch --site mysite.atlassian.net --email user@atlassian.com
acli admin auth switch --org myorgname
```

## Security

### Secret Handling
- **Never hardcode tokens or API keys in commands.** Always use environment variables (`$API_TOKEN`, `$API_KEY`) or file-based input (`< token.txt`).
- **Never log, echo, or display tokens** in output. Avoid piping secrets through intermediate files that persist on disk.
- **Prefer OAuth (`--web`) for interactive use.** Only use token-based auth for CI/automation where OAuth is not feasible.
- **Do not store tokens in shell history.** If using `echo "$API_TOKEN" | acli ...`, ensure the variable is set in the environment rather than inlined as a literal value.

### Destructive Operations
The following commands are **destructive or irreversible** — always confirm with the user before executing:
- `acli jira workitem delete` — permanently deletes work items
- `acli jira project delete` — permanently deletes a project and all its work items
- `acli admin user delete` — deletes managed user accounts
- `acli admin user deactivate` — deactivates user accounts
- `acli jira field delete` — moves custom fields to trash

These commands are **impactful but reversible**:
- `acli jira workitem archive` / `unarchive`
- `acli jira project archive` / `restore`
- `acli admin user cancel-delete` — cancels pending deletion
- `acli jira field cancel-delete` — restores field from trash

**Agent safety rules:**
1. Never run destructive commands without explicit user confirmation, even if `--yes` is available.
2. When bulk-targeting via `--jql` or `--filter`, first run a search with the same query to show the user what will be affected.
3. Prefer `--json` output to verify targets before applying destructive changes.
4. Do not combine `--yes` with destructive bulk operations unless the user explicitly requests unattended execution.

## Command Structure

```
acli <command> [<subcommand> ...] {MANDATORY FLAGS} [OPTIONAL FLAGS]
```

Four top-level command groups:
- `acli jira` - Jira Cloud operations (workitems, projects, boards, sprints, filters, dashboards, fields)
- `acli admin` - Organization administration (user management, auth)
- `acli rovodev` - Rovo Dev AI coding agent (Beta)
- `acli feedback` - Submit feedback/bug reports

## Common Patterns

### Output Formats
Most list/search commands support: `--json`, `--csv`, and default table output.

### Bulk Operations
Target multiple items via:
- `--key "KEY-1,KEY-2,KEY-3"` - comma-separated keys
- `--jql "project = TEAM AND status = 'To Do'"` - JQL query
- `--filter 10001` - saved filter ID
- `--from-file "items.txt"` - file with keys/IDs (comma/whitespace/newline separated)

Use `--ignore-errors` to continue past failures in bulk operations.
Use `--yes` / `-y` to skip confirmation prompts (useful for automation).

### Pagination
- `--limit N` - max items to return (defaults vary: 30-50)
- `--paginate` - fetch all pages automatically (overrides --limit)

### JSON Templates
Many create/edit commands support `--generate-json` to produce a template, and `--from-json` to consume it:
```bash
acli jira workitem create --generate-json > template.json
# edit template.json
acli jira workitem create --from-json template.json
```

## Quick Reference: Most Common Operations

### Work Items
```bash
# Create
acli jira workitem create --summary "Fix login bug" --project "TEAM" --type "Bug"
acli jira workitem create --summary "New feature" --project "TEAM" --type "Story" --assignee "@me" --label "frontend,p1"

# Search
acli jira workitem search --jql "project = TEAM AND assignee = currentUser()" --json
acli jira workitem search --jql "project = TEAM AND status = 'In Progress'" --fields "key,summary,assignee" --csv

# View
acli jira workitem view KEY-123
acli jira workitem view KEY-123 --json --fields "*all"

# Edit
acli jira workitem edit --key "KEY-123" --summary "Updated title" --assignee "user@atlassian.com"

# Transition
acli jira workitem transition --key "KEY-123" --status "Done"
acli jira workitem transition --jql "project = TEAM AND sprint in openSprints()" --status "In Progress"

# Assign
acli jira workitem assign --key "KEY-123" --assignee "@me"

# Comment
acli jira workitem comment create --key "KEY-123" --body "Work completed"

# Bulk create
acli jira workitem create-bulk --from-csv issues.csv
```

### Projects
```bash
acli jira project list --paginate --json
acli jira project view --key "TEAM" --json
acli jira project create --from-project "TEAM" --key "NEW" --name "New Project"
```

### Boards & Sprints
```bash
acli jira board search --project "TEAM"
acli jira board list-sprints --id 123 --state active
acli jira sprint list-workitems --sprint 1 --board 6
```

## Detailed Command Reference

For complete flag details, parameters, and examples for every command:

- **Jira work item commands** (create, edit, search, assign, transition, comment, clone, link, archive, attachment, watcher): See [references/jira-workitem-commands.md](references/jira-workitem-commands.md)
- **All other commands** (jira project/board/sprint/filter/dashboard/field, admin, rovodev, feedback): See [references/other-commands.md](references/other-commands.md)
