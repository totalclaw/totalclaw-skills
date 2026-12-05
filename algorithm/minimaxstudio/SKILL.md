---
name: minimax-studio
description: |
  使用 MiniMax AI 模型创建语音、音乐和视频。 TTS语音合成（文字转语音、语音克隆、语音设计、多段生成）、音乐生成（歌曲、器乐）、视频创作（文字转视频、图像转视频、起始帧、主题引用、模板、长篇多场景）、媒体处理（音视频格式转换、拼接、修剪、提取）的统一技能。当用户想要生成语音音频、创建歌曲或乐器曲目、制作 AI 视频、克隆或设计声音、转换媒体格式、合并/分割音频或视频文件或使用 MiniMax API 时使用。
description_en: "Create voice, music, and video with MiniMax AI models. A unified skill for TTS voice synthesis (text-to-speech, voice cloning, voice design, multi-segment generation), music generation (songs, instrumentals), video creation (text-to-video, image-to-video, start frame, subject reference, templates, long-form multi-scene), and media processing (audio/video format conversion, concatenation, trimming, extraction). Use when users want to generate voice audio, create songs or instrumental tracks, make AI videos, clone or design voices, convert media formats, merge/split audio or video files, or use MiniMax API."
description_ar: "أنشئ صوتًا وموسيقى وفيديو باستخدام نماذج MiniMax AI. مهارة موحدة لتوليف الكلام TTS (تحويل النص إلى كلام واستنساخ الصوت وتصميم الصوت والتوليد متعدد المقاطع) وتوليد الموسيقى (أغانٍ وآلات) وإنشاء الفيديو (نص إلى فيديو وصورة إلى فيديو وإطار البداية ومرجع الموضوع والقوالب والطويل متعدد المشاهد) ومعالجة الوسائط (تحويل صيغ الصوت والفيديو ودمجها وقصها واستخراجها). يُستخدم عندما يريد المستخدم توليد صوت كلام أو إنشاء أغنية أو مقطع آلات أو صنع فيديو بالذكاء الاصطناعي أو استنساخ/تصميم صوت أو تحويل صيغ الوسائط أو دمج/تقسيم ملفات صوت أو فيديو أو استخدام MiniMax API."
description_ms: "Cipta suara, muzik dan video menggunakan model MiniMax AI. Kemahiran bersepadu untuk sintesis suara TTS (teks ke pertuturan, pengklonan suara, reka bentuk suara, penjanaan berbilang segmen), penjanaan muzik (lagu, instrumental), penciptaan video (teks ke video, imej ke video, bingkai mula, rujukan tema, templat, berbilang babak panjang), pemprosesan media (penukaran format audio-video, cantuman, pemangkasan, pengekstrakan). Gunakan apabila pengguna ingin menjana audio pertuturan, mencipta lagu atau trek instrumental, menghasilkan video AI, mengklon atau merekabentuk suara, menukar format media, menggabung/membahagi fail audio atau video, atau menggunakan MiniMax API."
description_vi: "Tạo giọng nói, nhạc và video bằng mô hình MiniMax AI. Kỹ năng thống nhất cho tổng hợp giọng nói TTS (chuyển văn bản thành giọng nói, nhân bản giọng nói, thiết kế giọng nói, tạo nhiều đoạn), tạo nhạc (bài hát, nhạc cụ), sáng tạo video (văn bản thành video, hình ảnh thành video, khung bắt đầu, tham chiếu chủ đề, mẫu, nhiều cảnh dài), xử lý phương tiện (chuyển đổi định dạng âm thanh/video, ghép, cắt, trích xuất). Dùng khi người dùng muốn tạo âm thanh giọng nói, tạo bài hát hoặc bản nhạc cụ, làm video AI, nhân bản hoặc thiết kế giọng nói, chuyển đổi định dạng phương tiện, hợp nhất/tách tệp âm thanh hoặc video hoặc dùng MiniMax API."

---

# MiniMax Studio

Generate voice, music, and video content via MiniMax APIs. Includes voice cloning & voice design for custom voices, and FFmpeg-based media tools for audio/video format conversion, concatenation, trimming, and extraction.

## Output Directory

**All generated files MUST be saved to `minimax-output/` under the AGENT'S current working directory (NOT the skill directory).** Every script call MUST include an explicit `--output` / `-o` argument pointing to this location. Never omit the output argument or rely on script defaults.

**Rules:**
1. Before running any script, ensure `minimax-output/` exists in the agent's working directory (create if needed: `mkdir -p minimax-output`)
2. Always use absolute or relative paths from the agent's working directory: `--output minimax-output/video.mp4`
3. **Never** `cd` into the skill directory to run scripts — run from the agent's working directory using the full script path
4. Intermediate/temp files (segment audio, video segments, extracted frames) are automatically placed in `minimax-output/tmp/`. They can be cleaned up when no longer needed: `rm -rf minimax-output/tmp`

## Prerequisites

```bash
pip install -r requirements.txt   # requests, websockets, ffmpeg-python
brew install ffmpeg                # macOS
python scripts/check_environment.py
```

### API Key Configuration

The `MINIMAX_API_KEY` can be provided in two ways (either works):

1. **`.env` file** (recommended — persists across sessions):
   Create a `.env` file in the MiniMaxStudio project root (alongside SKILL.md):
   ```
   MINIMAX_API_KEY=sk-api-xxxxxxxxxxxxxxxxxxxxxxxx
   ```
   All scripts automatically load `.env` on startup. Environment variables take precedence over `.env` values.

2. **Environment variable**:
   ```bash
   export MINIMAX_API_KEY="sk-api-xxxxxxxxxxxxxxxxxxxxxxxx"
   ```

**IMPORTANT — When API Key is missing:**
Before running any script, check if `MINIMAX_API_KEY` is available (via env var or `.env` file). If it is NOT configured:
1. Ask the user to provide their MiniMax API key
2. Write the key to the `.env` file in the **MiniMaxStudio skill directory** (i.e., the directory containing this SKILL.md): `echo 'MINIMAX_API_KEY=sk-api-xxxxx' > <skill_directory>/.env`
3. Do NOT store the key in the agent's working directory — always write to the skill directory so it persists for all future sessions
4. The key starts with `sk-api-`, obtainable from https://platform.minimaxi.com

## Key Capabilities

| Capability | Description | Entry point |
|------------|-------------|-------------|
| TTS | Text-to-speech synthesis with multiple voices and emotions | `scripts/tts/generate_voice.py` |
| Voice Cloning | Clone a voice from an audio sample (10s–5min) | `scripts/tts/generate_voice.py clone` |
| Voice Design | Create a custom voice from a text description | `scripts/tts/generate_voice.py design` |
| Music Generation | Generate songs with lyrics or instrumental tracks | `scripts/music/generate_music.py` |
| Video Generation | Text-to-video, image-to-video, subject reference, templates | `scripts/video/generate_video.py` |
| Long Video | Multi-scene chained video with crossfade transitions | `scripts/video/generate_long_video.py` |
| Media Tools | Audio/video format conversion, concatenation, trimming, extraction | `scripts/media_tools.py` |

## TTS (Text-to-Speech)

Entry point: `scripts/tts/generate_voice.py`

### IMPORTANT: Single voice vs Multi-segment — Choose the right approach

| User intent | Approach |
|-------------|----------|
| Single voice / no multi-character need | `tts` command — generate the entire text in one call |
| Multiple characters / narrator + dialogue | `generate` command with segments.json |

**Default behavior:** When the user simply asks to generate speech/voice and does NOT mention multiple voices or characters, use the `tts` command directly with a single appropriate voice. Do NOT split into segments or use the multi-segment pipeline — just pass the full text to `tts` in one call.

Only use multi-segment `generate` when:
- The user explicitly needs multiple voices/characters
- The text requires narrator + character dialogue separation
- The text exceeds **10,000 characters** (API limit per request) — in this case, split into segments with the same voice

### Single-voice generation (DEFAULT)

```bash
python scripts/tts/generate_voice.py tts "Hello world" -o minimax-output/hello.mp3
python scripts/tts/generate_voice.py tts "你好世界" -v female-shaonv -o minimax-output/hello_cn.mp3
```

### Multi-segment generation (multi-voice / audiobook / podcast)

**Complete workflow — follow ALL steps in order:**

1. **Write segments.json** — split text into segments with voice assignments (see format and rules below)
2. **Run `generate` command** — this reads segments.json, generates audio for EACH segment via TTS API, then merges them into a single output file with crossfade

```bash
# Step 1: Write segments.json to minimax-output/
# (use the Write tool to create minimax-output/segments.json)

# Step 2: Generate audio from segments.json — this is the CRITICAL step
# It generates each segment individually and merges them into one file
python scripts/tts/generate_voice.py generate minimax-output/segments.json \
  -o minimax-output/output.mp3 --crossfade 200
```

**Do NOT skip Step 2.** Writing segments.json alone does nothing — you MUST run the `generate` command to actually produce audio.

### Voice management

```bash
# List all available voices
python scripts/tts/generate_voice.py list-voices

# Voice cloning (from audio sample, 10s–5min)
python scripts/tts/generate_voice.py clone sample.mp3 --voice-id my-voice

# Voice design (from text description)
python scripts/tts/generate_voice.py design "A warm female narrator voice" --voice-id narrator
```

### Audio processing

```bash
python scripts/tts/generate_voice.py merge part1.mp3 part2.mp3 -o minimax-output/combined.mp3
python scripts/tts/generate_voice.py convert input.wav -o minimax-output/output.mp3
```

### TTS Models

| Model | Notes |
|-------|-------|
| speech-2.8-hd | Recommended, auto emotion matching |
| speech-2.8-turbo | Faster variant |
| speech-2.6-hd | Previous gen, manual emotion |
| speech-2.6-turbo | Previous gen, faster |

### segments.json Format

Default crossfade between segments: **200ms** (`--crossfade 200`).

```json
[
  { "text": "Hello!", "voice_id": "female-shaonv", "emotion": "" },
  { "text": "Welcome.", "voice_id": "male-qn-qingse", "emotion": "happy" }
]
```

Leave `emotion` empty for speech-2.8 models (auto-matched from text).

### IMPORTANT: Multi-Segment Script Generation Rules (Audiobooks, Podcasts, etc.)

When generating segments.json for audiobooks, podcasts, or any multi-character narration, you MUST split narration text from character dialogue into separate segments with distinct voices.

**Rule: Narration and dialogue are ALWAYS separate segments.**

A sentence like `"Tom said: The weather is great today!"` must be split into two segments:
- Segment 1 (narrator voice): `"Tom said:"`
- Segment 2 (character voice): `"The weather is great today!"`

**Example — Audiobook with narrator + 2 characters:**

```json
[
  { "text": "Morning sunlight streamed into the classroom as students filed in one by one.", "voice_id": "narrator-voice", "emotion": "" },
  { "text": "Tom smiled and turned to Lisa:", "voice_id": "narrator-voice", "emotion": "" },
  { "text": "The weather is amazing today! Let's go to the park after school!", "voice_id": "tom-voice", "emotion": "happy" },
  { "text": "Lisa thought for a moment, then replied:", "voice_id": "narrator-voice", "emotion": "" },
  { "text": "Sure, but I need to drop off my backpack at home first.", "voice_id": "lisa-voice", "emotion": "" },
  { "text": "They exchanged a smile and went back to listening to the lecture.", "voice_id": "narrator-voice", "emotion": "" }
]
```

**Key principles:**
1. **Narrator** uses a consistent neutral narrator voice throughout
2. **Each character** has a dedicated voice_id, maintained consistently across all their dialogue
3. **Split at dialogue boundaries** — `"He said:"` is narrator, the quoted content is the character
4. **Do NOT merge** narrator text and character speech into a single segment
5. For characters without pre-existing voice_ids, use voice cloning or voice design to create them first, then reference the created voice_id in segments

## Music Generation

Entry point: `scripts/music/generate_music.py`

### IMPORTANT: Instrumental vs Lyrics — When to use which

| Scenario | Mode | Action |
|----------|------|--------|
| BGM for video / voice / podcast | Instrumental (default) | Use `--instrumental` directly, do NOT ask user |
| User explicitly asks to "create music" / "make a song" | Ask user first | Ask whether they want instrumental or with lyrics |

**When adding background music to video or voice content**, always default to instrumental mode (`--instrumental`). Do not ask the user — BGM should never have vocals competing with the main content.

**When the user explicitly asks to create/generate music as the primary task**, ask them whether they want:
- Instrumental (pure music, no vocals)
- With lyrics (song with vocals — user provides or you help write lyrics)

```bash
# Instrumental (for BGM or when user chooses instrumental)
python scripts/music/generate_music.py \
  --instrumental \
  --prompt "ambient electronic, atmospheric" \
  --output minimax-output/ambient.mp3 --download

# Song with lyrics (when user chooses vocal music)
python scripts/music/generate_music.py \
  --lyrics "[verse]\nHello world\n[chorus]\nLa la la" \
  --prompt "indie folk, melancholic" \
  --output minimax-output/song.mp3 --download

# With style fields
python scripts/music/generate_music.py \
  --lyrics "[verse]\nLyrics here" \
  --genre "pop" --mood "upbeat" --tempo "fast" \
  --output minimax-output/pop_track.mp3 --download
```

### Music Models

| Model | Notes |
|-------|-------|
| music-2.5+ | Recommended, supports `--instrumental` |
| music-2.5 | Previous version |

## Video Generation

### IMPORTANT: Single vs Multi-Segment — Choose the right script

| User intent | Script to use |
|-------------|---------------|
| Default / no special request | `scripts/video/generate_video.py` (single segment, **10s, 768P**) |
| User explicitly asks for "long video", "multi-scene", "story", or duration > 10s | `scripts/video/generate_long_video.py` (multi-segment) |

**Default behavior:** Always use single-segment `generate_video.py` with **duration 10s and resolution 768P** unless the user explicitly asks for a long video, multi-scene video, or specifies a total duration exceeding 10 seconds. Do NOT automatically split into multiple segments — a single 10s video is the standard output. Only use `generate_long_video.py` when the user clearly needs multi-scene or longer content.

Entry point (single video): `scripts/video/generate_video.py`
Entry point (long/multi-scene): `scripts/video/generate_long_video.py`

### Video Model Constraints (MUST follow)

**Duration limits by model and resolution:**

| Model | 720P | 768P | 1080P |
|-------|------|------|-------|
| MiniMax-Hailuo-2.3 | - | 6s or **10s** | 6s only |
| MiniMax-Hailuo-2.3-Fast | - | 6s or **10s** | 6s only |
| MiniMax-Hailuo-02 | - | 6s or **10s** | 6s only |
| T2V-01 / T2V-01-Director | 6s only | - | - |
| I2V-01 / I2V-01-Director / I2V-01-live | 6s only | - | - |
| S2V-01 (ref) | 6s only | - | - |

**Resolution options by model and duration:**

| Model | 6s | 10s |
|-------|-----|-----|
| MiniMax-Hailuo-2.3 | 768P (default), 1080P | 768P only |
| MiniMax-Hailuo-2.3-Fast | 768P (default), 1080P | 768P only |
| MiniMax-Hailuo-02 | 512P, 768P (default), 1080P | 512P, 768P (default) |
| Other models | 720P (default) | Not supported |

**Key rules:**
- **Default: 10s + 768P** (best balance of length and quality for MiniMax-Hailuo-2.3)
- 1080P only supports 6s duration — if user requests 1080P, set `--duration 6`
- 10s duration only works with 768P (or 512P on Hailuo-02) — never combine 10s + 1080P
- Older models (T2V-01, I2V-01, S2V-01) only support 6s at 720P

### IMPORTANT: Prompt Optimization (MUST follow before generating any video)

Before calling any video generation script, you MUST optimize the user's prompt by reading and applying `references/video-prompt-guide.md`. Never pass the user's raw description directly as `--prompt`.

**Optimization steps:**

1. **Apply the Professional Formula**: `Main subject + Scene + Movement + Camera motion + Aesthetic atmosphere`
   - BAD: `"A puppy in a park"`
   - GOOD: `"A golden retriever puppy runs toward the camera on a sun-dappled grass path in a park, [跟随] smooth tracking shot, warm golden hour lighting, shallow depth of field, joyful atmosphere"`

2. **Add camera instructions** using `[指令]` syntax: `[推进]`, `[拉远]`, `[跟随]`, `[固定]`, `[左摇]`, etc.

3. **Include aesthetic details**: lighting (golden hour, dramatic side lighting), color grading (warm tones, cinematic), texture (dust particles, rain droplets), atmosphere (intimate, epic, peaceful)

4. **Keep to 1-2 key actions** for 6-10 second videos — do not overcrowd with events

5. **For i2v mode** (image-to-video): Focus prompt on **movement and change only**, since the image already establishes the visual. Do NOT re-describe what's in the image.
   - BAD: `"A lake with mountains"` (just repeating the image)
   - GOOD: `"Gentle ripples spread across the water surface, a breeze rustles the distant trees, [固定] fixed camera, soft morning light, peaceful and serene"`

6. **For multi-segment long videos**: Each segment's prompt must be self-contained and optimized individually. The i2v segments (segment 2+) should describe motion/change relative to the previous segment's ending frame.

```bash
# Text-to-video (default: 10s, 768P)
python scripts/video/generate_video.py \
  --mode t2v \
  --prompt "A golden retriever puppy bounds toward the camera on a sunlit grass path, [跟随] tracking shot, warm golden hour, shallow depth of field, joyful" \
  --output minimax-output/puppy.mp4

# Text-to-video with 1080P (must use --duration 6)
python scripts/video/generate_video.py \
  --mode t2v \
  --prompt "A golden retriever puppy bounds toward the camera" \
  --duration 6 --resolution 1080P \
  --output minimax-output/puppy_hd.mp4

# Image-to-video (prompt focuses on MOTION, not image content)
python scripts/video/generate_video.py \
  --mode i2v \
  --prompt "The petals begin to sway gently in the breeze, soft light shifts across the surface, [固定] fixed framing, dreamy pastel tones" \
  --first-frame photo.jpg \
  --output minimax-output/animated.mp4

# Start-end frame interpolation (sef mode uses MiniMax-Hailuo-02)
python scripts/video/generate_video.py \
  --mode sef \
  --first-frame start.jpg --last-frame end.jpg \
  --output minimax-output/transition.mp4

# Subject reference (face consistency, ref mode uses S2V-01, 6s only)
python scripts/video/generate_video.py \
  --mode ref \
  --prompt "A young woman in a white dress walks slowly through a sunlit garden, [跟随] smooth tracking, warm natural lighting, cinematic depth of field" \
  --subject-image face.jpg \
  --duration 6 \
  --output minimax-output/person.mp4
```

### Long-form Video (Multi-scene)

Multi-scene long videos chain segments together: the first segment generates via text-to-video (t2v), then each subsequent segment uses the last frame of the previous segment as its first frame (i2v). Segments are joined with crossfade transitions for smooth continuity. Default is 10 seconds per segment.

**Workflow:**
1. Segment 1: t2v — generated purely from the optimized text prompt
2. Segment 2+: i2v — the previous segment's last frame becomes `first_frame_image`, prompt describes **motion and change from that ending state**
3. All segments are concatenated with 0.5s crossfade transitions to eliminate jump cuts
4. Optional: AI-generated background music is overlaid

**Prompt rules for each segment:**
- Each segment prompt MUST be independently optimized using the Professional Formula
- Segment 1 (t2v): Full scene description with subject, scene, camera, atmosphere
- Segment 2+ (i2v): Focus on **what changes and moves** from the previous ending frame. Do NOT repeat the visual description — the first frame already provides it
- Maintain visual consistency: keep lighting, color grading, and style keywords consistent across segments
- Each segment covers only 10 seconds of action — keep it focused

```bash
# Example: 3-segment story with optimized per-segment prompts (default: 10s/segment, 768P)
python scripts/video/generate_long_video.py \
  --scenes \
    "A lone astronaut stands on a red desert planet surface, wind blowing dust particles, [推进] slow push in toward the visor, dramatic rim lighting, cinematic sci-fi atmosphere" \
    "The astronaut turns and begins walking toward a distant glowing structure on the horizon, dust swirling around boots, [跟随] tracking from behind, vast desolate landscape, golden light from the structure" \
    "The astronaut reaches the structure entrance, a massive doorway pulses with blue energy, [推进] slow push in toward the doorway, light reflects off the visor, awe-inspiring epic scale" \
  --music-prompt "cinematic orchestral ambient, slow build, sci-fi atmosphere" \
  --output minimax-output/long_video.mp4

# With custom settings
python scripts/video/generate_long_video.py \
  --scenes "Scene 1 prompt" "Scene 2 prompt" \
  --segment-duration 10 \
  --resolution 768P \
  --crossfade 0.5 \
  --music-prompt "calm ambient background music" \
  --output minimax-output/long_video.mp4
```

### Add Background Music

```bash
python scripts/video/add_bgm.py \
  --video input.mp4 \
  --generate-bgm --instrumental \
  --music-prompt "soft piano background" \
  --bgm-volume 0.3 \
  --output minimax-output/output_with_bgm.mp4
```

### Template Video

```bash
python scripts/video/generate_template_video.py \
  --template-id 392753057216684038 \
  --media photo.jpg \
  --output minimax-output/template_output.mp4
```

### Video Models

| Mode | Default Model | Default Duration | Default Resolution | Notes |
|------|--------------|-----------------|-------------------|-------|
| t2v | MiniMax-Hailuo-2.3 | 10s | 768P | Latest text-to-video |
| i2v | MiniMax-Hailuo-2.3 | 10s | 768P | Latest image-to-video |
| sef | MiniMax-Hailuo-02 | 6s | 768P | Start-end frame |
| ref | S2V-01 | 6s | 720P | Subject reference, 6s only |

## Media Tools (Audio/Video Processing)

Entry point: `scripts/media_tools.py`

Standalone FFmpeg-based utilities for format conversion, concatenation, extraction, trimming, and audio overlay. Use these when the user needs to process existing media files without generating new content via MiniMax API.

### Video Format Conversion

```bash
# Convert between formats (mp4, mov, webm, mkv, avi, ts, flv)
python scripts/media_tools.py convert-video input.webm -o output.mp4
python scripts/media_tools.py convert-video input.mp4 -o output.mov

# With quality / resolution / fps options
python scripts/media_tools.py convert-video input.mp4 -o output.mp4 \
  --crf 18 --preset medium --resolution 1920x1080 --fps 30
```

### Audio Format Conversion

```bash
# Convert between formats (mp3, wav, flac, ogg, aac, m4a, opus, wma)
python scripts/media_tools.py convert-audio input.wav -o output.mp3
python scripts/media_tools.py convert-audio input.mp3 -o output.flac \
  --bitrate 320k --sample-rate 48000 --channels 2
```

### Video Concatenation

```bash
# Concatenate with crossfade transition (default 0.5s)
python scripts/media_tools.py concat-video seg1.mp4 seg2.mp4 seg3.mp4 -o merged.mp4

# Hard cut (no crossfade)
python scripts/media_tools.py concat-video seg1.mp4 seg2.mp4 -o merged.mp4 --crossfade 0
```

### Audio Concatenation

```bash
# Simple concatenation
python scripts/media_tools.py concat-audio part1.mp3 part2.mp3 -o combined.mp3

# With crossfade
python scripts/media_tools.py concat-audio part1.mp3 part2.mp3 -o combined.mp3 --crossfade 1
```

### Extract Audio from Video

```bash
# Extract as mp3
python scripts/media_tools.py extract-audio video.mp4 -o audio.mp3

# Extract as wav with higher bitrate
python scripts/media_tools.py extract-audio video.mp4 -o audio.wav --bitrate 320k
```

### Video Trimming

```bash
# Trim by start/end time (seconds)
python scripts/media_tools.py trim-video input.mp4 -o clip.mp4 --start 5 --end 15

# Trim by start + duration
python scripts/media_tools.py trim-video input.mp4 -o clip.mp4 --start 10 --duration 8
```

### Add Audio to Video (Overlay / Replace)

```bash
# Mix audio with existing video audio
python scripts/media_tools.py add-audio --video video.mp4 --audio bgm.mp3 -o output.mp4 \
  --volume 0.3 --fade-in 2 --fade-out 3

# Replace original audio entirely
python scripts/media_tools.py add-audio --video video.mp4 --audio narration.mp3 -o output.mp4 \
  --replace
```

### Media File Info

```bash
python scripts/media_tools.py probe input.mp4
```

## Script Architecture

```
scripts/
├── check_environment.py          # Env verification
├── env_loader.py                # .env file loader (auto-loaded by all scripts)
├── media_tools.py               # Audio/video conversion, concat, trim, extract
├── tts/
│   ├── generate_voice.py         # CLI entry point
│   ├── sync_tts.py               # Synchronous TTS API
│   ├── async_tts.py              # Async (task-based) TTS API
│   ├── segment_tts.py            # Multi-segment pipeline
│   ├── audio_processing.py       # FFmpeg audio processing
│   ├── voice_clone.py            # Voice cloning API
│   ├── voice_design.py           # Voice design API
│   ├── voice_management.py       # Voice CRUD operations
│   └── utils.py                  # Shared: API config, VoiceSetting, AudioSetting
├── music/
│   ├── generate_music.py         # Music generation CLI
│   └── utils_audio.py            # Audio format utilities
└── video/
    ├── generate_video.py         # Video generation CLI (4 modes)
    ├── generate_long_video.py    # Multi-scene long video
    ├── generate_template_video.py # Template-based video
    └── add_bgm.py               # Background music overlay
```

## References

Read these for detailed API parameters, voice catalogs, and prompt engineering:

- [tts-guide.md](references/tts-guide.md) — TTS setup, voice management, audio processing, segment format, troubleshooting
- [tts-voice-catalog.md](references/tts-voice-catalog.md) — Full voice catalog with IDs, descriptions, and parameter reference
- [music-api.md](references/music-api.md) — Music generation API: endpoints, parameters, response format
- [video-api.md](references/video-api.md) — Video API: endpoints, models, parameters, camera instructions, templates
- [video-prompt-guide.md](references/video-prompt-guide.md) — Video prompt engineering: formulas, styles, image-to-video tips

---

## 中文说明

# MiniMax Studio

通过 MiniMax API 生成语音、音乐和视频内容。包含用于自定义声音的语音克隆与语音设计，以及基于 FFmpeg 的媒体工具，用于音视频格式转换、拼接、修剪和提取。

## 输出目录

**所有生成的文件都必须保存到 AGENT 当前工作目录下的 `minimax-output/`（而非技能目录）。** 每次脚本调用都必须包含一个显式的 `--output` / `-o` 参数，指向此位置。切勿省略输出参数或依赖脚本的默认值。

**规则：**
1. 在运行任何脚本之前，确保 agent 工作目录中存在 `minimax-output/`（如有需要则创建：`mkdir -p minimax-output`）
2. 始终使用相对于 agent 工作目录的绝对或相对路径：`--output minimax-output/video.mp4`
3. **切勿** `cd` 进入技能目录来运行脚本 — 应从 agent 工作目录使用完整脚本路径运行
4. 中间/临时文件（片段音频、视频片段、提取的帧）会自动放置在 `minimax-output/tmp/` 中。不再需要时可清理：`rm -rf minimax-output/tmp`

## 前置条件

```bash
pip install -r requirements.txt   # requests, websockets, ffmpeg-python
brew install ffmpeg                # macOS
python scripts/check_environment.py
```

### API Key 配置

`MINIMAX_API_KEY` 可以通过两种方式提供（任一均可）：

1. **`.env` 文件**（推荐 — 在多个会话间持久化）：
   在 MiniMaxStudio 项目根目录（与 SKILL.md 同级）中创建一个 `.env` 文件：
   ```
   MINIMAX_API_KEY=sk-api-xxxxxxxxxxxxxxxxxxxxxxxx
   ```
   所有脚本在启动时都会自动加载 `.env`。环境变量优先于 `.env` 中的值。

2. **环境变量**：
   ```bash
   export MINIMAX_API_KEY="sk-api-xxxxxxxxxxxxxxxxxxxxxxxx"
   ```

**重要 — 当 API Key 缺失时：**
在运行任何脚本之前，检查 `MINIMAX_API_KEY` 是否可用（通过环境变量或 `.env` 文件）。如果它未配置：
1. 请求用户提供他们的 MiniMax API 密钥
2. 将密钥写入 **MiniMaxStudio 技能目录**（即包含此 SKILL.md 的目录）中的 `.env` 文件：`echo 'MINIMAX_API_KEY=sk-api-xxxxx' > <skill_directory>/.env`
3. 不要将密钥存储在 agent 的工作目录中 — 始终写入技能目录，以便它在所有未来会话中持久化
4. 密钥以 `sk-api-` 开头，可从 https://platform.minimaxi.com 获取

## 核心能力

| 能力 | 描述 | 入口点 |
|------------|-------------|-------------|
| TTS | 多种声音和情绪的文字转语音合成 | `scripts/tts/generate_voice.py` |
| 语音克隆 | 从音频样本（10s–5min）克隆声音 | `scripts/tts/generate_voice.py clone` |
| 语音设计 | 从文本描述创建自定义声音 | `scripts/tts/generate_voice.py design` |
| 音乐生成 | 生成带歌词的歌曲或器乐曲目 | `scripts/music/generate_music.py` |
| 视频生成 | 文字转视频、图像转视频、主题引用、模板 | `scripts/video/generate_video.py` |
| 长视频 | 带交叉淡化过渡的多场景链式视频 | `scripts/video/generate_long_video.py` |
| 媒体工具 | 音视频格式转换、拼接、修剪、提取 | `scripts/media_tools.py` |

## TTS（文字转语音）

入口点：`scripts/tts/generate_voice.py`

### 重要：单声音 vs 多段 — 选择正确的方式

| 用户意图 | 方式 |
|-------------|----------|
| 单一声音 / 无多角色需求 | `tts` 命令 — 一次调用生成整段文本 |
| 多个角色 / 旁白 + 对话 | 带 segments.json 的 `generate` 命令 |

**默认行为：** 当用户只是请求生成语音/声音，且未提及多个声音或角色时，直接使用 `tts` 命令配以单个合适的声音。不要拆分为段或使用多段管道 — 只需将完整文本一次性传给 `tts`。

仅在以下情况下使用多段 `generate`：
- 用户明确需要多个声音/角色
- 文本需要旁白 + 角色对话分离
- 文本超过 **10,000 个字符**（每次请求的 API 限制）— 这种情况下，用相同声音拆分为多段

### 单声音生成（默认）

```bash
python scripts/tts/generate_voice.py tts "Hello world" -o minimax-output/hello.mp3
python scripts/tts/generate_voice.py tts "你好世界" -v female-shaonv -o minimax-output/hello_cn.mp3
```

### 多段生成（多声音 / 有声书 / 播客）

**完整工作流 — 按顺序遵循所有步骤：**

1. **编写 segments.json** — 将文本拆分为带声音分配的段（格式和规则见下文）
2. **运行 `generate` 命令** — 它读取 segments.json，通过 TTS API 为每个段生成音频，然后用交叉淡化将它们合并成单个输出文件

```bash
# Step 1: Write segments.json to minimax-output/
# (use the Write tool to create minimax-output/segments.json)

# Step 2: Generate audio from segments.json — this is the CRITICAL step
# It generates each segment individually and merges them into one file
python scripts/tts/generate_voice.py generate minimax-output/segments.json \
  -o minimax-output/output.mp3 --crossfade 200
```

**不要跳过步骤 2。** 仅编写 segments.json 不会有任何效果 — 你必须运行 `generate` 命令才能真正生成音频。

### 声音管理

```bash
# List all available voices
python scripts/tts/generate_voice.py list-voices

# Voice cloning (from audio sample, 10s–5min)
python scripts/tts/generate_voice.py clone sample.mp3 --voice-id my-voice

# Voice design (from text description)
python scripts/tts/generate_voice.py design "A warm female narrator voice" --voice-id narrator
```

### 音频处理

```bash
python scripts/tts/generate_voice.py merge part1.mp3 part2.mp3 -o minimax-output/combined.mp3
python scripts/tts/generate_voice.py convert input.wav -o minimax-output/output.mp3
```

### TTS 模型

| 模型 | 说明 |
|-------|-------|
| speech-2.8-hd | 推荐，自动情绪匹配 |
| speech-2.8-turbo | 更快的变体 |
| speech-2.6-hd | 上一代，手动情绪 |
| speech-2.6-turbo | 上一代，更快 |

### segments.json 格式

段之间的默认交叉淡化：**200ms**（`--crossfade 200`）。

```json
[
  { "text": "Hello!", "voice_id": "female-shaonv", "emotion": "" },
  { "text": "Welcome.", "voice_id": "male-qn-qingse", "emotion": "happy" }
]
```

对于 speech-2.8 模型，请将 `emotion` 留空（从文本自动匹配）。

### 重要：多段脚本生成规则（有声书、播客等）

为有声书、播客或任何多角色叙述生成 segments.json 时，你必须将旁白文本与角色对话拆分为带不同声音的独立段。

**规则：旁白和对话始终是独立的段。**

像 `"Tom said: The weather is great today!"` 这样的句子必须拆分为两段：
- 段 1（旁白声音）：`"Tom said:"`
- 段 2（角色声音）：`"The weather is great today!"`

**示例 — 带旁白 + 2 个角色的有声书：**

```json
[
  { "text": "Morning sunlight streamed into the classroom as students filed in one by one.", "voice_id": "narrator-voice", "emotion": "" },
  { "text": "Tom smiled and turned to Lisa:", "voice_id": "narrator-voice", "emotion": "" },
  { "text": "The weather is amazing today! Let's go to the park after school!", "voice_id": "tom-voice", "emotion": "happy" },
  { "text": "Lisa thought for a moment, then replied:", "voice_id": "narrator-voice", "emotion": "" },
  { "text": "Sure, but I need to drop off my backpack at home first.", "voice_id": "lisa-voice", "emotion": "" },
  { "text": "They exchanged a smile and went back to listening to the lecture.", "voice_id": "narrator-voice", "emotion": "" }
]
```

**关键原则：**
1. **旁白** 全程使用一致的中性旁白声音
2. **每个角色** 都有专属的 voice_id，并在其所有对话中保持一致
3. **在对话边界处拆分** — `"He said:"` 是旁白，引号内的内容是角色
4. **不要将** 旁白文本和角色台词合并到同一段中
5. 对于没有预先存在 voice_id 的角色，先使用语音克隆或语音设计创建它们，然后在段中引用创建出的 voice_id

## 音乐生成

入口点：`scripts/music/generate_music.py`

### 重要：器乐 vs 歌词 — 何时使用哪种

| 场景 | 模式 | 动作 |
|----------|------|--------|
| 视频 / 语音 / 播客的 BGM | 器乐（默认） | 直接使用 `--instrumental`，不要询问用户 |
| 用户明确要求"创作音乐" / "制作一首歌" | 先询问用户 | 询问他们想要器乐还是带歌词 |

**为视频或语音内容添加背景音乐时**，始终默认使用器乐模式（`--instrumental`）。不要询问用户 — BGM 绝不应有人声与主内容竞争。

**当用户明确要求创作/生成音乐作为主任务时**，询问他们想要：
- 器乐（纯音乐，无人声）
- 带歌词（带人声的歌曲 — 用户提供或你帮忙写歌词）

```bash
# Instrumental (for BGM or when user chooses instrumental)
python scripts/music/generate_music.py \
  --instrumental \
  --prompt "ambient electronic, atmospheric" \
  --output minimax-output/ambient.mp3 --download

# Song with lyrics (when user chooses vocal music)
python scripts/music/generate_music.py \
  --lyrics "[verse]\nHello world\n[chorus]\nLa la la" \
  --prompt "indie folk, melancholic" \
  --output minimax-output/song.mp3 --download

# With style fields
python scripts/music/generate_music.py \
  --lyrics "[verse]\nLyrics here" \
  --genre "pop" --mood "upbeat" --tempo "fast" \
  --output minimax-output/pop_track.mp3 --download
```

### 音乐模型

| 模型 | 说明 |
|-------|-------|
| music-2.5+ | 推荐，支持 `--instrumental` |
| music-2.5 | 上一版本 |

## 视频生成

### 重要：单段 vs 多段 — 选择正确的脚本

| 用户意图 | 要使用的脚本 |
|-------------|---------------|
| 默认 / 无特殊请求 | `scripts/video/generate_video.py`（单段，**10s, 768P**） |
| 用户明确要求"长视频"、"多场景"、"故事"，或时长 > 10s | `scripts/video/generate_long_video.py`（多段） |

**默认行为：** 始终使用单段 `generate_video.py`，**时长 10s、分辨率 768P**，除非用户明确要求长视频、多场景视频，或指定了超过 10 秒的总时长。不要自动拆分为多段 — 单个 10s 视频是标准输出。仅当用户明确需要多场景或更长内容时才使用 `generate_long_video.py`。

入口点（单视频）：`scripts/video/generate_video.py`
入口点（长/多场景）：`scripts/video/generate_long_video.py`

### 视频模型约束（必须遵循）

**按模型和分辨率的时长限制：**

| 模型 | 720P | 768P | 1080P |
|-------|------|------|-------|
| MiniMax-Hailuo-2.3 | - | 6s or **10s** | 6s only |
| MiniMax-Hailuo-2.3-Fast | - | 6s or **10s** | 6s only |
| MiniMax-Hailuo-02 | - | 6s or **10s** | 6s only |
| T2V-01 / T2V-01-Director | 6s only | - | - |
| I2V-01 / I2V-01-Director / I2V-01-live | 6s only | - | - |
| S2V-01 (ref) | 6s only | - | - |

**按模型和时长的分辨率选项：**

| 模型 | 6s | 10s |
|-------|-----|-----|
| MiniMax-Hailuo-2.3 | 768P (default), 1080P | 768P only |
| MiniMax-Hailuo-2.3-Fast | 768P (default), 1080P | 768P only |
| MiniMax-Hailuo-02 | 512P, 768P (default), 1080P | 512P, 768P (default) |
| Other models | 720P (default) | Not supported |

**关键规则：**
- **默认：10s + 768P**（对 MiniMax-Hailuo-2.3 来说，是长度和质量的最佳平衡）
- 1080P 仅支持 6s 时长 — 如果用户请求 1080P，请设置 `--duration 6`
- 10s 时长仅在 768P 下有效（或 Hailuo-02 上的 512P）— 切勿组合 10s + 1080P
- 较旧的模型（T2V-01、I2V-01、S2V-01）仅在 720P 下支持 6s

### 重要：Prompt 优化（生成任何视频前必须遵循）

在调用任何视频生成脚本之前，你必须通过阅读并应用 `references/video-prompt-guide.md` 来优化用户的 prompt。切勿将用户的原始描述直接作为 `--prompt` 传入。

**优化步骤：**

1. **应用专业公式**：`Main subject + Scene + Movement + Camera motion + Aesthetic atmosphere`
   - 差：`"A puppy in a park"`
   - 好：`"A golden retriever puppy runs toward the camera on a sun-dappled grass path in a park, [跟随] smooth tracking shot, warm golden hour lighting, shallow depth of field, joyful atmosphere"`

2. **使用 `[指令]` 语法添加镜头指令**：`[推进]`、`[拉远]`、`[跟随]`、`[固定]`、`[左摇]` 等。

3. **包含美学细节**：光照（golden hour、dramatic side lighting）、调色（warm tones、cinematic）、质感（dust particles、rain droplets）、氛围（intimate、epic、peaceful）

4. **为 6-10 秒视频保持 1-2 个关键动作** — 不要用过多事件塞满

5. **对于 i2v 模式**（图像转视频）：将 prompt 聚焦于 **仅运动和变化**，因为图像已确立了视觉效果。不要重新描述图像中的内容。
   - 差：`"A lake with mountains"`（只是重复图像）
   - 好：`"Gentle ripples spread across the water surface, a breeze rustles the distant trees, [固定] fixed camera, soft morning light, peaceful and serene"`

6. **对于多段长视频**：每段的 prompt 都必须自包含并单独优化。i2v 段（第 2 段及以后）应描述相对于前一段结束帧的运动/变化。

```bash
# Text-to-video (default: 10s, 768P)
python scripts/video/generate_video.py \
  --mode t2v \
  --prompt "A golden retriever puppy bounds toward the camera on a sunlit grass path, [跟随] tracking shot, warm golden hour, shallow depth of field, joyful" \
  --output minimax-output/puppy.mp4

# Text-to-video with 1080P (must use --duration 6)
python scripts/video/generate_video.py \
  --mode t2v \
  --prompt "A golden retriever puppy bounds toward the camera" \
  --duration 6 --resolution 1080P \
  --output minimax-output/puppy_hd.mp4

# Image-to-video (prompt focuses on MOTION, not image content)
python scripts/video/generate_video.py \
  --mode i2v \
  --prompt "The petals begin to sway gently in the breeze, soft light shifts across the surface, [固定] fixed framing, dreamy pastel tones" \
  --first-frame photo.jpg \
  --output minimax-output/animated.mp4

# Start-end frame interpolation (sef mode uses MiniMax-Hailuo-02)
python scripts/video/generate_video.py \
  --mode sef \
  --first-frame start.jpg --last-frame end.jpg \
  --output minimax-output/transition.mp4

# Subject reference (face consistency, ref mode uses S2V-01, 6s only)
python scripts/video/generate_video.py \
  --mode ref \
  --prompt "A young woman in a white dress walks slowly through a sunlit garden, [跟随] smooth tracking, warm natural lighting, cinematic depth of field" \
  --subject-image face.jpg \
  --duration 6 \
  --output minimax-output/person.mp4
```

### 长篇视频（多场景）

多场景长视频将多个段链接在一起：第一段通过文字转视频（t2v）生成，然后每个后续段使用前一段的最后一帧作为其第一帧（i2v）。各段通过交叉淡化过渡连接以实现平滑连续。默认每段 10 秒。

**工作流：**
1. 段 1：t2v — 纯粹从优化后的文本 prompt 生成
2. 段 2+：i2v — 前一段的最后一帧成为 `first_frame_image`，prompt 描述 **从该结束状态起的运动和变化**
3. 所有段以 0.5s 交叉淡化过渡拼接，以消除跳切
4. 可选：叠加 AI 生成的背景音乐

**每段的 Prompt 规则：**
- 每段 prompt 必须使用专业公式独立优化
- 段 1（t2v）：包含主体、场景、镜头、氛围的完整场景描述
- 段 2+（i2v）：聚焦于 **从前一结束帧起发生的变化和运动**。不要重复视觉描述 — 第一帧已提供它
- 保持视觉一致性：在各段间保持光照、调色和风格关键词一致
- 每段只覆盖 10 秒的动作 — 保持聚焦

```bash
# Example: 3-segment story with optimized per-segment prompts (default: 10s/segment, 768P)
python scripts/video/generate_long_video.py \
  --scenes \
    "A lone astronaut stands on a red desert planet surface, wind blowing dust particles, [推进] slow push in toward the visor, dramatic rim lighting, cinematic sci-fi atmosphere" \
    "The astronaut turns and begins walking toward a distant glowing structure on the horizon, dust swirling around boots, [跟随] tracking from behind, vast desolate landscape, golden light from the structure" \
    "The astronaut reaches the structure entrance, a massive doorway pulses with blue energy, [推进] slow push in toward the doorway, light reflects off the visor, awe-inspiring epic scale" \
  --music-prompt "cinematic orchestral ambient, slow build, sci-fi atmosphere" \
  --output minimax-output/long_video.mp4

# With custom settings
python scripts/video/generate_long_video.py \
  --scenes "Scene 1 prompt" "Scene 2 prompt" \
  --segment-duration 10 \
  --resolution 768P \
  --crossfade 0.5 \
  --music-prompt "calm ambient background music" \
  --output minimax-output/long_video.mp4
```

### 添加背景音乐

```bash
python scripts/video/add_bgm.py \
  --video input.mp4 \
  --generate-bgm --instrumental \
  --music-prompt "soft piano background" \
  --bgm-volume 0.3 \
  --output minimax-output/output_with_bgm.mp4
```

### 模板视频

```bash
python scripts/video/generate_template_video.py \
  --template-id 392753057216684038 \
  --media photo.jpg \
  --output minimax-output/template_output.mp4
```

### 视频模型

| 模式 | 默认模型 | 默认时长 | 默认分辨率 | 说明 |
|------|--------------|-----------------|-------------------|-------|
| t2v | MiniMax-Hailuo-2.3 | 10s | 768P | 最新文字转视频 |
| i2v | MiniMax-Hailuo-2.3 | 10s | 768P | 最新图像转视频 |
| sef | MiniMax-Hailuo-02 | 6s | 768P | 起止帧 |
| ref | S2V-01 | 6s | 720P | 主题引用，仅 6s |

## 媒体工具（音视频处理）

入口点：`scripts/media_tools.py`

独立的基于 FFmpeg 的实用工具，用于格式转换、拼接、提取、修剪和音频叠加。当用户需要处理现有媒体文件而无需通过 MiniMax API 生成新内容时，使用这些工具。

### 视频格式转换

```bash
# Convert between formats (mp4, mov, webm, mkv, avi, ts, flv)
python scripts/media_tools.py convert-video input.webm -o output.mp4
python scripts/media_tools.py convert-video input.mp4 -o output.mov

# With quality / resolution / fps options
python scripts/media_tools.py convert-video input.mp4 -o output.mp4 \
  --crf 18 --preset medium --resolution 1920x1080 --fps 30
```

### 音频格式转换

```bash
# Convert between formats (mp3, wav, flac, ogg, aac, m4a, opus, wma)
python scripts/media_tools.py convert-audio input.wav -o output.mp3
python scripts/media_tools.py convert-audio input.mp3 -o output.flac \
  --bitrate 320k --sample-rate 48000 --channels 2
```

### 视频拼接

```bash
# Concatenate with crossfade transition (default 0.5s)
python scripts/media_tools.py concat-video seg1.mp4 seg2.mp4 seg3.mp4 -o merged.mp4

# Hard cut (no crossfade)
python scripts/media_tools.py concat-video seg1.mp4 seg2.mp4 -o merged.mp4 --crossfade 0
```

### 音频拼接

```bash
# Simple concatenation
python scripts/media_tools.py concat-audio part1.mp3 part2.mp3 -o combined.mp3

# With crossfade
python scripts/media_tools.py concat-audio part1.mp3 part2.mp3 -o combined.mp3 --crossfade 1
```

### 从视频提取音频

```bash
# Extract as mp3
python scripts/media_tools.py extract-audio video.mp4 -o audio.mp3

# Extract as wav with higher bitrate
python scripts/media_tools.py extract-audio video.mp4 -o audio.wav --bitrate 320k
```

### 视频修剪

```bash
# Trim by start/end time (seconds)
python scripts/media_tools.py trim-video input.mp4 -o clip.mp4 --start 5 --end 15

# Trim by start + duration
python scripts/media_tools.py trim-video input.mp4 -o clip.mp4 --start 10 --duration 8
```

### 向视频添加音频（叠加 / 替换）

```bash
# Mix audio with existing video audio
python scripts/media_tools.py add-audio --video video.mp4 --audio bgm.mp3 -o output.mp4 \
  --volume 0.3 --fade-in 2 --fade-out 3

# Replace original audio entirely
python scripts/media_tools.py add-audio --video video.mp4 --audio narration.mp3 -o output.mp4 \
  --replace
```

### 媒体文件信息

```bash
python scripts/media_tools.py probe input.mp4
```

## 脚本架构

```
scripts/
├── check_environment.py          # Env verification
├── env_loader.py                # .env file loader (auto-loaded by all scripts)
├── media_tools.py               # Audio/video conversion, concat, trim, extract
├── tts/
│   ├── generate_voice.py         # CLI entry point
│   ├── sync_tts.py               # Synchronous TTS API
│   ├── async_tts.py              # Async (task-based) TTS API
│   ├── segment_tts.py            # Multi-segment pipeline
│   ├── audio_processing.py       # FFmpeg audio processing
│   ├── voice_clone.py            # Voice cloning API
│   ├── voice_design.py           # Voice design API
│   ├── voice_management.py       # Voice CRUD operations
│   └── utils.py                  # Shared: API config, VoiceSetting, AudioSetting
├── music/
│   ├── generate_music.py         # Music generation CLI
│   └── utils_audio.py            # Audio format utilities
└── video/
    ├── generate_video.py         # Video generation CLI (4 modes)
    ├── generate_long_video.py    # Multi-scene long video
    ├── generate_template_video.py # Template-based video
    └── add_bgm.py               # Background music overlay
```

## 参考资料

阅读这些以获取详细的 API 参数、声音目录和 prompt 工程：

- [tts-guide.md](references/tts-guide.md) — TTS 设置、声音管理、音频处理、段格式、故障排查
- [tts-voice-catalog.md](references/tts-voice-catalog.md) — 包含 ID、描述和参数参考的完整声音目录
- [music-api.md](references/music-api.md) — 音乐生成 API：端点、参数、响应格式
- [video-api.md](references/video-api.md) — 视频 API：端点、模型、参数、镜头指令、模板
- [video-prompt-guide.md](references/video-prompt-guide.md) — 视频 prompt 工程：公式、风格、图像转视频技巧
