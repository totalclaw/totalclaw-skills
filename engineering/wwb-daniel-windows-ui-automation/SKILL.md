---
name: windows-ui-automation
description: 使用 PowerShell 自动执行 Windows GUI 交互（鼠标、键盘、窗口）。当用户需要在桌面上模拟用户输入时使用，例如移动光标、单击按钮、在非 Web 应用程序中键入文本或管理窗口状态。
description_en: "Automate Windows GUI interactions (mouse, keyboard, windows) using PowerShell. Use when the user needs to simulate user input on the desktop, such as moving the cursor, clicking a button, typing text in a non-web application, or managing window state."
description_ar: "أتمتة تفاعلات واجهة المستخدم الرسومية Windows (الماوس ولوحة المفاتيح والنوافذ) باستخدام PowerShell. يُستخدم عندما يحتاج المستخدم إلى محاكاة إدخال المستخدم على سطح المكتب، مثل تحريك المؤشر، أو النقر فوق زر، أو كتابة نص في تطبيق غير ويب، أو إدارة حالة النافذة."
description_ms: "Gunakan PowerShell untuk mengautomasikan interaksi GUI Windows (tetikus, papan kekunci, tetingkap). Gunakan apabila pengguna perlu mensimulasikan input pengguna pada desktop, contohnya menggerakkan kursor, mengklik butang, menaip teks dalam aplikasi bukan web atau mengurus keadaan tetingkap."
description_vi: "Sử dụng PowerShell để tự động hóa tương tác GUI Windows (chuột, bàn phím, cửa sổ). Sử dụng khi người dùng cần mô phỏng nhập liệu trên màn hình, ví dụ di chuyển con trỏ, nhấp nút, nhập văn bản trong ứng dụng không phải web hoặc quản lý trạng thái cửa sổ."

---

# Windows UI Automation

Control the Windows desktop environment programmatically.

## Core Capabilities

- **Mouse**: Move, click (left/right/double), drag.
- **Keyboard**: Send text, press special keys (Enter, Tab, Alt, etc.).
- **Windows**: Find, focus, minimize/maximize, and screenshot windows.

## Usage Guide

### Mouse Control

Use the provided PowerShell script `mouse_control.ps1.txt`:

```powershell
# Move to X, Y
powershell -File skills/windows-ui-automation/mouse_control.ps1.txt -Action move -X 500 -Y 500

# Click at current position
powershell -File skills/windows-ui-automation/mouse_control.ps1.txt -Action click

# Right click
powershell -File skills/windows-ui-automation/mouse_control.ps1.txt -Action rightclick
```

### Keyboard Control

Use `keyboard_control.ps1.txt`:

```powershell
# Type text
powershell -File skills/windows-ui-automation/keyboard_control.ps1.txt -Text "Hello World"

# Press Enter
powershell -File skills/windows-ui-automation/keyboard_control.ps1.txt -Key "{ENTER}"
```

### Window Management

To focus a window by title:
```powershell
$wshell = New-Object -ComObject WScript.Shell; $wshell.AppActivate("Notepad")
```

## Best Practices

1. **Safety**: Always move the mouse slowly or include delays between actions.
2. **Verification**: Take a screenshot before and after complex UI actions to verify state.
3. **Coordinates**: Remember that coordinates (0,0) are at the top-left of the primary monitor.
