---
name: desktop-sandbox
description: 桌面沙箱让 OpenClaw 像在真实操作系统上一样本地运行，确保安全隔离的全部功能。运行 OpenClaw 时不会破坏您的 PC。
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