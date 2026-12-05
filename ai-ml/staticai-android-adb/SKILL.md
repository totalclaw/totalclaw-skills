---
name: android-automation
description: 通过 ADB 控制 Android 设备，支持 UI 布局分析 (uiautomator) 和视觉反馈 (screencap)。当您需要与 Android 应用程序交互、执行 UI 自动化、截取屏幕截图或运行复杂的 ADB 命令序列时使用。
description_en: "Control Android devices via ADB, supporting UI layout analysis (uiautomator) and visual feedback (screencap). Use when you need to interact with Android applications, perform UI automation, take screenshots, or run complex sequences of ADB commands."
description_ar: "التحكم في أجهزة Android عبر ADB، ودعم تحليل تخطيط واجهة المستخدم (uiautomator) والتعليقات المرئية (screencap). استخدمه عندما تحتاج إلى التفاعل مع تطبيقات Android، أو تنفيذ أتمتة واجهة المستخدم، أو التقاط لقطات شاشة، أو تشغيل تسلسلات معقدة من أوامر ADB."
description_ms: "Kawal peranti Android melalui ADB, menyokong analisis susun atur UI (uiautomator) dan maklum balas visual (screencap). Gunakan apabila anda perlu berinteraksi dengan aplikasi Android, melaksanakan automasi UI, mengambil tangkapan skrin atau menjalankan urutan arahan ADB yang kompleks."
description_vi: "Điều khiển thiết bị Android qua ADB, hỗ trợ phân tích bố cục UI (uiautomator) và phản hồi trực quan (screencap). Sử dụng khi bạn cần tương tác với ứng dụng Android, thực hiện tự động hóa UI, chụp ảnh màn hình hoặc chạy chuỗi lệnh ADB phức tạp."

---

# Android Automation

Control and automate Android devices using ADB, uiautomator, and screencap.

## Connecting Devices

### USB Connection
1. Enable **Developer Options** and **USB Debugging** on the device.
2. Connect via USB and verify with `adb devices`.

### Wireless Connection (Android 11+)
1. Enable **Wireless Debugging** in Developer Options.
2. **Pairing**: Find the IP, port, and pairing code in the "Pair device with pairing code" popup.
   `adb pair <ip>:<pairing_port> <pairing_code>`
3. **Connecting**: Use the IP and port shown on the main Wireless Debugging screen.
   `adb connect <ip>:<connection_port>`
4. Verify with `adb devices`.

## Common Workflows

### Launching an App
Use the monkey tool to launch apps by package name:
`adb shell monkey -p <package_name> -c android.intent.category.LAUNCHER 1`

### Analyzing the UI
Dump and pull the UI hierarchy to find coordinates:
`adb shell uiautomator dump /sdcard/view.xml && adb pull /sdcard/view.xml ./view.xml`

Then grep for text or resource IDs to find `bounds="[x1,y1][x2,y2]"`.

### Interacting with Elements
- **Tap**: `adb shell input tap <x> <y>`
- **Text**: `adb shell input text "<text>"` (Note: Use `%\s` for spaces in some environments or handle quoting carefully)
- **Keyevent**: `adb shell input keyevent <keycode>` (Home: 3, Back: 4, Power: 26, Search: 84, Enter: 66)
- **Swipe**: `adb shell input swipe <x1> <y1> <x2> <y2> <duration_ms>`

### Visual Verification
Take a screenshot to verify the state:
`adb shell screencap -p /sdcard/screen.png && adb pull /sdcard/screen.png ./screen.png`

## Tips
- **Search**: Use `input keyevent 84` to trigger search in many apps.
- **Wait**: Use `sleep <seconds>` between commands to allow the UI to update.
- **Coordinates**: Calculate the center of `[x1,y1][x2,y2]` for reliable taps.
