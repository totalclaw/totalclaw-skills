---
name: qwen3-tts
description: |
  使用 Qwen3-TTS VoiceDesign 进行文本转语音。通过自然语言描述+基于种子的音色固定来设计自定义声音。包括兼容 OpenAI 的 API 服务器、一键设置和批量种子探索工具。在生成语音、设计声音或向 OpenClaw 添加 TTS 时使用。
description_en: "Text-to-speech with Qwen3-TTS VoiceDesign. Design custom voices via natural language descriptions plus seed-based timbre pinning. Includes an OpenAI-compatible API server, one-click setup, and batch seed exploration tools. Use when generating speech, designing voices, or adding TTS to OpenClaw."
description_ar: "استخدم Qwen3-TTS VoiceDesign لتحويل النص إلى كلام. صمّم أصواتًا مخصصة عبر وصف باللغة الطبيعية + تثبيت نبرة قائم على البذرة. يتضمن خادم API متوافق مع OpenAI، وإعدادًا بنقرة واحدة، وأدوات استكشاف بذور دفعةً واحدة. استخدمه عند توليد الكلام أو تصميم الأصوات أو إضافة TTS إلى OpenClaw."
description_ms: "Gunakan Qwen3-TTS VoiceDesign untuk teks ke pertuturan. Reka suara tersuai melalui penerangan bahasa semula jadi + penetapan timbre berasaskan benih. Termasuk pelayan API yang serasi dengan OpenAI, Tetapan satu klik dan alat penerokaan benih kelompok. Gunakan semasa menjana pertuturan, mereka bentuk suara atau menambah TTS ke OpenClaw."
description_vi: "Sử dụng Qwen3-TTS VoiceDesign để chuyển văn bản thành giọng nói. Thiết kế giọng nói tùy chỉnh qua mô tả ngôn ngữ tự nhiên + cố định âm sắc dựa trên hạt giống. Bao gồm máy chủ API tương thích OpenAI, Cài đặt một chạm và công cụ khám phá hạt giống hàng loạt. Dùng khi tạo giọng nói, thiết kế giọng nói hoặc thêm TTS vào OpenClaw."

---

# Qwen3-TTS VoiceDesign

Text → Speech with natural language voice descriptions + seed-based timbre fixation.

## Quick Start

```bash
# Generate speech (uses server defaults)
TTS_URL=http://your-server:8881 scripts/say.sh "Hello world!"

# Save to file
scripts/say.sh "Save this" output.mp3

# Batch compare seeds (voice exploration)
scripts/batch_seeds.sh "Hello world!" 42 123 201 456 789 /tmp/seeds
```

## Environment Variables

All config via env vars — text is the only required argument:

| Variable | Default | Description |
|----------|---------|-------------|
| `TTS_URL` | `http://localhost:8881` | Server base URL (client side) |
| `TTS_SEED` | `4096` | Random seed → controls timbre |
| `TTS_INSTRUCT` | (generic female voice) | Voice description prompt |
| `TTS_MODEL_PATH` | `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` | Model weights path |
| `TTS_PORT` | `8881` | Server listen port |
| `TTS_HOST` | `0.0.0.0` | Server bind address |
| `TTS_FORMAT` | `mp3` | Output format: `mp3` / `wav` |

Server reads from `.env` file in its directory. Client scripts read from shell env.

## Voice Description Example

```
30岁男性播音员，声音低沉磁性，
语速稳重从容，咬字清晰标准，
像新闻联播主播的专业感，又带一点温暖。
```

> **Tip:** Once you've found your perfect voice (description + seed), set them as server defaults in `.env`. Then client calls only need to pass `text`.

## API

### OpenAI-Compatible

```bash
curl -X POST $TTS_URL/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"input": "Hello!"}' -o speech.mp3
```

### Custom (seed + instruct override)

```bash
curl -X POST $TTS_URL/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello!", "seed": 201, "instruct": "温柔女生"}' -o speech.mp3
```

### GET (quick test)

```bash
curl "$TTS_URL/tts?text=Hello&seed=201" -o test.mp3
```

## Seed Mechanics

Same `(description + seed)` → same timbre. Different seeds → completely different voices.

⚠️ **Seeds are purely random** — seed 42 and 43 can sound completely different. Finding a voice = opening blind boxes.

**Workflow:** fix description → batch 30-40 seeds → listen → shortlist 2-3 → compare across scenarios → pick.

## Deploy Your Own

```bash
# One-click setup (Python 3.10+ and CUDA GPU required)
bash scripts/setup.sh ./my-tts

# Configure voice in .env
echo 'TTS_SEED=201' >> ./my-tts/.env
echo 'TTS_INSTRUCT=Your voice description here' >> ./my-tts/.env

# Start server
bash scripts/setup.sh start ./my-tts
```

Setup installs: `qwen-tts`, `soundfile`, `pydub`, `uvicorn`, `fastapi`, `torch` (CUDA).
Downloads VoiceDesign model (~3.5GB) via ModelScope (China) or HuggingFace.

**Requirements:** CUDA GPU with 4GB+ VRAM, Python 3.10+, ~4GB disk.

## Scripts

| Script | Purpose |
|--------|---------|
| `scripts/say.sh` | Generate speech — `say.sh "text" [output.mp3]` |
| `scripts/batch_seeds.sh` | Compare seeds — `batch_seeds.sh "text" seed1 seed2 ...` |
| `scripts/tts_server.py` | FastAPI server (fully env-configurable) |
| `scripts/setup.sh` | One-click deploy (venv + deps + model download) |

## OpenClaw Integration

In `openclaw.json`:
```json
{
  "env": { "OPENAI_TTS_BASE_URL": "http://<your-server>:8881/v1" },
  "messages": {
    "tts": {
      "provider": "openai",
      "openai": { "apiKey": "dummy", "model": "qwen3-tts", "voice": "default" },
      "timeoutMs": 120000
    }
  }
}
```

## Server Management

```bash
# Health check
curl -s $TTS_URL/health

# Start (foreground)
python tts_server.py

# Start (background, Linux/macOS)
nohup python tts_server.py > server.log 2>&1 &

# Auto-restart (Windows — scheduled task + guard script)
# Create tts_guard.bat:
#   @echo off
#   :loop
#   python tts_server.py
#   timeout /t 10
#   goto loop
# Register: schtasks /create /tn "TTS-Guard" /tr "tts_guard.bat" /sc onlogon /rl highest

# Auto-restart (Linux — systemd)
# See setup.sh output for systemd unit template

# Stop
# Linux/macOS: kill $(lsof -ti:8881)
# Windows: for /f "tokens=5" %a in ('netstat -aon ^| findstr :8881') do taskkill /PID %a /F
```

## Troubleshooting

- **Connection refused** → Server not running; start it
- **30s+ first request** → Cold start (model loading ~60s); subsequent requests 10-15s
- **Behind proxy** → Set `NO_PROXY=<server_ip>` on client side
- **Windows firewall** → `netsh advfirewall firewall add rule name="TTS" dir=in action=allow protocol=TCP localport=8881`
- **No flash-attn on Windows** → Expected; falls back to PyTorch SDPA (slower but works)
- **PowerShell corrupts Chinese** → Edit `.env`/config via Python or SCP, not PowerShell `Set-Content`
- **Process dies on SSH disconnect** → Use scheduled task (Windows) or systemd (Linux) instead of foreground

## Voice Design Tips

Describe like casting a voice actor:
- **Age/gender**: "18岁女大学生" / "30岁男性播音员"
- **Texture**: "柔和温暖" / "清脆明亮" / "低沉磁性"
- **Emotion**: "轻柔细腻" / "活泼开朗"
- **Accent**: "南方口音软糯" / "台湾腔" / "东北大碴子味"
- **Metaphor**: "像棉花糖" / "像播音主持" (helps the model capture feeling)

⚠️ **Timbre ≠ description.** Description controls style/emotion; seed controls timbre. Don't put personality traits ("灵动俏皮") in description — that's the seed's job.

---

## 中文说明

# Qwen3-TTS VoiceDesign

文本 → 语音，支持自然语言声音描述 + 基于种子的音色固定。

## 快速开始

```bash
# Generate speech (uses server defaults)
TTS_URL=http://your-server:8881 scripts/say.sh "Hello world!"

# Save to file
scripts/say.sh "Save this" output.mp3

# Batch compare seeds (voice exploration)
scripts/batch_seeds.sh "Hello world!" 42 123 201 456 789 /tmp/seeds
```

## 环境变量

所有配置均通过环境变量完成——文本是唯一必需的参数：

| 变量 | 默认值 | 描述 |
|----------|---------|-------------|
| `TTS_URL` | `http://localhost:8881` | 服务器基础 URL（客户端） |
| `TTS_SEED` | `4096` | 随机种子 → 控制音色 |
| `TTS_INSTRUCT` | （通用女声） | 声音描述提示词 |
| `TTS_MODEL_PATH` | `Qwen/Qwen3-TTS-12Hz-1.7B-VoiceDesign` | 模型权重路径 |
| `TTS_PORT` | `8881` | 服务器监听端口 |
| `TTS_HOST` | `0.0.0.0` | 服务器绑定地址 |
| `TTS_FORMAT` | `mp3` | 输出格式：`mp3` / `wav` |

服务器从其目录中的 `.env` 文件读取配置。客户端脚本从 shell 环境读取。

## 声音描述示例

```
30岁男性播音员，声音低沉磁性，
语速稳重从容，咬字清晰标准，
像新闻联播主播的专业感，又带一点温暖。
```

> **提示：** 一旦你找到了完美的声音（描述 + 种子），就将它们设为 `.env` 中的服务器默认值。之后客户端调用只需传递 `text` 即可。

## API

### 兼容 OpenAI

```bash
curl -X POST $TTS_URL/v1/audio/speech \
  -H "Content-Type: application/json" \
  -d '{"input": "Hello!"}' -o speech.mp3
```

### 自定义（覆盖 seed + instruct）

```bash
curl -X POST $TTS_URL/tts \
  -H "Content-Type: application/json" \
  -d '{"text": "Hello!", "seed": 201, "instruct": "温柔女生"}' -o speech.mp3
```

### GET（快速测试）

```bash
curl "$TTS_URL/tts?text=Hello&seed=201" -o test.mp3
```

## 种子机制

相同的 `(description + seed)` → 相同的音色。不同的种子 → 完全不同的声音。

⚠️ **种子是完全随机的** — 种子 42 和 43 听起来可能完全不同。寻找一个声音 = 开盲盒。

**工作流程：** 固定描述 → 批量生成 30-40 个种子 → 试听 → 入围 2-3 个 → 在不同场景下对比 → 选定。

## 自行部署

```bash
# One-click setup (Python 3.10+ and CUDA GPU required)
bash scripts/setup.sh ./my-tts

# Configure voice in .env
echo 'TTS_SEED=201' >> ./my-tts/.env
echo 'TTS_INSTRUCT=Your voice description here' >> ./my-tts/.env

# Start server
bash scripts/setup.sh start ./my-tts
```

安装项：`qwen-tts`、`soundfile`、`pydub`、`uvicorn`、`fastapi`、`torch`（CUDA）。
通过 ModelScope（中国）或 HuggingFace 下载 VoiceDesign 模型（约 3.5GB）。

**要求：** 具备 4GB+ 显存的 CUDA GPU、Python 3.10+、约 4GB 磁盘空间。

## 脚本

| 脚本 | 用途 |
|--------|---------|
| `scripts/say.sh` | 生成语音 — `say.sh "text" [output.mp3]` |
| `scripts/batch_seeds.sh` | 对比种子 — `batch_seeds.sh "text" seed1 seed2 ...` |
| `scripts/tts_server.py` | FastAPI 服务器（完全可通过环境变量配置） |
| `scripts/setup.sh` | 一键部署（venv + 依赖 + 模型下载） |

## OpenClaw 集成

在 `openclaw.json` 中：
```json
{
  "env": { "OPENAI_TTS_BASE_URL": "http://<your-server>:8881/v1" },
  "messages": {
    "tts": {
      "provider": "openai",
      "openai": { "apiKey": "dummy", "model": "qwen3-tts", "voice": "default" },
      "timeoutMs": 120000
    }
  }
}
```

## 服务器管理

```bash
# Health check
curl -s $TTS_URL/health

# Start (foreground)
python tts_server.py

# Start (background, Linux/macOS)
nohup python tts_server.py > server.log 2>&1 &

# Auto-restart (Windows — scheduled task + guard script)
# Create tts_guard.bat:
#   @echo off
#   :loop
#   python tts_server.py
#   timeout /t 10
#   goto loop
# Register: schtasks /create /tn "TTS-Guard" /tr "tts_guard.bat" /sc onlogon /rl highest

# Auto-restart (Linux — systemd)
# See setup.sh output for systemd unit template

# Stop
# Linux/macOS: kill $(lsof -ti:8881)
# Windows: for /f "tokens=5" %a in ('netstat -aon ^| findstr :8881') do taskkill /PID %a /F
```

## 故障排除

- **连接被拒绝** → 服务器未运行；启动它
- **首次请求耗时 30 秒以上** → 冷启动（模型加载约 60 秒）；后续请求 10-15 秒
- **位于代理之后** → 在客户端设置 `NO_PROXY=<server_ip>`
- **Windows 防火墙** → `netsh advfirewall firewall add rule name="TTS" dir=in action=allow protocol=TCP localport=8881`
- **Windows 上没有 flash-attn** → 属正常情况；会回退到 PyTorch SDPA（较慢但可用）
- **PowerShell 破坏中文** → 通过 Python 或 SCP 编辑 `.env`/配置，而非 PowerShell 的 `Set-Content`
- **SSH 断开连接时进程终止** → 使用计划任务（Windows）或 systemd（Linux），而非前台运行

## 声音设计技巧

像挑选配音演员一样去描述：
- **年龄/性别**："18岁女大学生" / "30岁男性播音员"
- **质感**："柔和温暖" / "清脆明亮" / "低沉磁性"
- **情感**："轻柔细腻" / "活泼开朗"
- **口音**："南方口音软糯" / "台湾腔" / "东北大碴子味"
- **比喻**："像棉花糖" / "像播音主持"（帮助模型捕捉感觉）

⚠️ **音色 ≠ 描述。** 描述控制风格/情感；种子控制音色。不要把性格特质（"灵动俏皮"）放进描述里——那是种子的职责。
