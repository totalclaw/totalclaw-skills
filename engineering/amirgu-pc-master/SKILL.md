---
name: pc-master
description: |
  从 WSL2 控制 Windows PC。当用户要求打开/关闭应用程序、管理进程、截取屏幕截图、控制窗口、管理 Windows (C:\) 上的文件、自动化任务或执行任何需要从 WSL2 与 Windows 主机交互的操作（例如“打开 Chrome”、“杀死 Spotify”、“截取屏幕截图”、“列出正在运行的应用程序”、“在 Windows 上移动文件”）时使用。
description_en: >-
  Control a Windows PC from WSL2. Use when the user asks to open/close apps, manage processes, take screenshots, control windows, manage files on Windows (C:\), automate tasks, or perform any operation that requires interacting with the Windows host from WSL2 (e.g. "open Chrome", "kill Spotify", "take a screenshot", "list running apps", "move files on Windows").
description_ar: >-
  التحكم في جهاز Windows من WSL2. يُستخدم عندما يطلب المستخدم فتح/إغلاق التطبيقات، إدارة العمليات، التقاط لقطات الشاشة، التحكم في النوافذ، إدارة الملفات على Windows (C:\)، أتمتة المهام أو تنفيذ أي عملية تتطلب التفاعل مع مضيف Windows من WSL2 (مثل "افتح Chrome"، "أوقف Spotify"، "التقط لقطة شاشة"، "اعرض التطبيقات قيد التشغيل"، "انقل الملفات على Windows").
description_ms: >-
  Kawal PC Windows daripada WSL2. Gunakan apabila pengguna meminta untuk membuka/menutup aplikasi, mengurus proses, mengambil tangkapan skrin, mengawal tetingkap, mengurus fail pada Windows (C:\), mengautomasikan tugas atau melakukan sebarang operasi yang memerlukan interaksi dengan hos Windows daripada WSL2 (contohnya "buka Chrome", "matikan Spotify", "ambil tangkapan skrin", "senaraikan aplikasi yang sedang berjalan", "pindahkan fail pada Windows").
description_vi: >-
  Điều khiển PC Windows từ WSL2. Dùng khi người dùng yêu cầu mở/đóng ứng dụng, quản lý tiến trình, chụp ảnh màn hình, điều khiển cửa sổ, quản lý tệp trên Windows (C:\), tự động hóa tác vụ hoặc thực hiện bất kỳ thao tác nào cần tương tác với máy chủ Windows từ WSL2 (ví dụ "mở Chrome", "kill Spotify", "chụp ảnh màn hình", "liệt kê ứng dụng đang chạy", "di chuyển tệp trên Windows").

---

# PC Master — Windows Control from WSL2

All Windows binaries are accessible via `/mnt/c/Windows/System32/`. Call them directly from bash.

## Prerequisites

WSL2 interop must be working. If `.exe` calls fail with `UtilAcceptVsock` errors, ask the user to run `wsl --shutdown` in Windows and relaunch WSL.

## Core Commands

### Processes
```bash
# List all processes
/mnt/c/Windows/System32/tasklist.exe

# Filter by name
/mnt/c/Windows/System32/tasklist.exe /FI "IMAGENAME eq chrome.exe"

# Kill by name
/mnt/c/Windows/System32/taskkill.exe /F /IM chrome.exe

# Kill by PID
/mnt/c/Windows/System32/taskkill.exe /F /PID 1234
```

### Launch Applications
```bash
# Open a URL in default browser
/mnt/c/Windows/System32/cmd.exe /c "start https://google.com"

# Open an app by name
/mnt/c/Windows/System32/cmd.exe /c "start chrome"
/mnt/c/Windows/System32/cmd.exe /c "start spotify"
/mnt/c/Windows/System32/cmd.exe /c "start notepad"

# Open a file with its default app
/mnt/c/Windows/System32/cmd.exe /c "start C:\\Users\\User\\file.pdf"

# Launch full path
/mnt/c/Windows/System32/cmd.exe /c "start \"\" \"C:\\Program Files\\App\\app.exe\""
```

> ⚠️ `cmd.exe /c start` must be run from a Windows path. Use `/mnt/c/Windows/System32/cmd.exe /c "cd /d C:\ && start ..."` if cwd is a UNC path (WSL path).

### PowerShell (advanced)
```bash
PS=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe

# Run a command
$PS -NonInteractive -Command "Get-Process | Select-Object -First 10"

# Get window titles
$PS -NonInteractive -Command "Get-Process | Where-Object {$_.MainWindowTitle} | Select-Object Name, MainWindowTitle"

# Set volume
$PS -NonInteractive -Command "(New-Object -ComObject WScript.Shell).SendKeys([char]174)"
```

### Screenshot
```bash
# Take a screenshot and save to Windows desktop
PS=/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe
$PS -NonInteractive -Command "Add-Type -AssemblyName System.Windows.Forms; [System.Windows.Forms.Screen]::PrimaryScreen | ForEach-Object { \$bmp = New-Object System.Drawing.Bitmap(\$_.Bounds.Width, \$_.Bounds.Height); \$g = [System.Drawing.Graphics]::FromImage(\$bmp); \$g.CopyFromScreen(\$_.Bounds.Location, [System.Drawing.Point]::Empty, \$_.Bounds.Size); \$bmp.Save('C:\\screenshot.png') }"
```

### File System (Windows paths)
```bash
# Windows C:\ is at /mnt/c/ in WSL
ls /mnt/c/Users/
cat /mnt/c/Users/Username/Desktop/file.txt
cp /mnt/c/Users/Username/Downloads/file.zip /mnt/c/Users/Username/Desktop/

# Find Windows username
ls /mnt/c/Users/ | grep -v "Public\|Default\|All Users"
```

### System Info
```bash
# Windows version
/mnt/c/Windows/System32/cmd.exe /c "ver"

# Disk usage
/mnt/c/Windows/System32/cmd.exe /c "wmic logicaldisk get size,freespace,caption"

# Network info
/mnt/c/Windows/System32/ipconfig.exe
```

## Common Patterns

**Close and reopen an app:**
```bash
/mnt/c/Windows/System32/taskkill.exe /F /IM chrome.exe
sleep 2
/mnt/c/Windows/System32/cmd.exe /c "start chrome"
```

**Check if app is running:**
```bash
/mnt/c/Windows/System32/tasklist.exe /FI "IMAGENAME eq spotify.exe" | grep -i spotify && echo "Running" || echo "Not running"
```

**Open a specific website:**
```bash
/mnt/c/Windows/System32/cmd.exe /c "start https://www.google.com"
```

## Notes
- Output may contain garbled characters (Windows encoding vs UTF-8) — this is normal, content is still readable
- Some GUI apps launched via `start` won't produce output — that's expected
- For interactive PowerShell scripts, write to a temp file and read it back instead of capturing stdout directly
- See `references/windows-apps.md` for common app executable names
