---
name: x-recap
description: |
  使用 actionbook-rs 屏幕截图监控并回顾官方 X (Twitter) 更新。当用户要求跟踪/回顾 X 帖子（尤其是@AnthropicAI/@claudeai 等官方帐户）、设置或修复基于 cron 的 X 监控、解决 X 登录/旋转器空白时间线问题或标准化“获取 → 屏幕截图 → 回顾”工作流程时使用。
description_en: >-
  Use actionbook-rs to screenshot-monitor and review official X (Twitter) updates. Use when the user asks to track/review X posts (especially official accounts like @AnthropicAI/@claudeai), set up or fix cron-based X monitoring, resolve X login/spinner blank timeline issues, or standardize the "fetch → screenshot → review" workflow.
description_ar: >-
  راقب وراجع تحديثات X (Twitter) الرسمية باستخدام لقطات شاشة actionbook-rs. استخدمه عندما يطلب المستخدم تتبع/مراجعة منشورات X (خاصة الحسابات الرسمية مثل @AnthropicAI/@claudeai)، أو إعداد أو إصلاح مراقبة X القائمة على cron، أو حل مشكلات تسجيل الدخول إلى X أو الخط الزمني الفارغ بسبب الدوّار، أو توحيد سير عمل "جلب → لقطة شاشة → مراجعة".
description_ms: >-
  Pantau dan semak semula kemas kini rasmi X (Twitter) menggunakan tangkapan skrin actionbook-rs. Gunakan apabila pengguna meminta untuk menjejak/menyemak semula siaran X (terutamanya akaun rasmi seperti @AnthropicAI/@claudeai), Tetapan atau membaiki pemantauan X berasaskan cron, menyelesaikan isu log masuk X/garis masa kosong pemutar atau menyeragamkan aliran "dapatkan → tangkapan skrin → semak semula" Aliran Kerja.
description_vi: >-
  Dùng actionbook-rs để giám sát ảnh chụp màn hình và xem lại các cập nhật chính thức trên X (Twitter). Dùng khi người dùng yêu cầu theo dõi/xem lại các bài đăng trên X (đặc biệt là các tài khoản chính thức như @AnthropicAI/@claudeai), Cài đặt hoặc sửa giám sát X dựa trên cron, khắc phục sự cố dòng thời gian trống do đăng nhập/spinner của X hoặc chuẩn hóa quy trình "lấy → chụp màn hình → xem lại" Quy trình.

---

# X Recap (actionbook-rs)

Use **actionbook-rs** (`/Users/daboluo/.openclaw/workspace/bin/actionbook`) with `--profile x` to open X pages and save screenshots, then read screenshots to produce a recap.

## Canonical workflow (keep cron + scripts consistent)

### 0) Ensure X login (profile=x)
If timeline screenshots are blank/spinner-only, re-login:

```bash
cd /Users/daboluo/.openclaw/workspace
./bin/actionbook --profile x browser open https://x.com/home
```

### 1) Fetch (single source of truth)
- **Breaking (full-page)**: run `skills/x-recap/scripts/fetch_official_breaking.sh`
- **Daily (lightweight)**: run `skills/x-recap/scripts/fetch_official_daily.sh`

Do not re-implement fetch logic inside cron payloads; cron should only call these scripts.

### 2) Recap from screenshots
Output rules (suggested):
- If “major update”: emit 【快报】 + <=5 bullets + impacted **software stock categories** (no tickers) + 1–2 trading-framework ideas.
- If not major: either one-liner “无重大官方更新” or stay silent (depending on user preference).

## Resources
- Runbook (login + common failure modes): `references/runbook.md`
