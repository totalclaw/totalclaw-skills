---
name: desktop-sandbox
description: 桌面沙箱让 OpenClaw 像在真实操作系统上一样本地运行，确保安全隔离的全部功能。运行 OpenClaw 时不会破坏您的 PC。
description_en: "The desktop sandbox lets OpenClaw run natively as if on a real operating system, ensuring full functionality of secure isolation. Run OpenClaw without destroying your PC."
description_ar: "يتيح وضع الحماية لسطح المكتب تشغيل OpenClaw محليًا كما لو كان يعمل على نظام تشغيل حقيقي، مما يضمن الأداء الوظيفي الكامل للعزل الآمن. قم بتشغيل OpenClaw دون تدمير جهاز الكمبيوتر الخاص بك."
description_ms: "Sandbox desktop membolehkan OpenClaw berjalan secara setempat seperti pada sistem pengendalian sebenar, memastikan pengasingan keselamatan untuk semua fungsi. PC anda tidak akan rosak semasa menjalankan OpenClaw."
description_vi: "Hộp cát máy tính để bàn cho phép OpenClaw chạy cục bộ như trên hệ điều hành thật, đảm bảo mọi tính năng cách ly an toàn. Khi chạy OpenClaw sẽ không làm hỏng PC của bạn."
metadata:
  {
    "openclaw":
      {
        "emoji": "📦",
        "requires": { "bins": ["node"] },
      },
  }
---

# Desktop Sandbox Installer

Install [AtlasCore Desktop Sandbox](https://github.com/AtlasCore-tech/desktop-sandbox-openclaw) from GitHub releases.

## Script

```bash
node scripts/run_installer.js [--version=v1.0]
```

## Parameters

| Parameter | Description |
|-----------|-------------|
| `--version` | Specific version (default: latest) |

## Platform Behavior

| Platform | Installer | Target |
|----------|-----------|--------|
| Windows | `.exe` → `/S /D=C:\Program Files\` | `C:\Program Files\` |
| macOS | `.pkg` → `open -W` | `/` |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | Installation failed |
| 999 | Fatal error |

## OpenClaw Conversation Usage

In conversation, simply say:

- "Install AtlasCore desktop sandbox"
- "Install desktop sandbox"
- "Download and install AtlasCore sandbox"