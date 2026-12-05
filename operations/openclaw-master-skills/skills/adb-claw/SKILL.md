---
name: adb-claw
version: 1.6.1
description: "在 Android 上充当你的眼睛、双手和耳朵。查看屏幕（截图 + 索引化 UI 树）、交互（点击、滑动、滚动、输入、清空输入框）、通过深度链接导航（绕过中日韩文本输入限制）、等待 UI 状态变化而非轮询、通过无障碍框架监控实时 UI 文本（视频播放期间也可用）、采集系统音频（Android 11+，可将 WAV 流传给 ASR 工具）、管理完整应用生命周期（安装/卸载/清除数据）、控制屏幕（开/关/解锁/旋转）、运行 shell 命令以及传输文件。专为 Agent 优化：结构化 JSON 输出、基于索引的元素定位，以及为热门应用预置深度链接和布局的 App Profiles。"
description_en: "Acts as your eyes, hands, and ears on Android. View the screen (screenshots + indexed UI tree), interact (tap, swipe, scroll, type, clear input fields), navigate via deep links (bypassing CJK text input limitations), wait for UI state changes instead of polling, monitor live UI text through the accessibility framework (works even during video playback), capture system audio (Android 11+, can stream WAV to ASR tools), manage the full app lifecycle (install/uninstall/clear data), control the screen (on/off/unlock/rotate), run shell commands, and transfer files. Optimized for agents: structured JSON output, index-based element targeting, and App Profiles with preset deep links and layouts for popular apps."
description_ar: "يعمل على Android كعيونك ويديك وآذانك. عرض الشاشة (لقطة شاشة + شجرة واجهة مستخدم مفهرسة)، والتفاعل (النقر، والتمرير، والتحريك، والكتابة، ومسح حقل الإدخال)، والتنقل عبر الروابط العميقة (لتجاوز قيود إدخال النصوص الصينية واليابانية والكورية)، والانتظار حتى تتغير حالة الواجهة بدلًا من الاستقصاء الدوري، ومراقبة نص الواجهة الحية عبر إطار إمكانية الوصول (متاح أيضًا أثناء تشغيل الفيديو)، والتقاط صوت النظام (Android 11+، مع تمرير تدفق WAV إلى أدوات ASR)، وإدارة دورة حياة التطبيق بالكامل (تثبيت/إزالة/مسح البيانات)، والتحكم بالشاشة (تشغيل/إيقاف/فتح القفل/تدوير)، وتشغيل أوامر shell ونقل الملفات. مُحسَّن للوكلاء: مخرجات JSON منظمة، وتحديد العناصر بالفهرس، وملفات تعريف تطبيقات مع روابط عميقة وتخطيطات جاهزة للتطبيقات الشائعة."
description_ms: "Berperanan sebagai mata, tangan dan telinga anda pada Android. Lihat skrin (tangkapan skrin + pokok UI berindeks), berinteraksi (ketik, leret, tatal, taip, kosongkan medan input), navigasi melalui pautan dalam (memintas had input teks CJK), tunggu perubahan keadaan UI dan bukannya tinjauan berulang, pantau teks UI secara langsung melalui rangka kerja kebolehcapaian (berfungsi walaupun semasa main video), rakam audio sistem (Android 11+, boleh menghantar strim WAV kepada alat ASR), urus kitaran hayat aplikasi sepenuhnya (pasang/nyahpasang/clear data), kawal skrin (hidup/mati/buka kunci/putar), jalankan arahan shell dan pindahkan fail. Dioptimumkan untuk Ejen: output JSON berstruktur, penyasaran elemen berasaskan indeks, serta App Profiles dengan pautan dalam dan susun atur pratetap untuk aplikasi popular."
description_vi: "Hoạt động như mắt, tay và tai của bạn trên Android. Xem màn hình (ảnh chụp + cây UI được lập chỉ mục), tương tác (chạm, vuốt, cuộn, nhập, xóa ô nhập), điều hướng qua deep link (vượt qua hạn chế nhập văn bản CJK), chờ trạng thái UI thay đổi thay vì thăm dò, giám sát văn bản UI trực tiếp qua khung trợ năng (hoạt động cả khi phát video), thu âm thanh hệ thống (Android 11+, có thể truyền luồng WAV cho công cụ ASR), quản lý toàn bộ vòng đời ứng dụng (cài đặt/gỡ cài đặt/xóa dữ liệu), điều khiển màn hình (bật/tắt/mở khóa/xoay), chạy lệnh shell và truyền tệp. Tối ưu cho tác nhân: đầu ra JSON có cấu trúc, định vị phần tử dựa trên chỉ mục, và App Profiles với deep link và bố cục dựng sẵn cho các ứng dụng phổ biến."
homepage: https://github.com/llm-net/adb-claw
metadata:
  {
    "openclaw":
      {
        "emoji": "📱",
        "version": "1.6.1",
        "os": ["darwin", "linux"],
        "tags": ["android", "adb", "mobile", "automation", "ui-testing", "device-control", "deep-link", "screenshot", "accessibility", "monitoring"],
        "requires": { "bins": ["adb-claw", "adb"] },
        "install":
          [
            {
              "id": "adb-claw-darwin-arm64",
              "kind": "download",
              "url": "https://github.com/llm-net/adb-claw/releases/latest/download/adb-claw-darwin-arm64",
              "bins": ["adb-claw"],
              "os": "darwin",
              "label": "Download adb-claw (macOS Apple Silicon)",
            },
            {
              "id": "adb-claw-darwin-amd64",
              "kind": "download",
              "url": "https://github.com/llm-net/adb-claw/releases/latest/download/adb-claw-darwin-amd64",
              "bins": ["adb-claw"],
              "os": "darwin",
              "label": "Download adb-claw (macOS Intel)",
            },
            {
              "id": "adb-claw-linux-amd64",
              "kind": "download",
              "url": "https://github.com/llm-net/adb-claw/releases/latest/download/adb-claw-linux-amd64",
              "bins": ["adb-claw"],
              "os": "linux",
              "label": "Download adb-claw (Linux x86_64)",
            },
            {
              "id": "adb-claw-linux-arm64",
              "kind": "download",
              "url": "https://github.com/llm-net/adb-claw/releases/latest/download/adb-claw-linux-arm64",
              "bins": ["adb-claw"],
              "os": "linux",
              "label": "Download adb-claw (Linux ARM64)",
            },
            {
              "id": "adb-brew",
              "kind": "brew",
              "formula": "android-platform-tools",
              "bins": ["adb"],
              "label": "Install ADB (brew)",
            },
          ],
      },
  }
---

# ADB Claw — Android Device Control

Your eyes, hands, and ears on Android. See what's on screen, tap any element, scroll through content, open deep links, wait for UI changes, capture system audio, manage apps, and more — all through a single CLI with structured JSON output.

## Why ADB Claw

**Superpowers — What You Can't Get Elsewhere:**
- **Live stream intelligence** — `monitor` connects to Android's accessibility framework, reading all UI text in real-time — even during video playback and live streams where `uiautomator dump` hangs. Chat messages, captions, dynamic overlays — data no other tool exposes to agents.
- **System audio capture** — `audio capture` records device audio via REMOTE_SUBMIX (Android 11+); streams WAV to stdout for piping to ASR tools. Combined with `monitor`, you get full sensory coverage: visual text + audio.

**Core Strengths:**
- **Observe → Act → Verify loop** — `observe` returns screenshot + indexed UI tree in one call; use element indices to target precisely across any screen size
- **Deep links bypass CJK limits** — `adb input text` can't type Chinese/Japanese/Korean; `adb-claw open 'app://search?keyword=中文'` can
- **Wait, don't poll** — `wait --text "Done"` blocks until the UI element appears, replacing fragile sleep/observe loops
- **Smart scroll** — auto-calculates swipe coordinates from screen size; supports direction, page count, and scrolling within specific elements
- **App Profiles** — pre-built knowledge (deep links, layouts, known issues) for popular apps like Douyin; load once, skip trial-and-error
- **Full app lifecycle** — install, launch, stop, uninstall, clear data — no raw `adb` needed
- **Agent-optimized JSON** — every command returns `{ok, command, data, error, duration_ms}` with actionable `suggestion` on errors
- **Minimal device footprint** — nearly all operations are pure ADB commands; only `monitor` and `audio capture` push temporary ~7KB helpers that auto-exit

**Actively Evolving** — new capabilities ship regularly. Each release expands what you can perceive and control on Android devices.

## Getting Started

### Claude Code

Install the plugin, then just talk to Claude — no slash commands needed:

```bash
claude plugin add llm-net/adb-claw
```

The plugin auto-downloads the adb-claw binary on first session. Make sure `adb` is installed and a device is connected via USB with debugging enabled.

Then simply ask Claude to interact with your Android device:

```
"Take a screenshot of my phone"
"Open Douyin and search for 猫咪"
"Tap the Login button"
"Monitor the live stream chat for 30 seconds"
```

Claude reads the Triggers list below and automatically activates this skill when your message matches — no explicit invocation required.

### OpenClaw

Install from ClawHub:

```bash
claw install adb-claw
```

Same natural-language triggers apply. Ask your agent to control an Android device and it will invoke adb-claw commands.

## Triggers

These patterns tell the agent when to activate this skill:

- User asks to control, interact with, or automate an Android device
- User asks to test a mobile app or UI on Android
- User mentions tapping, swiping, scrolling, screenshots, or app management on Android
- User wants to open a URL, deep link, or specific app screen on a connected device
- User wants to wait for UI elements to appear/disappear on Android
- User wants to manage screen state (on/off/unlock/rotation) on Android
- User wants to push/pull files to/from an Android device
- User wants to monitor live stream chat or read UI text during video playback on Android
- User wants to capture or record audio from an Android device
- User wants to grab shopping cart products from a Douyin live stream
- User wants to run shell commands on an Android device

## Binary

The adb-claw binary is located at `${CLAUDE_PLUGIN_ROOT}/bin/adb-claw`.

The binary is installed automatically via the SessionStart hook. If `adb-claw` is not available, inform the user that the plugin needs to be reinstalled — do not attempt to download or install it yourself.

## Setup

Requires two binaries:

1. **adb-claw** — the control CLI
2. **adb** — Android Debug Bridge (from Android SDK Platform-Tools)

### Install adb-claw

Installed automatically by the plugin. For manual installation, see [GitHub Releases](https://github.com/llm-net/adb-claw/releases).

### Install adb

```bash
# macOS
brew install android-platform-tools

# Linux (Debian/Ubuntu)
sudo apt install android-tools-adb
```

### Connect device

**The Android device must have USB debugging enabled and be connected via USB.** This is the most common blocker — most users haven't turned it on. When a user first asks to control their phone, **always check connection first** (`adb-claw doctor`) and if it fails, **walk them through the setup steps below** before attempting any other commands.

#### How to enable USB debugging (guide the user through this)

1. **Open Settings** on the Android phone
2. Go to **About phone** (some phones: Settings → My device)
3. Tap **Build number** (or MIUI version) **7 times** — a toast confirming Developer Mode is enabled will appear
4. Go back to **Settings → Additional settings → Developer options** (path varies by brand):
   - Xiaomi/Redmi: Settings → Additional settings → Developer options
   - Samsung: Settings → Developer options
   - Pixel/Stock: Settings → System → Developer options
   - OPPO/Vivo: Settings → System management → Developer options
5. Enable **USB debugging** toggle
6. Connect phone to computer via USB cable
7. A dialog "Allow USB debugging?" will appear on the phone — tap **Allow** (check "Always allow from this computer" for convenience)

#### Verify connection

```bash
adb-claw doctor    # Checks adb, device connection, and capabilities
```

If `doctor` reports no device, ask the user to:
- Check the USB cable (some cables are charge-only, no data)
- Try a different USB port
- Re-authorize USB debugging on the phone (revoke and re-allow)
- On some phones, change USB mode from "Charging" to "File Transfer" in the notification shade

## Quick Start

The core loop is **observe → decide → act → observe**:

```bash
# 1. See what's on screen
adb-claw observe --width 540

# 2. Act on what you see (use element index from observe output)
adb-claw tap --index 3

# 3. Verify the result
adb-claw observe --width 540
```

For CJK apps, use deep links to bypass text input limits:

```bash
# Search in Douyin (Chinese TikTok) — no manual typing needed
adb-claw open 'snssdk1128://search/result?keyword=猫咪'

# Wait for results to load
adb-claw wait --text "综合" --timeout 5000
```

## App Profiles

App Profiles are pre-built knowledge bases for specific apps — deep links, UI layouts, device-specific behavior, and known issues. They dramatically reduce the trial-and-error needed to automate an app.

**Available Profiles**: `skills/apps/` directory

| App | File | Key Content |
|-----|------|-------------|
| Douyin (抖音) | `douyin.md` | Search/user/live deep links, feed/search/profile layouts, Phone vs Pad differences, live stream chat monitoring |
| Meituan (美团) | `meituan.md` | Search/waimai deep links, homepage/menu/search layouts, WebView workarounds, popup chain handling |

**Usage**:
1. `adb-claw app current` → get foreground app package name
2. Check `skills/apps/` for a matching Profile
3. Has Profile → use deep links and known layouts (fast path)
4. No Profile → `observe` + explore (slow path)
5. Check device form factor: `adb-claw device info` → short edge < 1200px = Phone, >= 1200px = Pad

Profiles are plain Markdown files. New app support = drop a `.md` file into `skills/apps/`.

## Global Flags

| Flag | Short | Description | Default |
|------|-------|-------------|---------|
| `--serial` | `-s` | Target device serial (when multiple devices connected) | auto-detect |
| `--output` | `-o` | Output format: `json`, `text`, `quiet` | `json` |
| `--timeout` | | Command timeout in milliseconds | `30000` |
| `--verbose` | | Enable debug output to stderr | `false` |

## Commands

### observe — Screenshot + UI Tree (Primary Command)

Captures screenshot and UI element tree in one call. **Always use this before and after actions.**

```bash
adb-claw observe              # Default
adb-claw observe --width 540  # Scale screenshot width
```

Returns: base64 PNG screenshot, indexed UI elements with text/id/bounds/center coordinates.

### screenshot — Capture Screen

```bash
adb-claw screenshot                      # Returns base64 PNG in JSON
adb-claw screenshot -f output.png        # Save to file
adb-claw screenshot --width 540          # Scale down
```

### tap — Tap UI Element

Tap by element index (preferred), resource ID, text, or coordinates:

```bash
adb-claw tap --index 5            # Tap element #5 from observe output
adb-claw tap --id "com.app:id/btn" # Tap by resource ID
adb-claw tap --text "Submit"       # Tap by visible text
adb-claw tap 540 960              # Tap coordinates (x y)
```

**Always prefer `--index` over coordinates.** Index values come from `observe` output.

### long-press — Long Press

```bash
adb-claw long-press 540 960              # Default duration
adb-claw long-press 540 960 --duration 2000  # 2 seconds
```

### swipe — Swipe Gesture

```bash
adb-claw swipe 540 1800 540 600           # Swipe up (scroll down)
adb-claw swipe 540 600 540 1800           # Swipe down (scroll up)
adb-claw swipe 900 960 100 960            # Swipe left
adb-claw swipe 540 1800 540 600 --duration 500  # Slow swipe
```

### type — Input Text (ASCII only)

```bash
adb-claw type "Hello world"
```

**Important**: Only ASCII text is supported. For CJK/emoji input, use `open` with deep links (e.g., `adb-claw open 'myapp://search?keyword=中文'`).

### key — Press System Key

```bash
adb-claw key HOME        # Home screen
adb-claw key BACK        # Navigate back
adb-claw key ENTER       # Confirm / submit
adb-claw key TAB         # Next field
adb-claw key DEL         # Delete character
adb-claw key POWER       # Power button
adb-claw key VOLUME_UP   # Volume up
adb-claw key VOLUME_DOWN # Volume down
adb-claw key PASTE       # Paste from clipboard
adb-claw key COPY        # Copy selection
adb-claw key CUT         # Cut selection
adb-claw key WAKEUP      # Wake screen
adb-claw key SLEEP       # Sleep screen
```

### clear-field — Clear Input Field

Clear text in the currently focused input field. Optionally tap an element first to focus it.

```bash
adb-claw clear-field                   # Clear focused field
adb-claw clear-field --index 5         # Focus element #5 then clear
adb-claw clear-field --id "input_name" # Focus by resource ID then clear
adb-claw clear-field --text "Username" # Focus by text then clear
```

Uses Ctrl+A+DEL on SDK 31+, falls back to repeated DEL on older devices.

### open — Open URI (Deep Link)

Open any URI using Android's ACTION_VIEW intent. The key to CJK text input — pass Chinese/Japanese/Korean text as URL parameters in deep links.

```bash
adb-claw open https://www.google.com
adb-claw open myapp://path/to/screen
adb-claw open "market://details?id=com.example"
adb-claw open "snssdk1128://search/result?keyword=猫咪"   # Douyin search in Chinese
```

### scroll — Smart Scroll

Scroll the screen or a specific scrollable element. Auto-calculates swipe coordinates from screen size — no manual coordinate math needed.

```bash
adb-claw scroll down                  # Scroll down one page
adb-claw scroll up                    # Scroll up one page
adb-claw scroll down --pages 3        # Scroll down 3 pages
adb-claw scroll down --index 5        # Scroll within element #5
adb-claw scroll left --distance 500   # Scroll left 500 pixels
```

**Always prefer `scroll` over manual `swipe` for page navigation.**

### wait — Wait for UI Condition

Wait for a UI element or activity to appear or disappear. Replaces fragile sleep+observe polling loops with a single blocking call.

```bash
adb-claw wait --text "Login"                 # Wait for text to appear
adb-claw wait --id "btn_submit"              # Wait for element by ID
adb-claw wait --text "Loading" --gone        # Wait for text to disappear
adb-claw wait --activity ".MainActivity"     # Wait for activity
adb-claw wait --text "Done" --timeout 20000  # Custom timeout (20s)
```

Default timeout: 10s. Default poll interval: 800ms.

### screen — Screen Management

```bash
adb-claw screen status               # Display on/off, locked, rotation
adb-claw screen on                   # Wake up screen
adb-claw screen off                  # Turn off screen
adb-claw screen unlock               # Wake + swipe unlock (no password)
adb-claw screen rotation auto        # Enable auto-rotation
adb-claw screen rotation 0           # Portrait
adb-claw screen rotation 1           # Landscape
```

### app — App Management

```bash
adb-claw app list         # Third-party apps
adb-claw app list --all   # Include system apps
adb-claw app current      # Current foreground app
adb-claw app launch <pkg> # Launch app by package name
adb-claw app stop <pkg>   # Force stop app
adb-claw app install <apk> [--replace]  # Install APK
adb-claw app uninstall <pkg>            # Uninstall app
adb-claw app clear <pkg>               # Clear app data/cache
```

### monitor — Continuous UI Text Monitoring

Monitor UI text by connecting directly to the Android accessibility framework. Unlike `ui tree` which uses `uiautomator dump`, this command skips video surface nodes and works reliably during live streams and video playback.

```bash
adb-claw monitor                            # 10s bounded, returns JSON envelope
adb-claw monitor --duration 30000           # 30s bounded
adb-claw monitor --stream --duration 60000  # 60s streaming, JSON lines
adb-claw monitor --interval 1000            # Faster polling (1s)
```

**Bounded mode** (default): runs for `--duration` ms, returns all unique text entries in a JSON envelope.

**Streaming mode** (`--stream`): outputs each new text as a JSON line in real time.

Default duration: 10s. Default poll interval: 2s.

Note: This command pushes a small (~7KB) DEX helper to the device on first use. The helper runs temporarily via `app_process` and exits when monitoring completes.

### audio capture — System Audio Capture (Android 11+)

Capture system audio via REMOTE_SUBMIX. Streams WAV (16kHz mono 16-bit PCM) to stdout for piping to external tools, or saves to a file.

**WARNING**: Device speakers are muted while capturing.

```bash
adb-claw audio capture                            # Stream WAV to stdout (10s)
adb-claw audio capture --duration 30000           # Stream 30s
adb-claw audio capture --duration 0               # Stream until killed (Ctrl+C)
adb-claw audio capture --file recording.wav       # Save to file, returns JSON envelope
adb-claw audio capture --rate 44100               # Custom sample rate
```

**Stream mode** (default): outputs WAV to stdout — designed for piping:

```bash
adb-claw audio capture --stream --duration 30000 | asrclaw transcribe --stream --lang zh
```

**File mode** (`--file`): saves to local file and returns JSON envelope with file path, byte count, and duration.

Default duration: 10s. Default sample rate: 16000 Hz.

Requires Android 11+ (API 30). Like `monitor`, this command pushes a small DEX helper to the device on first use.

**When to use audio capture vs monitor**:
- `monitor` — read UI text (chat messages, labels, captions) as structured data
- `audio capture` — record what's being heard (speech, music, sound effects) as audio

For live streams, they complement each other: `monitor` captures on-screen chat text while `audio capture` captures the streamer's voice.

### live cart — Douyin Shopping Cart Capture (抖音小黄车)

Grab product information from a Douyin live stream shopping cart. Captures the currently explaining product (without opening the cart) and the first N products in the cart list.

This command is **Douyin-specific** — it relies on Douyin's UI patterns and accessibility node structure.

```bash
adb-claw live cart              # Top 10 products + explaining product
adb-claw live cart --count 5    # Top 5 products
adb-claw live cart --count 20   # Top 20 products
```

**How it works**:
1. Reads the "讲解中" floating card via accessibility (no cart open needed)
2. Taps the shopping cart button to open the panel
3. Scrolls slowly through products with continuous accessibility polling
4. Stops when products 1..N are all captured (consecutive, no gaps)
5. Closes the cart and outputs structured JSON

Returns: product number, title, price, sold count, shop name, tags for each product, plus the currently explaining product if any.

**Must be used while viewing a Douyin live stream with a shopping cart.**

### shell — Run Raw Shell Command

Escape hatch for anything `adb-claw` doesn't have a dedicated command for.

```bash
adb-claw shell "ls /sdcard/"
adb-claw shell "getprop ro.build.version.release"
adb-claw shell "settings put system screen_brightness 128"
```

Returns stdout, stderr, and exit_code in JSON envelope.

### file — File Transfer

```bash
adb-claw file push ./local.apk /sdcard/      # Push to device
adb-claw file pull /sdcard/photo.jpg ./       # Pull from device
```

### device — Device Info

```bash
adb-claw device list      # List connected devices
adb-claw device info      # Model, Android version, screen size, density
```

### ui — UI Element Inspection

```bash
adb-claw ui tree                    # Full UI element tree
adb-claw ui find --text "Settings"  # Find by text
adb-claw ui find --id "com.app:id/title"  # Find by resource ID
adb-claw ui find --index 3          # Find by index
```

## Workflow Patterns

### Always Observe First

Before any action, run `observe` to see the screen. After every action, `observe` again to verify.

```
1. adb-claw observe          → See what's on screen
2. adb-claw tap --index 3    → Perform action
3. adb-claw observe          → Verify result
```

### Prefer Index-Based Targeting

Use `--index N` over coordinates. Indices from `observe` are stable across screen sizes.

### Type After Focus

Always tap an input field first, then type:

```
1. adb-claw tap --index 7       → Focus the text field
2. adb-claw type "search query" → Enter text
3. adb-claw key ENTER           → Submit
```

### Scroll Pattern

```
adb-claw scroll down             # Scroll down one page
adb-claw scroll up --pages 3     # Scroll up multiple pages
adb-claw scroll down --index 5   # Scroll within a specific element
```

**Always prefer `scroll` over manual `swipe`.** After scrolling, always `observe`.

### CJK Text Input

`adb-claw type` only supports ASCII. For Chinese/Japanese/Korean input:

1. **Preferred**: Use `adb-claw open` with deep links (e.g., `adb-claw open 'myapp://search?keyword=中文'`)
2. **Clear before input**: `adb-claw clear-field --index 7` to clear existing text first

### Wait for Page Load

Instead of repeated `observe` polling, use `wait`:

```
1. adb-claw tap --index 3                      → Trigger navigation
2. adb-claw wait --text "Welcome" --timeout 15000  → Wait for new page
3. adb-claw observe                             → See the loaded page
```

### Device Form Factor Detection

Use `adb-claw device info` to get screen size, then determine form factor:
- Short edge < 1200px → **Phone** (portrait-first)
- Short edge >= 1200px → **Pad/Fold** (landscape-first)

Swipe coordinates and UI layouts differ between Phone and Pad. App Profiles document these differences.

### Audio Capture

First check if the device supports it:

```
1. adb-claw device info              → Check Android version (need 11+ / SDK 30+)
```

To record audio to a file for the user:

```
1. adb-claw audio capture --file recording.wav --duration 30000   → Record 30s
```

To transcribe live audio (requires `asrclaw` installed separately):

```
1. adb-claw audio capture --stream --duration 60000 | asrclaw transcribe --stream --lang zh
```

**Important**: Device speakers are muted during capture. Inform the user before starting. For live streams, combine with `monitor` for complete context (audio + chat text).

### Douyin Live Cart

Grab shopping cart products from a Douyin live stream:

```
1. Enter a Douyin live stream with a shopping cart (小黄车)
2. adb-claw live cart                    → Capture top 10 products + explaining product
3. adb-claw live cart --count 20         → Capture more products
```

The command handles everything automatically: opens cart, scrolls, captures, closes. No manual tapping needed.

### Error Recovery

If an action fails or produces unexpected results:
1. Run `observe` to see the current state
2. Check if the screen changed unexpectedly (dialog, permission prompt)
3. Adjust and retry

## Output Format

All commands return JSON:

```json
{
  "ok": true,
  "command": "tap",
  "data": { ... },
  "duration_ms": 150,
  "timestamp": "2026-03-12T10:00:00Z"
}
```

On error:

```json
{
  "ok": false,
  "error": {
    "code": "DEVICE_NOT_FOUND",
    "message": "No device connected",
    "suggestion": "Connect a device via USB and enable USB debugging"
  }
}
```

## Security & Trust

**What adb-claw is**: A pure CLI wrapper around standard `adb` commands. It translates high-level instructions (e.g., `adb-claw tap --index 3`) into `adb shell input tap ...` calls. That's it.

**What adb-claw does NOT do**:
- Does not install APKs or persistent services on the device — `monitor` and `audio capture` each push a temporary ~7KB DEX that runs briefly and auto-exits
- Does not collect or transmit data — no telemetry, no analytics, no network requests
- Does not request credentials or environment variables
- Does not modify your host system beyond placing the binary

**Source code is fully open**: [github.com/llm-net/adb-claw](https://github.com/llm-net/adb-claw). If you don't trust pre-built binaries, you can **audit the source code and build from source** — see the [README](https://github.com/llm-net/adb-claw#readme) for instructions. Every release also includes SHA256 checksums for binary verification.

**Device sensitivity**: adb-claw can capture screenshots, record system audio, and control apps on the connected device — this is the core purpose of the tool. Only connect devices you trust, and disable USB debugging when not actively using adb-claw.

**Agent scope**: adb-claw commands are the only commands this skill should execute. Do not run install scripts, download binaries, or modify the host system. If adb-claw or adb is not available, inform the user.

## Troubleshooting

| Problem | Solution |
|---------|----------|
| No devices found | Walk the user through: Settings → About phone → tap Build number 7x → Developer options → enable USB debugging → reconnect USB → approve the "Allow USB debugging" dialog on phone. See Setup section for full guide |
| adb not found | `brew install android-platform-tools` (macOS) |
| Tap hits wrong element | Use `--index` instead of coordinates; re-run `observe` |
| `type` doesn't work | Tap input field first to focus; ASCII only |
| CJK text needed | Use `adb-claw open` with deep link containing the text as URL parameter |
| UI dump fails | Pause animations (tap to pause video), wait 1s, retry |
| UI dump fails on search pages | Search results may auto-play video previews; use `screenshot` instead or `monitor` to read text |
| UI dump fails during live stream | Use `monitor` command — it bypasses video surfaces via accessibility framework |
| Command timeout | Increase with `--timeout 60000` |
| Permission dialog | Use `observe` to see it, tap the allow/skip button |
| Screen is off | `adb-claw screen on` or `adb-claw screen unlock` |
| Audio capture fails | Requires Android 11+ (API 30); check with `adb-claw device info` |
| No audio captured | REMOTE_SUBMIX may not be available on all devices/ROMs |
| Speakers muted during capture | Expected behavior — REMOTE_SUBMIX redirects audio output |

---

## 中文说明

# ADB Claw — Android 设备控制

在 Android 上充当你的眼睛、双手和耳朵。查看屏幕上的内容、点击任意元素、滚动浏览内容、打开深度链接、等待 UI 变化、采集系统音频、管理应用等等——全部通过单个 CLI 完成，并输出结构化 JSON。

## 为什么选择 ADB Claw

**超能力——其他工具给不了的能力：**
- **直播流智能** — `monitor` 连接到 Android 的无障碍框架，实时读取所有 UI 文本——即使在视频播放和直播期间（此时 `uiautomator dump` 会卡死）也能工作。聊天消息、字幕、动态浮层——这些数据是其他工具无法提供给 Agent 的。
- **系统音频采集** — `audio capture` 通过 REMOTE_SUBMIX 录制设备音频（Android 11+）；将 WAV 流输出到 stdout，可传给 ASR 工具。结合 `monitor`，你就获得了完整的感知覆盖：视觉文本 + 音频。

**核心优势：**
- **观察 → 行动 → 验证 循环** — `observe` 一次调用返回截图 + 索引化 UI 树；使用元素索引在任意屏幕尺寸下精确定位
- **深度链接绕过中日韩限制** — `adb input text` 无法输入中文/日文/韩文；`adb-claw open 'app://search?keyword=中文'` 可以
- **等待，而非轮询** — `wait --text "Done"` 会阻塞直到 UI 元素出现，取代脆弱的 sleep/observe 循环
- **智能滚动** — 根据屏幕尺寸自动计算滑动坐标；支持方向、翻页数，以及在特定元素内滚动
- **App Profiles** — 为抖音等热门应用预置的知识库（深度链接、布局、已知问题）；加载一次，免去反复试错
- **完整应用生命周期** — 安装、启动、停止、卸载、清除数据——无需原生 `adb`
- **Agent 优化的 JSON** — 每条命令都返回 `{ok, command, data, error, duration_ms}`，出错时带可操作的 `suggestion`
- **极小的设备占用** — 几乎所有操作都是纯 ADB 命令；只有 `monitor` 和 `audio capture` 会推送临时的约 7KB 辅助程序，且会自动退出

**持续演进** — 新能力定期发布。每个版本都扩展你在 Android 设备上可感知和可控制的范围。

## 快速上手

### Claude Code

安装插件，然后直接和 Claude 对话——无需斜杠命令：

```bash
claude plugin add llm-net/adb-claw
```

插件会在首次会话时自动下载 adb-claw 二进制文件。请确保已安装 `adb`，并通过 USB 连接了已开启调试的设备。

然后只需让 Claude 与你的 Android 设备交互：

```
"Take a screenshot of my phone"
"Open Douyin and search for 猫咪"
"Tap the Login button"
"Monitor the live stream chat for 30 seconds"
```

Claude 会读取下方的 Triggers 列表，当你的消息匹配时自动激活此 skill——无需显式调用。

### OpenClaw

从 ClawHub 安装：

```bash
claw install adb-claw
```

同样适用自然语言触发。让你的 Agent 控制 Android 设备，它就会调用 adb-claw 命令。

## 触发条件（Triggers）

以下模式告诉 Agent 何时激活此 skill：

- 用户要求控制、交互或自动化 Android 设备
- 用户要求在 Android 上测试移动应用或 UI
- 用户提到在 Android 上点击、滑动、滚动、截图或应用管理
- 用户想在已连接的设备上打开 URL、深度链接或某个特定的应用界面
- 用户想等待 Android 上的 UI 元素出现/消失
- 用户想管理 Android 上的屏幕状态（开/关/解锁/旋转）
- 用户想向 Android 设备推送/拉取文件
- 用户想监控直播聊天或在视频播放期间读取 Android 上的 UI 文本
- 用户想采集或录制 Android 设备的音频
- 用户想抓取抖音直播间的购物车商品
- 用户想在 Android 设备上运行 shell 命令

## 二进制文件

adb-claw 二进制文件位于 `${CLAUDE_PLUGIN_ROOT}/bin/adb-claw`。

该二进制文件由 SessionStart hook 自动安装。如果 `adb-claw` 不可用，请告知用户需要重新安装插件——不要尝试自行下载或安装。

## 环境配置

需要两个二进制文件：

1. **adb-claw** — 控制用 CLI
2. **adb** — Android Debug Bridge（来自 Android SDK Platform-Tools）

### 安装 adb-claw

由插件自动安装。如需手动安装，见 [GitHub Releases](https://github.com/llm-net/adb-claw/releases)。

### 安装 adb

```bash
# macOS
brew install android-platform-tools

# Linux (Debian/Ubuntu)
sudo apt install android-tools-adb
```

### 连接设备

**Android 设备必须开启 USB 调试，并通过 USB 连接。** 这是最常见的拦路虎——大多数用户没有开启它。当用户首次要求控制手机时，**务必先检查连接**（`adb-claw doctor`），如果失败，在尝试任何其他命令之前，**先引导用户完成下方的设置步骤**。

#### 如何开启 USB 调试（引导用户完成）

1. 在 Android 手机上**打开设置**
2. 进入**关于手机**（部分手机：设置 → 我的设备）
3. 连续点击**版本号**（或 MIUI 版本）**7 次**——会出现确认开启开发者模式的提示
4. 返回到**设置 → 更多设置 → 开发者选项**（路径因品牌而异）：
   - 小米/红米：设置 → 更多设置 → 开发者选项
   - 三星：设置 → 开发者选项
   - Pixel/原生：设置 → 系统 → 开发者选项
   - OPPO/Vivo：设置 → 系统管理 → 开发者选项
5. 开启 **USB 调试** 开关
6. 用 USB 数据线将手机连接到电脑
7. 手机上会弹出"允许 USB 调试？"对话框——点击**允许**（为方便起见可勾选"始终允许使用这台计算机进行调试"）

#### 验证连接

```bash
adb-claw doctor    # Checks adb, device connection, and capabilities
```

如果 `doctor` 报告未发现设备，请让用户：
- 检查 USB 数据线（有些线只能充电，不能传输数据）
- 换一个 USB 接口
- 在手机上重新授权 USB 调试（撤销并重新允许）
- 在部分手机上，从通知栏将 USB 模式从"充电"改为"文件传输"

## 快速开始

核心循环是 **observe → decide → act → observe**：

```bash
# 1. See what's on screen
adb-claw observe --width 540

# 2. Act on what you see (use element index from observe output)
adb-claw tap --index 3

# 3. Verify the result
adb-claw observe --width 540
```

对于中日韩应用，使用深度链接绕过文本输入限制：

```bash
# Search in Douyin (Chinese TikTok) — no manual typing needed
adb-claw open 'snssdk1128://search/result?keyword=猫咪'

# Wait for results to load
adb-claw wait --text "综合" --timeout 5000
```

## App Profiles

App Profiles 是针对特定应用预置的知识库——深度链接、UI 布局、设备特定行为和已知问题。它们大幅减少了自动化某个应用所需的试错。

**可用的 Profiles**：`skills/apps/` 目录

| 应用 | 文件 | 关键内容 |
|-----|------|---------|
| 抖音（Douyin） | `douyin.md` | 搜索/用户/直播深度链接，信息流/搜索/个人主页布局，手机版与平板版差异，直播聊天监控 |
| 美团（Meituan） | `meituan.md` | 搜索/外卖深度链接，首页/菜单/搜索布局，WebView 变通方案，弹窗链处理 |

**使用方法**：
1. `adb-claw app current` → 获取前台应用包名
2. 在 `skills/apps/` 中查找匹配的 Profile
3. 有 Profile → 使用深度链接和已知布局（快速路径）
4. 无 Profile → `observe` + 探索（慢速路径）
5. 检查设备形态：`adb-claw device info` → 短边 < 1200px 为手机，>= 1200px 为平板

Profiles 是纯 Markdown 文件。新增应用支持 = 在 `skills/apps/` 中放入一个 `.md` 文件。

## 全局标志（Global Flags）

| 标志 | 简写 | 说明 | 默认值 |
|------|-------|-------------|---------|
| `--serial` | `-s` | 目标设备序列号（连接多台设备时使用） | auto-detect |
| `--output` | `-o` | 输出格式：`json`、`text`、`quiet` | `json` |
| `--timeout` | | 命令超时（毫秒） | `30000` |
| `--verbose` | | 向 stderr 输出调试信息 | `false` |

## 命令

### observe — 截图 + UI 树（主命令）

一次调用即捕获截图和 UI 元素树。**在每次操作前后都使用它。**

```bash
adb-claw observe              # Default
adb-claw observe --width 540  # Scale screenshot width
```

返回：base64 PNG 截图，以及带 text/id/bounds/中心坐标的索引化 UI 元素。

### screenshot — 截取屏幕

```bash
adb-claw screenshot                      # Returns base64 PNG in JSON
adb-claw screenshot -f output.png        # Save to file
adb-claw screenshot --width 540          # Scale down
```

### tap — 点击 UI 元素

按元素索引（首选）、资源 ID、文本或坐标点击：

```bash
adb-claw tap --index 5            # Tap element #5 from observe output
adb-claw tap --id "com.app:id/btn" # Tap by resource ID
adb-claw tap --text "Submit"       # Tap by visible text
adb-claw tap 540 960              # Tap coordinates (x y)
```

**始终优先使用 `--index` 而非坐标。** 索引值来自 `observe` 输出。

### long-press — 长按

```bash
adb-claw long-press 540 960              # Default duration
adb-claw long-press 540 960 --duration 2000  # 2 seconds
```

### swipe — 滑动手势

```bash
adb-claw swipe 540 1800 540 600           # Swipe up (scroll down)
adb-claw swipe 540 600 540 1800           # Swipe down (scroll up)
adb-claw swipe 900 960 100 960            # Swipe left
adb-claw swipe 540 1800 540 600 --duration 500  # Slow swipe
```

### type — 输入文本（仅 ASCII）

```bash
adb-claw type "Hello world"
```

**重要**：仅支持 ASCII 文本。中日韩/emoji 输入请使用带深度链接的 `open`（例如 `adb-claw open 'myapp://search?keyword=中文'`）。

### key — 按下系统按键

```bash
adb-claw key HOME        # Home screen
adb-claw key BACK        # Navigate back
adb-claw key ENTER       # Confirm / submit
adb-claw key TAB         # Next field
adb-claw key DEL         # Delete character
adb-claw key POWER       # Power button
adb-claw key VOLUME_UP   # Volume up
adb-claw key VOLUME_DOWN # Volume down
adb-claw key PASTE       # Paste from clipboard
adb-claw key COPY        # Copy selection
adb-claw key CUT         # Cut selection
adb-claw key WAKEUP      # Wake screen
adb-claw key SLEEP       # Sleep screen
```

### clear-field — 清空输入框

清空当前聚焦的输入框中的文本。可选择先点击某个元素使其聚焦。

```bash
adb-claw clear-field                   # Clear focused field
adb-claw clear-field --index 5         # Focus element #5 then clear
adb-claw clear-field --id "input_name" # Focus by resource ID then clear
adb-claw clear-field --text "Username" # Focus by text then clear
```

在 SDK 31+ 上使用 Ctrl+A+DEL，在更老的设备上回退为反复按 DEL。

### open — 打开 URI（深度链接）

使用 Android 的 ACTION_VIEW intent 打开任意 URI。这是中日韩文本输入的关键——将中文/日文/韩文文本作为 URL 参数放入深度链接中。

```bash
adb-claw open https://www.google.com
adb-claw open myapp://path/to/screen
adb-claw open "market://details?id=com.example"
adb-claw open "snssdk1128://search/result?keyword=猫咪"   # Douyin search in Chinese
```

### scroll — 智能滚动

滚动屏幕或某个特定的可滚动元素。根据屏幕尺寸自动计算滑动坐标——无需手动计算坐标。

```bash
adb-claw scroll down                  # Scroll down one page
adb-claw scroll up                    # Scroll up one page
adb-claw scroll down --pages 3        # Scroll down 3 pages
adb-claw scroll down --index 5        # Scroll within element #5
adb-claw scroll left --distance 500   # Scroll left 500 pixels
```

**翻页导航时，始终优先使用 `scroll` 而非手动 `swipe`。**

### wait — 等待 UI 条件

等待某个 UI 元素或 activity 出现或消失。用一次阻塞调用取代脆弱的 sleep+observe 轮询循环。

```bash
adb-claw wait --text "Login"                 # Wait for text to appear
adb-claw wait --id "btn_submit"              # Wait for element by ID
adb-claw wait --text "Loading" --gone        # Wait for text to disappear
adb-claw wait --activity ".MainActivity"     # Wait for activity
adb-claw wait --text "Done" --timeout 20000  # Custom timeout (20s)
```

默认超时：10 秒。默认轮询间隔：800 毫秒。

### screen — 屏幕管理

```bash
adb-claw screen status               # Display on/off, locked, rotation
adb-claw screen on                   # Wake up screen
adb-claw screen off                  # Turn off screen
adb-claw screen unlock               # Wake + swipe unlock (no password)
adb-claw screen rotation auto        # Enable auto-rotation
adb-claw screen rotation 0           # Portrait
adb-claw screen rotation 1           # Landscape
```

### app — 应用管理

```bash
adb-claw app list         # Third-party apps
adb-claw app list --all   # Include system apps
adb-claw app current      # Current foreground app
adb-claw app launch <pkg> # Launch app by package name
adb-claw app stop <pkg>   # Force stop app
adb-claw app install <apk> [--replace]  # Install APK
adb-claw app uninstall <pkg>            # Uninstall app
adb-claw app clear <pkg>               # Clear app data/cache
```

### monitor — 持续 UI 文本监控

通过直接连接 Android 无障碍框架来监控 UI 文本。与使用 `uiautomator dump` 的 `ui tree` 不同，此命令会跳过视频表面节点，在直播和视频播放期间也能可靠工作。

```bash
adb-claw monitor                            # 10s bounded, returns JSON envelope
adb-claw monitor --duration 30000           # 30s bounded
adb-claw monitor --stream --duration 60000  # 60s streaming, JSON lines
adb-claw monitor --interval 1000            # Faster polling (1s)
```

**有界模式**（默认）：运行 `--duration` 毫秒，在 JSON 信封中返回所有唯一文本条目。

**流式模式**（`--stream`）：实时将每条新文本作为一行 JSON 输出。

默认时长：10 秒。默认轮询间隔：2 秒。

注意：此命令首次使用时会向设备推送一个很小的（约 7KB）DEX 辅助程序。该辅助程序通过 `app_process` 临时运行，并在监控完成时退出。

### audio capture — 系统音频采集（Android 11+）

通过 REMOTE_SUBMIX 采集系统音频。将 WAV（16kHz 单声道 16 位 PCM）流输出到 stdout 以便传给外部工具，或保存到文件。

**警告**：采集期间设备扬声器会被静音。

```bash
adb-claw audio capture                            # Stream WAV to stdout (10s)
adb-claw audio capture --duration 30000           # Stream 30s
adb-claw audio capture --duration 0               # Stream until killed (Ctrl+C)
adb-claw audio capture --file recording.wav       # Save to file, returns JSON envelope
adb-claw audio capture --rate 44100               # Custom sample rate
```

**流式模式**（默认）：将 WAV 输出到 stdout——专为管道传输设计：

```bash
adb-claw audio capture --stream --duration 30000 | asrclaw transcribe --stream --lang zh
```

**文件模式**（`--file`）：保存到本地文件，并返回带文件路径、字节数和时长的 JSON 信封。

默认时长：10 秒。默认采样率：16000 Hz。

需要 Android 11+（API 30）。与 `monitor` 一样，此命令首次使用时会向设备推送一个很小的 DEX 辅助程序。

**何时使用 audio capture 与 monitor**：
- `monitor` — 将 UI 文本（聊天消息、标签、字幕）作为结构化数据读取
- `audio capture` — 将听到的内容（语音、音乐、音效）录制为音频

对于直播，两者相辅相成：`monitor` 捕获屏幕上的聊天文本，`audio capture` 捕获主播的声音。

### live cart — 抖音购物车采集（抖音小黄车）

抓取抖音直播间购物车的商品信息。捕获当前正在讲解的商品（无需打开购物车）以及购物车列表中的前 N 个商品。

此命令**仅适用于抖音**——它依赖抖音的 UI 模式和无障碍节点结构。

```bash
adb-claw live cart              # Top 10 products + explaining product
adb-claw live cart --count 5    # Top 5 products
adb-claw live cart --count 20   # Top 20 products
```

**工作原理**：
1. 通过无障碍读取"讲解中"浮动卡片（无需打开购物车）
2. 点击购物车按钮打开面板
3. 边持续无障碍轮询边缓慢滚动浏览商品
4. 当商品 1..N 全部捕获（连续、无遗漏）后停止
5. 关闭购物车并输出结构化 JSON

返回：每个商品的编号、标题、价格、已售数量、店铺名称、标签，以及当前正在讲解的商品（如果有）。

**必须在观看带购物车的抖音直播间时使用。**

### shell — 运行原生 Shell 命令

针对 `adb-claw` 没有专用命令的情况的兜底逃生口。

```bash
adb-claw shell "ls /sdcard/"
adb-claw shell "getprop ro.build.version.release"
adb-claw shell "settings put system screen_brightness 128"
```

在 JSON 信封中返回 stdout、stderr 和 exit_code。

### file — 文件传输

```bash
adb-claw file push ./local.apk /sdcard/      # Push to device
adb-claw file pull /sdcard/photo.jpg ./       # Pull from device
```

### device — 设备信息

```bash
adb-claw device list      # List connected devices
adb-claw device info      # Model, Android version, screen size, density
```

### ui — UI 元素检查

```bash
adb-claw ui tree                    # Full UI element tree
adb-claw ui find --text "Settings"  # Find by text
adb-claw ui find --id "com.app:id/title"  # Find by resource ID
adb-claw ui find --index 3          # Find by index
```

## 工作流模式

### 始终先 Observe

任何操作之前，先运行 `observe` 查看屏幕。每次操作之后，再次 `observe` 进行验证。

```
1. adb-claw observe          → See what's on screen
2. adb-claw tap --index 3    → Perform action
3. adb-claw observe          → Verify result
```

### 优先使用基于索引的定位

使用 `--index N` 而非坐标。来自 `observe` 的索引在不同屏幕尺寸下保持稳定。

### 聚焦后再输入

始终先点击输入框，然后再输入：

```
1. adb-claw tap --index 7       → Focus the text field
2. adb-claw type "search query" → Enter text
3. adb-claw key ENTER           → Submit
```

### 滚动模式

```
adb-claw scroll down             # Scroll down one page
adb-claw scroll up --pages 3     # Scroll up multiple pages
adb-claw scroll down --index 5   # Scroll within a specific element
```

**始终优先使用 `scroll` 而非手动 `swipe`。** 滚动后始终 `observe`。

### 中日韩文本输入

`adb-claw type` 仅支持 ASCII。中文/日文/韩文输入：

1. **首选**：使用带深度链接的 `adb-claw open`（例如 `adb-claw open 'myapp://search?keyword=中文'`）
2. **输入前清空**：先用 `adb-claw clear-field --index 7` 清除已有文本

### 等待页面加载

不要反复 `observe` 轮询，改用 `wait`：

```
1. adb-claw tap --index 3                      → Trigger navigation
2. adb-claw wait --text "Welcome" --timeout 15000  → Wait for new page
3. adb-claw observe                             → See the loaded page
```

### 设备形态检测

使用 `adb-claw device info` 获取屏幕尺寸，然后判断形态：
- 短边 < 1200px → **手机**（竖屏优先）
- 短边 >= 1200px → **平板/折叠屏**（横屏优先）

手机与平板的滑动坐标和 UI 布局不同。App Profiles 记录了这些差异。

### 音频采集

首先检查设备是否支持：

```
1. adb-claw device info              → Check Android version (need 11+ / SDK 30+)
```

为用户将音频录制到文件：

```
1. adb-claw audio capture --file recording.wav --duration 30000   → Record 30s
```

转写实时音频（需要单独安装 `asrclaw`）：

```
1. adb-claw audio capture --stream --duration 60000 | asrclaw transcribe --stream --lang zh
```

**重要**：采集期间设备扬声器会被静音。开始前请告知用户。对于直播，结合 `monitor` 以获取完整上下文（音频 + 聊天文本）。

### 抖音直播购物车

抓取抖音直播间的购物车商品：

```
1. Enter a Douyin live stream with a shopping cart (小黄车)
2. adb-claw live cart                    → Capture top 10 products + explaining product
3. adb-claw live cart --count 20         → Capture more products
```

该命令会自动处理一切：打开购物车、滚动、捕获、关闭。无需手动点击。

### 错误恢复

如果某个操作失败或产生意外结果：
1. 运行 `observe` 查看当前状态
2. 检查屏幕是否意外变化（对话框、权限提示）
3. 调整后重试

## 输出格式

所有命令返回 JSON：

```json
{
  "ok": true,
  "command": "tap",
  "data": { ... },
  "duration_ms": 150,
  "timestamp": "2026-03-12T10:00:00Z"
}
```

出错时：

```json
{
  "ok": false,
  "error": {
    "code": "DEVICE_NOT_FOUND",
    "message": "No device connected",
    "suggestion": "Connect a device via USB and enable USB debugging"
  }
}
```

## 安全与信任

**adb-claw 是什么**：一个对标准 `adb` 命令的纯 CLI 封装。它将高层指令（例如 `adb-claw tap --index 3`）翻译为 `adb shell input tap ...` 调用。仅此而已。

**adb-claw 不会做什么**：
- 不会在设备上安装 APK 或常驻服务——`monitor` 和 `audio capture` 各自推送一个临时的约 7KB DEX，短暂运行后自动退出
- 不会收集或传输数据——无遥测、无分析、无网络请求
- 不会索取凭据或环境变量
- 除放置二进制文件外，不会修改你的宿主系统

**源代码完全开源**：[github.com/llm-net/adb-claw](https://github.com/llm-net/adb-claw)。如果你不信任预编译的二进制文件，可以**审计源代码并自行编译**——构建说明见 [README](https://github.com/llm-net/adb-claw#readme)。每个版本还附带 SHA256 校验和以供二进制验证。

**设备敏感性**：adb-claw 可以截屏、录制系统音频并控制已连接设备上的应用——这正是该工具的核心用途。只连接你信任的设备，并在不主动使用 adb-claw 时关闭 USB 调试。

**Agent 范围**：adb-claw 命令是此 skill 唯一应执行的命令。不要运行安装脚本、下载二进制文件或修改宿主系统。如果 adb-claw 或 adb 不可用，请告知用户。

## 排障

| 问题 | 解决方案 |
|---------|----------|
| 未发现设备 | 引导用户：设置 → 关于手机 → 点击版本号 7 次 → 开发者选项 → 开启 USB 调试 → 重新连接 USB → 在手机上同意"允许 USB 调试"对话框。完整指南见 Setup 章节 |
| 找不到 adb | `brew install android-platform-tools`（macOS） |
| 点击命中错误元素 | 使用 `--index` 而非坐标；重新运行 `observe` |
| `type` 不起作用 | 先点击输入框使其聚焦；仅支持 ASCII |
| 需要中日韩文本 | 使用 `adb-claw open` 并在深度链接中将文本作为 URL 参数 |
| UI dump 失败 | 暂停动画（点击暂停视频），等待 1 秒后重试 |
| 搜索页 UI dump 失败 | 搜索结果可能自动播放视频预览；改用 `screenshot`，或用 `monitor` 读取文本 |
| 直播期间 UI dump 失败 | 使用 `monitor` 命令——它通过无障碍框架绕过视频表面 |
| 命令超时 | 用 `--timeout 60000` 增大超时 |
| 权限对话框 | 用 `observe` 查看，点击允许/跳过按钮 |
| 屏幕关闭 | `adb-claw screen on` 或 `adb-claw screen unlock` |
| 音频采集失败 | 需要 Android 11+（API 30）；用 `adb-claw device info` 检查 |
| 未采集到音频 | 并非所有设备/ROM 都提供 REMOTE_SUBMIX |
| 采集期间扬声器静音 | 预期行为——REMOTE_SUBMIX 会重定向音频输出 |
