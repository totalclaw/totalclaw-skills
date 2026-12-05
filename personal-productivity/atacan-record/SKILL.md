---
name: record
description: |
  用于从终端录制音频（麦克风）、屏幕（视频/屏幕截图）和相机（视频/照片）的 macOS CLI 工具。当用户或 AI 代理需要执行以下操作时使用：(1) 录制麦克风音频，(2) 捕获屏幕视频或屏幕截图，(3) 捕获相机视频或照片，(4) 列出可用设备/显示器/相机，或通过命令行在 macOS 上涉及音频/视频/图像捕获的任何任务。触发关键字，例如：记录、麦克风、屏幕捕获、屏幕截图、屏幕录制、相机、网络摄像头、照片、音频捕获。
description_en: "macOS CLI tool for recording audio (microphone), screen (video/screenshot), and camera (video/photo) from the terminal. Use when a user or AI agent needs to: (1) record microphone audio, (2) capture screen video or screenshots, (3) capture camera video or photos, (4) list available devices/displays/cameras, or any task involving audio/video/image capture on macOS via the command line. Trigger keywords such as: record, microphone, screen capture, screenshot, screen recording, camera, webcam, photo, audio capture."
description_ar: "أداة macOS CLI لتسجيل الصوت (الميكروفون) والشاشة (فيديو/لقطات شاشة) والكاميرا (فيديو/صور) من الطرفية. تُستخدم عندما يحتاج المستخدم أو وكيل الذكاء الاصطناعي إلى: (1) تسجيل صوت الميكروفون، (2) التقاط فيديو الشاشة أو لقطة شاشة، (3) التقاط فيديو الكاميرا أو صورة، (4) سرد الأجهزة/الشاشات/الكاميرات المتاحة، أو أي مهمة تتعلق بالتقاط الصوت/الفيديو/الصور عبر سطر الأوامر على macOS. كلمات مُشغّلة مثل: تسجيل، ميكروفون، التقاط الشاشة، لقطة شاشة، تسجيل الشاشة، كاميرا، كاميرا ويب، صورة، التقاط صوت."
description_ms: "Alat macOS CLI untuk merakam audio (mikrofon), skrin (video/tangkapan skrin) dan kamera (video/foto) dari terminal. Gunakan apabila pengguna atau ejen AI perlu: (1) merakam audio mikrofon, (2) menangkap video skrin atau tangkapan skrin, (3) menangkap video atau foto kamera, (4) menyenaraikan peranti/paparan/kamera yang tersedia, atau sebarang tugas yang melibatkan tangkapan audio/video/imej pada macOS melalui baris arahan. Kata kunci pencetus, contohnya: rakam, mikrofon, tangkapan skrin, tangkapan skrin, rakaman skrin, kamera, webcam, foto, tangkapan audio."
description_vi: "Công cụ macOS CLI để ghi âm thanh (micrô), màn hình (video/ảnh chụp màn hình) và camera (video/ảnh) từ terminal. Sử dụng khi người dùng hoặc tác nhân AI cần: (1) ghi âm micrô, (2) chụp video màn hình hoặc ảnh chụp màn hình, (3) chụp video hoặc ảnh camera, (4) liệt kê thiết bị/màn hình/camera khả dụng, hoặc bất kỳ tác vụ nào liên quan đến ghi âm thanh/video/hình ảnh trên macOS qua dòng lệnh. Từ khóa kích hoạt, ví dụ: ghi, micrô, chụp màn hình, ảnh chụp màn hình, ghi màn hình, camera, webcam, ảnh, ghi âm thanh."

---

# record CLI

A macOS command-line tool for recording audio, screen, and camera output. Designed for both human users and AI agents operating in a terminal.

Output file paths are printed to **stdout**. Status messages go to **stderr**, making the tool pipeline-friendly.

## IMPORTANT: User Consent Required

**Always ask the user for explicit permission before running any recording command.** Recording audio (microphone), screen, or camera captures sensitive data and may be unexpected. Before executing `record audio`, `record screen`, or `record camera`, confirm with the user that they intend to record, what will be captured, and the duration. Listing devices (`--list-devices`, `--list-displays`, `--list-windows`, `--list-cameras`) and taking screenshots (`--screenshot`) are less intrusive but should still be confirmed if not explicitly requested.

## Installation

```bash
brew install atacan/tap/record
```

## Quick Reference

```bash
# Audio
record audio --duration 10                    # Record 10s of audio
record audio --duration 5 --json              # JSON output with file path

# Screen
record screen --duration 5                    # Record screen for 5s
record screen --screenshot                    # Take a screenshot
record screen --screenshot --output /tmp/s.png

# Camera
record camera --duration 5                    # Record webcam for 5s
record camera --photo                         # Take a photo
```

## Subcommands

| Subcommand | Purpose |
|---|---|
| `record audio` | Record from microphone |
| `record screen` | Record screen video or take a screenshot |
| `record camera` | Record from webcam or take a photo |

Each subcommand has its own `--help` flag with full option details.

## Key Patterns for AI Agents

### Get the output file path

The tool prints the output file path to stdout. Capture it:

```bash
FILE=$(record audio --duration 5)
echo "Recorded to: $FILE"
```

### Use --json for structured output

All subcommands support `--json` to emit machine-readable JSON to stdout:

```bash
record audio --duration 5 --json
```

### Use --duration for non-interactive recording

Without `--duration`, the tool waits for a keypress to stop (requires a real TTY). AI agents should always pass `--duration <seconds>` to ensure the command terminates.

### List available devices

```bash
record audio --list-devices
record screen --list-displays
record screen --list-windows
record camera --list-cameras
```

Add `--json` for structured output.

### Control output location

```bash
record audio --duration 5 --output /tmp/recording.m4a
record screen --screenshot --output /tmp/screen.png --overwrite
```

Without `--output`, files are saved to a temporary directory.

### Screen recording with audio

```bash
record screen --duration 10 --audio system    # system audio only
record screen --duration 10 --audio mic       # microphone only
record screen --duration 10 --audio both      # system + mic
```

### Capture a specific window or display

```bash
record screen --screenshot --window "Safari"
record screen --duration 5 --display primary
```

## macOS Permissions

The terminal app (Terminal, iTerm2, etc.) must have the relevant permission enabled in **System Settings > Privacy & Security**:

- **Microphone** - for `record audio` and `record camera --audio`
- **Screen Recording** - for `record screen`
- **Camera** - for `record camera`

## Troubleshooting

If a command fails or behaves unexpectedly, run:

```bash
record <subcommand> --help
```

The `--help` output always reflects the installed version and is the authoritative reference.

## Detailed Command References

For full option listings and advanced usage:

- **Audio**: See [references/audio.md](references/audio.md)
- **Screen**: See [references/screen.md](references/screen.md)
- **Camera**: See [references/camera.md](references/camera.md)
