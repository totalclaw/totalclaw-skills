---
name: mac-control
description: |
  使用 cliclick 和 AppleScript 通过鼠标/键盘自动化控制 Mac。用于单击 UI 元素、截取屏幕截图、获取窗口边界、处理 Retina 显示屏上的坐标缩放以及自动化 UI 交互，例如单击 Chrome 扩展程序图标、关闭对话框或工具栏按钮。
description_en: "Use cliclick and AppleScript to control the Mac via mouse/keyboard automation. Use for clicking UI elements, taking screenshots, getting window bounds, handling coordinate scaling on Retina displays, and automating UI interactions such as clicking Chrome extension icons, closing dialogs, or toolbar buttons."
description_ar: "استخدم cliclick وAppleScript للتحكم في Mac عبر أتمتة الماوس/لوحة المفاتيح. استخدمه للنقر على عناصر واجهة المستخدم، أو التقاط لقطات شاشة، أو الحصول على حدود النوافذ، أو التعامل مع تحجيم الإحداثيات على شاشات Retina، أو أتمتة تفاعلات واجهة المستخدم مثل النقر على أيقونة إضافة Chrome أو إغلاق مربع حوار أو زر شريط أدوات."
description_ms: "Gunakan cliclick dan AppleScript untuk mengawal Mac melalui automasi tetikus/papan kekunci. Digunakan untuk mengklik elemen UI, mengambil tangkapan skrin, mendapatkan sempadan tetingkap, mengendalikan penskalaan koordinat pada paparan Retina dan mengautomasikan interaksi UI seperti mengklik ikon sambungan Chrome, menutup kotak dialog atau butang bar alat."
description_vi: "Sử dụng cliclick và AppleScript để điều khiển Mac bằng tự động hóa chuột/bàn phím. Dùng để nhấp phần tử UI, chụp ảnh màn hình, lấy ranh giới cửa sổ, xử lý tỷ lệ tọa độ trên màn hình Retina và tự động hóa tương tác UI như nhấp biểu tượng tiện ích Chrome, đóng Trò chuyện hoặc nút thanh công cụ."

---

# Mac Control

Automate Mac UI interactions using cliclick (mouse/keyboard) and system tools.

## Tools

- **cliclick**: `/opt/homebrew/bin/cliclick` - mouse/keyboard control
- **screencapture**: Built-in screenshot tool
- **magick**: ImageMagick for image analysis
- **osascript**: AppleScript for window info

## Coordinate System (Eason's Mac Mini)

**Current setup**: 1920x1080 display, **1:1 scaling** (no conversion needed!)

- Screenshot coords = cliclick coords
- If screenshot shows element at (800, 500), click at (800, 500)

### For Retina Displays (2x)

If screenshot is 2x the logical resolution:
```bash
# Convert: cliclick_coords = screenshot_coords / 2
cliclick c:$((screenshot_x / 2)),$((screenshot_y / 2))
```

### Calibration Script

Run to verify your scale factor:
```bash
/Users/eason/clawd/scripts/calibrate-cursor.sh
```

## cliclick Commands

```bash
# Click at coordinates
/opt/homebrew/bin/cliclick c:500,300

# Move mouse (no click) - Note: may not visually update cursor
/opt/homebrew/bin/cliclick m:500,300

# Double-click
/opt/homebrew/bin/cliclick dc:500,300

# Right-click
/opt/homebrew/bin/cliclick rc:500,300

# Click and drag
/opt/homebrew/bin/cliclick dd:100,100 du:200,200

# Type text
/opt/homebrew/bin/cliclick t:"hello world"

# Press key (Return, Escape, Tab, etc.)
/opt/homebrew/bin/cliclick kp:return
/opt/homebrew/bin/cliclick kp:escape

# Key with modifier (cmd+w to close window)
/opt/homebrew/bin/cliclick kd:cmd t:w ku:cmd

# Get current mouse position
/opt/homebrew/bin/cliclick p

# Wait before action (ms)
/opt/homebrew/bin/cliclick -w 100 c:500,300
```

## Screenshots

```bash
# Full screen (silent)
/usr/sbin/screencapture -x /tmp/screenshot.png

# With cursor (may not work for custom cursor colors)
/usr/sbin/screencapture -C -x /tmp/screenshot.png

# Interactive region selection
screencapture -i region.png

# Delayed capture
screencapture -T 3 -x delayed.png  # 3 second delay
```

## Workflow: Screenshot → Analyze → Click

**Best practice for reliable clicking:**

1. **Take screenshot**
   ```bash
   /usr/sbin/screencapture -x /tmp/screen.png
   ```

2. **View screenshot** (Read tool) to find target coordinates

3. **Click at those coordinates** (1:1 on 1920x1080)
   ```bash
   /opt/homebrew/bin/cliclick c:X,Y
   ```

4. **Verify** by taking another screenshot

### Example: Click a button

```bash
# 1. Screenshot
/usr/sbin/screencapture -x /tmp/before.png

# 2. View image, find button at (850, 450)
# (Use Read tool on /tmp/before.png)

# 3. Click
/opt/homebrew/bin/cliclick c:850,450

# 4. Verify
/usr/sbin/screencapture -x /tmp/after.png
```

## Window Bounds

```bash
# Get Chrome window bounds
osascript -e 'tell application "Google Chrome" to get bounds of front window'
# Returns: 0, 38, 1920, 1080  (left, top, right, bottom)
```

## Common Patterns

### Chrome Extension Icon (Browser Relay)

Use AppleScript to find exact button position:

```bash
# Find Clawdbot extension button position
osascript -e '
tell application "System Events"
    tell process "Google Chrome"
        set toolbarGroup to group 2 of group 3 of toolbar 1 of group 1 of group 1 of group 1 of group 1 of group 1 of window 1
        set allButtons to every pop up button of toolbarGroup
        repeat with btn in allButtons
            if description of btn contains "Clawdbot" then
                return position of btn & size of btn
            end if
        end repeat
    end tell
end tell
'
# Output: 1755, 71, 34, 34 (x, y, width, height)

# Click center of button
# center_x = x + width/2 = 1755 + 17 = 1772
# center_y = y + height/2 = 71 + 17 = 88
/opt/homebrew/bin/cliclick c:1772,88
```

### Clicking by Color Detection

If you need to find a specific colored element:

```bash
# Find red (#FF0000) pixels in screenshot
magick /tmp/screen.png txt:- | grep "#FF0000" | head -5

# Calculate center of colored region
magick /tmp/screen.png txt:- | grep "#FF0000" | awk -F'[,:]' '
  BEGIN{sx=0;sy=0;c=0}
  {sx+=$1;sy+=$2;c++}
  END{printf "Center: (%d, %d)\n", sx/c, sy/c}'
```

### Dialog Button Click

1. Screenshot the dialog
2. Find button coordinates visually
3. Click (no scaling on 1920x1080)

```bash
# Example: Click "OK" button at (960, 540)
/opt/homebrew/bin/cliclick c:960,540
```

### Type in Text Field

```bash
# Click to focus, then type
/opt/homebrew/bin/cliclick c:500,300
sleep 0.2
/opt/homebrew/bin/cliclick t:"Hello world"
/opt/homebrew/bin/cliclick kp:return
```

## Helper Scripts

Located in `/Users/eason/clawd/scripts/`:

- `calibrate-cursor.sh` - Calibrate coordinate scaling
- `click-at-visual.sh` - Click at screenshot coordinates
- `get-cursor-pos.sh` - Get current cursor position
- `attach-browser-relay.sh` - Auto-click Browser Relay extension

## Keyboard Navigation (When Clicks Fail)

**Google OAuth and protected pages block synthetic mouse clicks!** Use keyboard navigation:

```bash
# Tab to navigate between elements
osascript -e 'tell application "System Events" to keystroke tab'

# Shift+Tab to go backwards
osascript -e 'tell application "System Events" to key code 48 using shift down'

# Enter to activate focused element
osascript -e 'tell application "System Events" to keystroke return'

# Full workflow: Tab 3 times then Enter
osascript -e '
tell application "System Events"
    keystroke tab
    delay 0.15
    keystroke tab
    delay 0.15
    keystroke tab
    delay 0.15
    keystroke return
end tell
'
```

**When to use keyboard instead of mouse:**
- Google OAuth / login pages (anti-automation protection)
- Popup dialogs with focus trapping
- When mouse clicks consistently fail after verification

## Chrome Browser Relay & Multiple Windows

**Problem**: Browser Relay may list tabs from multiple Chrome windows, causing `snapshot` to fail on the desired tab.

**Solution**:
1. Close extra Chrome windows before automation
2. Or ensure only the target window has relay attached

**Check tabs visible to relay**:
```bash
# In agent code
browser action=tabs profile=chrome
```

If target tab missing from list → wrong window attached.

**Verify single window**:
```bash
osascript -e 'tell application "Google Chrome" to return count of windows'
```

## Verify-Before-Click Workflow

**Critical**: Always verify coordinates BEFORE clicking important buttons.

```bash
# 1. Take screenshot
osascript -e 'do shell script "/usr/sbin/screencapture -x /tmp/before.png"'

# 2. View screenshot (Read tool), note target position

# 3. Move mouse to verify position (optional)
python3 -c "import pyautogui; pyautogui.moveTo(X, Y)"
osascript -e 'do shell script "/usr/sbin/screencapture -C -x /tmp/verify.png"'

# 4. Check cursor is on target, THEN click
/opt/homebrew/bin/cliclick c:X,Y

# 5. Take screenshot to confirm action worked
osascript -e 'do shell script "/usr/sbin/screencapture -x /tmp/after.png"'
```

## Troubleshooting

**Click lands wrong**: Verify scale factor with calibration script

**cliclick m: doesn't move cursor visually**: Use `c:` (click) instead, or check with `cliclick p` to confirm position changed

**Permission denied**: System Settings → Privacy & Security → Accessibility → Add `/opt/homebrew/bin/node`

**Window not found**: Check exact app name:
```bash
osascript -e 'tell application "System Events" to get name of every process whose background only is false'
```

**Clicks ignored on OAuth/protected pages**: These pages block synthetic events. Use keyboard navigation (Tab + Enter) instead.

**pyautogui vs cliclick coordinates differ**: Stick with cliclick for consistency. pyautogui may have different coordinate mapping.

**Quartz CGEvent clicks don't work**: Some pages (Google OAuth) block low-level mouse events too. Keyboard is the only reliable method.

---

## 中文说明

# Mac 控制

使用 cliclick（鼠标/键盘）和系统工具自动化 Mac UI 交互。

## 工具

- **cliclick**: `/opt/homebrew/bin/cliclick` - 鼠标/键盘控制
- **screencapture**: 内置截图工具
- **magick**: 用于图像分析的 ImageMagick
- **osascript**: 用于获取窗口信息的 AppleScript

## 坐标系统（Eason 的 Mac Mini）

**当前设置**：1920x1080 显示屏，**1:1 缩放**（无需转换！）

- 截图坐标 = cliclick 坐标
- 如果截图显示某元素位于 (800, 500)，则在 (800, 500) 处单击

### 对于 Retina 显示屏（2x）

如果截图是逻辑分辨率的 2 倍：
```bash
# Convert: cliclick_coords = screenshot_coords / 2
cliclick c:$((screenshot_x / 2)),$((screenshot_y / 2))
```

### 校准脚本

运行以验证你的缩放系数：
```bash
/Users/eason/clawd/scripts/calibrate-cursor.sh
```

## cliclick 命令

```bash
# Click at coordinates
/opt/homebrew/bin/cliclick c:500,300

# Move mouse (no click) - Note: may not visually update cursor
/opt/homebrew/bin/cliclick m:500,300

# Double-click
/opt/homebrew/bin/cliclick dc:500,300

# Right-click
/opt/homebrew/bin/cliclick rc:500,300

# Click and drag
/opt/homebrew/bin/cliclick dd:100,100 du:200,200

# Type text
/opt/homebrew/bin/cliclick t:"hello world"

# Press key (Return, Escape, Tab, etc.)
/opt/homebrew/bin/cliclick kp:return
/opt/homebrew/bin/cliclick kp:escape

# Key with modifier (cmd+w to close window)
/opt/homebrew/bin/cliclick kd:cmd t:w ku:cmd

# Get current mouse position
/opt/homebrew/bin/cliclick p

# Wait before action (ms)
/opt/homebrew/bin/cliclick -w 100 c:500,300
```

## 截图

```bash
# Full screen (silent)
/usr/sbin/screencapture -x /tmp/screenshot.png

# With cursor (may not work for custom cursor colors)
/usr/sbin/screencapture -C -x /tmp/screenshot.png

# Interactive region selection
screencapture -i region.png

# Delayed capture
screencapture -T 3 -x delayed.png  # 3 second delay
```

## 工作流程：截图 → 分析 → 单击

**实现可靠单击的最佳实践：**

1. **截取屏幕截图**
   ```bash
   /usr/sbin/screencapture -x /tmp/screen.png
   ```

2. **查看截图**（Read 工具）以找到目标坐标

3. **在这些坐标处单击**（1920x1080 上为 1:1）
   ```bash
   /opt/homebrew/bin/cliclick c:X,Y
   ```

4. **验证**：再截取一张截图

### 示例：单击按钮

```bash
# 1. Screenshot
/usr/sbin/screencapture -x /tmp/before.png

# 2. View image, find button at (850, 450)
# (Use Read tool on /tmp/before.png)

# 3. Click
/opt/homebrew/bin/cliclick c:850,450

# 4. Verify
/usr/sbin/screencapture -x /tmp/after.png
```

## 窗口边界

```bash
# Get Chrome window bounds
osascript -e 'tell application "Google Chrome" to get bounds of front window'
# Returns: 0, 38, 1920, 1080  (left, top, right, bottom)
```

## 常见模式

### Chrome 扩展程序图标（Browser Relay）

使用 AppleScript 查找按钮的确切位置：

```bash
# Find Clawdbot extension button position
osascript -e '
tell application "System Events"
    tell process "Google Chrome"
        set toolbarGroup to group 2 of group 3 of toolbar 1 of group 1 of group 1 of group 1 of group 1 of group 1 of window 1
        set allButtons to every pop up button of toolbarGroup
        repeat with btn in allButtons
            if description of btn contains "Clawdbot" then
                return position of btn & size of btn
            end if
        end repeat
    end tell
end tell
'
# Output: 1755, 71, 34, 34 (x, y, width, height)

# Click center of button
# center_x = x + width/2 = 1755 + 17 = 1772
# center_y = y + height/2 = 71 + 17 = 88
/opt/homebrew/bin/cliclick c:1772,88
```

### 通过颜色检测进行单击

如果你需要查找特定颜色的元素：

```bash
# Find red (#FF0000) pixels in screenshot
magick /tmp/screen.png txt:- | grep "#FF0000" | head -5

# Calculate center of colored region
magick /tmp/screen.png txt:- | grep "#FF0000" | awk -F'[,:]' '
  BEGIN{sx=0;sy=0;c=0}
  {sx+=$1;sy+=$2;c++}
  END{printf "Center: (%d, %d)\n", sx/c, sy/c}'
```

### 对话框按钮单击

1. 截取对话框的屏幕截图
2. 直观地查找按钮坐标
3. 单击（1920x1080 上无缩放）

```bash
# Example: Click "OK" button at (960, 540)
/opt/homebrew/bin/cliclick c:960,540
```

### 在文本字段中输入

```bash
# Click to focus, then type
/opt/homebrew/bin/cliclick c:500,300
sleep 0.2
/opt/homebrew/bin/cliclick t:"Hello world"
/opt/homebrew/bin/cliclick kp:return
```

## 辅助脚本

位于 `/Users/eason/clawd/scripts/`：

- `calibrate-cursor.sh` - 校准坐标缩放
- `click-at-visual.sh` - 在截图坐标处单击
- `get-cursor-pos.sh` - 获取当前光标位置
- `attach-browser-relay.sh` - 自动单击 Browser Relay 扩展程序

## 键盘导航（当单击失败时）

**Google OAuth 和受保护页面会阻止合成鼠标单击！** 请使用键盘导航：

```bash
# Tab to navigate between elements
osascript -e 'tell application "System Events" to keystroke tab'

# Shift+Tab to go backwards
osascript -e 'tell application "System Events" to key code 48 using shift down'

# Enter to activate focused element
osascript -e 'tell application "System Events" to keystroke return'

# Full workflow: Tab 3 times then Enter
osascript -e '
tell application "System Events"
    keystroke tab
    delay 0.15
    keystroke tab
    delay 0.15
    keystroke tab
    delay 0.15
    keystroke return
end tell
'
```

**何时使用键盘而非鼠标：**
- Google OAuth / 登录页面（反自动化保护）
- 带有焦点捕获的弹出对话框
- 当验证后鼠标单击仍持续失败时

## Chrome Browser Relay 与多窗口

**问题**：Browser Relay 可能会列出来自多个 Chrome 窗口的标签页，导致对目标标签页执行 `snapshot` 失败。

**解决方案**：
1. 在自动化之前关闭多余的 Chrome 窗口
2. 或确保只有目标窗口附加了 relay

**检查 relay 可见的标签页**：
```bash
# In agent code
browser action=tabs profile=chrome
```

如果目标标签页未出现在列表中 → 附加了错误的窗口。

**验证单个窗口**：
```bash
osascript -e 'tell application "Google Chrome" to return count of windows'
```

## 单击前验证工作流程

**关键**：在单击重要按钮之前，务必先验证坐标。

```bash
# 1. Take screenshot
osascript -e 'do shell script "/usr/sbin/screencapture -x /tmp/before.png"'

# 2. View screenshot (Read tool), note target position

# 3. Move mouse to verify position (optional)
python3 -c "import pyautogui; pyautogui.moveTo(X, Y)"
osascript -e 'do shell script "/usr/sbin/screencapture -C -x /tmp/verify.png"'

# 4. Check cursor is on target, THEN click
/opt/homebrew/bin/cliclick c:X,Y

# 5. Take screenshot to confirm action worked
osascript -e 'do shell script "/usr/sbin/screencapture -x /tmp/after.png"'
```

## 故障排除

**单击位置错误**：使用校准脚本验证缩放系数

**cliclick m: 没有在视觉上移动光标**：改用 `c:`（单击），或使用 `cliclick p` 确认位置已更改

**权限被拒绝**：系统设置 → 隐私与安全性 → 辅助功能 → 添加 `/opt/homebrew/bin/node`

**找不到窗口**：检查确切的应用名称：
```bash
osascript -e 'tell application "System Events" to get name of every process whose background only is false'
```

**OAuth/受保护页面上的单击被忽略**：这些页面会阻止合成事件。请改用键盘导航（Tab + Enter）。

**pyautogui 与 cliclick 坐标不同**：为保持一致请坚持使用 cliclick。pyautogui 的坐标映射可能不同。

**Quartz CGEvent 单击不起作用**：某些页面（Google OAuth）也会阻止低级别鼠标事件。键盘是唯一可靠的方法。
