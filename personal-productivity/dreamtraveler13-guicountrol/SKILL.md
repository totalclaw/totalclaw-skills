---
name: linux-gui-control
description: |
  使用 xdotool、wmctrl 和 Dogtail 控制 Linux 桌面 GUI。当您需要与非浏览器应用程序交互、模拟鼠标/键盘输入、管理窗口或检查 X11/GNOME 上应用程序的 UI 层次结构时使用。支持：(1) 在应用程序中单击/键入，(2) 调整窗口大小/移动窗口，(3) 从应用程序中提取基于文本的 UI 树 (A11y)，(4) 截取屏幕截图以进行可视化分析。
description_en: "Use xdotool, wmctrl, and Dogtail to control the Linux desktop GUI. Use when you need to interact with non-browser apps, simulate mouse/keyboard input, manage windows, or inspect an app's UI hierarchy on X11/GNOME. Supports: (1) clicking/typing in apps, (2) resizing/moving windows, (3) extracting text-based UI trees from apps (A11y), (4) taking screenshots for visual analysis."
description_ar: "تحكم في واجهة سطح مكتب Linux الرسومية باستخدام xdotool وwmctrl وDogtail. استخدمه عندما تحتاج إلى التفاعل مع تطبيقات غير المتصفح، أو محاكاة إدخال الماوس/لوحة المفاتيح، أو إدارة النوافذ، أو فحص التسلسل الهرمي لواجهة تطبيقات X11/GNOME. يدعم: (1) النقر/الكتابة في التطبيقات، (2) تغيير حجم/نقل النوافذ، (3) استخراج شجرة واجهة نصية من التطبيقات (A11y)، (4) التقاط لقطات شاشة للتحليل البصري."
description_ms: "Kawal GUI desktop Linux menggunakan xdotool, wmctrl dan Dogtail. Gunakan apabila anda perlu berinteraksi dengan aplikasi bukan pelayar, mensimulasikan input tetikus/papan kekunci, mengurus tetingkap atau memeriksa hierarki UI aplikasi pada X11/GNOME. Menyokong: (1) klik/taip dalam aplikasi, (2) ubah saiz/pindah tetingkap, (3) ekstrak pokok UI berasaskan teks daripada aplikasi (A11y), (4) ambil tangkapan skrin untuk analisis visual."
description_vi: "Điều khiển GUI máy tính để bàn Linux bằng xdotool, wmctrl và Dogtail. Dùng khi bạn cần tương tác với ứng dụng không phải trình duyệt, mô phỏng nhập chuột/bàn phím, quản lý cửa sổ hoặc kiểm tra phân cấp UI của ứng dụng trên X11/GNOME. Hỗ trợ: (1) nhấp/gõ trong ứng dụng, (2) thay đổi kích thước/di chuyển cửa sổ, (3) trích xuất cây UI dạng văn bản từ ứng dụng (A11y), (4) chụp ảnh màn hình để phân tích trực quan."

---

# Linux GUI Control

This skill provides tools and procedures for automating interactions with the Linux desktop environment.

## Quick Start

### 1. Identify Target Window
Use `wmctrl` to find the exact name of the window you want to control.
```bash
wmctrl -l
```

### 2. Inspect UI Hierarchy
For apps supporting accessibility (GNOME apps, Electron apps with `--force-renderer-accessibility`), use the inspection script to find button names without taking screenshots.
```bash
python3 scripts/inspect_ui.py "<app_name>"
```

### 3. Perform Actions
Use `xdotool` via the helper script for common actions.
```bash
# Activate window
./scripts/gui_action.sh activate "<window_name>"

# Click coordinates
./scripts/gui_action.sh click 500 500

# Type text
./scripts/gui_action.sh type "Hello World"

# Press a key
./scripts/gui_action.sh key "Return"
```

## Workflows

### Operating an App via Text UI
1. List windows with `wmctrl -l`.
2. Activate the target window.
3. Run `scripts/inspect_ui.py` to get the list of buttons and inputs.
4. Use `xdotool key Tab` and `Return` to navigate, or `click` if coordinates are known.
5. If text-based inspection fails, fallback to taking a screenshot and using vision.

### Forcing Accessibility in Electron Apps
Many modern apps (VS Code, Discord, Cider, Chrome) need a flag to expose their UI tree:
```bash
pkill <app>
nohup <app> --force-renderer-accessibility > /dev/null 2>&1 &
```

## Tool Reference

- **wmctrl**: Window management (list, activate, move, resize).
- **xdotool**: Input simulation (click, type, key, mousemove).
- **dogtail**: UI tree extraction via AT-SPI (Accessibility bus).
- **scrot**: Lightweight screenshot tool.
