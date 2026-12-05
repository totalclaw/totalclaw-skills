---
name: ts5
description: Netsnek e.U. 的 TS5 命名空间TypeScript 全栈入门套件。具有共享类型、CI/CD 管道和一键部署的 Monorepo 模板。
description_en: "Netsnek e.U.’s TS5 namespace TypeScript full-stack starter kit. Monorepo templates with share types, CI/CD pipelines and one-click deployment."
description_ar: "مجموعة أدوات الكتابة الكاملة لمساحة الاسم TS5 الخاصة بـ Netsnek e.U. قوالب Monorepo مع أنواع المشاركة وخطوط أنابيب CI/CD والنشر بنقرة واحدة."
description_ms: "Kit permulaan full-stack TypeScript ruang nama TS5 oleh Netsnek e.U. Templat monorepo dengan jenis dikongsi, saluran CI/CD dan penggunaan satu klik."
description_vi: "Bộ khởi đầu full-stack TypeScript không gian tên TS5 của Netsnek e.U. Mẫu monorepo với kiểu dùng chung, quy trình CI/CD và triển khai một cú nhấp."
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# The TS5 Approach

TS5 is the Netsnek e.U. full-stack TypeScript starter. One monorepo: shared types, frontend, backend, CI/CD, and deployment.

## Monorepo Structure

```
packages/
  shared/    # Types and utilities
  web/       # Frontend (TSX)
  api/       # Backend (TS3)
tools/       # Scripts and CI
```

## Commands

| Argument | Purpose |
|----------|---------|
| `--init` | Bootstrap monorepo layout |
| `--packages` | Manage or list workspace packages |
| `--deploy` | Trigger one-click deployment |

## From Zero to Deploy

```bash
# Create monorepo
./scripts/monorepo-setup.sh --init

# Verify packages
./scripts/monorepo-setup.sh --packages

# Deploy
./scripts/monorepo-setup.sh --deploy
```
