---
name: "tradmangh-key-expiry-tracker"
description: "Track only expiry dates (metadata) for API keys/client secrets/certificates and alert before they expire."
description_zh: "仅跟踪 API 密钥、客户端密钥和证书的到期日期（元数据），并在到期前发出警报。"
description_ar: "تتبَّع تواريخ انتهاء الصلاحية فقط (البيانات الوصفية) لمفاتيح API وأسرار العملاء والشهادات، ونبِّه قبل انتهائها."
description_ms: "Jejaki hanya tarikh luput (metadata) untuk kunci API/rahsia klien/sijil dan beri amaran sebelum ia tamat tempoh."
description_vi: "Chỉ theo dõi ngày hết hạn (siêu dữ liệu) của khóa API/client secret/chứng chỉ và cảnh báo trước khi hết hạn."
---

# Key Expiry Tracker

Track **only expiry dates** (metadata) for API keys/client secrets/certificates and alert before they expire.

## Description

Key Expiry Tracker helps you avoid outages by tracking **only the expiry dates** of credentials (API keys, client secrets, certificates) and reminding you ahead of time.

**It never stores, reads, or transmits any credential values** — you maintain a local JSON list with labels and expiry timestamps.

**Token cost:** ~200-500 tokens per run (cron + simple JSON parsing).

## Usage

### Add a new credential

Edit `~/.openclaw/workspace/.credentials.json`:

```json
{
  "credentials": [
    {
      "name": "Azure OpenClaw Calendar",
      "type": "client-secret",
      "expires": "2026-03-15T00:00:00Z",
      "provider": "Microsoft Azure",
      "notes": "For M365 calendar integration"
    }
  ]
}
```

### Run check manually

```bash
~/.openclaw/workspace/skills/key-expiry-tracker/scripts/check-credentials.sh
```

### Cron schedule

Weekly on Sunday at 10:00:

```
cron add --name "key-expiry-tracker" \
  --schedule "0 10 * * 0" \
  --payload '{"kind":"systemEvent","text":"Run key-expiry-tracker weekly check"}' \
  --sessionTarget main
```

## Credential Types

- `client-secret`: Azure AD, API keys
- `api-key`: Third-party APIs (OpenAI, etc.)
- `certificate`: SSL/TLS certs
- `token`: OAuth tokens, refresh tokens
- `password`: Passwords with expiry

## Alert Thresholds

- **14 days**: Warning (yellow)
- **7 days**: Critical (red)
- **Expired**: Already expired!

## JSON Schema

```json
{
  "credentials": [
    {
      "name": "string (required)",
      "type": "client-secret|api-key|certificate|token|password",
      "expires": "ISO-8601 timestamp (required)",
      "provider": "string (optional)",
      "renewed": "ISO-8601 timestamp (optional, last renewal)",
      "notes": "string (optional)"
    }
  ]
}
```

---

## 中文说明

# 密钥过期追踪器

仅追踪 API 密钥/客户端密钥/证书的**过期日期**（元数据），并在它们过期前发出提醒。

## 说明

密钥过期追踪器通过**仅追踪**凭据（API 密钥、客户端密钥、证书）的**过期日期**并提前提醒你，从而帮助你避免服务中断。

**它从不存储、读取或传输任何凭据值** —— 你在本地维护一份带有标签和过期时间戳的 JSON 列表。

**令牌成本：** 每次运行约 200-500 个令牌（cron + 简单的 JSON 解析）。

## 用法

### 添加新凭据

编辑 `~/.openclaw/workspace/.credentials.json`：

```json
{
  "credentials": [
    {
      "name": "Azure OpenClaw Calendar",
      "type": "client-secret",
      "expires": "2026-03-15T00:00:00Z",
      "provider": "Microsoft Azure",
      "notes": "For M365 calendar integration"
    }
  ]
}
```

### 手动运行检查

```bash
~/.openclaw/workspace/skills/key-expiry-tracker/scripts/check-credentials.sh
```

### Cron 计划

每周日 10:00：

```
cron add --name "key-expiry-tracker" \
  --schedule "0 10 * * 0" \
  --payload '{"kind":"systemEvent","text":"Run key-expiry-tracker weekly check"}' \
  --sessionTarget main
```

## 凭据类型

- `client-secret`：Azure AD、API 密钥
- `api-key`：第三方 API（OpenAI 等）
- `certificate`：SSL/TLS 证书
- `token`：OAuth 令牌、刷新令牌
- `password`：带过期时间的密码

## 提醒阈值

- **14 天**：警告（黄色）
- **7 天**：紧急（红色）
- **已过期**：已经过期！

## JSON 结构

```json
{
  "credentials": [
    {
      "name": "string (required)",
      "type": "client-secret|api-key|certificate|token|password",
      "expires": "ISO-8601 timestamp (required)",
      "provider": "string (optional)",
      "renewed": "ISO-8601 timestamp (optional, last renewal)",
      "notes": "string (optional)"
    }
  ]
}
```
