---
name: flomo-notes
description: 通过 Flomo 收件箱 Webhook 将笔记保存到 Flomo。当用户说“保存到 flomo”、“记录到 flomo”、“flomo 笔记”或要求在 flomo 中存储笔记时使用。
description_en: >-
  Save notes to Flomo via the Flomo Inbox webhook. Used when the user says "save to flomo", "record to flomo", "flomo notes" or asks for notes to be stored in flomo.
description_ar: >-
  احفظ الملاحظات في Flomo عبر خطاف الويب الخاص بـ Flomo Inbox. يُستخدم عندما يقول المستخدم "حفظ في flomo"، أو "التسجيل في flomo"، أو "ملاحظات flomo" أو يطلب تخزين الملاحظات في flomo.
description_ms: >-
  Simpan nota ke Flomo melalui Webhook Peti Masuk Flomo. Gunakan apabila pengguna berkata "simpan ke flomo", "rekod ke flomo", "nota flomo" atau meminta untuk menyimpan nota dalam flomo.
description_vi: >-
  Lưu ghi chú vào Flomo qua Webhook hộp thư đến Flomo. Dùng khi người dùng nói "lưu vào flomo", "ghi vào flomo", "ghi chú flomo" hoặc yêu cầu lưu ghi chú trong flomo.

---

# flomo-notes

Save notes to [Flomo](https://flomoapp.com/) using a single webhook POST.

## Setup

Provide your Flomo inbox webhook URL via environment variable:

- `FLOMO_WEBHOOK_URL` (required), example:
  `https://flomoapp.com/iwh/XXXXXXXX`

You can set it either:

1) In `~/.openclaw/openclaw.json` (recommended):

```json5
{
  skills: {
    entries: {
      "flomo-notes": {
        env: {
          FLOMO_WEBHOOK_URL: "https://flomoapp.com/iwh/XXXXXXXX"
        }
      }
    }
  }
}
```

2) Or in your shell/service environment:

```bash
export FLOMO_WEBHOOK_URL="https://flomoapp.com/iwh/XXXXXXXX"
```

## How the skill works

When triggered, run:

```bash
bash scripts/save_to_flomo.sh "<note text>"
```

## Example prompts (to trigger)

- `save to flomo: buy milk, eggs`
- `记录到 flomo：下周美股大事件...`

## Script manual test

```bash
FLOMO_WEBHOOK_URL="https://flomoapp.com/iwh/XXXXXXXX" \
  bash scripts/save_to_flomo.sh "hello from openclaw"
```

## Security

Treat the webhook URL like a secret: anyone with it can post into your Flomo inbox.
