---
name: datahive-installer
description: |
  以确定性无头友好流程安装和设置 DataHive：(1) 检查/安装浏览器（Chrome 或 Chromium），(2) 检查/创建 DataHive 浏览器配置文件，(3) 检查 Gog 邮箱访问，(4) 仅通过 CRX 安装 DataHive 扩展（绝不是 Chrome Web Store UI），(5) 通过电子邮件魔术链接登录并验证仪表板和扩展程序是否已登录。用于“安装 datahive”、“为 datahive 设置所有内容”等请求，或“安装 datahive 扩展”。
description_en: >-
  Install and set up DataHive in a deterministic, headless-friendly flow: (1) check/install browser (Chrome or Chromium), (2) check/create DataHive browser profile, (3) check Gog email access, (4) install the DataHive extension only via CRX (never the Chrome Web Store UI), (5) log in via email magic link and verify the dashboard and extension are logged in. Use for requests like "install datahive", "set up everything for datahive", or "install the datahive extension".
description_ar: >-
  تثبيت وإعداد DataHive بعملية حتمية صديقة للبيئة بلا واجهة: (1) فحص/تثبيت المتصفح (Chrome أو Chromium)، (2) فحص/إنشاء ملف تعريف متصفح DataHive، (3) فحص وصول بريد Gog، (4) تثبيت إضافة DataHive عبر CRX فقط (وليس عبر واجهة Chrome Web Store أبدًا)، (5) تسجيل الدخول عبر رابط سحري بالبريد والتحقق من تسجيل الدخول في لوحة التحكم والإضافة. يُستخدم لطلبات مثل "تثبيت datahive" أو "إعداد كل شيء لـ datahive" أو "تثبيت إضافة datahive".
description_ms: >-
  Pasang dan Tetapan DataHive melalui aliran mesra tanpa kepala yang deterministik: (1) semak/pasang pelayar (Chrome atau Chromium), (2) semak/cipta profil pelayar DataHive, (3) semak akses e-mel Gog, (4) pasang sambungan DataHive hanya melalui CRX (bukan sekali-kali UI Chrome Web Store), (5) log masuk melalui pautan ajaib e-mel dan sahkan papan pemuka serta sambungan telah log masuk. Digunakan untuk permintaan seperti "pasang datahive", "Tetapan semua untuk datahive", atau "pasang sambungan datahive".
description_vi: >-
  Cài đặt và Cài đặt DataHive bằng quy trình không giao diện xác định: (1) kiểm tra/cài trình duyệt (Chrome hoặc Chromium), (2) kiểm tra/tạo hồ sơ trình duyệt DataHive, (3) kiểm tra quyền truy cập email Gog, (4) chỉ cài tiện ích DataHive qua CRX (tuyệt đối không qua giao diện Chrome Web Store), (5) đăng nhập qua liên kết magic email và xác minh bảng điều khiển và tiện ích đã đăng nhập. Dùng cho các yêu cầu như "cài datahive", "Cài đặt mọi thứ cho datahive" hoặc "cài tiện ích datahive".

---

# DataHive Installer

Follow this exact sequence.

## Browser selection
- Select browser target first:
  - `BROWSER=chrome` for Google Chrome
  - `BROWSER=chromium` for Chromium
- Use the same browser target consistently in all script steps.

## 1) Check browser installation
- Run `BROWSER=<target> scripts/check_browser.sh`.
- If missing, install with:
  - `BROWSER=<target> scripts/install_browser.sh`
- Re-run browser check and continue only when target browser is confirmed.

## 2) Check DataHive browser profile
- Check whether browser profile `datahive` exists in OpenClaw config.
- If profile is missing, create profile `datahive` with CDP port `18810`.
- Continue only when profile `datahive` is available and startable.

## 3) Check Gog availability
- Verify Gog auth/account is available for the default mailbox.
- If Gog is unavailable, stop and report blocker:
  - User must set up Gog first.

## 4) Install DataHive extension via CRX only
- Use extension ID `bonfdkhbkkdoipfojcnimjagphdnfedb`.
- Do not use Chrome Web Store UI.
- Run:
  - `BROWSER=<target> scripts/install_extension_crx.sh bonfdkhbkkdoipfojcnimjagphdnfedb`
  - `scripts/install_extension_policy.sh bonfdkhbkkdoipfojcnimjagphdnfedb`
- Restart the `datahive` browser profile after script execution.
- Open `chrome://extensions/` in `datahive` profile and verify:
  - Extension card `DataHive` is visible
  - Extension is enabled/active
  - Browser shows managed/policy state when applicable
- If verification fails, stop and report extension-install blocker.

## 5) Login flow + final validation (required)
- Open DataHive login in `datahive` profile.
- Use email login only (no Google OAuth).
- Enter default email and click **Login with email**.
- Fetch latest DataHive magic-link email via Gog.
- Open `https://dashboard.datahive.ai/auth?token=...`.

After finishing the login flow, run this final validation exactly:
- Make sure you are in browser profile `datahive`.
- Confirm the dashboard is logged in while using browser profile `datahive`.
- Confirm the DataHive extension is installed in browser profile `datahive`.

## Completion Criteria
- Target browser is installed and runnable.
- `datahive` browser profile exists and runs.
- Gog mailbox access works.
- Login flow is completed via email magic link.
- Final validation passed:
  - Active profile is `datahive`.
  - Dashboard is logged in in `datahive` profile.
  - DataHive extension is installed in `datahive` profile.

## Resources
- `scripts/check_browser.sh`
- `scripts/install_browser.sh`
- `scripts/install_extension_crx.sh`
- `scripts/install_extension_policy.sh`
- `references/email-access.md`
