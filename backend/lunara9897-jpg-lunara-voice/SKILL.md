---
name: lunara-voice
description: Lunara Voice OpenClaw 插件捆绑包，包含安装和发布帮助程序
description_en: "Lunara Voice OpenClaw plug-in bundle containing installation and publishing helpers"
description_ar: "Lunara Voice OpenClaw حزمة المكونات الإضافية التي تحتوي على مساعدي التثبيت والنشر"
description_ms: "Pakej pemalam Lunara Voice OpenClaw dengan pembantu pemasangan dan penerbitan"
description_vi: "Gói plugin Lunara Voice OpenClaw, bao gồm trình trợ giúp cài đặt và phát hành"
metadata: {"openclaw": {"always": true, "emoji": "📞", "homepage": "https://lunaravox.com"}}
---

# Lunara Voice Bundle

This skill bundle ships everything needed to install and run the Lunara Voice plugin locally.

## What is included

- `plugin/` — full copy of the OpenClaw plugin source
- `scripts/install-plugin.sh` — local install helper
- `references/PUBLISH.md` — release and ClawHub publish steps

## Install plugin from this bundle

Run:

```bash
bash {baseDir}/scripts/install-plugin.sh
```

Then restart Gateway.

## Configure plugin

Set plugin config in `~/.openclaw/openclaw.json`:

```json
{
  "plugins": {
    "entries": {
      "lunara-voice": {
        "enabled": true,
        "config": {
          "apiBaseUrl": "https://your-server.herokuapp.com",
          "apiKey": "lnr_live_KEYID_SECRET",
          "userEmail": "user@example.com"
        }
      }
    }
  }
}
```

## Verify

```bash
openclaw plugins list
openclaw plugins info lunara-voice
openclaw plugins doctor
```
