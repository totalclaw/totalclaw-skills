---
name: playwright-browser
description: |
  使用 Playwright Chromium 在 Clawdbot 中设置无头浏览器自动化。在为 WSL/Linux 环境配置浏览器工具、安装浏览器依赖项或启用无头 Web 自动化时使用。处理 Chromium 安装、系统库依赖项和 Clawdbot 浏览器配置。
description_en: "Set up headless browser automation in Clawdbot using Playwright Chromium. Use when configuring browser tools for WSL/Linux environments, installing browser dependencies, or enabling headless web automation. Handles Chromium installation, system library dependencies, and Clawdbot browser configuration."
description_ar: "أعد أتمتة المتصفح بلا واجهة في Clawdbot باستخدام Playwright Chromium. يُستخدم عند تكوين أدوات المتصفح لبيئات WSL/Linux أو تثبيت تبعيات المتصفح أو تمكين أتمتة الويب بلا واجهة. تعامل مع تثبيت Chromium وتبعيات مكتبات النظام وتكوين متصفح Clawdbot."
description_ms: "Gunakan Playwright Chromium untuk automasi pelayar tanpa kepala Tetapan dalam Clawdbot. Gunakan apabila mengkonfigurasi alat pelayar untuk persekitaran WSL/Linux, memasang kebergantungan pelayar atau mendayakan automasi web tanpa kepala. Uruskan pemasangan Chromium, kebergantungan pustaka sistem dan konfigurasi pelayar Clawdbot."
description_vi: "Sử dụng Playwright Chromium để tự động hóa trình duyệt không giao diện trong Clawdbot. Sử dụng khi cấu hình công cụ trình duyệt cho môi trường WSL/Linux, cài đặt phụ thuộc trình duyệt hoặc bật tự động hóa web không giao diện. Xử lý cài đặt Chromium, phụ thuộc thư viện hệ thống và cấu hình trình duyệt Clawdbot."

---

# Playwright Browser Setup

Configure Clawdbot's browser tool to use Playwright-managed Chromium for headless automation in WSL/Linux environments.

## Quick Setup

Run the setup script to install everything:

```bash
./scripts/setup.sh
```

This will:
1. Install Playwright and Chromium
2. Install required system libraries (requires sudo)
3. Patch Clawdbot config to use the Playwright browser

## Manual Setup

### 1. Install Playwright Chromium

```bash
npx playwright install chromium
```

### 2. Install System Dependencies

Chromium requires NSS and ALSA libraries:

```bash
# Ubuntu/Debian
sudo apt-get install -y libnss3 libasound2t64

# If libasound2t64 doesn't exist (older Ubuntu):
sudo apt-get install -y libnss3 libasound2
```

### 3. Find Chromium Path

```bash
find ~/.cache/ms-playwright -name "chrome" -path "*/chrome-linux64/*" 2>/dev/null | head -1
```

### 4. Configure Clawdbot

Patch the gateway config:

```bash
clawdbot config patch '{"browser": {"executablePath": "<path-from-step-3>", "headless": true, "noSandbox": true}}'
```

Or use the provided script:

```bash
./scripts/configure-clawdbot.sh
```

## Verification

Test the browser works:

```bash
~/.cache/ms-playwright/chromium-*/chrome-linux64/chrome --headless --no-sandbox --disable-gpu --dump-dom https://example.com
```

## Notes

- `noSandbox: true` is required for WSL/container environments
- `headless: true` runs without a visible window (faster, no display needed)
- For visible browser, set `headless: false` and ensure WSLg or X11 is configured
