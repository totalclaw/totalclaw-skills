---
name: clawd-presence
description: AI 代理的物理存在显示。在专用终端/屏幕上显示可定制的字母组合 (A-Z)、状态状态和当前活动。提供比聊天更快的反馈 - 扫一眼显示屏即可了解客服人员正在做什么。在设置始终在线的代理可见性时使用。
description_en: "The physical presence of the AI agent is displayed. Displays customizable alphabets (A-Z), status status and current activity on a dedicated terminal/screen. Provide feedback faster than chat - just glance at the display to see what the agent is doing. Used when Settings has always-on agent visibility."
description_ar: "يتم عرض التواجد الفعلي لعامل الذكاء الاصطناعي. يعرض الحروف الهجائية القابلة للتخصيص (A-Z)، وحالة الحالة والنشاط الحالي على شاشة/محطة مخصصة. قم بتوفير التعليقات بشكل أسرع من الدردشة - ما عليك سوى إلقاء نظرة سريعة على الشاشة لترى ما يفعله الوكيل. يُستخدم عندما يكون لدى الإعدادات إمكانية رؤية الوكيل دائمًا."
description_ms: "Paparan kehadiran fizikal untuk ejen AI. Paparkan monogram boleh ubah (A-Z), status keadaan dan aktiviti semasa pada terminal/skrin khusus. Beri maklum balas lebih pantas daripada sembang - pandang sepintas pada paparan untuk tahu apa yang ejen sedang lakukan. Gunakan untuk keterlihatan ejen sentiasa aktif di Tetapan."
description_vi: "Hiển thị hiện diện vật lý cho tác nhân AI. Hiển thị chữ cái tùy chỉnh (A-Z), trạng thái và hoạt động hiện tại trên terminal/màn hình chuyên dụng. Cung cấp phản hồi nhanh hơn trò chuyện - liếc màn hình là biết tác nhân đang làm gì. Dùng khi cần khả năng hiển thị tác nhân luôn bật tại Cài đặt."

---

# Clawd Presence

Terminal-based presence display for AI agents.

## Why

Chat has latency. A presence display inverts this - the agent broadcasts state continuously, you glance at it like a clock.

## Setup

```bash
# Configure (auto-detect from clawdbot or manual)
python3 scripts/configure.py --auto
# or
python3 scripts/configure.py --letter A --name "AGENT"

# Run display in dedicated terminal
python3 scripts/display.py
```

## Update Status

Call from your agent whenever starting a task:

```bash
python3 scripts/status.py work "Building feature"
python3 scripts/status.py think "Analyzing data"
python3 scripts/status.py idle "Ready"
python3 scripts/status.py alert "Need attention"
python3 scripts/status.py sleep
```

## States

| State | Color | Use |
|-------|-------|-----|
| `idle` | Cyan | Waiting |
| `work` | Green | Executing |
| `think` | Yellow | Processing |
| `alert` | Red | Needs human |
| `sleep` | Blue | Low power |

## Auto-Idle

Returns to idle after 5 minutes of no updates. Prevents stale states.

```bash
python3 scripts/configure.py --timeout 300  # seconds, 0 to disable
```

## Files

- `scripts/display.py` - Main display
- `scripts/status.py` - Update status
- `scripts/configure.py` - Settings
- `assets/monograms/` - Letter designs A-Z
