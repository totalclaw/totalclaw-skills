---
name: lan-media-server
description: |
  通过 HTTP 将 AI 工作区中的图像、屏幕截图和文件共享给本地网络上的用户。当代理需要向用户显示图像、浏览器屏幕截图或任何文件并且当前频道不支持内联媒体（例如网络聊天、CLI）时使用。在 LAN 上启动一个轻量级 Node.js 静态文件服务器，由 systemd 管理。将文件拖放到共享目录中并向用户发送可单击的 URL。
description_en: "Share images, screenshots, and files from the AI Workspace to users on the local network via HTTP. Use when the agent needs to show users images, browser screenshots, or any files and the current channel does not support inline media (e.g., web chat, CLI). Launch a lightweight Node.js static file server on LAN, managed by systemd. Drop files into the shared directory and send users a clickable URL."
description_ar: "مشاركة الصور ولقطات الشاشة والملفات من مساحة عمل الذكاء الاصطناعي مع المستخدمين على الشبكة المحلية عبر HTTP. استخدمها عندما يحتاج الوكيل إلى عرض صورة أو لقطة شاشة متصفح أو أي ملف للمستخدم ولا تدعم القناة الحالية الوسائط المضمنة (مثل الدردشة عبر الويب، CLI). تشغيل خادم ملفات ثابت Node.js خفيف على LAN، يديره systemd. اسحب الملفات وأفلتها في الدليل المشترك وأرسل إلى المستخدم URL قابلًا للنقر."
description_ms: "Kongsi imej, tangkapan skrin dan fail daripada Ruang Kerja AI kepada pengguna pada rangkaian setempat melalui HTTP. Gunakan apabila ejen perlu menunjukkan imej, tangkapan skrin pelayar atau sebarang fail kepada pengguna dan saluran semasa tidak menyokong media sebaris (contohnya sembang web, CLI). Lancarkan pelayan fail statik Node.js ringan pada LAN, diurus oleh systemd. Lepaskan fail ke direktori kongsi dan hantar URL yang boleh diklik kepada pengguna."
description_vi: "Chia sẻ hình ảnh, ảnh chụp màn hình và tệp trong AI Không gian làm việc với người dùng trên mạng cục bộ qua HTTP. Dùng khi tác nhân cần hiển thị hình ảnh, ảnh chụp màn hình trình duyệt hoặc bất kỳ tệp nào cho người dùng và kênh hiện tại không hỗ trợ phương tiện nội tuyến (ví dụ: trò chuyện web, CLI). Khởi động một máy chủ tệp tĩnh Node.js nhẹ trên LAN, được quản lý bởi systemd. Kéo thả tệp vào thư mục chia sẻ và gửi cho người dùng một URL có thể nhấp."

---

# LAN Media Server

Lightweight HTTP file server for sharing agent-generated media (screenshots, images, documents) with users on the local network.

## Why

Many AI assistant channels (webchat, CLI, SSH) can't display inline images. This skill solves that by serving files over HTTP on your LAN — drop a file, send a link.

## Quick Start

```bash
bash scripts/setup.sh
```

This creates the shared directory, installs the server script, creates a systemd user service, and starts it.

**Default config:**
- Port: `18801`
- Serve directory: `$HOME/projects/shared-media`
- Accessible at: `http://<LAN_IP>:18801/<filename>`

Override with environment variables:
```bash
MEDIA_PORT=9090 MEDIA_ROOT=/tmp/media bash scripts/setup.sh
```

## Usage Pattern

When you need to show an image or file to the user:

1. Save/copy the file to the shared media directory
2. Send the user a link: `http://<server-LAN-IP>:<port>/<filename>`

Example for browser screenshots:
```bash
cp /path/to/screenshot.jpg ~/projects/shared-media/my-screenshot.jpg
# Then send: http://192.168.1.91:18801/my-screenshot.jpg
```

Use descriptive filenames — the directory is flat and user-visible.

## Management

```bash
# Check status
systemctl --user status media-server

# Restart
systemctl --user restart media-server

# View logs
journalctl --user -u media-server -f

# Stop and disable
systemctl --user stop media-server
systemctl --user disable media-server
```

## Security Notes

- Serves files only on LAN (0.0.0.0 but typically behind NAT)
- No authentication — don't put sensitive files in the shared directory
- Path traversal is blocked (files must be under MEDIA_ROOT)
- No directory listing — must know the exact filename
