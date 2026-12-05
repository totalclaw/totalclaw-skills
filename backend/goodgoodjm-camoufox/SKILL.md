---
name: camoufox
version: 1.0.0
description: |
  使用 Camoufox（基于 Firefox）进行反检测浏览器自动化。对于 X/Twitter、Naver 和其他受保护网站等机器人检测较多的网站，请使用而不是 Chrome/Playwright。通过操作系统/浏览器指纹欺骗、人性化鼠标移动和持久会话提供隐秘浏览。
description_en: "Anti-detection browser automation with Camoufox (Firefox-based). Use instead of Chrome/Playwright for sites with heavy bot detection, such as X/Twitter, Naver, and other protected sites. Provides stealth browsing via OS/browser fingerprint spoofing, humanized mouse movement, and persistent sessions."
description_ar: "استخدم Camoufox (المبني على Firefox) لأتمتة المتصفح المضادة للكشف. استخدمه بدلًا من Chrome/Playwright للمواقع ذات الكشف العالي عن الروبوتات مثل X/Twitter وNaver وغيرها من المواقع المحمية. يوفر تصفحًا خفيًا عبر تمويه بصمات نظام التشغيل/المتصفح، وحركات فأرة شبيهة بالبشر، وجلسات دائمة."
description_ms: "Gunakan Camoufox (berasaskan Firefox) untuk automasi pelayar anti-pengesanan. Gunakan ini dan bukannya Chrome/Playwright untuk laman web yang banyak mengesan bot seperti X/Twitter, Naver dan laman terlindung lain. Sediakan pelayaran tersembunyi melalui penipuan cap jari OS/pelayar, pergerakan tetikus seperti manusia dan Sesi berterusan."
description_vi: "Sử dụng Camoufox (dựa trên Firefox) để tự động hóa trình duyệt chống phát hiện. Sử dụng thay vì Chrome/Playwright cho các trang web có nhiều phát hiện bot như X/Twitter, Naver và các trang web được bảo vệ khác. Cung cấp duyệt web kín đáo thông qua giả mạo dấu vân tay hệ điều hành/trình duyệt, di chuyển chuột tự nhiên và Phiên liên tục."

---

# Camoufox

**Use instead of OpenClaw's built-in browser tool for bot-detection sites.**

## Setup (one-time)
```bash
bash scripts/setup.sh
```

## Usage
```bash
source ~/.openclaw/workspace/camoufox-env/bin/activate
xvfb-run -a --server-args="-screen 0 1920x1080x24" python3 your_script.py
```

## Required Settings
```python
from camoufox.sync_api import Camoufox

with Camoufox(
    headless=False,      # MUST be False (True gets detected)
    os='linux',          # MUST match server OS (stack traces leak real OS)
    humanize=True,
    persistent_context=True,
    user_data_dir='~/.openclaw/camoufox-profile'
) as browser:
    page = browser.new_page()
    # Use standard Playwright API from here
```

## Paths
- venv: `~/.openclaw/workspace/camoufox-env/`
- profile: `~/.openclaw/camoufox-profile/`

## CAPTCHA Handling
First visit to protected sites may need manual CAPTCHA:
```bash
DISPLAY=:1 python3 scripts/login_session.py https://site.com/login
```
Solve via VNC, session saves to profile for future automation.

## Scripts
- `scripts/setup.sh` - Install dependencies
- `scripts/browse.py <url> --screenshot out.png` - Quick browse
- `scripts/login_session.py <url>` - VNC manual login
