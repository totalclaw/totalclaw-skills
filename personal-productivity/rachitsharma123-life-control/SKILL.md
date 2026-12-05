---
name: life-control
description: |
  为 OpenClaw 代理车队编排 Life Control CLI 技能：初始化 Life Control 数据库、注册代理角色、连接 Telegram 机器人并运行日常例程（晨间对齐、身体协议、财务脉搏、社交雷达、工作启动、关机）。当用户要求创建或运行生活控制系统、OpenClaw 技能集成或用于个人生活跟踪的代理角色自动化时使用。
description_en: "Orchestrate Life Control CLI skills for a fleet of OpenClaw agents: initialize the Life Control database, register agent roles, connect the Telegram bot, and run daily routines (morning alignment, body protocol, financial pulse, social radar, work startup, shutdown). Use when the user asks to create or run a life control system, OpenClaw skill integration, or agent role automation for personal life tracking."
description_ar: "تنسيق أسطول وكلاء Life Control CLI لمهارة OpenClaw: تهيئة قاعدة بيانات Life Control، وتسجيل أدوار الوكلاء، وربط روبوت Telegram، وتشغيل الروتين اليومي (المحاذاة الصباحية، بروتوكول الجسد، نبض المال، الرادار الاجتماعي، بدء العمل، الإيقاف). يُستخدم عندما يطلب المستخدم إنشاء أو تشغيل نظام التحكم في الحياة، أو تكامل مهارة OpenClaw، أو أتمتة أدوار الوكلاء لتتبع الحياة الشخصية."
description_ms: "Orkestrasi Life Control CLI Kemahiran untuk armada ejen OpenClaw: mulakan pangkalan data Life Control, daftar ejen Peranan, sambungkan bot Telegram dan jalankan rutin harian (penjajaran pagi, protokol badan, nadi kewangan, radar sosial, permulaan kerja, tutup). Gunakan apabila pengguna meminta untuk mencipta atau menjalankan sistem kawalan kehidupan, integrasi OpenClaw Kemahiran atau automasi ejen Peranan untuk penjejakan kehidupan peribadi."
description_vi: "Điều phối Life Control cho đội tác nhân OpenClaw CLI Kỹ năng: khởi tạo cơ sở dữ liệu Life Control, đăng ký tác nhân Vai trò, kết nối bot Telegram và chạy các quy trình hàng ngày (căn chỉnh buổi sáng, giao thức cơ thể, nhịp tài chính, radar xã hội, khởi động công việc, tắt máy). Dùng khi người dùng yêu cầu tạo hoặc chạy hệ thống điều khiển cuộc sống, tích hợp OpenClaw Kỹ năng hoặc tự động hóa tác nhân Vai trò để theo dõi cuộc sống cá nhân."

---

# Life Control

## Overview
Set up and operate the Life Control CLI so OpenClaw can run agent personas that track life domains (wellness, finance, fashion, career, relationships, spiritual growth) with routines and Telegram notifications.

## Quick start (OpenClaw)
1. Ensure the repo root is available.
2. Export Telegram chat ID + agent bot tokens.
3. Run `skills/life-control/scripts/bootstrap.sh`.
4. Use `lc dashboard`, `lc list`, and routine scripts to coordinate.

If you need persona mappings or OpenClaw-specific notes, load `references/openclaw.md`.

## Core workflows

### 1) Bootstrap personas
- Run `skills/life-control/scripts/bootstrap.sh`.
- Verify agents with `lc fleet`.

### 2) Add goals + logs
- Use `lc add` and `lc log` for structured tracking.
- Use `qlog` for quick metrics (protein, water, workout, expense, meditate).

### 3) Run daily routines
- Scripts live in `routines/` (Morning Alignment, Body Protocol, Financial Pulse, Social Radar, Work Priming, Shutdown).
- Add `crontab-template.txt` entries for automatic scheduling.

### 4) Telegram notifications
- Use `lc notify` to queue messages per agent.
- Run `telegram-sender.sh` via cron to deliver to each bot.

## Resources

### scripts/
- `bootstrap.sh`: initializes the DB and registers persona agents by calling `setup-agents.sh`.

### references/
- `openclaw.md`: persona mapping + OpenClaw integration notes.
