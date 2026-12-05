---
name: audio-cog
description: 由 CellCog 提供支持的 AI 音频生成和文本转语音。三个语音提供程序（OpenAI、ElevenLabs、MiniMax），语音克隆、头像语音、音效生成、音乐创作长达 10 分钟。使用 AI 进行专业配音、旁白和音频制作。
description_en: "AI audio generation and text-to-speech powered by CellCog. Three voice providers (OpenAI, ElevenLabs, MiniMax), voice cloning, avatar voice, sound effects generation, music creation up to 10 minutes. Use AI for professional voiceover, narration, and audio production."
description_ar: "توليد الصوت بالذكاء الاصطناعي وتحويل النص إلى كلام مدعوم من CellCog. ثلاثة موفري صوت (OpenAI، ElevenLabs، MiniMax)، استنساخ الصوت، صوت الصورة الرمزية، توليد المؤثرات الصوتية، إنشاء الموسيقى حتى 10 دقائق. استخدم الذكاء الاصطناعي للتعليق الصوتي والسرد والإنتاج الصوتي الاحترافي."
description_ms: "Penjanaan audio AI dan teks ke pertuturan yang dikuasakan oleh CellCog. Tiga penyedia suara (OpenAI, ElevenLabs, MiniMax), pengklonan suara, suara avatar, penjanaan kesan bunyi, penciptaan muzik sehingga 10 minit. Gunakan AI untuk alih suara profesional, naratif dan penghasilan audio."
description_vi: "Tạo âm thanh AI và chuyển văn bản thành giọng nói được cung cấp bởi CellCog. Ba nhà cung cấp giọng nói (OpenAI, ElevenLabs, MiniMax), nhân bản giọng nói, giọng nói avatar, tạo hiệu ứng âm thanh, sáng tác nhạc dài tới 10 phút. Lồng tiếng chuyên nghiệp, thuyết minh và sản xuất âm thanh bằng AI."
metadata:
  openclaw:
    emoji: "🎵"
    os: [darwin, linux, windows]
author: CellCog
homepage: https://cellcog.ai
dependencies: [cellcog]
---

# Audio Cog - AI Audio Generation Powered by CellCog

Create professional audio with AI — voiceovers, music, sound effects, and personalized avatar voices.

CellCog provides **three voice providers**, each with different strengths. Choose based on your needs:

| Scenario | Provider | Why |
|----------|----------|-----|
| Standard narration/voiceover | OpenAI | Best voice style control, consistent quality |
| Emotional/dramatic delivery | ElevenLabs | Richest emotional range, supports emotion tags |
| Cloned voice (avatar) | MiniMax | Only provider with voice cloning support |
| Character voice with specific accent | ElevenLabs | 100+ diverse pre-made voices |
| Fine pitch/speed/volume control | MiniMax | Granular voice settings |

---

## Prerequisites

This skill requires the `cellcog` skill for SDK setup and API calls.

```bash
clawhub install cellcog
```

**Read the cellcog skill first** for SDK setup. This skill shows you what's possible.

---

## Voice Providers

### OpenAI (Default)

Best for standard narration, voiceovers, and single-speaker content with precise delivery control.

**Key strength**: Natural-language style instructions — describe the accent, tone, pacing, and emotion you want.

**8 built-in voices:**

| Voice | Gender | Characteristics |
|-------|--------|----------------|
| **cedar** | Male | Warm, resonant, authoritative, trustworthy |
| **marin** | Female | Bright, articulate, emotionally agile, professional |
| **ballad** | Male | Smooth, melodic, musical quality |
| **coral** | Female | Vibrant, lively, dynamic, spirited |
| **echo** | Male | Calm, measured, thoughtful, deliberate |
| **sage** | Female | Wise, contemplative, reflective |
| **shimmer** | Female | Soft, gentle, soothing, approachable |
| **verse** | Male | Poetic, rhythmic, artistic, expressive |

Best quality: **cedar** (male), **marin** (female).

**Style customization examples:**
- "Warm conversational tone, medium pace, slight enthusiasm when mentioning features. American accent."
- "Deep, hushed, enigmatic, with a slow deliberate cadence — true crime narrator style."
- "Heavy French accent, sophisticated yet friendly, moderate pacing with deliberate pauses."

---

### ElevenLabs

Best for emotional delivery, dramatic content, character voices, and audiobook narration.

**Key strength**: Emotion tags embedded directly in text — `[laughs]`, `[sighs]`, `[whispers]`, `[excited]`, `[sarcastic]`. Plus 100+ diverse pre-made voices.

**Emotion tags (use sparingly — 1-2 per paragraph):**

| Tag | Effect |
|-----|--------|
| `[laughs]` | Natural laughter |
| `[chuckles]` | Soft/brief laughter |
| `[sighs]` | Sighing |
| `[gasps]` | Surprise/shock |
| `[whispers]` | Whispering delivery |
| `[pause]` | Natural pause/beat |
| `[sad]`, `[happy]`, `[excited]`, `[angry]`, `[sarcastic]` | Emotional delivery |

**Example prompt:**
> "Generate speech using ElevenLabs with a warm British male voice:
> 'And then, just when everyone thought it was over... [pause] [whispers] it wasn't.'"

---

### MiniMax

Best for cloned voices (avatars) and fine-grained voice control.

**Key strength**: MiniMax Speech 2.8 HD — studio-grade audio quality. Supports avatar cloned voice IDs for personalized content, plus 17+ standard pre-made voices with granular speed, pitch, and volume control.

**Standard voices include:** `Deep_Voice_Man`, `Calm_Woman`, `Casual_Guy`, `Lively_Girl`, `Wise_Woman`, `Friendly_Person`, `Young_Knight`, `Elegant_Man`, and more.

**Voice settings:** emotion (happy/sad/angry/neutral/etc.), speed (0.5–2.0), volume (0–10), pitch (-12 to 12).

---

## Avatar / Cloned Voice

Users can create avatars on CellCog with their own cloned voice. When an avatar has a cloned voice, CellCog uses the MiniMax provider to generate speech that sounds like that person.

**How it works:**
- The user creates an avatar on cellcog.ai and uploads voice samples
- CellCog clones their voice using MiniMax Speech 2.8 HD
- Any audio request referencing that avatar uses their cloned voice

**Example prompt:**
> "Generate a voiceover using my avatar Luna's voice: 'Welcome to our quarterly update. I'm excited to share some incredible results with you today.'"

This is powerful for creating consistent, personalized content — marketing videos, podcast intros, course narration — all in the user's own voice.

---

## Sound Effects (SFX)

CellCog generates standalone sound effects from text descriptions. Royalty-free, 0.1 to 30 seconds.

**Example prompts:**
- "Generate a sound effect of heavy rain hitting a metal roof with occasional thunder, 10 seconds"
- "Create a crispy footsteps-on-fresh-snow sound effect, 5 seconds"
- "Generate an echoing door slam in a large empty warehouse"

**Tips for better SFX:**
- Be specific about textures and environment
- Specify duration when exact length matters
- For ambient audio longer than 30 seconds, generate a short loopable segment and extend with ffmpeg

---

## Music Generation

Create original music from text descriptions. 3 seconds to 10 minutes. Royalty-free.

**Capabilities:**
- Any genre or genre fusion
- Instrumental and vocal tracks (specify if you want vocals)
- Complex arrangements, mood transitions, and energy dynamics
- Describe what you want — the model handles music theory

**Example prompts:**
- "Create 2 minutes of calm lo-fi hip-hop background music with soft piano and mellow beats, 75 BPM"
- "Generate a 15-second upbeat tech podcast intro jingle"
- "Create 90 seconds of cinematic orchestral music — start soft and inspiring, build to a confident crescendo"
- "Generate a 3-minute pop song about summer adventures with female vocals"

For precise section-by-section control (exact timing per section), describe your composition plan in detail — CellCog handles the structure.

**All generated music is royalty-free** — use commercially without attribution or licensing fees.

---

## Multi-Language Support

All three voice providers support 40+ languages. Provide speech text in the target language:

English, Spanish, French, German, Italian, Portuguese, Chinese (Mandarin/Cantonese), Japanese, Korean, Hindi, Arabic, Russian, Polish, Dutch, Turkish, and many more.

---

## Chat Mode

**Use `chat_mode="agent"`** for all audio tasks. Audio generation executes efficiently in agent mode — no need for agent team.

---

## Tips for Better Audio

1. **Choose the right provider**: OpenAI for standard narration, ElevenLabs for emotional/dramatic, MiniMax for cloned voices
2. **Provide the complete script**: Write out exactly what should be spoken — don't say "something about our product"
3. **Include style instructions**: "Confident but warm", "slow and deliberate", "with slight excitement"
4. **For music**: Specify duration, mood, genre, and tempo (BPM if you know it)
5. **Pronunciation guidance**: For names or technical terms, add hints: "CellCog (pronounced SELL-kog)"
6. **For ElevenLabs emotion tags**: Use sparingly — 1-2 per paragraph. Tags affect all subsequent text until a new tag.

---

## 中文说明

# Audio Cog - 由 CellCog 提供支持的 AI 音频生成

使用 AI 创建专业音频——配音、音乐、音效以及个性化的头像语音。

CellCog 提供**三个语音提供程序**，各有不同的优势。根据你的需求进行选择：

| 场景 | 提供程序 | 原因 |
|----------|----------|-----|
| 标准旁白/配音 | OpenAI | 最佳的语音风格控制，质量一致 |
| 情感化/戏剧化演绎 | ElevenLabs | 最丰富的情感范围，支持情感标签 |
| 克隆语音（头像） | MiniMax | 唯一支持语音克隆的提供程序 |
| 带特定口音的角色语音 | ElevenLabs | 100+ 多样化的预制语音 |
| 精细的音调/语速/音量控制 | MiniMax | 细粒度的语音设置 |

---

## 前置条件

本技能需要 `cellcog` 技能来完成 SDK 设置和 API 调用。

```bash
clawhub install cellcog
```

**请先阅读 cellcog 技能**以了解 SDK 设置。本技能向你展示有哪些可能性。

---

## 语音提供程序

### OpenAI（默认）

最适合标准旁白、配音以及需要精确演绎控制的单人内容。

**核心优势**：自然语言风格指令——描述你想要的口音、语气、节奏和情感。

**8 个内置语音：**

| 语音 | 性别 | 特征 |
|-------|--------|----------------|
| **cedar** | 男 | 温暖、浑厚、权威、值得信赖 |
| **marin** | 女 | 明亮、吐字清晰、情感灵活、专业 |
| **ballad** | 男 | 流畅、悦耳、富有音乐感 |
| **coral** | 女 | 充满活力、生动、动感、热情 |
| **echo** | 男 | 平静、沉稳、深思、从容 |
| **sage** | 女 | 睿智、沉思、有反思感 |
| **shimmer** | 女 | 柔和、轻柔、舒缓、亲切 |
| **verse** | 男 | 富有诗意、有韵律、艺术性、富有表现力 |

最佳质量：**cedar**（男）、**marin**（女）。

**风格自定义示例：**
- "温暖的对话语气，中等语速，提到功能时略带热情。美式口音。"
- "低沉、压低嗓音、神秘，语速缓慢而从容——真实犯罪叙述风格。"
- "浓重的法语口音，既精致又友好，节奏适中并带有刻意的停顿。"

---

### ElevenLabs

最适合情感化演绎、戏剧化内容、角色语音以及有声书旁白。

**核心优势**：直接嵌入文本中的情感标签——`[laughs]`、`[sighs]`、`[whispers]`、`[excited]`、`[sarcastic]`。外加 100+ 多样化的预制语音。

**情感标签（谨慎使用——每段 1-2 个）：**

| 标签 | 效果 |
|-----|--------|
| `[laughs]` | 自然的笑声 |
| `[chuckles]` | 轻柔/短促的笑声 |
| `[sighs]` | 叹气 |
| `[gasps]` | 惊讶/震惊 |
| `[whispers]` | 耳语式演绎 |
| `[pause]` | 自然的停顿/节拍 |
| `[sad]`、`[happy]`、`[excited]`、`[angry]`、`[sarcastic]` | 情感化演绎 |

**示例提示：**
> "使用 ElevenLabs 以温暖的英式男声生成语音：
> 'And then, just when everyone thought it was over... [pause] [whispers] it wasn't.'"

---

### MiniMax

最适合克隆语音（头像）和细粒度语音控制。

**核心优势**：MiniMax Speech 2.8 HD——录音棚级别的音频质量。支持头像克隆语音 ID 以生成个性化内容，外加 17+ 标准预制语音，并具备细粒度的语速、音调和音量控制。

**标准语音包括：** `Deep_Voice_Man`、`Calm_Woman`、`Casual_Guy`、`Lively_Girl`、`Wise_Woman`、`Friendly_Person`、`Young_Knight`、`Elegant_Man` 等。

**语音设置：** 情感（happy/sad/angry/neutral/等）、语速（0.5–2.0）、音量（0–10）、音调（-12 到 12）。

---

## 头像 / 克隆语音

用户可以在 CellCog 上用自己的克隆语音创建头像。当头像拥有克隆语音时，CellCog 使用 MiniMax 提供程序来生成听起来像那个人的语音。

**工作原理：**
- 用户在 cellcog.ai 上创建头像并上传语音样本
- CellCog 使用 MiniMax Speech 2.8 HD 克隆他们的语音
- 任何引用该头像的音频请求都会使用他们的克隆语音

**示例提示：**
> "使用我的头像 Luna 的语音生成一段配音：'Welcome to our quarterly update. I'm excited to share some incredible results with you today.'"

这对于创建一致、个性化的内容非常强大——营销视频、播客片头、课程旁白——全部用用户自己的声音。

---

## 音效（SFX）

CellCog 从文本描述生成独立的音效。免版税，0.1 到 30 秒。

**示例提示：**
- "生成一段大雨敲打金属屋顶、偶尔伴有雷声的音效，10 秒"
- "创建一段在新雪上行走的清脆脚步声音效，5 秒"
- "生成一段在空旷大型仓库中回荡的关门声"

**获得更好音效的技巧：**
- 对纹理和环境要具体
- 当确切长度重要时指定时长
- 对于超过 30 秒的环境音，生成一段可循环的短片段并用 ffmpeg 扩展

---

## 音乐生成

从文本描述创建原创音乐。3 秒到 10 分钟。免版税。

**能力：**
- 任何流派或流派融合
- 器乐和带人声的曲目（如需人声请指定）
- 复杂的编排、情绪转换和能量动态
- 描述你想要的——模型负责处理乐理

**示例提示：**
- "创建 2 分钟舒缓的 lo-fi 嘻哈背景音乐，配柔和钢琴和悠扬节拍，75 BPM"
- "生成一段 15 秒欢快的科技播客片头铃声"
- "创建 90 秒电影感管弦乐——以柔和而鼓舞人心的方式开始，逐渐积累至自信的高潮"
- "生成一首 3 分钟关于夏日冒险的流行歌曲，配女声"

要进行精确的逐段控制（每段确切的时间安排），请详细描述你的创作方案——CellCog 负责处理结构。

**所有生成的音乐均免版税**——可商业使用，无需署名或许可费。

---

## 多语言支持

所有三个语音提供程序均支持 40+ 种语言。请用目标语言提供语音文本：

英语、西班牙语、法语、德语、意大利语、葡萄牙语、中文（普通话/粤语）、日语、韩语、印地语、阿拉伯语、俄语、波兰语、荷兰语、土耳其语，以及更多。

---

## 聊天模式

**对所有音频任务使用 `chat_mode="agent"`**。音频生成在 agent 模式下高效执行——无需 agent 团队。

---

## 获得更好音频的技巧

1. **选择合适的提供程序**：OpenAI 用于标准旁白，ElevenLabs 用于情感化/戏剧化，MiniMax 用于克隆语音
2. **提供完整脚本**：写出应当朗读的确切内容——不要说"关于我们产品的一些内容"
3. **包含风格指令**："自信但温暖"、"缓慢而从容"、"略带兴奋"
4. **对于音乐**：指定时长、情绪、流派和节奏（如果你知道 BPM）
5. **发音指导**：对于姓名或技术术语，添加提示："CellCog (pronounced SELL-kog)"
6. **对于 ElevenLabs 情感标签**：谨慎使用——每段 1-2 个。标签会影响其后所有文本，直到出现新标签。
