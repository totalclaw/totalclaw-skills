---
name: desktop-guardian
description: |
  适用于 OpenClaw 的 macOS GUI 自动化和桌面控制，由 Hammerspoon 提供支持。为您的代理提供与 Mac 桌面交互的完全访问权限 - 查询窗口、管理应用程序、关闭浏览器选项卡、单击对话框按钮、关闭弹出窗口以及发送按键。包括始终在线的桌面守护程序，可主动监视系统对话框、权限提示、错误弹出窗口和未经授权的应用程序，自动采取操作或在需要人工输入时向您发出警报。在以下情况下使用：(1) 您的代理需要与 macOS GUI 交互，(2) 监控和响应桌面弹出窗口/对话框/警报，(3) 管理打开的应用程序、浏览器窗口和选项卡，(4) 执行桌面清洁策略，(5) OpenClaw 的任何 macOS 辅助功能自动化。
description_en: "macOS GUI automation and desktop control for OpenClaw, powered by Hammerspoon. Gives your agent full access to interact with the Mac desktop - query windows, manage apps, close browser tabs, click dialog buttons, dismiss popups, and send keystrokes. Includes an always-on desktop daemon that proactively monitors for system dialogs, permission prompts, error popups, and unauthorized apps, taking action automatically or alerting you when human input is needed. Use when: (1) your agent needs to interact with the macOS GUI, (2) monitoring and responding to desktop popups/dialogs/alerts, (3) managing open apps, browser windows, and tabs, (4) enforcing desktop hygiene policies, (5) any macOS accessibility automation for OpenClaw."
description_ar: "أتمتة واجهة macOS الرسومية والتحكم بسطح المكتب لـ OpenClaw، مدعومة بـ Hammerspoon. تمنح وكيلك وصولًا كاملًا للتفاعل مع سطح مكتب Mac — الاستعلام عن النوافذ، وإدارة التطبيقات، وإغلاق تبويبات المتصفح، والنقر على أزرار الحوارات، وإغلاق النوافذ المنبثقة، وإرسال ضغطات المفاتيح. يشمل خادمًا دائمًا لسطح المكتب يراقب بنشاط حوارات النظام ومطالبات الأذونات والنوافذ المنبثقة للأخطاء والتطبيقات غير المصرح بها، ويتخذ إجراءات تلقائيًا أو ينبهك عند الحاجة إلى إدخال بشري. يُستخدم عندما: (1) يحتاج وكيلك إلى التفاعل مع واجهة macOS الرسومية، (2) مراقبة والرد على النوافذ المنبثقة/الحوارات/التنبيهات على سطح المكتب، (3) إدارة التطبيقات المفتوحة ونوافذ وتبويبات المتصفح، (4) تنفيذ سياسة تنظيف سطح المكتب، (5) أي أتمتة macOS لإمكانية الوصول في OpenClaw."
description_ms: "Automasi GUI dan kawalan desktop macOS untuk OpenClaw, dikuasakan oleh Hammerspoon. Beri ejen anda akses penuh untuk berinteraksi dengan desktop Mac - siasat tetingkap, urus aplikasi, tutup tab pelayar, klik butang Sembang, tutup tetingkap timbul dan hantar ketukan kekunci. Termasuk daemon desktop sentiasa aktif yang memantau secara proaktif Sembang sistem, gesaan kebenaran, tetingkap timbul ralat dan aplikasi tanpa kebenaran, mengambil tindakan secara automatik atau memberi amaran kepada anda apabila input manusia diperlukan. Gunakan apabila: (1) ejen anda perlu berinteraksi dengan GUI macOS, (2) memantau dan bertindak balas terhadap tetingkap timbul/Sembang/amaran desktop, (3) mengurus aplikasi terbuka, tetingkap pelayar dan tab, (4) melaksanakan dasar pembersihan desktop, (5) sebarang automasi kebolehcapaian macOS untuk OpenClaw."
description_vi: "Tự động hóa GUI macOS và điều khiển máy tính để bàn cho OpenClaw, được hỗ trợ bởi Hammerspoon. Cung cấp cho tác nhân của bạn quyền truy cập đầy đủ để tương tác với máy tính để bàn Mac - truy vấn cửa sổ, quản lý ứng dụng, đóng tab trình duyệt, nhấp vào nút hộp Trò chuyện, đóng cửa sổ bật lên và gửi tổ hợp phím. Bao gồm trình nền máy tính để bàn luôn hoạt động, chủ động giám sát hộp Trò chuyện hệ thống, lời nhắc quyền, cửa sổ bật lên lỗi và ứng dụng trái phép, tự động thực hiện hành động hoặc cảnh báo bạn khi cần nhập thủ công. Sử dụng khi: (1) tác nhân của bạn cần tương tác với GUI macOS, (2) giám sát và phản hồi cửa sổ bật lên/hộp Trò chuyện/cảnh báo trên máy tính để bàn, (3) quản lý ứng dụng đang mở, cửa sổ trình duyệt và tab, (4) thực thi chính sách dọn dẹp máy tính để bàn, (5) tự động hóa trợ năng macOS bất kỳ cho OpenClaw."

---

# Desktop Guardian

Full macOS GUI access and desktop automation for OpenClaw, powered by **Hammerspoon**.

## What It Does

### 🖥️ GUI Access
- **Query** all open windows, apps, and dialogs with full detail (titles, buttons, states)
- **Close** specific windows or tabs — not just kill entire apps
- **Click buttons** in system dialogs and popups (with safety guardrails)
- **Send keypresses** to any app
- **Quit or force-quit** apps programmatically
- **Chrome DevTools Protocol** integration for tab-level browser control

### 🛡️ Active Desktop Monitoring
- **Watches** for system dialogs, permission prompts, error popups, and alerts in real-time
- **Auto-dismisses** known-safe dialogs (e.g., "app downloaded from internet")
- **Alerts you** via Telegram/chat when human input is needed (e.g., security prompts)
- **Detects and closes** unauthorized apps and excess browser windows/tabs
- **Enforces** configurable desktop policies via YAML rules
- **Logs** every action for full audit trail

## Requirements

- macOS (Tahoe or later)
- Hammerspoon (installed automatically) + Accessibility permission
- Python 3 + PyYAML (installed automatically)
- Optional: Chrome with `--remote-debugging-port=9222` for tab-level control

## Installation

```bash
bash scripts/install.sh
```

This will:
1. Install Hammerspoon if needed
2. Install the DesktopGuardian Spoon
3. Guide you through Accessibility permission
4. Compile the Swift fallback for degraded mode
5. Set up config, logs, and LaunchAgent

## Configuration

Config file: `~/.openclaw/skills/desktop-guardian/policy.yaml`

See `assets/config.example.yaml` for all options. Key settings:

- **cleanup.enabled**: Master switch for auto-cleanup (default: true)
- **cleanup.apps.whitelist**: Apps allowed to run; others get closed
- **browsers.chrome.max_windows/max_tabs**: Limits before auto-close
- **dialogs.auto_dismiss**: Apps whose dialogs are safe to dismiss
- **dialogs.ignore**: Apps whose dialogs should be silently ignored
- **alerts.notify_on_actions**: Send notification for every auto-action

## Chrome Tab Monitoring

For tab-level granularity, Chrome must run with CDP enabled:

```bash
open -a "Google Chrome" --args --remote-debugging-port=9222
```

Without CDP, only window counts are available.

## Kill Switch

Instantly disable all actions:
```bash
touch ~/.openclaw/skills/desktop-guardian/KILL_SWITCH
```

Remove to re-enable:
```bash
rm ~/.openclaw/skills/desktop-guardian/KILL_SWITCH
```

## Graceful Degradation

Without Hammerspoon, the skill runs in **monitor-only mode** using a Swift fallback binary. It can detect violations but cannot auto-close or dismiss anything.

## helpers.py Subcommands

```
parse_config          — Output config as key=value pairs
validate_config       — Validate config (exit 0/1)
check_quiet           — Exit 0 if NOT in quiet hours
evaluate_snapshot     — Apply policy to snapshot JSON → violations + actions
parse_query           — Convert snapshot to key=value pairs
safe_hs_command       — Generate safe hs -c command string
update_state          — Update alert cooldown state
log_violation         — Append to violation log
daily_summary         — Generate daily summary
list_apps             — List apps from last snapshot
check_cooldown        — Check if alert cooldown has expired
```

## Security

- **Never** interpolates shell variables into `hs -c` commands
- Hardcoded button blacklist: won't click Allow, Delete, Install, etc.
- Hardcoded app blacklist: won't dismiss SecurityAgent, Keychain Access, etc.
- All app names validated against `^[a-zA-Z0-9 ._-]+$`
- Config file mode 600, state uses atomic writes
- Full audit log of every action taken

## Uninstall

```bash
bash scripts/uninstall.sh
```

Removes LaunchAgent, Spoon, and init.lua entries. Preserves config/logs unless you choose to remove them. Does NOT uninstall Hammerspoon.
