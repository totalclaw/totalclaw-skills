---
name: google-gemini-media
description: 使用 Gemini API（Nano Banana 图像生成、Veo 视频、Gemini TTS 语音和音频理解）提供端到端多模式媒体工作流程和代码模板，以实现“生成 + 理解”。
description_en: >-
  Provides end-to-end multimodal media Workflow programs and code templates for "generate + understand" using Gemini API (Nano Banana image generation, Veo video, Gemini TTS speech and audio understanding).
description_ar: >-
  يوفر برامج وسائط متعددة الوسائط شاملة سير العمل وقوالب التعليمات البرمجية "لإنشاء + فهم" باستخدام Gemini API (إنشاء صور Nano Banana، وVeo video، وGemini TTS وفهم الكلام والصوت).
description_ms: >-
  Sediakan aliran kerja media multimodal hujung ke hujung dan templat kod menggunakan Gemini API (penjanaan imej Nano Banana, video Veo, pertuturan TTS Gemini dan pemahaman audio) untuk mencapai "jana + faham".
description_vi: "Cung cấp quy trình Quy trình và mẫu mã đa phương thức đầu-cuối bằng Gemini API (tạo hình ảnh Nano Banana, video Veo, giọng nói TTS Gemini và hiểu âm thanh) để đạt được “tạo + hiểu”."
license: MIT
---

# Gemini Multimodal Media (Image/Video/Speech) Skill

## 1. Goals and scope

This Skill consolidates six Gemini API capabilities into reusable workflows and implementation templates:

- Image generation (Nano Banana: text-to-image, image editing, multi-turn iteration)
- Image understanding (caption/VQA/classification/comparison, multi-image prompts; supports inline and Files API)
- Video generation (Veo 3.1: text-to-video, aspect ratio/resolution control, reference-image guidance, first/last frames, video extension, native audio)
- Video understanding (upload/inline/YouTube URL; summaries, Q&A, timestamped evidence)
- Speech generation (Gemini native TTS: single-speaker and multi-speaker; controllable style/accent/pace/tone)
- Audio understanding (upload/inline; description, transcription, time-range transcription, token counting)

> Convention: This Skill follows the official Google Gen AI SDK (Node.js/REST) as the main line; currently only Node.js/REST examples are provided. If your project already wraps other languages or frameworks, map this Skill's request structure, model selection, and I/O spec to your wrapper layer.

---

## 2. Quick routing (decide which capability to use)

1) **Do you need to produce images?**
- Need to generate images from scratch or edit based on an image -> use **Nano Banana image generation** (see Section 5)

2) **Do you need to understand images?**
- Need recognition, description, Q&A, comparison, or info extraction -> use **Image understanding** (see Section 6)

3) **Do you need to produce video?**
- Need to generate an 8-second video (optionally with native audio) -> use **Veo 3.1 video generation** (see Section 7)

4) **Do you need to understand video?**
- Need summaries/Q&A/segment extraction with timestamps -> use **Video understanding** (see Section 8)

5) **Do you need to read text aloud?**
- Need controllable narration, podcast/audiobook style, etc. -> use **Speech generation (TTS)** (see Section 9)

6) **Do you need to understand audio?**
- Need audio descriptions, transcription, time-range transcription, token counting -> use **Audio understanding** (see Section 10)

---

## 3. Unified engineering constraints and I/O spec (must read)

### 3.0 Prerequisites (dependencies and tools)

- Node.js 18+ (match your project version)
- Install SDK (example):
```bash
npm install @google/genai
```
- REST examples only need `curl`; if you need to parse image Base64, install `jq` (optional).

### 3.1 Authentication and environment variables

- Put your API key in `GEMINI_API_KEY`
- REST requests use `x-goog-api-key: $GEMINI_API_KEY`

### 3.2 Two file input modes: Inline vs Files API

**Inline (embedded bytes/Base64)**
- Pros: shorter call chain, good for small files.
- Key constraint: total request size (text prompt + system instructions + embedded bytes) typically has a ~20MB ceiling.

**Files API (upload then reference)**
- Pros: good for large files, reusing the same file, or multi-turn conversations.
- Typical flow:
  1. `files.upload(...)` (SDK) or `POST /upload/v1beta/files` (REST resumable)
  2. Use `file_data` / `file_uri` in `generateContent`

> Engineering suggestion: implement `ensure_file_uri()` so that when a file exceeds a threshold (for example 10-15MB warning) or is reused, you automatically route through the Files API.

### 3.3 Unified handling of binary media outputs

- **Images**: usually returned as `inline_data` (Base64) in response parts; in the SDK use `part.as_image()` or decode Base64 and save as PNG/JPG.
- **Speech (TTS)**: usually returns **PCM** bytes (Base64); save as `.pcm` or wrap into `.wav` (commonly 24kHz, 16-bit, mono).
- **Video (Veo)**: long-running async task; poll the operation; download the file (or use the returned URI).

---

## 4. Model selection matrix (choose by scenario)

> Important: model names, versions, limits, and quotas can change over time. Verify against official docs before use. Last updated: 2026-01-22.

### 4.1 Image generation (Nano Banana)
- **gemini-2.5-flash-image**: optimized for speed/throughput; good for frequent, low-latency generation/editing.
- **gemini-3-pro-image-preview**: stronger instruction following and high-fidelity text rendering; better for professional assets and complex edits.

### 4.2 General image/video/audio understanding
- Docs use `gemini-3-flash-preview` for image, video, and audio understanding (choose stronger models as needed for quality/cost).

### 4.3 Video generation (Veo)
- Example model: `veo-3.1-generate-preview` (generates 8-second video and can natively generate audio).

### 4.4 Speech generation (TTS)
- Example model: `gemini-2.5-flash-preview-tts` (native TTS, currently in preview).

---

## 5. Image generation (Nano Banana)

### 5.1 Text-to-Image

**SDK (Node.js) minimal template**
```js
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const response = await ai.models.generateContent({
  model: "gemini-2.5-flash-image",
  contents:
    "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
});

const parts = response.candidates?.[0]?.content?.parts ?? [];
for (const part of parts) {
  if (part.text) console.log(part.text);
  if (part.inlineData?.data) {
    fs.writeFileSync("out.png", Buffer.from(part.inlineData.data, "base64"));
  }
}
```

**REST (with imageConfig) minimal template**
```bash
curl -s -X POST   "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent"   -H "x-goog-api-key: $GEMINI_API_KEY"   -H "Content-Type: application/json"   -d '{
    "contents":[{"parts":[{"text":"Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"}]}],
    "generationConfig": {"imageConfig": {"aspectRatio":"16:9"}}
  }'
```

**REST image parsing (Base64 decode)**
```bash
curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contents":[{"parts":[{"text":"A minimal studio product shot of a nano banana"}]}]}' \
  | jq -r '.candidates[0].content.parts[] | select(.inline_data) | .inline_data.data' \
  | base64 --decode > out.png

# macOS can use: base64 -D > out.png
```

### 5.2 Text-and-Image-to-Image

Use case: given an image, **add/remove/modify elements**, change style, color grading, etc.

**SDK (Node.js) minimal template**
```js
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const prompt =
  "Add a nano banana on the table, keep lighting consistent, cinematic tone.";
const imageBase64 = fs.readFileSync("input.png").toString("base64");

const response = await ai.models.generateContent({
  model: "gemini-2.5-flash-image",
  contents: [
    { text: prompt },
    { inlineData: { mimeType: "image/png", data: imageBase64 } },
  ],
});

const parts = response.candidates?.[0]?.content?.parts ?? [];
for (const part of parts) {
  if (part.inlineData?.data) {
    fs.writeFileSync("edited.png", Buffer.from(part.inlineData.data, "base64"));
  }
}
```

### 5.3 Multi-turn image iteration (Multi-turn editing)

Best practice: use chat for continuous iteration (for example: generate first, then "only edit a specific region/element", then "make variants in the same style").  
To output mixed "text + image" results, set `response_modalities` to `["TEXT", "IMAGE"]`.

### 5.4 ImageConfig

You can set in `generationConfig.imageConfig` or the SDK config:
- `aspectRatio`: e.g. `16:9`, `1:1`.
- `imageSize`: e.g. `2K`, `4K` (higher resolution is usually slower/more expensive and model support can vary).

---

## 6. Image understanding (Image Understanding)

### 6.1 Two ways to provide input images

- **Inline image data**: suitable for small files (total request size < 20MB).
- **Files API upload**: better for large files or reuse across multiple requests.

### 6.2 Inline images (Node.js) minimal template
```js
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const imageBase64 = fs.readFileSync("image.jpg").toString("base64");

const response = await ai.models.generateContent({
  model: "gemini-3-flash-preview",
  contents: [
    { inlineData: { mimeType: "image/jpeg", data: imageBase64 } },
    { text: "Caption this image, and list any visible brands." },
  ],
});

console.log(response.text);
```

### 6.3 Upload and reference with Files API (Node.js) minimal template
```js
import { GoogleGenAI, createPartFromUri, createUserContent } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });
const uploaded = await ai.files.upload({ file: "image.jpg" });

const response = await ai.models.generateContent({
  model: "gemini-3-flash-preview",
  contents: createUserContent([
    createPartFromUri(uploaded.uri, uploaded.mimeType),
    "Caption this image.",
  ]),
});

console.log(response.text);
```

### 6.4 Multi-image prompts

Append multiple images as multiple `Part` entries in the same `contents`; you can mix uploaded references and inline bytes.

---

## 7. Video generation (Veo 3.1)

### 7.1 Core features (must know)
- Generates **8-second** high-fidelity video, optionally 720p / 1080p / 4k, and supports native audio generation (dialogue, ambience, SFX).
- Supports:
  - Aspect ratio (16:9 / 9:16)
  - Video extension (extend a generated video; typically limited to 720p)
  - First/last frame control (frame-specific)
  - Up to 3 reference images (image-based direction)

### 7.2 SDK (Node.js) minimal template: async polling + download
```js
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const prompt =
  "A cinematic shot of a cat astronaut walking on the moon. Include subtle wind ambience.";
let operation = await ai.models.generateVideos({
  model: "veo-3.1-generate-preview",
  prompt,
  config: { resolution: "1080p" },
});

while (!operation.done) {
  await new Promise((resolve) => setTimeout(resolve, 10_000));
  operation = await ai.operations.getVideosOperation({ operation });
}

const video = operation.response?.generatedVideos?.[0]?.video;
if (!video) throw new Error("No video returned");
await ai.files.download({ file: video, downloadPath: "out.mp4" });
```

### 7.3 REST minimal template: predictLongRunning + poll + download

Key point: Veo REST uses `:predictLongRunning` to return an operation name, then poll `GET /v1beta/{operation_name}`; once done, download from the video URI in the response.

### 7.4 Common controls (recommend a unified wrapper)

- `aspectRatio`: `"16:9"` or `"9:16"`
- `resolution`: `"720p" | "1080p" | "4k"` (higher resolutions are usually slower/more expensive)
- When writing prompts: put dialogue in quotes; explicitly call out SFX and ambience; use cinematography language (camera position, movement, composition, lens effects, mood).
- Negative constraints: if the API supports a negative prompt field, use it; otherwise list elements you do not want to see.

### 7.5 Important limits (engineering fallback needed)

- Latency can vary from seconds to minutes; implement timeouts and retries.
- Generated videos are only retained on the server for a limited time (download promptly).
- Outputs include a SynthID watermark.

**Polling fallback (with timeout/backoff) pseudocode**
```js
const deadline = Date.now() + 300_000; // 5 min
let sleepMs = 2000;
while (!operation.done && Date.now() < deadline) {
  await new Promise((resolve) => setTimeout(resolve, sleepMs));
  sleepMs = Math.min(Math.floor(sleepMs * 1.5), 15_000);
  operation = await ai.operations.getVideosOperation({ operation });
}
if (!operation.done) throw new Error("video generation timed out");
```

---

## 8. Video understanding (Video Understanding)

### 8.1 Video input options
- **Files API upload**: recommended when file > 100MB, video length > ~1 minute, or you need reuse.
- **Inline video data**: for smaller files.
- **Direct YouTube URL**: can analyze public videos.

### 8.2 Files API (Node.js) minimal template
```js
import { GoogleGenAI, createPartFromUri, createUserContent } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });
const uploaded = await ai.files.upload({ file: "sample.mp4" });

const response = await ai.models.generateContent({
  model: "gemini-3-flash-preview",
  contents: createUserContent([
    createPartFromUri(uploaded.uri, uploaded.mimeType),
    "Summarize this video. Provide timestamps for key events.",
  ]),
});

console.log(response.text);
```

### 8.3 Timestamp prompting strategy
- Ask for segmented bullets with "(mm:ss)" timestamps.
- Require "evidence with specific time ranges" and include downstream structured extraction (JSON) in the same prompt if needed.

---

## 9. Speech generation (Text-to-Speech, TTS)

### 9.1 Positioning
- Native TTS: for "precise reading + controllable style" (podcasts, audiobooks, ad voiceover, etc.).
- Distinguish from the Live API: Live API is more interactive and non-structured audio/multimodal conversation; TTS is focused on controlled narration.

### 9.2 Single-speaker TTS (Node.js) minimal template
```js
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const response = await ai.models.generateContent({
  model: "gemini-2.5-flash-preview-tts",
  contents: [{ parts: [{ text: "Say cheerfully: Have a wonderful day!" }] }],
  config: {
    responseModalities: ["AUDIO"],
    speechConfig: {
      voiceConfig: {
        prebuiltVoiceConfig: { voiceName: "Kore" },
      },
    },
  },
});

const data =
  response.candidates?.[0]?.content?.parts?.[0]?.inlineData?.data ?? "";
if (!data) throw new Error("No audio returned");
fs.writeFileSync("out.pcm", Buffer.from(data, "base64"));
```

### 9.3 Multi-speaker TTS (max 2 speakers)
Requirements:
- Use `multiSpeakerVoiceConfig`
- Each speaker name must match the dialogue labels in the prompt (e.g., Joe/Jane).

### 9.4 Voice options and language
- `voice_name` supports 30 prebuilt voices (for example Zephyr, Puck, Charon, Kore, etc.).
- The model can auto-detect input language and supports 24 languages (see docs for the list).

### 9.5 "Director notes" (strongly recommended for high-quality voice)
Provide controllable directions for style, pace, accent, etc., but avoid over-constraining.

---

## 10. Audio understanding (Audio Understanding)

### 10.1 Typical tasks
- Describe audio content (including non-speech like birds, alarms, etc.)
- Generate transcripts
- Transcribe specific time ranges
- Count tokens (for cost estimates/segmentation)

### 10.2 Files API (Node.js) minimal template
```js
import { GoogleGenAI, createPartFromUri, createUserContent } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });
const uploaded = await ai.files.upload({ file: "sample.mp3" });

const response = await ai.models.generateContent({
  model: "gemini-3-flash-preview",
  contents: createUserContent([
    "Describe this audio clip.",
    createPartFromUri(uploaded.uri, uploaded.mimeType),
  ]),
});

console.log(response.text);
```

### 10.3 Key limits and engineering tips
- Supports common formats: WAV/MP3/AIFF/AAC/OGG/FLAC.
- Audio tokenization: about 32 tokens/second (about 1920 tokens per minute; values may change).
- Total audio length per prompt is capped at 9.5 hours; multi-channel audio is downmixed; audio is resampled (see docs for exact parameters).
- If total request size exceeds 20MB, you must use the Files API.

---

## 11. End-to-end examples (composition)

### Example A: Image generation -> validation via understanding
1) Generate product images with Nano Banana (require negative space, consistent lighting).
2) Use image understanding for self-check: verify text clarity, brand spelling, and unsafe elements.
3) If not satisfied, feed the generated image into text+image editing and iterate.

### Example B: Video generation -> video understanding -> narration script
1) Generate an 8-second shot with Veo (include dialogue or SFX).
2) Download and save (respect retention window).
3) Upload video to video understanding to produce a storyboard + timestamps + narration copy (then feed to TTS).

### Example C: Audio understanding -> time-range transcription -> TTS redub
1) Upload meeting audio and transcribe full content.
2) Transcribe or summarize specific time ranges.
3) Use TTS to generate a "broadcast" version of the summary.

---

## 12. Compliance and risk (must follow)

- Ensure you have the necessary rights to upload images/video/audio; do not generate infringing, deceptive, harassing, or harmful content.
- Generated images and videos include SynthID watermarking; videos may also have regional/person-based generation constraints.
- Production systems must implement timeouts, retries, failure fallbacks, and human review/post-processing for generated content.

---

## 13. Quick reference (Checklist)

- [ ] Pick the right model: image generation (Flash Image / Pro Image Preview), video generation (Veo 3.1), TTS (Gemini 2.5 TTS), understanding (Gemini Flash/Pro).
- [ ] Pick the right input mode: inline for small files; Files API for large/reuse.
- [ ] Parse binary outputs correctly: image/audio via inline_data decode; video via operation polling + download.
- [ ] For video generation: set aspectRatio / resolution, and download promptly (avoid expiration).
- [ ] For TTS: set response_modalities=["AUDIO"]; max 2 speakers; speaker names must match prompt.
- [ ] For audio understanding: countTokens when needed; segment long audio or use Files API.

---

## 中文说明

# Gemini 多模态媒体（图像/视频/语音）技能

## 1. 目标与范围

本技能将六项 Gemini API 能力整合为可复用的工作流程和实现模板：

- 图像生成（Nano Banana：文生图、图像编辑、多轮迭代）
- 图像理解（图说/VQA/分类/比较，多图提示；支持内联和 Files API）
- 视频生成（Veo 3.1：文生视频、宽高比/分辨率控制、参考图引导、首/尾帧、视频扩展、原生音频）
- 视频理解（上传/内联/YouTube URL；摘要、问答、带时间戳的证据）
- 语音生成（Gemini 原生 TTS：单说话人和多说话人；可控的风格/口音/语速/语气）
- 音频理解（上传/内联；描述、转录、时间范围转录、token 计数）

> 约定：本技能以官方 Google Gen AI SDK（Node.js/REST）为主线；目前仅提供 Node.js/REST 示例。如果你的项目已封装其他语言或框架，请将本技能的请求结构、模型选择和 I/O 规范映射到你的封装层。

---

## 2. 快速路由（决定使用哪项能力）

1) **你需要生成图像吗？**
- 需要从零生成图像或基于图像进行编辑 -> 使用 **Nano Banana 图像生成**（见第 5 节）

2) **你需要理解图像吗？**
- 需要识别、描述、问答、比较或信息提取 -> 使用 **图像理解**（见第 6 节）

3) **你需要生成视频吗？**
- 需要生成 8 秒视频（可选带原生音频）-> 使用 **Veo 3.1 视频生成**（见第 7 节）

4) **你需要理解视频吗？**
- 需要带时间戳的摘要/问答/片段提取 -> 使用 **视频理解**（见第 8 节）

5) **你需要朗读文本吗？**
- 需要可控的旁白、播客/有声书风格等 -> 使用 **语音生成（TTS）**（见第 9 节）

6) **你需要理解音频吗？**
- 需要音频描述、转录、时间范围转录、token 计数 -> 使用 **音频理解**（见第 10 节）

---

## 3. 统一工程约束与 I/O 规范（必读）

### 3.0 前置条件（依赖与工具）

- Node.js 18+（与你的项目版本一致）
- 安装 SDK（示例）：
```bash
npm install @google/genai
```
- REST 示例只需 `curl`；如需解析图像 Base64，请安装 `jq`（可选）。

### 3.1 身份验证与环境变量

- 将你的 API 密钥放入 `GEMINI_API_KEY`
- REST 请求使用 `x-goog-api-key: $GEMINI_API_KEY`

### 3.2 两种文件输入模式：Inline 与 Files API

**Inline（内嵌字节/Base64）**
- 优点：调用链更短，适合小文件。
- 关键约束：请求总大小（文本提示 + 系统指令 + 内嵌字节）通常有约 20MB 的上限。

**Files API（先上传再引用）**
- 优点：适合大文件、复用同一文件或多轮对话。
- 典型流程：
  1. `files.upload(...)`（SDK）或 `POST /upload/v1beta/files`（REST 可续传）
  2. 在 `generateContent` 中使用 `file_data` / `file_uri`

> 工程建议：实现 `ensure_file_uri()`，使得当文件超过阈值（例如 10-15MB 警告）或被复用时，自动通过 Files API 路由。

### 3.3 二进制媒体输出的统一处理

- **图像**：通常在响应 parts 中以 `inline_data`（Base64）返回；在 SDK 中使用 `part.as_image()` 或解码 Base64 并保存为 PNG/JPG。
- **语音（TTS）**：通常返回 **PCM** 字节（Base64）；保存为 `.pcm` 或封装为 `.wav`（通常为 24kHz、16 位、单声道）。
- **视频（Veo）**：长时间运行的异步任务；轮询 operation；下载文件（或使用返回的 URI）。

---

## 4. 模型选择矩阵（按场景选择）

> 重要：模型名称、版本、限制和配额可能随时间变化。使用前请对照官方文档核实。最后更新：2026-01-22。

### 4.1 图像生成（Nano Banana）
- **gemini-2.5-flash-image**：针对速度/吞吐量优化；适合频繁、低延迟的生成/编辑。
- **gemini-3-pro-image-preview**：更强的指令遵循和高保真文本渲染；更适合专业素材和复杂编辑。

### 4.2 通用图像/视频/音频理解
- 文档对图像、视频和音频理解使用 `gemini-3-flash-preview`（按质量/成本需要选择更强的模型）。

### 4.3 视频生成（Veo）
- 示例模型：`veo-3.1-generate-preview`（生成 8 秒视频并可原生生成音频）。

### 4.4 语音生成（TTS）
- 示例模型：`gemini-2.5-flash-preview-tts`（原生 TTS，目前处于预览阶段）。

---

## 5. 图像生成（Nano Banana）

### 5.1 文生图

**SDK（Node.js）最小模板**
```js
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const response = await ai.models.generateContent({
  model: "gemini-2.5-flash-image",
  contents:
    "Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme",
});

const parts = response.candidates?.[0]?.content?.parts ?? [];
for (const part of parts) {
  if (part.text) console.log(part.text);
  if (part.inlineData?.data) {
    fs.writeFileSync("out.png", Buffer.from(part.inlineData.data, "base64"));
  }
}
```

**REST（带 imageConfig）最小模板**
```bash
curl -s -X POST   "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent"   -H "x-goog-api-key: $GEMINI_API_KEY"   -H "Content-Type: application/json"   -d '{
    "contents":[{"parts":[{"text":"Create a picture of a nano banana dish in a fancy restaurant with a Gemini theme"}]}],
    "generationConfig": {"imageConfig": {"aspectRatio":"16:9"}}
  }'
```

**REST 图像解析（Base64 解码）**
```bash
curl -s -X POST "https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-flash-image:generateContent" \
  -H "x-goog-api-key: $GEMINI_API_KEY" \
  -H "Content-Type: application/json" \
  -d '{"contents":[{"parts":[{"text":"A minimal studio product shot of a nano banana"}]}]}' \
  | jq -r '.candidates[0].content.parts[] | select(.inline_data) | .inline_data.data' \
  | base64 --decode > out.png

# macOS can use: base64 -D > out.png
```

### 5.2 图文生图

使用场景：给定一张图像，**添加/移除/修改元素**、更改风格、调色等。

**SDK（Node.js）最小模板**
```js
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const prompt =
  "Add a nano banana on the table, keep lighting consistent, cinematic tone.";
const imageBase64 = fs.readFileSync("input.png").toString("base64");

const response = await ai.models.generateContent({
  model: "gemini-2.5-flash-image",
  contents: [
    { text: prompt },
    { inlineData: { mimeType: "image/png", data: imageBase64 } },
  ],
});

const parts = response.candidates?.[0]?.content?.parts ?? [];
for (const part of parts) {
  if (part.inlineData?.data) {
    fs.writeFileSync("edited.png", Buffer.from(part.inlineData.data, "base64"));
  }
}
```

### 5.3 多轮图像迭代（多轮编辑）

最佳实践：使用 chat 进行持续迭代（例如：先生成，然后"仅编辑特定区域/元素"，再"以同样风格制作变体"）。
要输出"文本 + 图像"混合结果，将 `response_modalities` 设置为 `["TEXT", "IMAGE"]`。

### 5.4 ImageConfig

你可以在 `generationConfig.imageConfig` 或 SDK config 中设置：
- `aspectRatio`：例如 `16:9`、`1:1`。
- `imageSize`：例如 `2K`、`4K`（更高分辨率通常更慢/更贵，且模型支持情况可能不同）。

---

## 6. 图像理解（Image Understanding）

### 6.1 提供输入图像的两种方式

- **内联图像数据**：适合小文件（请求总大小 < 20MB）。
- **Files API 上传**：更适合大文件或在多个请求间复用。

### 6.2 内联图像（Node.js）最小模板
```js
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const imageBase64 = fs.readFileSync("image.jpg").toString("base64");

const response = await ai.models.generateContent({
  model: "gemini-3-flash-preview",
  contents: [
    { inlineData: { mimeType: "image/jpeg", data: imageBase64 } },
    { text: "Caption this image, and list any visible brands." },
  ],
});

console.log(response.text);
```

### 6.3 使用 Files API 上传并引用（Node.js）最小模板
```js
import { GoogleGenAI, createPartFromUri, createUserContent } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });
const uploaded = await ai.files.upload({ file: "image.jpg" });

const response = await ai.models.generateContent({
  model: "gemini-3-flash-preview",
  contents: createUserContent([
    createPartFromUri(uploaded.uri, uploaded.mimeType),
    "Caption this image.",
  ]),
});

console.log(response.text);
```

### 6.4 多图提示

在同一个 `contents` 中追加多张图像作为多个 `Part` 条目；你可以混合使用上传引用和内联字节。

---

## 7. 视频生成（Veo 3.1）

### 7.1 核心功能（必知）
- 生成 **8 秒** 高保真视频，可选 720p / 1080p / 4k，并支持原生音频生成（对话、环境音、音效）。
- 支持：
  - 宽高比（16:9 / 9:16）
  - 视频扩展（扩展已生成的视频；通常限制为 720p）
  - 首/尾帧控制（帧特定）
  - 最多 3 张参考图（基于图像的引导）

### 7.2 SDK（Node.js）最小模板：异步轮询 + 下载
```js
import { GoogleGenAI } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const prompt =
  "A cinematic shot of a cat astronaut walking on the moon. Include subtle wind ambience.";
let operation = await ai.models.generateVideos({
  model: "veo-3.1-generate-preview",
  prompt,
  config: { resolution: "1080p" },
});

while (!operation.done) {
  await new Promise((resolve) => setTimeout(resolve, 10_000));
  operation = await ai.operations.getVideosOperation({ operation });
}

const video = operation.response?.generatedVideos?.[0]?.video;
if (!video) throw new Error("No video returned");
await ai.files.download({ file: video, downloadPath: "out.mp4" });
```

### 7.3 REST 最小模板：predictLongRunning + 轮询 + 下载

要点：Veo REST 使用 `:predictLongRunning` 返回一个 operation 名称，然后轮询 `GET /v1beta/{operation_name}`；完成后，从响应中的视频 URI 下载。

### 7.4 常用控制项（建议统一封装）

- `aspectRatio`：`"16:9"` 或 `"9:16"`
- `resolution`：`"720p" | "1080p" | "4k"`（更高分辨率通常更慢/更贵）
- 编写提示时：将对话放在引号中；明确指出音效和环境音；使用电影摄影语言（机位、运动、构图、镜头效果、氛围）。
- 负面约束：如果 API 支持负面提示字段，请使用它；否则列出你不希望看到的元素。

### 7.5 重要限制（需要工程上的兜底）

- 延迟可能从几秒到几分钟不等；实现超时和重试。
- 生成的视频在服务器上仅保留有限时间（请及时下载）。
- 输出包含 SynthID 水印。

**轮询兜底（带超时/退避）伪代码**
```js
const deadline = Date.now() + 300_000; // 5 min
let sleepMs = 2000;
while (!operation.done && Date.now() < deadline) {
  await new Promise((resolve) => setTimeout(resolve, sleepMs));
  sleepMs = Math.min(Math.floor(sleepMs * 1.5), 15_000);
  operation = await ai.operations.getVideosOperation({ operation });
}
if (!operation.done) throw new Error("video generation timed out");
```

---

## 8. 视频理解（Video Understanding）

### 8.1 视频输入选项
- **Files API 上传**：当文件 > 100MB、视频长度 > 约 1 分钟，或需要复用时推荐使用。
- **内联视频数据**：适合较小文件。
- **直接 YouTube URL**：可分析公开视频。

### 8.2 Files API（Node.js）最小模板
```js
import { GoogleGenAI, createPartFromUri, createUserContent } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });
const uploaded = await ai.files.upload({ file: "sample.mp4" });

const response = await ai.models.generateContent({
  model: "gemini-3-flash-preview",
  contents: createUserContent([
    createPartFromUri(uploaded.uri, uploaded.mimeType),
    "Summarize this video. Provide timestamps for key events.",
  ]),
});

console.log(response.text);
```

### 8.3 时间戳提示策略
- 要求带 "(mm:ss)" 时间戳的分段要点。
- 要求"带具体时间范围的证据"，并在同一提示中包含下游结构化提取（JSON，如需要）。

---

## 9. 语音生成（文本转语音，TTS）

### 9.1 定位
- 原生 TTS：用于"精确朗读 + 可控风格"（播客、有声书、广告配音等）。
- 与 Live API 区分：Live API 更偏向交互式和非结构化的音频/多模态对话；TTS 专注于受控旁白。

### 9.2 单说话人 TTS（Node.js）最小模板
```js
import { GoogleGenAI } from "@google/genai";
import * as fs from "node:fs";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });

const response = await ai.models.generateContent({
  model: "gemini-2.5-flash-preview-tts",
  contents: [{ parts: [{ text: "Say cheerfully: Have a wonderful day!" }] }],
  config: {
    responseModalities: ["AUDIO"],
    speechConfig: {
      voiceConfig: {
        prebuiltVoiceConfig: { voiceName: "Kore" },
      },
    },
  },
});

const data =
  response.candidates?.[0]?.content?.parts?.[0]?.inlineData?.data ?? "";
if (!data) throw new Error("No audio returned");
fs.writeFileSync("out.pcm", Buffer.from(data, "base64"));
```

### 9.3 多说话人 TTS（最多 2 个说话人）
要求：
- 使用 `multiSpeakerVoiceConfig`
- 每个说话人名称必须与提示中的对话标签匹配（例如 Joe/Jane）。

### 9.4 语音选项与语言
- `voice_name` 支持 30 种预置语音（例如 Zephyr、Puck、Charon、Kore 等）。
- 模型可自动检测输入语言，并支持 24 种语言（参见文档中的列表）。

### 9.5 "导演备注"（强烈建议用于高质量语音）
为风格、语速、口音等提供可控的指示，但避免过度约束。

---

## 10. 音频理解（Audio Understanding）

### 10.1 典型任务
- 描述音频内容（包括非语音，如鸟鸣、警报等）
- 生成转录文本
- 转录特定时间范围
- 计数 token（用于成本估算/分段）

### 10.2 Files API（Node.js）最小模板
```js
import { GoogleGenAI, createPartFromUri, createUserContent } from "@google/genai";

const ai = new GoogleGenAI({ apiKey: process.env.GEMINI_API_KEY });
const uploaded = await ai.files.upload({ file: "sample.mp3" });

const response = await ai.models.generateContent({
  model: "gemini-3-flash-preview",
  contents: createUserContent([
    "Describe this audio clip.",
    createPartFromUri(uploaded.uri, uploaded.mimeType),
  ]),
});

console.log(response.text);
```

### 10.3 关键限制与工程提示
- 支持常见格式：WAV/MP3/AIFF/AAC/OGG/FLAC。
- 音频 token 化：约 32 tokens/秒（约每分钟 1920 tokens；数值可能变化）。
- 每个提示的音频总长度上限为 9.5 小时；多声道音频会被下混；音频会被重采样（确切参数参见文档）。
- 如果请求总大小超过 20MB，必须使用 Files API。

---

## 11. 端到端示例（组合）

### 示例 A：图像生成 -> 通过理解进行验证
1) 用 Nano Banana 生成产品图（要求留白、一致的光照）。
2) 使用图像理解进行自检：验证文本清晰度、品牌拼写和不安全元素。
3) 如不满意，将生成的图像送入图文编辑并迭代。

### 示例 B：视频生成 -> 视频理解 -> 旁白脚本
1) 用 Veo 生成 8 秒镜头（包含对话或音效）。
2) 下载并保存（遵守保留窗口）。
3) 将视频上传至视频理解，生成分镜 + 时间戳 + 旁白文案（然后送入 TTS）。

### 示例 C：音频理解 -> 时间范围转录 -> TTS 重新配音
1) 上传会议音频并转录全部内容。
2) 转录或总结特定时间范围。
3) 使用 TTS 生成摘要的"广播"版本。

---

## 12. 合规与风险（必须遵守）

- 确保你拥有上传图像/视频/音频的必要权利；不要生成侵权、欺骗、骚扰或有害的内容。
- 生成的图像和视频包含 SynthID 水印；视频还可能有基于地区/人物的生成约束。
- 生产系统必须为生成内容实现超时、重试、失败兜底以及人工审核/后处理。

---

## 13. 快速参考（检查清单）

- [ ] 选择正确的模型：图像生成（Flash Image / Pro Image Preview）、视频生成（Veo 3.1）、TTS（Gemini 2.5 TTS）、理解（Gemini Flash/Pro）。
- [ ] 选择正确的输入模式：小文件用内联；大文件/复用用 Files API。
- [ ] 正确解析二进制输出：图像/音频通过 inline_data 解码；视频通过 operation 轮询 + 下载。
- [ ] 视频生成：设置 aspectRatio / resolution，并及时下载（避免过期）。
- [ ] TTS：设置 response_modalities=["AUDIO"]；最多 2 个说话人；说话人名称必须与提示匹配。
- [ ] 音频理解：需要时使用 countTokens；分段处理长音频或使用 Files API。
