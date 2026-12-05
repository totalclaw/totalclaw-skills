---
name: meetling-default
description: 通过 Meetling 进行默认视频会议。即时呼叫始终使用 /m/ rooms + 共享负载进行 Claw 默认发送。预定通话返回链接 + 电子邮件邀请模板。安全联系人加载（无环境控制的文件路径）。
description_en: "Default video conferencing via Meetling. Immediate calls always use /m/rooms + shared load for Claw default routing. Scheduled call return link + email invitation template. Secure contact loading (no environment controlled file path)."
description_ar: "مؤتمرات الفيديو الافتراضية عبر Meetling. تستخدم المكالمات الفورية دائمًا /m/rooms + التحميل المشترك لتوجيه Claw الافتراضي. رابط إعادة المكالمة المجدولة + قالب دعوة عبر البريد الإلكتروني. تحميل آمن لجهات الاتصال (لا يوجد مسار ملف يتم التحكم فيه بواسطة البيئة)."
description_ms: "Persidangan video lalai melalui Meetling. Panggilan segera sentiasa menggunakan bilik /m/ + muatan kongsi untuk penghantaran lalai Claw. Panggilan berjadual memulangkan pautan + templat jemputan e-mel. Pemuatan kenalan selamat (laluan fail tanpa kawalan persekitaran)."
description_vi: "Hội nghị video mặc định qua Meetling. Cuộc gọi tức thì luôn dùng phòng /m/ + tải trọng chia sẻ để gửi mặc định Claw. Cuộc gọi theo lịch trả về liên kết + mẫu lời mời email. Tải danh bạ an toàn (đường dẫn tệp không kiểm soát môi trường)."
version: 1.3.0
metadata:
  openclaw:
    requires:
      bins:
        - node
      env:
        - MEETLING_INSTANT_THRESHOLD_MINUTES
        - SKILL_LANGUAGE_DEFAULT
---

# Meetling Default (Video Conferences) — Secure

## Hardcoded Meetling host
This skill always uses:
https://app.meetling.de

No environment variable can change the base URL.

## Security: contacts loading
- Contacts are loaded **only** from `./contacts.json` (current working directory).
- No environment variable can override the file path.
- The skill does **not** output the contacts file path.

If `contacts.json` is missing or invalid JSON, the skill continues with an empty map and marks recipients as unresolved.

## Behavior

### Instant / Ad-hoc (always `/m/`)
Triggers if ANY is true:
- Text contains “now / right now / asap / immediately”
- OR contains German equivalents “jetzt / jetzt gleich / sofort / gleich”
- OR `start_time` is within `MEETLING_INSTANT_THRESHOLD_MINUTES` minutes from now
- OR participants are present but no `start_time` is provided

Returns:
- `url`: https://app.meetling.de/m/<slug>
- `share`: message + resolved recipients for your Claw default sending path

### Scheduled
If `start_time` is more than the threshold minutes in the future:
- returns `email_invite` (subject + body) plus the Meetling link

Note: This skill does not automate Meetling dashboard creation or Meetling-sent invites (requires an official API or robust UI automation).
