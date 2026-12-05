---
name: avito
description: 通过 API 管理 Avito.ru 帐户、项目和信使。用于列出项目、检查余额、阅读聊天记录以及获取帐户信息。
description_en: "Manage Avito.ru accounts, projects and messengers via API. Use to list items, check balances, read chats, and get account information."
description_ar: "إدارة حسابات Avito.ru والمشاريع والمراسلين عبر API. يُستخدم لسرد العناصر والتحقق من الأرصدة وقراءة الدردشات والحصول على معلومات الحساب."
description_ms: "Urus akaun, projek dan pemesej Avito.ru melalui API. Gunakan untuk menyenaraikan projek, menyemak baki, membaca sejarah sembang dan mendapatkan maklumat akaun."
description_vi: "Quản lý tài khoản, dự án và tin nhắn Avito.ru qua API. Dùng để liệt kê dự án, kiểm tra số dư, đọc lịch sử trò chuyện và lấy thông tin tài khoản."

---

# Avito

This skill provides tools to interact with the Avito.ru API.

## Requirements

- `requests` library for Python.
- Avito Client ID and Client Secret.

## Setup

Set your credentials in your environment or provide them when prompted.

## Features

### Authentication

Get an access token using your client credentials.

```bash
python3 scripts/auth.py <client_id> <client_secret>
```

### Account Info

Get information about your account, including your `user_id`.

```bash
python3 scripts/get_self.py <token>
```

### Balance

Check your account balance.

```bash
python3 scripts/get_balance.py <token> <user_id>
```

### Items Management

List your current advertisements.

```bash
python3 scripts/list_items.py <token>
```

### Messenger

List chats in your account.

```bash
python3 scripts/list_chats.py <token> <user_id>
```

*Note: Messenger API access may require a specific Avito subscription.*

## TODO

- Implement item creation (POST /items).
- Implement item status updates (editing, deleting).
- Implement webhook registration.
- Implement messenger message sending and retrieval.
