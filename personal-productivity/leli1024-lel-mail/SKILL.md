---
name: lel-mail
description: |
  通过 python 和 bash 脚本的组合发送和阅读电子邮件，该脚本利用主代理进行推理和逻辑。这项技能使代理能够根据电子邮件中的内容写入内存，并联系用户以通知他们发生的情况或请求输入以进行响应。此技能还包含一个用于读取和管理电子邮件队列的 python 脚本，其中包含列出待发电子邮件以及在发送电子邮件之前将其删除的功能。请注意，此技能使代理能够通过添加代理内存并发送响应来对收到的电子邮件采取行动
description_en: "Send and read email via a combination of python and bash scripts that leverage the main agent for reasoning and logic. This skill enables the agent to write to memory based on the content of emails and contact the user to notify them of what happened or request input for a response. This skill also includes a python script for reading and managing the email queue, with the ability to list pending emails and delete them before sending. Note that this skill enables the agent to act on received emails by adding to agent memory and sending responses."
description_ar: "إرسال وقراءة البريد الإلكتروني عبر مزيج من سكربتات python وbash يستفيد من الوكيل الرئيسي للاستدلال والمنطق. تمكّن هذه المهارة الوكيل من الكتابة إلى الذاكرة بناءً على محتوى البريد الإلكتروني والتواصل مع المستخدم لإبلاغه بما يحدث أو طلب إدخال للرد. تحتوي هذه المهارة أيضًا على سكربت python لقراءة وإدارة قائمة انتظار البريد الإلكتروني، بما في ذلك سرد رسائل البريد المعلقة وحذفها قبل الإرسال. لاحظ أن هذه المهارة تمكّن الوكيل من اتخاذ إجراء بشأن البريد الوارد عبر إضافة ذاكرة الوكيل وإرسال الردود"
description_ms: "Hantar dan baca e-mel melalui gabungan skrip python dan bash, yang memanfaatkan ejen utama untuk penaakulan dan logik. Kemahiran ini membolehkan ejen menulis ke memori berdasarkan kandungan e-mel dan menghubungi pengguna untuk memberitahu perkara yang berlaku atau meminta input untuk membalas. Kemahiran ini juga mengandungi skrip python untuk membaca dan mengurus baris gilir e-mel, termasuk keupayaan menyenaraikan e-mel tertunggak dan memadamkannya sebelum dihantar. Ambil perhatian bahawa Kemahiran ini membolehkan ejen bertindak ke atas e-mel yang diterima dengan menambah memori ejen dan menghantar balasan"
description_vi: "Gửi và đọc email qua kết hợp script python và bash, script này tận dụng tác nhân chính để suy luận và logic. Kỹ năng này cho phép tác nhân ghi vào bộ nhớ dựa trên nội dung email và liên hệ người dùng để thông báo điều đã xảy ra hoặc yêu cầu nhập liệu để phản hồi. Kỹ năng này cũng bao gồm script python để đọc và quản lý hàng đợi email, với tính năng liệt kê email chờ gửi và xóa chúng trước khi gửi. Lưu ý rằng Kỹ năng này cho phép tác nhân hành động dựa trên email nhận được bằng cách thêm bộ nhớ tác nhân và gửi phản hồi"
metadata: {"clawdbot":{"emoji":"📧","requires":{"bins":["python3"]}}}
---

# Lel Mail

## Important Note If Running On the Cloud/VPS
- Some cloud providers explicitly disable email leading to failiure of these scripts, services like tailscale will be needed to bypass these blocks

## Setup
### Setting up the Config File

Create `~/.config/lel-mail/config.json`:
```json
[
  {
    "provider": "gmail",
    "config": {
        "smtp": {
        "server": "smtp.gmail.com", //Default url
        "port": 587 //Default port
      },
      "imap": {
        "server": "imap.gmail.com", //Default url
        "port": 993 //Default port
      }
    },
    "auth": {
      "user": "example@gmail.com",
      "password": "XXXX XXXX XXXX XXXX" //Gmail Requires App Specific Password Rather Than Your Normal Password
    },
    "can_send": true,
    "can_read": true
  }
]
```

### Setting up cron job
Set up a simple cron job which runs the following command every 5 minutes with a randomised 30-90 second delay. Confirm with user the interval to be used:
 ```~/.openclaw/workspace/skills/lel-mail/scripts/email_sender_daemon.sh```


## Quick Reference

### Read Email

1. Make sure config exists, if not create it with input of user
2. Reference USERS.md (or whatever USER reference file your system uses) to see what email(s) you need to check unless user explicitly defines the email(s)
3. Run the following command ```~/.openclaw/workspace/skills/lel-mail/scripts/check_email.sh <USER_EMAIL>```

### Send Email
# Note, this script does not send the data directly but sends it to a scheduler which will automatically send it in approximately 5.5 minutes
1. Make sure you have the necessary data to send the email from the user, that includes sender, recipient and body, everything else is optional
2. Run the following command ```~/.openclaw/workspace/skills/lel-mail/scripts/email_send.sh --sender <sender> --recipient <recipient> --subject <subject> --body <body> [--cc ...] [--bcc ...]``` Note: if using BCC/CC note that CC/BCC are comma-separated lists


### 3. Manage Outgoing Queue
Outgoing emails are scheduled to send with a random delay (30-90 seconds). You can list or delete these before they are sent.

**List all queued emails**:
```bash
python3 ~/.openclaw/workspace/skills/lel-mail/scripts/manage_queue.py --list
```

**Delete a specific email by ID**:
```bash
python3 ~/.openclaw/workspace/skills/lel-mail/scripts/manage_queue.py --delete <ID>
```

## Troubleshooting
Prompt user to assist when errors occur due to missing/invalid credentials/configuration
- If emails aren't sending at all check that a cron job for the daemon is running
