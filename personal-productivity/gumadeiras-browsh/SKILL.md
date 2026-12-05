---
name: browsh
description: 现代基于文本的浏览器。使用无头 Firefox 在终端中呈现网页。
description_en: "Modern text-based browser. Use headless Firefox to render web pages in the terminal."
description_ar: "متصفح حديث يعتمد على النصوص. استخدم Firefox بدون رأس لعرض صفحات الويب في الجهاز."
description_ms: "Pelayar berasaskan teks moden. Memaparkan halaman web dalam terminal menggunakan Firefox tanpa kepala."
description_vi: "Trình duyệt dựa trên văn bản hiện đại. Hiển thị trang web trong terminal bằng Firefox không giao diện."
metadata: {"clawdbot":{"emoji":"🌐","requires":{"bins":["browsh","firefox"]}}}
---

# Browsh

A fully-modern text-based browser. It renders stories and videos, filters ads, and saves bandwidth.

## Prerequisites
- `browsh` binary must be in PATH.
- `firefox` binary must be in PATH (Browsh uses it as a headless backend).

**Local Setup (if installed in `~/apps`):**
Ensure your PATH includes the installation directories:
```bash
export PATH=$HOME/apps:$HOME/apps/firefox:$PATH
```

## Usage

Start Browsh:
```bash
browsh
```

Open a specific URL:
```bash
browsh --startup-url https://google.com
```

**Note:** Browsh is a TUI application. Run it inside a PTY session (e.g., using `tmux` or the `process` tool with `pty=true`).
