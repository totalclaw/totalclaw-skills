---
name: acestep
description: 使用 ACE-Step API 生成音乐、编辑歌曲和重新混音音乐。支持文本转音乐、歌词生成、音频延续和音频重画。当用户提到生成音乐、创作歌曲、音乐制作、混音或音频延续时，请使用此技能。
description_en: "Generate music, edit songs, and remix music with ACE-Step API. Supports text-to-music, lyrics generation, audio continuation and audio redrawing. Use this Skill when the user refers to generating music, composing songs, music production, mixing, or audio continuations."
description_ar: "قم بإنشاء الموسيقى وتحرير الأغاني وإعادة مزج الموسيقى باستخدام ACE-Step API. يدعم تحويل النص إلى موسيقى وتوليد كلمات الأغاني واستمرار الصوت وإعادة رسم الصوت. استخدم هذا مهارة عندما يشير المستخدم إلى إنشاء الموسيقى أو تأليف الأغاني أو إنتاج الموسيقى أو المزج أو استمرار الصوت."
description_ms: "Jana muzik, sunting lagu dan remix muzik menggunakan ACE-Step. Menyokong teks-ke-muzik, penjanaan lirik, sambungan audio dan lukisan semula audio. Gunakan alat ini apabila pengguna menyebut penjanaan muzik, penciptaan lagu, penghasilan muzik, remix atau sambungan audio."
description_vi: "Tạo nhạc, chỉnh sửa bài hát và remix nhạc bằng ACE-Step. Hỗ trợ chuyển văn bản thành nhạc, tạo lời bài hát, tiếp nối âm thanh và vẽ lại âm thanh. Sử dụng công cụ này khi người dùng đề cập đến việc tạo nhạc, sáng tác bài hát, sản xuất nhạc, remix hoặc tiếp nối âm thanh."
allowed-tools: Read, Write, Bash, Skill
---

# ACE-Step Music Generation Skill

Use ACE-Step V1.5 API for music generation. **Always use `scripts/acestep.sh` script** — do NOT call API endpoints directly.

## Quick Start

```bash
# 1. cd to this skill's directory
cd {project_root}/{.claude or .codex}/skills/acestep/

# 2. Check API service health
./scripts/acestep.sh health

# 3. Generate with lyrics (recommended)
./scripts/acestep.sh generate -c "pop, female vocal, piano" -l "[Verse] Your lyrics here..." --duration 120 --language zh

# 4. Output saved to: {project_root}/acestep_output/
```

## Workflow

For user requests requiring vocals:
1. Use the **acestep-songwriting** skill for lyrics writing, caption creation, duration/BPM/key selection
2. Write complete, well-structured lyrics yourself based on the songwriting guide
3. Generate using Caption mode with `-c` and `-l` parameters

Only use Simple/Random mode (`-d` or `random`) for quick inspiration or instrumental exploration.

If the user needs a simple music video, use the **acestep-simplemv** skill to render one with waveform visualization and synced lyrics.

**MV Production Requirements**: Making a simple MV requires three additional skills to be installed:
- **acestep-songwriting** — for writing lyrics and planning song structure
- **acestep-lyrics-transcription** — for transcribing audio to timestamped lyrics (LRC)
- **acestep-simplemv** — for rendering the final music video

## Script Commands

**CRITICAL - Complete Lyrics Input**: When providing lyrics via the `-l` parameter, you MUST pass ALL lyrics content WITHOUT any omission:
- If user provides lyrics, pass the ENTIRE text they give you
- If you generate lyrics yourself, pass the COMPLETE lyrics you created
- NEVER truncate, shorten, or pass only partial lyrics
- Missing lyrics will result in incomplete or incoherent songs

**Music Parameters**: Use the **acestep-songwriting** skill for guidance on duration, BPM, key scale, and time signature.

```bash
# need to cd to this skill's directory first
cd {project_root}/{.claude or .codex}/skills/acestep/

# Caption mode - RECOMMENDED: Write lyrics first, then generate
./scripts/acestep.sh generate -c "Electronic pop, energetic synths" -l "[Verse] Your complete lyrics
[Chorus] Full chorus here..." --duration 120 --bpm 128

# Instrumental only
./scripts/acestep.sh generate "Jazz with saxophone"

# Quick exploration (Simple/Random mode)
./scripts/acestep.sh generate -d "A cheerful song about spring"
./scripts/acestep.sh random

# Options
./scripts/acestep.sh generate "Rock" --duration 60 --batch 2
./scripts/acestep.sh generate "EDM" --no-thinking    # Faster

# Other commands
./scripts/acestep.sh status <job_id>
./scripts/acestep.sh health
./scripts/acestep.sh models
```

## Output Files

After generation, the script automatically saves results to the `acestep_output` folder in the project root (same level as `.claude`):

```
project_root/
├── .claude/
│   └── skills/acestep/...
├── acestep_output/          # Output directory
│   ├── <job_id>.json         # Complete task result (JSON)
│   ├── <job_id>_1.mp3        # First audio file
│   ├── <job_id>_2.mp3        # Second audio file (if batch_size > 1)
│   └── ...
└── ...
```

### JSON Result Structure

**Important**: When LM enhancement is enabled (`use_format=true`), the final synthesized content may differ from your input. Check the JSON file for actual values:

| Field | Description |
|-------|-------------|
| `prompt` | **Actual caption** used for synthesis (may be LM-enhanced) |
| `lyrics` | **Actual lyrics** used for synthesis (may be LM-enhanced) |
| `metas.prompt` | Original input caption |
| `metas.lyrics` | Original input lyrics |
| `metas.bpm` | BPM used |
| `metas.keyscale` | Key scale used |
| `metas.duration` | Duration in seconds |
| `generation_info` | Detailed timing and model info |
| `seed_value` | Seeds used (for reproducibility) |
| `lm_model` | LM model name |
| `dit_model` | DiT model name |

To get the actual synthesized lyrics, parse the JSON and read the top-level `lyrics` field, not `metas.lyrics`.

## Configuration

**Important**: Configuration follows this priority (high to low):

1. **Command line arguments** > **config.json defaults**
2. User-specified parameters **temporarily override** defaults but **do not modify** config.json
3. Only `config --set` command **permanently modifies** config.json

### Default Config File (`scripts/config.json`)

```json
{
  "api_url": "http://127.0.0.1:8001",
  "api_key": "",
  "api_mode": "completion",
  "generation": {
    "thinking": true,
    "use_format": false,
    "use_cot_caption": true,
    "use_cot_language": false,
    "batch_size": 1,
    "audio_format": "mp3",
    "vocal_language": "en"
  }
}
```

| Option | Default | Description |
|--------|---------|-------------|
| `api_url` | `http://127.0.0.1:8001` | API server address |
| `api_key` | `""` | API authentication key (optional) |
| `api_mode` | `completion` | API mode: `completion` (OpenRouter, default) or `native` (polling) |
| `generation.thinking` | `true` | Enable 5Hz LM (higher quality, slower) |
| `generation.audio_format` | `mp3` | Output format (mp3/wav/flac) |
| `generation.vocal_language` | `en` | Vocal language |

## Prerequisites - ACE-Step API Service

**IMPORTANT**: This skill requires the ACE-Step API server to be running.

### Required Dependencies

The `scripts/acestep.sh` script requires: **curl** and **jq**.

```bash
# Check dependencies
curl --version
jq --version
```

If jq is not installed, the script will attempt to install it automatically. If automatic installation fails:
- **Windows**: `choco install jq` or download from https://jqlang.github.io/jq/download/
- **macOS**: `brew install jq`
- **Linux**: `sudo apt-get install jq` (Debian/Ubuntu) or `sudo dnf install jq` (Fedora)

### Before First Use

**You MUST check the API key and URL status before proceeding.** Run:

```bash
cd "{project_root}/{.claude or .codex}/skills/acestep/" && bash ./scripts/acestep.sh config --check-key
cd "{project_root}/{.claude or .codex}/skills/acestep/" && bash ./scripts/acestep.sh config --get api_url
```

#### Case 1: Using Official Cloud API (`https://api.acemusic.ai`) without API key

If `api_url` is `https://api.acemusic.ai` and `api_key` is `empty`, you MUST stop and guide the user to configure their key:

1. Tell the user: "You're using the ACE-Step official cloud API, but no API key is configured. An API key is required to use this service."
2. Explain how to get a key: API keys are currently available through [acemusic.ai](https://acemusic.ai/api-key) for free.
3. Use `AskUserQuestion` to ask the user to provide their API key.
4. Once provided, configure it:
   ```bash
   cd "{project_root}/{.claude or .codex}/skills/acestep/" && bash ./scripts/acestep.sh config --set api_key <KEY>
   ```
5. Additionally, inform the user: "If you also want to render music videos (MV), it's recommended to configure a lyrics transcription API key as well (OpenAI Whisper or ElevenLabs Scribe), so that lyrics can be automatically transcribed with accurate timestamps. You can configure it later via the `acestep-lyrics-transcription` skill."

#### Case 2: API key is configured

Verify the API endpoint: `./scripts/acestep.sh health` and proceed with music generation.

#### Case 3: Using local/custom API without key

Local services (`http://127.0.0.1:*`) typically don't require a key. Verify with `./scripts/acestep.sh health` and proceed.

If health check fails:
- Ask: "Do you have ACE-Step installed?"
- **If installed but not running**: Use the acestep-docs skill to help them start the service
- **If not installed**: Use acestep-docs skill to guide through installation

### Service Configuration

**Official Cloud API:** ACE-Step provides an official API endpoint at `https://api.acemusic.ai`. To use it:
```bash
./scripts/acestep.sh config --set api_url "https://api.acemusic.ai"
./scripts/acestep.sh config --set api_key "your-key"
./scripts/acestep.sh config --set api_mode completion
```
API keys are currently available through [acemusic.ai](https://acemusic.ai/api-key) for free. 

**Local Service (Default):** No configuration needed — connects to `http://127.0.0.1:8001`.

**Custom Remote Service:** Update `scripts/config.json` or use:
```bash
./scripts/acestep.sh config --set api_url "http://remote-server:8001"
./scripts/acestep.sh config --set api_key "your-key"
```

**API Key Handling**: When checking whether an API key is configured, use `config --check-key` which only reports `configured` or `empty` without printing the actual key. **NEVER use `config --get api_key`** or read `config.json` directly — these would expose the user's API key. The `config --list` command is safe — it automatically masks API keys as `***` in output.

### API Mode

The skill supports two API modes. Switch via `api_mode` in `scripts/config.json`:

| Mode | Endpoint | Description |
|------|----------|-------------|
| `completion` (default) | `/v1/chat/completions` | OpenRouter-compatible, sync request, audio returned as base64 |
| `native` | `/release_task` + `/query_result` | Async polling mode, supports all parameters |

**Switch mode:**
```bash
./scripts/acestep.sh config --set api_mode completion
./scripts/acestep.sh config --set api_mode native
```

**Completion mode notes:**
- No polling needed — single request returns result directly
- Audio is base64-encoded inline in the response (auto-decoded and saved)
- `inference_steps`, `infer_method`, `shift` are not configurable (server defaults)
- `--no-wait` and `status` commands are not applicable in completion mode
- Requires `model` field — auto-detected from `/v1/models` if not specified

### Using acestep-docs Skill for Setup Help

**IMPORTANT**: For installation and startup, always use the acestep-docs skill to get complete and accurate guidance.

**DO NOT provide simplified startup commands** - each user's environment may be different. Always guide them to use acestep-docs for proper setup.

---

For API debugging, see [API Reference](./api-reference.md).

---

## 中文说明

# ACE-Step 音乐生成技能

使用 ACE-Step V1.5 API 进行音乐生成。**始终使用 `scripts/acestep.sh` 脚本** —— 不要直接调用 API 端点。

## 快速开始

```bash
# 1. cd to this skill's directory
cd {project_root}/{.claude or .codex}/skills/acestep/

# 2. Check API service health
./scripts/acestep.sh health

# 3. Generate with lyrics (recommended)
./scripts/acestep.sh generate -c "pop, female vocal, piano" -l "[Verse] Your lyrics here..." --duration 120 --language zh

# 4. Output saved to: {project_root}/acestep_output/
```

## 工作流程

对于需要人声的用户请求：
1. 使用 **acestep-songwriting** 技能进行歌词创作、caption 编写、时长/BPM/调性选择
2. 根据作词指南，自己编写完整、结构良好的歌词
3. 使用 Caption 模式配合 `-c` 和 `-l` 参数进行生成

仅在需要快速获取灵感或探索器乐时，才使用 Simple/Random 模式（`-d` 或 `random`）。

如果用户需要制作简单的音乐视频，请使用 **acestep-simplemv** 技能，渲染带有波形可视化和同步歌词的视频。

**MV 制作要求**：制作简单的 MV 需要额外安装三个技能：
- **acestep-songwriting** —— 用于撰写歌词和规划歌曲结构
- **acestep-lyrics-transcription** —— 用于将音频转录为带时间戳的歌词（LRC）
- **acestep-simplemv** —— 用于渲染最终的音乐视频

## 脚本命令

**至关重要 —— 完整歌词输入**：通过 `-l` 参数提供歌词时，你必须传入全部歌词内容，不得有任何省略：
- 如果用户提供了歌词，传入他们给你的全部文本
- 如果你自己生成歌词，传入你创作的完整歌词
- 切勿截断、缩短或只传入部分歌词
- 缺失歌词会导致歌曲不完整或不连贯

**音乐参数**：使用 **acestep-songwriting** 技能获取关于时长、BPM、调性音阶和拍号的指导。

```bash
# need to cd to this skill's directory first
cd {project_root}/{.claude or .codex}/skills/acestep/

# Caption mode - RECOMMENDED: Write lyrics first, then generate
./scripts/acestep.sh generate -c "Electronic pop, energetic synths" -l "[Verse] Your complete lyrics
[Chorus] Full chorus here..." --duration 120 --bpm 128

# Instrumental only
./scripts/acestep.sh generate "Jazz with saxophone"

# Quick exploration (Simple/Random mode)
./scripts/acestep.sh generate -d "A cheerful song about spring"
./scripts/acestep.sh random

# Options
./scripts/acestep.sh generate "Rock" --duration 60 --batch 2
./scripts/acestep.sh generate "EDM" --no-thinking    # Faster

# Other commands
./scripts/acestep.sh status <job_id>
./scripts/acestep.sh health
./scripts/acestep.sh models
```

## 输出文件

生成完成后，脚本会自动将结果保存到项目根目录下的 `acestep_output` 文件夹（与 `.claude` 同级）：

```
project_root/
├── .claude/
│   └── skills/acestep/...
├── acestep_output/          # Output directory
│   ├── <job_id>.json         # Complete task result (JSON)
│   ├── <job_id>_1.mp3        # First audio file
│   ├── <job_id>_2.mp3        # Second audio file (if batch_size > 1)
│   └── ...
└── ...
```

### JSON 结果结构

**重要**：当启用 LM 增强（`use_format=true`）时，最终合成的内容可能与你的输入不同。请查看 JSON 文件以获取实际值：

| 字段 | 说明 |
|-------|-------------|
| `prompt` | 用于合成的**实际 caption**（可能经过 LM 增强） |
| `lyrics` | 用于合成的**实际歌词**（可能经过 LM 增强） |
| `metas.prompt` | 原始输入 caption |
| `metas.lyrics` | 原始输入歌词 |
| `metas.bpm` | 使用的 BPM |
| `metas.keyscale` | 使用的调性音阶 |
| `metas.duration` | 时长（秒） |
| `generation_info` | 详细的时间和模型信息 |
| `seed_value` | 使用的种子（用于复现） |
| `lm_model` | LM 模型名称 |
| `dit_model` | DiT 模型名称 |

要获取实际合成的歌词，请解析 JSON 并读取顶层的 `lyrics` 字段，而非 `metas.lyrics`。

## 配置

**重要**：配置遵循以下优先级（从高到低）：

1. **命令行参数** > **config.json 默认值**
2. 用户指定的参数会**临时覆盖**默认值，但**不会修改** config.json
3. 只有 `config --set` 命令才会**永久修改** config.json

### 默认配置文件（`scripts/config.json`）

```json
{
  "api_url": "http://127.0.0.1:8001",
  "api_key": "",
  "api_mode": "completion",
  "generation": {
    "thinking": true,
    "use_format": false,
    "use_cot_caption": true,
    "use_cot_language": false,
    "batch_size": 1,
    "audio_format": "mp3",
    "vocal_language": "en"
  }
}
```

| 选项 | 默认值 | 说明 |
|--------|---------|-------------|
| `api_url` | `http://127.0.0.1:8001` | API 服务器地址 |
| `api_key` | `""` | API 认证密钥（可选） |
| `api_mode` | `completion` | API 模式：`completion`（OpenRouter，默认）或 `native`（轮询） |
| `generation.thinking` | `true` | 启用 5Hz LM（质量更高，速度更慢） |
| `generation.audio_format` | `mp3` | 输出格式（mp3/wav/flac） |
| `generation.vocal_language` | `en` | 人声语言 |

## 前置条件 —— ACE-Step API 服务

**重要**：此技能需要 ACE-Step API 服务器处于运行状态。

### 必需的依赖项

`scripts/acestep.sh` 脚本需要：**curl** 和 **jq**。

```bash
# Check dependencies
curl --version
jq --version
```

如果未安装 jq，脚本会尝试自动安装。如果自动安装失败：
- **Windows**：`choco install jq` 或从 https://jqlang.github.io/jq/download/ 下载
- **macOS**：`brew install jq`
- **Linux**：`sudo apt-get install jq`（Debian/Ubuntu）或 `sudo dnf install jq`（Fedora）

### 首次使用前

**在继续之前，你必须检查 API 密钥和 URL 的状态。** 运行：

```bash
cd "{project_root}/{.claude or .codex}/skills/acestep/" && bash ./scripts/acestep.sh config --check-key
cd "{project_root}/{.claude or .codex}/skills/acestep/" && bash ./scripts/acestep.sh config --get api_url
```

#### 情况 1：使用官方云端 API（`https://api.acemusic.ai`）但没有 API 密钥

如果 `api_url` 为 `https://api.acemusic.ai` 且 `api_key` 为 `empty`，你必须停止并引导用户配置密钥：

1. 告知用户："你正在使用 ACE-Step 官方云端 API，但尚未配置 API 密钥。使用此服务需要 API 密钥。"
2. 说明如何获取密钥：目前可通过 [acemusic.ai](https://acemusic.ai/api-key) 免费获取 API 密钥。
3. 使用 `AskUserQuestion` 请用户提供其 API 密钥。
4. 提供后，进行配置：
   ```bash
   cd "{project_root}/{.claude or .codex}/skills/acestep/" && bash ./scripts/acestep.sh config --set api_key <KEY>
   ```
5. 此外，告知用户："如果你还想渲染音乐视频（MV），建议同时配置歌词转录 API 密钥（OpenAI Whisper 或 ElevenLabs Scribe），以便自动转录歌词并标注准确的时间戳。你可以稍后通过 `acestep-lyrics-transcription` 技能进行配置。"

#### 情况 2：已配置 API 密钥

验证 API 端点：`./scripts/acestep.sh health`，然后继续进行音乐生成。

#### 情况 3：使用本地/自定义 API 且无密钥

本地服务（`http://127.0.0.1:*`）通常不需要密钥。使用 `./scripts/acestep.sh health` 验证后继续。

如果健康检查失败：
- 询问："你是否已安装 ACE-Step？"
- **如果已安装但未运行**：使用 acestep-docs 技能帮助其启动服务
- **如果未安装**：使用 acestep-docs 技能引导完成安装

### 服务配置

**官方云端 API：** ACE-Step 在 `https://api.acemusic.ai` 提供官方 API 端点。使用方法：
```bash
./scripts/acestep.sh config --set api_url "https://api.acemusic.ai"
./scripts/acestep.sh config --set api_key "your-key"
./scripts/acestep.sh config --set api_mode completion
```
目前可通过 [acemusic.ai](https://acemusic.ai/api-key) 免费获取 API 密钥。

**本地服务（默认）：** 无需配置 —— 连接到 `http://127.0.0.1:8001`。

**自定义远程服务：** 更新 `scripts/config.json` 或使用：
```bash
./scripts/acestep.sh config --set api_url "http://remote-server:8001"
./scripts/acestep.sh config --set api_key "your-key"
```

**API 密钥处理**：检查是否已配置 API 密钥时，使用 `config --check-key`，它只会报告 `configured` 或 `empty`，而不会打印实际密钥。**切勿使用 `config --get api_key`** 或直接读取 `config.json` —— 这会泄露用户的 API 密钥。`config --list` 命令是安全的 —— 它会在输出中自动将 API 密钥屏蔽为 `***`。

### API 模式

此技能支持两种 API 模式。通过 `scripts/config.json` 中的 `api_mode` 切换：

| 模式 | 端点 | 说明 |
|------|----------|-------------|
| `completion`（默认） | `/v1/chat/completions` | 兼容 OpenRouter，同步请求，音频以 base64 返回 |
| `native` | `/release_task` + `/query_result` | 异步轮询模式，支持所有参数 |

**切换模式：**
```bash
./scripts/acestep.sh config --set api_mode completion
./scripts/acestep.sh config --set api_mode native
```

**Completion 模式注意事项：**
- 无需轮询 —— 单次请求直接返回结果
- 音频在响应中以 base64 内联编码（自动解码并保存）
- `inference_steps`、`infer_method`、`shift` 不可配置（使用服务器默认值）
- `--no-wait` 和 `status` 命令在 completion 模式下不适用
- 需要 `model` 字段 —— 如未指定，会从 `/v1/models` 自动检测

### 使用 acestep-docs 技能获取安装帮助

**重要**：对于安装和启动，请始终使用 acestep-docs 技能以获取完整准确的指导。

**不要提供简化的启动命令** —— 每位用户的环境可能各不相同。请始终引导他们使用 acestep-docs 进行正确的设置。

---

如需调试 API，请参阅 [API Reference](./api-reference.md)。
