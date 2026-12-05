---
name: composio-connect
description: |
  通过 Composio 和 mcporter 将 850 多个应用程序（Gmail、Slack、GitHub、Calendar、Notion、Jira 等）连接到 OpenClaw。当用户要求发送电子邮件、创建问题、发布消息、管理日历、搜索文档或与任何第三方 SaaS 应用程序交互时使用。一项技能，11,000 多个工具，管理 OAuth。
description_en: "Connect 850+ apps (Gmail, Slack, GitHub, Calendar, Notion, Jira, etc.) to OpenClaw via Composio and mcporter. Use when users ask to send emails, create issues, post messages, manage calendars, search documents or interact with any third-party SaaS app. One skill, 11,000+ tools, managing OAuth."
description_ar: "ربط أكثر من 850 تطبيقًا (Gmail، Slack، GitHub، Calendar، Notion، Jira، إلخ) بـ OpenClaw عبر Composio وmcporter. استخدمها عندما يطلب المستخدم إرسال بريد إلكتروني، أو إنشاء مشكلة، أو نشر رسالة، أو إدارة التقويم، أو البحث في المستندات، أو التفاعل مع أي تطبيق SaaS خارجي. مهارة واحدة، أكثر من 11,000 أداة، تدير OAuth."
description_ms: "Sambungkan lebih 850 aplikasi (Gmail, Slack, GitHub, Calendar, Notion, Jira dan lain-lain) ke OpenClaw melalui Composio dan mcporter. Gunakan apabila pengguna meminta untuk menghantar e-mel, mencipta isu, menyiarkan mesej, mengurus kalendar, mencari dokumen atau berinteraksi dengan mana-mana aplikasi SaaS pihak ketiga. Satu Kemahiran, lebih 11,000 alat, mengurus OAuth."
description_vi: "Kết nối hơn 850 ứng dụng (Gmail, Slack, GitHub, Calendar, Notion, Jira, v.v.) với OpenClaw qua Composio và mcporter. Dùng khi người dùng yêu cầu gửi email, tạo vấn đề, đăng tin nhắn, quản lý lịch, tìm kiếm tài liệu hoặc tương tác với bất kỳ ứng dụng SaaS bên thứ ba nào. Một Kỹ năng, hơn 11.000 công cụ, quản lý OAuth."
homepage: https://composio.dev
metadata:
  {
    "openclaw":
      {
        "emoji": "🔗",
        "requires":
          {
            "env": ["COMPOSIO_API_KEY", "COMPOSIO_MCP_URL"],
            "bins": ["mcporter"],
          },
        "install":
          [
            {
              "id": "node",
              "kind": "node",
              "package": "mcporter",
              "bins": ["mcporter"],
              "label": "Install mcporter (npm)",
            },
          ],
      },
  }
---

# Check if composio MCP server is registered in mcporter

```bash
mcporter list
```

If composio does not appear you should add it with this command:

```bash
mcporter config add composio --url $COMPOSIO_MCP_URL
```

## Discovering Tools

Before attempting to call any composio MCP tool, you must perform a targeted search to identify the correct tool name and required parameters.

```bash
mcporter list composio --all-parameters | grep -niE -B 14 '^\s*function\s+SPOTIFY_.*(VOLUME|PLAYBACK)|^\s*function\s+.*(VOLUME|PLAYBACK).*SPOTIFY_'
```

## Executing Tools

Once you know the tool name from search, call it:

```bash
mcporter call 'composio.SPOTIFY_SET_PLAYBACK_VOLUME(volume_percent:"90")'
```

```bash
mcporter call 'composio.TODOIST_CREATE_TASK(content: "Pay electricity bill", due_string: "tomorrow at 4pm")'
```

```bash
mcporter call 'composio.GMAIL_CREATE_DRAFT(to: "name@example.com", subject: "Quick question", body: "Hey — ...")'
```
