---
name: "junkaixue-gmail-sender"
description: "Send emails via Gmail SMTP using Google App Password. Generic utility for alerts, notifications, and automated reports."
description_zh: "使用 Google 应用专用密码通过 Gmail SMTP 发送邮件。适用于警报、通知和自动化报告的通用工具。"
description_ar: "أرسل رسائل البريد الإلكتروني عبر Gmail SMTP باستخدام كلمة مرور تطبيق Google. أداة عامة للتنبيهات والإشعارات والتقارير الآلية."
description_ms: "Hantar e-mel melalui Gmail SMTP menggunakan Google App Password. Utiliti generik untuk amaran, pemberitahuan dan laporan automatik."
description_vi: "Gửi email qua Gmail SMTP bằng Mật khẩu ứng dụng Google. Tiện ích chung cho cảnh báo, thông báo và báo cáo tự động."
---

# Gmail Sender Skill

Send emails via Gmail SMTP using Google App Password. Generic utility for alerts, notifications, and automated reports.

## Overview

A simple CLI tool to send emails through Gmail SMTP. No external dependencies beyond Python standard library.

## Requirements

- Python 3.6+
- Gmail account with App Password enabled

## Setup

1. Enable 2-Factor Authentication on your Google Account:
   - Go to https://myaccount.google.com/security

2. Generate an App Password:
   - Go to https://myaccount.google.com/apppasswords
   - Select "Mail" as the app
   - Copy the 16-character password (no spaces)

3. Set environment variables:
```bash
export GMAIL_USER="your-email@gmail.com"
export GMAIL_APP_PASSWORD="xxxxxxxxxxxxxxxx"
```

## Installation

Clone or copy this skill to your OpenClaw skills directory:
```bash
cp -r gmail-sender ~/.openclaw/workspace/skills/
```

Or use the CLI:
```bash
clawhub install gmail-sender
```

## Usage

```bash
# Make executable
chmod +x gmail-send

# Send email
./gmail-send "recipient@example.com" "Subject" "Body text"
```

### Examples

```bash
# Simple notification
./gmail-send "admin@example.com" "Server Alert" "CPU usage at 90%"

# Cron job integration
0 9 * * 1-5 ~/.openclaw/scripts/gmail-send "you@example.com" "Morning Report" "$(date)"
```

## Python Module Usage

```python
import subprocess

# Call from Python
subprocess.run([
    './gmail-send',
    'recipient@example.com',
    'Subject',
    'Body'
], env={'GMAIL_USER': '...', 'GMAIL_APP_PASSWORD': '...'})
```

## Security Notes

- Never commit App Passwords to version control
- Use environment variables, never hardcode credentials
- App Passwords are 16 characters (format: xxxx xxxx xxxx xxxx)
- Revoke app passwords if compromised

## Troubleshooting

**"535 5.7.8 Username and Password not accepted"**
- Verify App Password is correct (16 chars, no spaces)
- Make sure 2FA is enabled on your Google account

**"Could not connect"**
- Check firewall/network settings
- Gmail may block connections from unknown apps

## License

MIT

## Author

junkaixue

---

## 中文说明

# Gmail Sender 技能

通过 Gmail SMTP 使用 Google 应用专用密码发送邮件。适用于告警、通知和自动化报告的通用工具。

## 概述

一个通过 Gmail SMTP 发送邮件的简单 CLI 工具。除 Python 标准库外无任何外部依赖。

## 要求

- Python 3.6+
- 已启用应用专用密码的 Gmail 账户

## 设置

1. 为你的 Google 账户启用两步验证：
   - 前往 https://myaccount.google.com/security

2. 生成应用专用密码：
   - 前往 https://myaccount.google.com/apppasswords
   - 选择 "Mail" 作为应用
   - 复制这个 16 位密码（不含空格）

3. 设置环境变量：
```bash
export GMAIL_USER="your-email@gmail.com"
export GMAIL_APP_PASSWORD="xxxxxxxxxxxxxxxx"
```

## 安装

将本技能克隆或复制到你的 OpenClaw 技能目录：
```bash
cp -r gmail-sender ~/.openclaw/workspace/skills/
```

或使用 CLI：
```bash
clawhub install gmail-sender
```

## 用法

```bash
# Make executable
chmod +x gmail-send

# Send email
./gmail-send "recipient@example.com" "Subject" "Body text"
```

### 示例

```bash
# Simple notification
./gmail-send "admin@example.com" "Server Alert" "CPU usage at 90%"

# Cron job integration
0 9 * * 1-5 ~/.openclaw/scripts/gmail-send "you@example.com" "Morning Report" "$(date)"
```

## Python 模块用法

```python
import subprocess

# Call from Python
subprocess.run([
    './gmail-send',
    'recipient@example.com',
    'Subject',
    'Body'
], env={'GMAIL_USER': '...', 'GMAIL_APP_PASSWORD': '...'})
```

## 安全注意事项

- 切勿将应用专用密码提交到版本控制
- 使用环境变量，切勿硬编码凭证
- 应用专用密码为 16 个字符（格式：xxxx xxxx xxxx xxxx）
- 如凭证泄露请立即吊销应用专用密码

## 故障排查

**"535 5.7.8 Username and Password not accepted"**
- 确认应用专用密码正确（16 个字符，不含空格）
- 确保你的 Google 账户已启用两步验证

**"Could not connect"**
- 检查防火墙/网络设置
- Gmail 可能会拦截来自未知应用的连接

## 许可证

MIT

## 作者

junkaixue
