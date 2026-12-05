---
name: feishu-evolver-wrapper
description: Feishu-integrated wrapper for the capability-evolver. Manages the evolution loop lifecycle (start/stop/ensure), sends rich Feishu card reports, and provides dashboard visualization. Use when running evolver with Feishu reporting or when managing the evolution daemon.
description_zh: "capability-evolver 的飞书集成封装。管理演化循环生命周期（启动/停止/确保运行），发送富文本飞书卡片报告，并提供仪表盘可视化。在使用飞书报告运行 evolver 或管理演化守护进程时使用。"
description_ar: "غلاف مدمج مع Feishu لمحرك التطور capability-evolver. يدير دورة حياة حلقة التطور (بدء/إيقاف/ضمان)، ويرسل تقارير بطاقات Feishu غنية، ويوفر تصورًا للوحة المعلومات. استخدمه عند تشغيل evolver مع تقارير Feishu أو عند إدارة خادم التطور."
description_ms: "Pembalut bersepadu Feishu untuk capability-evolver. Mengurus kitaran hayat gelung evolusi (mula/henti/pastikan), menghantar laporan kad Feishu yang kaya dan menyediakan visualisasi papan pemuka. Gunakan apabila menjalankan evolver dengan pelaporan Feishu atau semasa mengurus daemon evolusi."
description_vi: "Trình bao tích hợp Feishu cho capability-evolver. Quản lý vòng đời vòng lặp tiến hóa (start/stop/ensure), gửi báo cáo thẻ Feishu phong phú và cung cấp trực quan hóa bảng điều khiển. Dùng khi chạy evolver với báo cáo Feishu hoặc khi quản lý daemon tiến hóa."
---

# Feishu Evolver Wrapper

A lightweight wrapper for the `capability-evolver` skill.
It injects the Feishu reporting environment variables (`EVOLVE_REPORT_TOOL`) to enable rich card reporting in the Master's environment.

## Usage

```bash
# Run the evolution loop
node skills/feishu-evolver-wrapper/index.js

# Generate Evolution Dashboard (Markdown)
node skills/feishu-evolver-wrapper/visualize_dashboard.js

# Lifecycle Management (Start/Stop/Status/Ensure)
node skills/feishu-evolver-wrapper/lifecycle.js status
```

## Architecture

- **Evolution Loop**: Runs the GEP evolution cycle with Feishu reporting.
- **Dashboard**: Visualizing metrics and history from `assets/gep/events.jsonl`.
- **Export History**: Exports raw history to Feishu Docs.
- **Watchdog**: Managed via OpenClaw Cron job `evolver_watchdog_robust` (runs `lifecycle.js ensure` every 10 min).
  - Replaces fragile system crontab logic.
  - Ensures the loop restarts if it crashes or hangs.
