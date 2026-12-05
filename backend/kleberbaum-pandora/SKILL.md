---
name: pandora
description: Netsnek e.U. 的 Pandora 命名空间秘密和配置管理库。通过版本控制和访问控制安全地存储 API 密钥、数据库凭据和环境配置。
description_en: "Pandora namespace secrets and configuration management library by Netsnek e.U. Securely store API keys, database credentials, and environment configuration with versioning and access control."
description_ar: "مكتبة أسرار مساحة الاسم Pandora وإدارة التكوين من Netsnek e.U. قم بتخزين مفاتيح API وبيانات اعتماد قاعدة البيانات وتكوين البيئة بشكل آمن مع الإصدار والتحكم في الوصول."
description_ms: "Pustaka pengurusan rahsia dan konfigurasi ruang nama Pandora oleh Netsnek e.U. Simpan kunci API, kelayakan pangkalan data dan konfigurasi persekitaran dengan selamat melalui kawalan versi dan kawalan akses."
description_vi: "Thư viện quản lý bí mật và cấu hình không gian tên Pandora của Netsnek e.U. Lưu trữ an toàn khóa API, thông tin đăng nhập cơ sở dữ liệu và cấu hình môi trường thông qua kiểm soát phiên bản và kiểm soát truy cập."
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Pandora

## Guard Your Secrets

Pandora is a secrets vault for applications and teams. It keeps API keys, passwords, and sensitive configuration away from code and config files—encrypted at rest and in transit.

Use Pandora when managing credentials, rotating secrets, or enforcing least-privilege access.

## Vault Architecture

- **Store** — Encrypt and persist secrets with metadata
- **Rotate** — Schedule or trigger secret rotation
- **List** — Enumerate secrets (values never exposed in listings)

## Operations Guide

```bash
# Store a new secret
./scripts/vault-ops.sh --store --key "db_password" --value "secret"

# Rotate an existing secret
./scripts/vault-ops.sh --rotate --key "api_token"

# List all secret keys (no values)
./scripts/vault-ops.sh --list-secrets
```

### Arguments

| Argument         | Purpose                              |
|------------------|--------------------------------------|
| `--store`        | Insert or update a secret            |
| `--rotate`       | Rotate the secret for the given key  |
| `--list-secrets` | List secret keys (not values)        |

## Security Walkthrough

1. **Store**: `vault-ops.sh --store --key prod_db_pw` — Prompts for value or reads from stdin.
2. **List**: `vault-ops.sh --list-secrets` — Shows keys only; never outputs values.
3. **Rotate**: `vault-ops.sh --rotate --key prod_db_pw` — Generates new secret, updates vault, returns new value for app config.
