---
name: remotion-excalidraw-tts
description: |
  使用文本转语音（例如 macOS）从 Excalidraw (.excalidraw) 图表生成带旁白的 Remotion 视频并渲染为 MP4。在通过 Excalidraw 图表上的平移/缩放 + 焦点突出显示创建讲解视频时使用，并具有自动配音生成和 Remotion CLI 渲染功能。
description_en: "Generate narrated Remotion videos from Excalidraw (.excalidraw) diagrams and render to MP4 using text-to-speech (e.g., macOS). Use when creating explainer videos via pan/zoom + focus highlighting on Excalidraw diagrams, with automatic voiceover generation and Remotion CLI rendering."
description_ar: "أنشئ فيديو Remotion مع تعليق صوتي من مخططات Excalidraw (.excalidraw) باستخدام تحويل النص إلى كلام (مثل macOS) وعرضه كـ MP4. استخدمه عند إنشاء فيديوهات شرح عبر التكبير/التصغير على مخططات Excalidraw + إبراز التركيز، مع إنشاء تعليق صوتي تلقائي وقدرات عرض Remotion CLI."
description_ms: "Hasilkan video Remotion bernarasi daripada rajah Excalidraw (.excalidraw) menggunakan teks-ke-ucapan (contohnya macOS) dan render sebagai MP4. Gunakan semasa mencipta video penjelasan melalui pan/zoom + sorotan fokus pada rajah Excalidraw, dengan penjanaan suara latar automatik dan keupayaan render CLI Remotion."
description_vi: "Tạo video Remotion có thuyết minh từ sơ đồ Excalidraw (.excalidraw) bằng chuyển văn bản thành giọng nói (ví dụ: macOS) và kết xuất thành MP4. Sử dụng khi tạo video giải thích thông qua di chuyển/thu phóng + làm nổi bật tiêu điểm trên sơ đồ Excalidraw, với tính năng tạo giọng thuyết minh tự động và kết xuất CLI Remotion."

---

# Remotion + Excalidraw + TTS (Local)

Use this skill to turn an **Excalidraw diagram** + a **voiceover script** into a rendered **MP4** using:

- Remotion (render)
- Excalidraw (render the .excalidraw JSON directly)
- TTS via **macOS `say`** (offline)

## Quick start (one command)

Run:

```bash
python3 skills/remotion-excalidraw-tts/scripts/make_video.py \
  --diagram /absolute/path/to/diagram.excalidraw \
  --voiceover-text /absolute/path/to/voiceover.txt \
  --out /absolute/path/to/out.mp4
```

Optional: drive camera/focus/subtitles via storyboard JSON:

```bash
python3 skills/remotion-excalidraw-tts/scripts/make_video.py \
  --diagram /absolute/path/to/diagram.excalidraw \
  --voiceover-text /absolute/path/to/voiceover.txt \
  --storyboard-json /absolute/path/to/storyboard.json \
  --out /absolute/path/to/out.mp4
```

What it does:
1) copies the Remotion template project from `assets/template/remotion-project/` into a temp workdir
2) writes `public/diagram.excalidraw`
3) generates `public/voiceover.mp3` via `say` + `ffmpeg`
4) sets composition duration to match the voiceover length
5) renders MP4 with `npx remotion render`

## Inputs

- `--diagram`: `.excalidraw` JSON file (from Excalidraw export)
- `--voiceover-text`: plain text file (Chinese supported)

Optional:
- `--voiceover-mp3`: if you already have audio, skip TTS
- `--tts-backend`: `say` (default) | `openai` | `elevenlabs`
- `--fps`: default `30`

TTS backends:
- **macOS say**: `--tts-backend say --voice Tingting --rate 220`
- **OpenAI**: `--tts-backend openai --openai-model gpt-4o-mini-tts --openai-voice alloy` (requires `OPENAI_API_KEY`)
- **ElevenLabs**: `--tts-backend elevenlabs --elevenlabs-voice-id <voiceId> --elevenlabs-model eleven_multilingual_v2` (requires `ELEVENLABS_API_KEY`)

## Customizing scenes (pan/zoom/highlights)

### Option A: edit TypeScript storyboard

Template code lives in:
- `assets/template/remotion-project/src/video/storyboard/storyboard.ts`

Edit scenes:
- `cameraFrom/cameraTo` (x/y/scale)
- `focus` rectangle (x/y/width/height + label)
- `subtitle`

### Option B (recommended): provide `storyboard.json`

Pass `--storyboard-json /abs/path/storyboard.json`.

Schema reference:
- `references/storyboard.schema.json`

Minimal example:

```json
{
  "scenes": [
    {
      "name": "intro",
      "durationSec": 10,
      "subtitle": "很多智能体隔天就失忆。",
      "cameraFrom": {"x": 0, "y": 0, "scale": 1},
      "cameraTo": {"x": 0, "y": 0, "scale": 1},
      "focus": {"x": 140, "y": 120, "width": 1640, "height": 340, "label": "问题"}
    }
  ]
}
```

## Requirements

- macOS (for `say`)
- `ffmpeg` + `ffprobe`
- Node.js + npm (the script will run `npm i` in the temp project)
