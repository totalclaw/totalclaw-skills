---
name: taildrop
description: 将文件从 Tailscale Taildrop 收件箱下载到本地存储。当用户想要检索通过 Tailscale 发送的文件或提及 Taildrop 时使用。
description_en: "Download files from the Tailscale Taildrop inbox to local storage. Used when the user wants to retrieve a file sent via Tailscale or mention Taildrop."
description_ar: "قم بتنزيل الملفات من صندوق الوارد Tailscale Taildrop إلى وحدة التخزين المحلية. يُستخدم عندما يريد المستخدم استرداد ملف تم إرساله عبر Tailscale أو الإشارة إلى Taildrop."
description_ms: "Muat turun fail daripada peti masuk Tailscale Taildrop ke storan setempat. Gunakan apabila pengguna ingin mendapatkan semula fail yang dihantar melalui Tailscale atau menyebut Taildrop."
description_vi: "Tải tệp từ hộp thư đến Tailscale Taildrop về lưu trữ cục bộ. Dùng khi người dùng muốn truy xuất tệp đã gửi qua Tailscale hoặc nhắc đến Taildrop."

---

# Taildrop File Retrieval

Download files from Tailscale's Taildrop inbox to your local Downloads folder.

## Quick Usage

```bash
~/clawd/skills/taildrop/scripts/taildrop-get.sh
```

This will:
- Check for files in the Taildrop inbox
- Download them to `~/Downloads/`
- Handle filename conflicts (skip duplicates by default)
- Report what was downloaded

## Options

```bash
# Download to a custom directory
~/clawd/skills/taildrop/scripts/taildrop-get.sh /path/to/directory

# Overwrite existing files
~/clawd/skills/taildrop/scripts/taildrop-get.sh --overwrite

# Rename duplicates
~/clawd/skills/taildrop/scripts/taildrop-get.sh --rename
```

## Prerequisites

- Tailscale must be installed and running
- User must be set as Tailscale operator (run once): `sudo tailscale set --operator=$USER`
- Otherwise, sudo is required for each download

## Notes

- Unlike macOS/Windows, Linux Tailscale doesn't auto-save Taildrop files
- Files stay in the inbox until manually retrieved
- The script can run in loop mode to auto-receive files as they arrive
