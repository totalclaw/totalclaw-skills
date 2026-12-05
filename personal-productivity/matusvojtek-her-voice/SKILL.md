---
name: Her Voice
description: 让你的代理人有发言权。当用户希望客服人员讲话、朗读或进行语音响应时使用。
description_en: "Let your agent have a say. Used when the user wants the customer service agent to speak, read aloud, or provide a voice response."
description_ar: "دع وكيلك يكون له رأي. يتم استخدامه عندما يريد المستخدم من وكيل خدمة العملاء التحدث أو القراءة بصوت عالٍ أو تقديم استجابة صوتية."
description_ms: "Berikan ejen anda suara. Digunakan apabila pengguna mahu ejen khidmat pelanggan bercakap, membaca dengan kuat atau memberi respons suara."
description_vi: "Cho agent của bạn quyền phát ngôn. Dùng khi người dùng muốn nhân viên CSKH nói, đọc to hoặc phản hồi bằng giọng nói."
metadata:
  openclaw:
    emoji: "🎙️"
    requires:
      bins: ["python3", "espeak-ng"]
---

# Her Voice 🎙️

**Give your agent a voice.** Audio responses powered by Kokoro TTS — a compact, naturally expressive model running entirely on-device.

### ✨ Features  

Highly optimized response time thanks to on-the-fly audio streaming technology. 100% free, no API keys required. Inspired by Samantha and Sky.  

- **⚡ On-the-fly Streaming** — Audio plays as it generates, very low latency
- **👄 The Voice of an angel** — Cutting-edge local text-to-speech model Kokoro TTS
- **🧠 TTS Daemon** — Keep the model warm in RAM for instant responses (can be disabled to save RAM)
- **🖥️ Persist Mode** — Drag & drop audio, paste text, use as a voice station
- **🔧 Fully Configurable** — Voice, speed, visualizer, notification sounds
- **🍎 MLX + PyTorch** — Native Metal acceleration on Apple Silicon, PyTorch fallback everywhere else
- **🎨 Real-time Visualizer** — Floating 60fps LED bars that react to speech (macOS only)

## First-Run Setup

```bash
python3 SKILL_DIR/scripts/setup.py
```

> **Note:** `SKILL_DIR` is the root directory of this skill — the agent resolves it automatically when running commands.

The setup wizard will:
1. Detect platform and select TTS engine (MLX on Apple Silicon, PyTorch elsewhere)
2. Find or install the appropriate TTS backend (mlx-audio or kokoro)
3. Install `espeak-ng` (Homebrew on macOS, apt on Linux)
4. Patch espeak loader if needed (macOS compatibility)
5. Compile the native visualizer binary (macOS only)
6. Download the Kokoro model
7. Create config at `~/.her-voice/config.json`

Check status anytime:
```bash
python3 SKILL_DIR/scripts/setup.py status
```

### Post-Setup: Names & Pronunciation

After setup, configure the agent and user names:
```bash
python3 SKILL_DIR/scripts/config.py set agent_name "Jackie"
python3 SKILL_DIR/scripts/config.py set user_name "Matúš"
python3 SKILL_DIR/scripts/config.py set user_name_tts "Mah-toosh"
```

**TTS pronunciation tip:** If the user's name is non-English, figure out a phonetic English spelling that Kokoro will pronounce correctly. Store it in `user_name_tts` and use that spelling whenever speaking the name aloud. The real name stays in `user_name` for display purposes.

## Speaking Text

```bash
# Basic usage
python3 SKILL_DIR/scripts/speak.py "Hello, world!"

# Skip visualizer for this call
python3 SKILL_DIR/scripts/speak.py --no-viz "Quick note"

# Save to file instead of playing
python3 SKILL_DIR/scripts/speak.py --save /tmp/output.wav "Save this"

# Override voice or speed
python3 SKILL_DIR/scripts/speak.py --voice af_bella --speed 1.2 "Faster!"

# Pipe text from stdin
echo "Piped text" | python3 SKILL_DIR/scripts/speak.py
```

### Options

| Flag | Description |
|------|-------------|
| `--no-viz` | Skip the visualizer for this call |
| `--persist` | Keep visualizer open after playback ends |
| `--save PATH` | Save audio to WAV file instead of playing |
| `--voice NAME` | Override the configured voice |
| `--speed N` | Override the configured speed multiplier |
| `--mode MODE` | Override visualizer mode (`v2` or `classic`) |

## Agent Workflow

When the user wants voice responses:

1. **Check voice mode** — is voice enabled or did the user ask for it?
2. **Play notification sound** (instant feedback while TTS generates):
   ```bash
   afplay /System/Library/Sounds/Blow.aiff &
   ```
3. **Speak the response:**
   ```bash
   python3 SKILL_DIR/scripts/speak.py "Response text here"
   ```
4. **Always provide text alongside voice** — accessibility matters.

### Notification Sound

The notification sound plays instantly (~0.1s) while TTS generates (~0.3-3s). This gives the user immediate feedback that the agent is responding.

Configure in `~/.her-voice/config.json`:
```json
{
  "notification_sound": {
    "enabled": true,
    "sound": "Blow"
  }
}
```

Available macOS sounds: `Blow`, `Bottle`, `Frog`, `Funk`, `Glass`, `Hero`, `Morse`, `Ping`, `Pop`, `Purr`, `Sosumi`, `Submarine`, `Tink`. Located in `/System/Library/Sounds/`.

## TTS Daemon

The daemon keeps the Kokoro model warm in RAM, eliminating ~1.1s of startup overhead per call.

The daemon auto-resolves the mlx-audio venv — no need to find the venv Python manually.

```bash
# Start (persists in background)
nohup python3 SKILL_DIR/scripts/daemon.py start > /tmp/her-voice-daemon.log 2>&1 & disown

# Status
python3 SKILL_DIR/scripts/daemon.py status

# Stop
python3 SKILL_DIR/scripts/daemon.py stop

# Restart
python3 SKILL_DIR/scripts/daemon.py restart
```

`speak.py` auto-detects the daemon: uses it if available, falls back to direct model loading.

**The daemon is optional.** Without it, speech still works — just ~1s slower per call as the model loads each time. Skip the daemon to save ~2.3GB RAM.

**Note:** The daemon writes its PID file and socket after the model is fully loaded and ready to accept connections. They live in `~/.her-voice/` with restricted permissions (owner-only access). The daemon won't survive a reboot — start it again after restart if needed.

## Visualizer

A floating overlay with three animated LED bars that react to speech in real-time. 60fps, native macOS (Cocoa + AVFoundation). **macOS only** — on other platforms, audio plays without the visualizer.

### Modes
- **v2** (default) — Three-tier pure red, center raw amplitude, sides with lag
- **classic** — Original smooth gradient look

### Controls
| Key | Action |
|-----|--------|
| ESC | Quit |
| Space | Pause/Resume (file mode) |
| ← → | Seek ±5s (file mode) |
| ⌘V | Paste text to speak (persist mode) |

### Persist Mode
Keep the visualizer on screen between playbacks. Use as a standalone voice station:
```bash
# Launch in persist mode (stays open, idle breathing animation)
~/.her-voice/bin/her-voice-viz --persist

# Stream mode + persist (stays open after speech ends)
python3 SKILL_DIR/scripts/speak.py --persist "Hello!"
```

In persist mode:
- **Drag & drop** audio files (.wav, .mp3, .aiff, .m4a) onto the visualizer to play them
- **⌘V** pastes clipboard text → streams directly from TTS daemon with full visualizer animation
- **Idle breathing** — subtle center bar pulse when waiting for input

### Standalone Usage
```bash
# Play a file with visualizer
~/.her-voice/bin/her-voice-viz --audio /path/to/file.wav

# Demo mode (simulated audio)
~/.her-voice/bin/her-voice-viz --demo

# Stream raw PCM
cat audio.raw | ~/.her-voice/bin/her-voice-viz --stream --sample-rate 24000
```

### Disable Visualizer
```bash
python3 SKILL_DIR/scripts/config.py set visualizer.enabled false
```

## Configuration

Config file: `~/.her-voice/config.json`

```bash
# View all settings
python3 SKILL_DIR/scripts/config.py status

# Get a value
python3 SKILL_DIR/scripts/config.py get voice

# Set a value (dot notation for nested keys)
python3 SKILL_DIR/scripts/config.py set speed 1.1
python3 SKILL_DIR/scripts/config.py set visualizer.mode classic
```

### Key Settings

| Key | Default | Description |
|-----|---------|-------------|
| `agent_name` | `""` | Agent's name (e.g. "Jackie") |
| `user_name` | `""` | User's real name |
| `user_name_tts` | `""` | Phonetic spelling for TTS (e.g. "Mah-toosh" for Matúš) |
| `voice` | `af_heart` | Base voice name |
| `voice_blend` | `{af_heart: 0.6, af_sky: 0.4}` | Voice blend weights |
| `speed` | `1.05` | Speech speed multiplier |
| `language` | `en` | Language code |
| `tts_engine` | `auto` | TTS engine: `auto`, `mlx`, or `pytorch` |
| `model` | `mlx-community/Kokoro-82M-bf16` | Model identifier (MLX) |
| `visualizer.enabled` | `true` | Show visualizer overlay |
| `visualizer.mode` | `v2` | Animation mode (v2/classic) |
| `visualizer.remember_position` | `true` | Save window position between sessions |
| `notification_sound.enabled` | `true` | Play sound before speaking |
| `notification_sound.sound` | `Blow` | macOS system sound name |
| `daemon.auto_start` | `true` | Advisory flag only — the daemon never self-starts. When `true`, the agent should start it on first voice use (saves ~1s/call, costs ~2.3GB RAM) |
| `daemon.socket_path` | `~/.her-voice/tts.sock` | Unix socket path |

## Voice Selection  

### Voice Blending  

Mix multiple voices for a unique sound. Configure `voice_blend` in config:
```json
{
  "voice_blend": {"af_heart": 0.6, "af_sky": 0.4}
}
```

The blended voice is stored as a `.safetensors` file in the model's voices directory (e.g., `af_heart_60_af_sky_40.safetensors`). Create it by running TTS once — `speak.py` looks for the pre-blended file automatically.

## Error Handling

| Error | Cause | Fix |
|-------|-------|-----|
| "mlx-audio not found" | Venv missing or broken | Run `setup.py` |
| "espeak-ng not found" | Phonemizer missing | `brew install espeak-ng` |
| Compilation failed | Xcode tools missing | `xcode-select --install` |
| "Model not found" | First run, no download | Run `setup.py` or speak once |
| Daemon "not running" | Crashed or rebooted | Start daemon again |
| No sound output | macOS audio permissions | Check System Settings → Sound → Output |
| Visualizer not showing | Binary not compiled | Run `setup.py` |
| "kokoro not found" | PyTorch venv missing | Run `setup.py` |
| PyTorch CUDA error | GPU driver mismatch | `pip install torch --force-reinstall` in kokoro venv |
| "soundfile not found" | Missing dependency | `pip install soundfile` in kokoro venv |

## Requirements

- **macOS + Apple Silicon** recommended for best experience (MLX engine + visualizer + notification sounds)
- **Linux/Intel Mac** supported via PyTorch Kokoro engine (no visualizer)
- **Windows** is not supported
- Xcode Command Line Tools for visualizer on macOS (`xcode-select --install`)
- `espeak-ng` for phonemization (`brew install espeak-ng` on macOS, `apt install espeak-ng` on Linux)
- ~500MB disk (model + venv)
- ~2.3GB RAM when daemon is running

## Uninstall

Remove all Her Voice data (config, venvs, compiled binary, daemon state):
```bash
python3 SKILL_DIR/scripts/daemon.py stop
rm -rf ~/.her-voice
```

## How It Works

1. **Kokoro 82M** — A compact neural TTS model with two backends: **MLX** (Apple's framework for native Metal GPU acceleration on Apple Silicon) and **PyTorch** (works everywhere). The engine is auto-detected based on platform, or can be forced via the `tts_engine` config option (`auto`, `mlx`, or `pytorch`)
2. **Streaming** — Audio generates and plays simultaneously. First sound in ~0.3s (with daemon) vs ~3s batch
3. **Visualizer** — Native macOS app (Swift/Cocoa) reads raw PCM from stdin, plays via AVAudioEngine with real-time amplitude metering
4. **Daemon** — Unix socket server holding the model in RAM. Eliminates Python import + model load overhead on every call

---

## 中文说明

# Her Voice 🎙️

**让你的代理拥有声音。** 由 Kokoro TTS 驱动的音频响应——一个紧凑、自然且富有表现力的模型，完全在本地设备上运行。

### ✨ 特性  

得益于即时音频流技术，响应时间经过高度优化。100% 免费，无需 API 密钥。灵感来源于 Samantha 和 Sky。  

- **⚡ 即时流式传输** —— 音频边生成边播放，延迟极低
- **👄 天使般的声音** —— 尖端的本地文本转语音模型 Kokoro TTS
- **🧠 TTS 守护进程** —— 让模型在 RAM 中保持预热以实现即时响应（可禁用以节省 RAM）
- **🖥️ 持久模式（Persist Mode）** —— 拖放音频、粘贴文本，作为语音工作站使用
- **🔧 完全可配置** —— 声音、速度、可视化器、通知音
- **🍎 MLX + PyTorch** —— 在 Apple Silicon 上原生 Metal 加速，其他平台回退到 PyTorch
- **🎨 实时可视化器** —— 随语音反应的悬浮 60fps LED 条（仅 macOS）

## 首次运行设置

```bash
python3 SKILL_DIR/scripts/setup.py
```

> **注意：** `SKILL_DIR` 是本技能的根目录——代理在运行命令时会自动解析它。

设置向导将会：
1. 检测平台并选择 TTS 引擎（Apple Silicon 上用 MLX，其他平台用 PyTorch）
2. 查找或安装合适的 TTS 后端（mlx-audio 或 kokoro）
3. 安装 `espeak-ng`（macOS 上用 Homebrew，Linux 上用 apt）
4. 如有需要，修补 espeak 加载器（macOS 兼容性）
5. 编译原生可视化器二进制文件（仅 macOS）
6. 下载 Kokoro 模型
7. 在 `~/.her-voice/config.json` 创建配置

随时检查状态：
```bash
python3 SKILL_DIR/scripts/setup.py status
```

### 设置后：名称与发音

设置完成后，配置代理和用户名称：
```bash
python3 SKILL_DIR/scripts/config.py set agent_name "Jackie"
python3 SKILL_DIR/scripts/config.py set user_name "Matúš"
python3 SKILL_DIR/scripts/config.py set user_name_tts "Mah-toosh"
```

**TTS 发音提示：** 如果用户的名字不是英文，请想出一个 Kokoro 能正确发音的拼音式英文拼写。将其存储在 `user_name_tts` 中，并在朗读该名字时始终使用此拼写。真实名字保留在 `user_name` 中用于显示。

## 朗读文本

```bash
# Basic usage
python3 SKILL_DIR/scripts/speak.py "Hello, world!"

# Skip visualizer for this call
python3 SKILL_DIR/scripts/speak.py --no-viz "Quick note"

# Save to file instead of playing
python3 SKILL_DIR/scripts/speak.py --save /tmp/output.wav "Save this"

# Override voice or speed
python3 SKILL_DIR/scripts/speak.py --voice af_bella --speed 1.2 "Faster!"

# Pipe text from stdin
echo "Piped text" | python3 SKILL_DIR/scripts/speak.py
```

### 选项

| 标志 | 描述 |
|------|------|
| `--no-viz` | 本次调用跳过可视化器 |
| `--persist` | 播放结束后保持可视化器打开 |
| `--save PATH` | 将音频保存为 WAV 文件而非播放 |
| `--voice NAME` | 覆盖配置的声音 |
| `--speed N` | 覆盖配置的速度倍率 |
| `--mode MODE` | 覆盖可视化器模式（`v2` 或 `classic`） |

## 代理工作流

当用户想要语音响应时：

1. **检查语音模式** —— 语音是否已启用，或用户是否要求语音？
2. **播放通知音**（在 TTS 生成时提供即时反馈）：
   ```bash
   afplay /System/Library/Sounds/Blow.aiff &
   ```
3. **朗读响应：**
   ```bash
   python3 SKILL_DIR/scripts/speak.py "Response text here"
   ```
4. **始终在提供语音的同时提供文本** —— 无障碍访问很重要。

### 通知音

通知音会即时播放（约 0.1 秒），而 TTS 正在生成（约 0.3-3 秒）。这能让用户立即得到代理正在响应的反馈。

在 `~/.her-voice/config.json` 中配置：
```json
{
  "notification_sound": {
    "enabled": true,
    "sound": "Blow"
  }
}
```

可用的 macOS 音效：`Blow`、`Bottle`、`Frog`、`Funk`、`Glass`、`Hero`、`Morse`、`Ping`、`Pop`、`Purr`、`Sosumi`、`Submarine`、`Tink`。位于 `/System/Library/Sounds/`。

## TTS 守护进程

守护进程让 Kokoro 模型在 RAM 中保持预热，消除每次调用约 1.1 秒的启动开销。

守护进程会自动解析 mlx-audio 虚拟环境——无需手动查找虚拟环境的 Python。

```bash
# Start (persists in background)
nohup python3 SKILL_DIR/scripts/daemon.py start > /tmp/her-voice-daemon.log 2>&1 & disown

# Status
python3 SKILL_DIR/scripts/daemon.py status

# Stop
python3 SKILL_DIR/scripts/daemon.py stop

# Restart
python3 SKILL_DIR/scripts/daemon.py restart
```

`speak.py` 会自动检测守护进程：可用时使用它，否则回退到直接加载模型。

**守护进程是可选的。** 没有它，语音仍可工作——只是每次调用慢约 1 秒，因为模型每次都要加载。跳过守护进程可节省约 2.3GB RAM。

**注意：** 守护进程在模型完全加载并准备好接受连接后才写入其 PID 文件和套接字。它们位于 `~/.her-voice/` 中，权限受限（仅所有者可访问）。守护进程无法在重启后存活——如有需要，请在重启后再次启动它。

## 可视化器

一个带有三条动画 LED 条的悬浮覆盖层，实时随语音反应。60fps，原生 macOS（Cocoa + AVFoundation）。**仅 macOS** —— 在其他平台上，音频会播放但没有可视化器。

### 模式
- **v2**（默认）—— 三层纯红色，中间为原始振幅，两侧带滞后
- **classic** —— 原始的平滑渐变外观

### 控制键
| 按键 | 操作 |
|-----|--------|
| ESC | 退出 |
| Space | 暂停/恢复（文件模式） |
| ← → | 快进/快退 ±5 秒（文件模式） |
| ⌘V | 粘贴文本进行朗读（持久模式） |

### 持久模式
在多次播放之间保持可视化器在屏幕上。作为独立的语音工作站使用：
```bash
# Launch in persist mode (stays open, idle breathing animation)
~/.her-voice/bin/her-voice-viz --persist

# Stream mode + persist (stays open after speech ends)
python3 SKILL_DIR/scripts/speak.py --persist "Hello!"
```

在持久模式下：
- **拖放**音频文件（.wav、.mp3、.aiff、.m4a）到可视化器上即可播放它们
- **⌘V** 粘贴剪贴板文本 → 直接从 TTS 守护进程流式传输，带完整的可视化器动画
- **空闲呼吸** —— 等待输入时中间条会有微妙的脉动

### 独立使用
```bash
# Play a file with visualizer
~/.her-voice/bin/her-voice-viz --audio /path/to/file.wav

# Demo mode (simulated audio)
~/.her-voice/bin/her-voice-viz --demo

# Stream raw PCM
cat audio.raw | ~/.her-voice/bin/her-voice-viz --stream --sample-rate 24000
```

### 禁用可视化器
```bash
python3 SKILL_DIR/scripts/config.py set visualizer.enabled false
```

## 配置

配置文件：`~/.her-voice/config.json`

```bash
# View all settings
python3 SKILL_DIR/scripts/config.py status

# Get a value
python3 SKILL_DIR/scripts/config.py get voice

# Set a value (dot notation for nested keys)
python3 SKILL_DIR/scripts/config.py set speed 1.1
python3 SKILL_DIR/scripts/config.py set visualizer.mode classic
```

### 关键设置

| 键 | 默认值 | 描述 |
|-----|---------|------|
| `agent_name` | `""` | 代理的名称（例如 "Jackie"） |
| `user_name` | `""` | 用户的真实姓名 |
| `user_name_tts` | `""` | 用于 TTS 的拼音拼写（例如 Matúš 用 "Mah-toosh"） |
| `voice` | `af_heart` | 基础声音名称 |
| `voice_blend` | `{af_heart: 0.6, af_sky: 0.4}` | 声音混合权重 |
| `speed` | `1.05` | 语速倍率 |
| `language` | `en` | 语言代码 |
| `tts_engine` | `auto` | TTS 引擎：`auto`、`mlx` 或 `pytorch` |
| `model` | `mlx-community/Kokoro-82M-bf16` | 模型标识符（MLX） |
| `visualizer.enabled` | `true` | 显示可视化器覆盖层 |
| `visualizer.mode` | `v2` | 动画模式（v2/classic） |
| `visualizer.remember_position` | `true` | 在会话之间保存窗口位置 |
| `notification_sound.enabled` | `true` | 朗读前播放音效 |
| `notification_sound.sound` | `Blow` | macOS 系统音效名称 |
| `daemon.auto_start` | `true` | 仅为提示标志——守护进程从不自启动。当为 `true` 时，代理应在首次使用语音时启动它（每次调用节省约 1 秒，消耗约 2.3GB RAM） |
| `daemon.socket_path` | `~/.her-voice/tts.sock` | Unix 套接字路径 |

## 声音选择  

### 声音混合  

混合多种声音以获得独特的音色。在配置中设置 `voice_blend`：
```json
{
  "voice_blend": {"af_heart": 0.6, "af_sky": 0.4}
}
```

混合后的声音以 `.safetensors` 文件的形式存储在模型的 voices 目录中（例如 `af_heart_60_af_sky_40.safetensors`）。运行一次 TTS 即可创建它——`speak.py` 会自动查找预混合的文件。

## 错误处理

| 错误 | 原因 | 修复 |
|-------|------|------|
| "mlx-audio not found" | 虚拟环境缺失或损坏 | 运行 `setup.py` |
| "espeak-ng not found" | 音素化器缺失 | `brew install espeak-ng` |
| Compilation failed | Xcode 工具缺失 | `xcode-select --install` |
| "Model not found" | 首次运行，未下载 | 运行 `setup.py` 或朗读一次 |
| Daemon "not running" | 已崩溃或重启 | 再次启动守护进程 |
| No sound output | macOS 音频权限 | 检查 System Settings → Sound → Output |
| Visualizer not showing | 二进制文件未编译 | 运行 `setup.py` |
| "kokoro not found" | PyTorch 虚拟环境缺失 | 运行 `setup.py` |
| PyTorch CUDA error | GPU 驱动不匹配 | 在 kokoro 虚拟环境中 `pip install torch --force-reinstall` |
| "soundfile not found" | 依赖缺失 | 在 kokoro 虚拟环境中 `pip install soundfile` |

## 要求

- 推荐 **macOS + Apple Silicon** 以获得最佳体验（MLX 引擎 + 可视化器 + 通知音）
- **Linux/Intel Mac** 通过 PyTorch Kokoro 引擎支持（无可视化器）
- **不支持 Windows**
- macOS 上的可视化器需要 Xcode Command Line Tools（`xcode-select --install`）
- 音素化需要 `espeak-ng`（macOS 上 `brew install espeak-ng`，Linux 上 `apt install espeak-ng`）
- 约 500MB 磁盘空间（模型 + 虚拟环境）
- 守护进程运行时约 2.3GB RAM

## 卸载

移除所有 Her Voice 数据（配置、虚拟环境、编译的二进制文件、守护进程状态）：
```bash
python3 SKILL_DIR/scripts/daemon.py stop
rm -rf ~/.her-voice
```

## 工作原理

1. **Kokoro 82M** —— 一个紧凑的神经 TTS 模型，带两个后端：**MLX**（Apple 的框架，用于在 Apple Silicon 上实现原生 Metal GPU 加速）和 **PyTorch**（随处可用）。引擎会根据平台自动检测，也可通过 `tts_engine` 配置选项强制指定（`auto`、`mlx` 或 `pytorch`）
2. **流式传输** —— 音频边生成边播放。首个声音约 0.3 秒（有守护进程时）对比批处理约 3 秒
3. **可视化器** —— 原生 macOS 应用（Swift/Cocoa），从 stdin 读取原始 PCM，通过 AVAudioEngine 播放并进行实时振幅计量
4. **守护进程** —— 将模型保存在 RAM 中的 Unix 套接字服务器。消除每次调用时 Python 导入 + 模型加载的开销
