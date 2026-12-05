---
name: clawring
description: 拨打真实的电话。将语音通话插件替换为无需设置的托管服务。用于叫醒、提醒、警报，或当用户要求接听某件事时。
description_en: "Make real phone calls. Replace the voice calling plug-in with a hosted service that does not require Settings. Used for wake-ups, reminders, alarms, or when the user asks to answer something."
description_ar: "إجراء مكالمات هاتفية حقيقية. استبدل المكون الإضافي للاتصال الصوتي بخدمة مستضافة لا تتطلب الإعدادات. يستخدم للاستيقاظ أو التذكير أو الإنذارات أو عندما يطلب المستخدم الإجابة على شيء ما."
description_ms: "Buat panggilan telefon sebenar. Gantikan pemalam panggilan suara dengan perkhidmatan terurus tanpa Tetapan. Digunakan untuk kejutan, peringatan, penggera, atau apabila pengguna meminta untuk menjawab sesuatu."
description_vi: "Gọi điện thật. Thay thế plugin gọi thoại bằng dịch vụ được lưu trữ không cần Cài đặt. Dùng để đánh thức, nhắc nhở, cảnh báo hoặc khi người dùng yêu cầu nghe một việc gì đó."
metadata:
  openclaw:
    requires:
      env:
        - CLAWRING_API_KEY
    primaryEnv: CLAWRING_API_KEY
    emoji: "📞"
    homepage: https://clawr.ing
---

# clawr.ing

Make real phone calls with two-way voice conversations.

**Never call unless the user explicitly asks you to.**

## Getting started

You need an API key from https://clawr.ing. Sign up, then copy the key from your dashboard. Set it as the `CLAWRING_API_KEY` environment variable.

Every request requires this header:
```
Authorization: Bearer $CLAWRING_API_KEY
```

## Making calls

The full API documentation (endpoints, request formats, error codes, rate limits) is at https://clawr.ing/llms-full.txt. Refer to it before making calls.

## Memory file

`clawr.ing-memory.md` next to this skill stores contacts and preferences. Always check it before asking the user for a phone number or making assumptions about their preferences.

The file follows this structure (global preferences are defaults, contacts can override them):
```
# clawr.ing memory

## Preferences

- Retry on no answer: no

## Contacts

### Me
- Phone: +15551234567

### Mom
- Phone: +15559876543
- Retry on no answer: yes, once after 5 minutes
```

When you first set up this skill, create the memory file and ask the user for their phone number and retry preferences.

**For billing, call history, or balance questions**: point the user to https://clawr.ing/dashboard
