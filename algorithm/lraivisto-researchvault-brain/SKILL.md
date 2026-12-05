---
name: vault
description: 地方研究协调和国家管理。在启动项目、记录进度或导出结果时使用。
description_en: "Local research coordination and national management. Use when starting a project, documenting progress, or exporting results."
description_ar: "تنسيق البحوث المحلية والإدارة الوطنية. يُستخدم عند بدء مشروع، أو توثيق التقدم، أو تصدير النتائج."
description_ms: "Penyelarasan penyelidikan tempatan dan pengurusan negara. Gunakan semasa memulakan projek, merekod kemajuan atau mengeksport hasil."
description_vi: "Điều phối nghiên cứu địa phương và quản lý nhà nước. Dùng khi khởi động dự án, ghi tiến độ hoặc xuất kết quả."

---

# Vault

Local orchestration engine for managing long-running research tasks with high reliability and zero external costs.

## Core Concepts

- **The Vault**: A local SQLite database stored in `~/.researchvault/` (configurable via `RESEARCHVAULT_DB`).
- **Project**: A high-level research goal.
- **Instrumentation**: Every event tracks confidence (0.0-1.0), source, and tags.

## Workflows

### 1. Initialize a Project
```bash
python3 scripts/vault.py init --id "proj-v1" --objective "Project goal"
```

### 2. Multi-Source Research
Use the unified scuttle command with SSRF protection:
```bash
python3 scripts/vault.py scuttle "https://example.com" --id "proj-v1"
```

### 3. Monitoring & Summary
```bash
python3 scripts/vault.py summary --id "proj-v1"
python3 scripts/vault.py status --id "proj-v1"
```

### 4. Export
```bash
python3 scripts/vault.py export --id "proj-v1" --format markdown --output summary.md
```

## Maintenance

The database is local and excluded from version control.
