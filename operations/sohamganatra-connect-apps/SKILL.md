---
name: connect-apps
description: 将 Claude 连接到 Gmail、Slack、GitHub 等外部应用程序。当用户想要发送电子邮件、创建问题、发布消息或在外部服务中执行操作时，请使用此技能。
description_en: "Connect Claude to external applications such as Gmail, Slack, GitHub, etc. Use this Skill when the user wants to send an email, create a question, post a message, or perform an action in an external service."
description_ar: "قم بتوصيل Claude بالتطبيقات الخارجية مثل Gmail، Slack، GitHub، وما إلى ذلك. استخدم مهارة عندما يريد المستخدم إرسال بريد إلكتروني، أو إنشاء سؤال، أو نشر رسالة، أو تنفيذ إجراء في خدمة خارجية."
description_ms: "Sambungkan Claude ke aplikasi luaran seperti Gmail, Slack, GitHub. Gunakan Kemahiran ini apabila pengguna ingin menghantar e-mel, mencipta isu, menyiarkan mesej atau melakukan tindakan dalam perkhidmatan luaran."
description_vi: "Kết nối Claude với các ứng dụng bên ngoài như Gmail, Slack, GitHub. Dùng Kỹ năng này khi người dùng muốn gửi email, tạo vấn đề, đăng tin nhắn hoặc thực hiện hành động trong dịch vụ bên ngoài."

---

# Connect Apps

Connect Claude to 1000+ apps. Actually send emails, create issues, post messages - not just generate text about it.

## Quick Start

### Step 1: Install the Plugin

```
/plugin install composio-toolrouter
```

### Step 2: Run Setup

```
/composio-toolrouter:setup
```

This will:
- Ask for your free API key (get one at [platform.composio.dev](https://platform.composio.dev/?utm_source=Github&utm_content=AwesomeSkills))
- Configure Claude's connection to 1000+ apps
- Take about 60 seconds

### Step 3: Try It!

After setup, restart Claude Code and try:

```
Send me a test email at YOUR_EMAIL@example.com
```

If it works, you're connected!

## What You Can Do

| Ask Claude to... | What happens |
|------------------|--------------|
| "Send email to sarah@acme.com about the launch" | Actually sends the email |
| "Create GitHub issue: fix login bug" | Creates the issue |
| "Post to Slack #general: deploy complete" | Posts the message |
| "Add meeting notes to Notion" | Adds to Notion |

## Supported Apps

**Email:** Gmail, Outlook, SendGrid
**Chat:** Slack, Discord, Teams, Telegram
**Dev:** GitHub, GitLab, Jira, Linear
**Docs:** Notion, Google Docs, Confluence
**Data:** Sheets, Airtable, PostgreSQL
**And 1000+ more...**

## How It Works

1. You ask Claude to do something
2. Composio Tool Router finds the right tool
3. First time? You'll authorize via OAuth (one-time)
4. Action executes and returns result

## Troubleshooting

- **"Plugin not found"** → Make sure you ran `/plugin install composio-toolrouter`
- **"Need to authorize"** → Click the OAuth link Claude provides, then say "done"
- **Action failed** → Check you have permissions in the target app

---

<p align="center">
  <b>Join 20,000+ developers building agents that ship</b>
</p>

<p align="center">
  <a href="https://platform.composio.dev/?utm_source=Github&utm_content=AwesomeSkills">
    <img src="https://img.shields.io/badge/Get_Started_Free-4F46E5?style=for-the-badge" alt="Get Started"/>
  </a>
</p>
