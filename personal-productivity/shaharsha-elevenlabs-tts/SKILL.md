---
name: elevenlabs-tts
description: |
  ElevenLabs TTS - OpenClaw 的最佳 ElevenLabs 集成。具有情感音频标签的 ElevenLabs 文本转语音、适用于 WhatsApp 的 ElevenLabs 语音合成、ElevenLabs 多语言支持。使用 ElevenLabs API 生成逼真的 AI 声音。
description_en: "ElevenLabs TTS - the best ElevenLabs integration for OpenClaw. ElevenLabs text-to-speech with emotional audio tags, ElevenLabs voice synthesis for WhatsApp, ElevenLabs multilingual support. Generate realistic AI voices with ElevenLabs API."
description_ar: "ElevenLabs TTS - أفضل تكامل لـ ElevenLabs مع OpenClaw. تحويل النص إلى كلام من ElevenLabs مع وسوم صوتية عاطفية، وتركيب صوت ElevenLabs لـ WhatsApp، ودعم ElevenLabs متعدد اللغات. أنشئ أصواتًا واقعية بالذكاء الاصطناعي باستخدام ElevenLabs API."
description_ms: "ElevenLabs TTS - integrasi ElevenLabs terbaik untuk OpenClaw. Teks ke pertuturan ElevenLabs dengan tag audio emosi, sintesis suara ElevenLabs untuk WhatsApp, sokongan berbilang bahasa ElevenLabs. Jana suara AI yang realistik menggunakan ElevenLabs API."
description_vi: "ElevenLabs TTS - tích hợp ElevenLabs tốt nhất cho OpenClaw. Chuyển văn bản thành giọng nói ElevenLabs với thẻ âm thanh cảm xúc, tổng hợp giọng nói ElevenLabs cho WhatsApp, hỗ trợ đa ngôn ngữ ElevenLabs. Tạo giọng nói AI chân thực bằng ElevenLabs API."
tags: [elevenlabs, tts, voice, text-to-speech, audio, speech, whatsapp, multilingual, ai-voice]
metadata: {"clawdbot":{"emoji":"🎙️","requires":{"env":["ELEVENLABS_API_KEY"],"system":["ffmpeg"],"tools":["ffmpeg"]},"primaryEnv":"ELEVENLABS_API_KEY","source":"https://clawhub.com/skills/elevenlabs-tts","version":"2.3.0"}}
allowed-tools: [exec, tts, message]
---

# ElevenLabs TTS (Text-to-Speech)

Generate expressive voice messages using ElevenLabs v3 with audio tags.

## Prerequisites

- **ElevenLabs API Key** (`ELEVENLABS_API_KEY`): Required. Get one at [elevenlabs.io](https://elevenlabs.io) → Profile → API Keys. Configure in `openclaw.json` under `messages.tts.elevenlabs.apiKey`.
- **ffmpeg**: Required for audio format conversion (MP3 → Opus for WhatsApp compatibility). Must be installed and available on PATH.

## Quick Start Examples

**Storytelling (emotional journey):**
```
[soft] It started like any other day... [pause] But something felt different. [nervous] My hands were shaking as I opened the envelope. [gasps] I got in! [excited] I actually got in! [laughs] [happy] This changes everything!
```

**Horror/Suspense (building dread):**
```
[whispers] The house has been empty for years... [pause] At least, that's what they told me. [nervous] But I keep hearing footsteps. [scared] They're getting closer. [gasps] [panicking] The door— it's opening by itself!
```

**Conversation with reactions:**
```
[curious] So what happened at the meeting? [pause] [surprised] Wait, they fired him?! [gasps] [sad] That's terrible... [sighs] He had a family. [thoughtful] I wonder what he'll do now.
```

**Hebrew (romantic moment):**
```
[soft] היא עמדה שם, מול השקיעה... [pause] הלב שלי פעם כל כך חזק. [nervous] לא ידעתי מה להגיד. [hesitates] אני... [breathes] [tender] את יודעת שאני אוהב אותך, נכון?
```

**Spanish (celebration to reflection):**
```
[excited] ¡Lo logramos! [laughs] [happy] No puedo creerlo... [pause] [thoughtful] Fueron tantos años de trabajo. [emotional] [soft] Gracias a todos los que creyeron en mí. [sighs] [content] Valió la pena cada momento.
```

## Configuration (OpenClaw)

In `openclaw.json`, configure TTS under `messages.tts`:

```json
{
  "messages": {
    "tts": {
      "provider": "elevenlabs",
      "elevenlabs": {
        "apiKey": "sk_your_api_key_here",
        "voiceId": "pNInz6obpgDQGcFmaJgB",
        "modelId": "eleven_v3",
        "languageCode": "en",
        "voiceSettings": {
          "stability": 0.5,
          "similarityBoost": 0.75,
          "style": 0,
          "useSpeakerBoost": true,
          "speed": 1
        }
      }
    }
  }
}
```

**Getting your API Key:**
1. Go to https://elevenlabs.io
2. Sign up/login
3. Click profile → API Keys
4. Copy your key

## Recommended Voices for v3

These premade voices are optimized for v3 and work well with audio tags:

| Voice | ID | Gender | Accent | Best For |
|-------|-----|--------|--------|----------|
| **Adam** | `pNInz6obpgDQGcFmaJgB` | Male | American | Deep narration, general use |
| **Rachel** | `21m00Tcm4TlvDq8ikWAM` | Female | American | Calm narration, conversational |
| **Brian** | `nPczCjzI2devNBz1zQrb` | Male | American | Deep narration, podcasts |
| **Charlotte** | `XB0fDUnXU5powFXDhCwa` | Female | English-Swedish | Expressive, video games |
| **George** | `JBFqnCBsd6RMkjVDRZzb` | Male | British | Raspy narration, storytelling |

**Finding more voices:**
- Browse: https://elevenlabs.io/voice-library
- v3-optimized collection: https://elevenlabs.io/app/voice-library/collections/aF6JALq9R6tXwCczjhKH
- API: `GET https://api.elevenlabs.io/v1/voices`

**Voice selection tips:**
- Use IVC (Instant Voice Clone) or premade voices - PVC not optimized for v3 yet
- Match voice character to your use case (whispering voice won't shout well)
- For expressive IVCs, include varied emotional tones in training samples

## Model Settings

- **Model**: `eleven_v3` (alpha) - ONLY model supporting audio tags
- **Languages**: 70+ supported with full audio tag control

### Stability Modes

| Mode | Stability | Description |
|------|-----------|-------------|
| **Creative** | 0.3-0.5 | More emotional/expressive, may hallucinate |
| **Natural** | 0.5-0.7 | Balanced, closest to original voice |
| **Robust** | 0.7-1.0 | Highly stable, less responsive to tags |

For audio tags, use **Creative** (0.5) or **Natural**. Higher stability reduces tag responsiveness.

### Speed Control

Range: 0.7 (slow) to 1.2 (fast), default 1.0

Extreme values affect quality. For pacing, prefer audio tags like `[rushed]` or `[drawn out]`.

## Critical Rules

### Length Limits
- **Optimal**: <800 characters per segment (best quality)
- **Maximum**: 10,000 characters (API hard limit)
- **Quality degrades** with longer text - voice becomes inconsistent

### Audio Tags - Best Practices for Natural Sound

**How many tags to use:**
- 1-2 tags per sentence or phrase (not more!)
- Tags persist until the next tag - no need to repeat
- Overusing tags sounds unnatural and robotic

**Where to place tags:**
- At emotional transition points
- Before key dramatic moments
- When energy/pace changes

**Context matters:**
- Write text that *matches* the tag emotion
- Longer text with context = better interpretation
- Example: `[nervous] I... I'm not sure about this. What if it doesn't work?` works better than `[nervous] Hello.`

**Combine tags for nuance:**
- `[nervously][whispers]` = nervous whispering
- `[excited][laughs]` = excited laughter
- Keep combinations to 2 tags max

**Regenerate for best results:**
- v3 is non-deterministic - same text = different outputs
- Generate 3+ versions, pick the best
- Small text tweaks can improve results

**Match tag to voice:**
- Don't use `[shouts]` on a whispering voice
- Don't use `[whispers]` on a loud/energetic voice
- Test tags with your chosen voice

### SSML Not Supported
v3 does NOT support SSML break tags. Use audio tags and punctuation instead.

### Punctuation Effects (use with tags!)

Punctuation enhances audio tags:
- **Ellipses (...)** → dramatic pauses: `[nervous] I... I don't know...`
- **CAPS** → emphasis: `[excited] That's AMAZING!`
- **Dashes (—)** → interruptions: `[explaining] So what you do is— [interrupting] Wait!`
- **Question marks** → uncertainty: `[nervous] Are you sure about this?`
- **Exclamation!** → energy boost: `[happy] We did it!`

Combine tags + punctuation for maximum effect:
```
[tired] It was a long day... [sighs] Nobody listens anymore.
```

## WhatsApp Voice Messages

### Complete Workflow

1. **Generate** with `tts` tool (returns MP3)
2. **Convert** to Opus (required for Android!)
3. **Send** with `message` tool

### Step-by-Step

**1. Generate TTS (add [pause] at end to prevent cutoff):**
```
tts text="[excited] This is amazing! [pause]" channel=whatsapp
```
Returns: `MEDIA:/tmp/tts-xxx/voice-123.mp3`

**2. Convert MP3 → Opus:**
```bash
ffmpeg -i /tmp/tts-xxx/voice-123.mp3 -c:a libopus -b:a 64k -vbr on -application voip /tmp/tts-xxx/voice-123.ogg
```

**3. Send the Opus file:**

WhatsApp requires a non-empty message body to send voice notes. Use a single space or dot as the message:

```
message action=send channel=whatsapp target="+972..." filePath="/tmp/tts-xxx/voice-123.ogg" asVoice=true message=" "
```

### Why Opus?

| Format | iOS | Android | Transcribe |
|--------|-----|---------|------------|
| MP3 | ✅ Works | ❌ May fail | ❌ No |
| Opus (.ogg) | ✅ Works | ✅ Works | ✅ Yes |

**Always convert to Opus** - it's the only format that:
- Works on all devices (iOS + Android)
- Supports WhatsApp's transcribe button

### Audio Cutoff Fix

ElevenLabs sometimes cuts off the last word. **Always add `[pause]` or `...` at the end:**
```
[excited] This is amazing! [pause]
```

## Long-Form Audio (Podcasts)

For content >800 chars:

1. Split into short segments (<800 chars each)
2. Generate each with `tts` tool
3. Concatenate with ffmpeg:
   ```bash
   cat > list.txt << EOF
   file '/path/file1.mp3'
   file '/path/file2.mp3'
   EOF
   ffmpeg -f concat -safe 0 -i list.txt -c copy final.mp3
   ```
4. Convert to Opus for WhatsApp
5. Send as single voice message

**Important**: Don't mention "part 2" or "chapter" - keep it seamless.

## Multi-Speaker Dialogue

v3 can handle multiple characters in one generation:

```
Jessica: [whispers] Did you hear that?
Chris: [interrupting] —I heard it too!
Jessica: [panicking] We need to hide!
```

**Dialogue tags**: `[interrupting]`, `[overlapping]`, `[cuts in]`, `[interjecting]`

## Audio Tags Quick Reference

| Category | Tags | When to Use |
|----------|------|-------------|
| **Emotions** | [excited], [happy], [sad], [angry], [nervous], [curious] | Main emotional state - use 1 per section |
| **Delivery** | [whispers], [shouts], [soft], [rushed], [drawn out] | Volume/speed changes |
| **Reactions** | [laughs], [sighs], [gasps], [clears throat], [gulps] | Natural human moments - sprinkle sparingly |
| **Pacing** | [pause], [hesitates], [stammers], [breathes] | Dramatic timing |
| **Character** | [French accent], [British accent], [robotic tone] | Character voice shifts |
| **Dialogue** | [interrupting], [overlapping], [cuts in] | Multi-speaker conversations |

**Most effective tags** (reliable results):
- Emotions: `[excited]`, `[nervous]`, `[sad]`, `[happy]`
- Reactions: `[laughs]`, `[sighs]`, `[whispers]`
- Pacing: `[pause]`

**Less reliable** (test and regenerate):
- Sound effects: `[explosion]`, `[gunshot]`
- Accents: results vary by voice

**Full tag list**: See [references/audio-tags.md](references/audio-tags.md)

## Troubleshooting

**Tags read aloud?**
- Verify using `eleven_v3` model
- Use IVC/premade voices, not PVC
- Simplify tags (no "tone" suffix)
- Increase text length (250+ chars)

**Voice inconsistent?**
- Segment is too long - split at <800 chars
- Regenerate (v3 is non-deterministic)
- Try lower stability setting

**WhatsApp won't play?**
- Convert to Opus format (see above)

**No emotion despite tags?**
- Voice may not match tag style
- Try Creative stability mode (0.5)
- Add more context around the tag

---

## 中文说明

# ElevenLabs TTS（文本转语音）

使用带音频标签的 ElevenLabs v3 生成富有表现力的语音消息。

## 前置条件

- **ElevenLabs API 密钥**（`ELEVENLABS_API_KEY`）：必需。在 [elevenlabs.io](https://elevenlabs.io) → Profile → API Keys 获取。在 `openclaw.json` 的 `messages.tts.elevenlabs.apiKey` 下配置。
- **ffmpeg**：用于音频格式转换（MP3 → Opus 以兼容 WhatsApp）所必需。必须已安装并在 PATH 中可用。

## 快速上手示例

**讲故事（情感历程）：**
```
[soft] It started like any other day... [pause] But something felt different. [nervous] My hands were shaking as I opened the envelope. [gasps] I got in! [excited] I actually got in! [laughs] [happy] This changes everything!
```

**恐怖/悬疑（逐渐积累的恐惧）：**
```
[whispers] The house has been empty for years... [pause] At least, that's what they told me. [nervous] But I keep hearing footsteps. [scared] They're getting closer. [gasps] [panicking] The door— it's opening by itself!
```

**带反应的对话：**
```
[curious] So what happened at the meeting? [pause] [surprised] Wait, they fired him?! [gasps] [sad] That's terrible... [sighs] He had a family. [thoughtful] I wonder what he'll do now.
```

**希伯来语（浪漫时刻）：**
```
[soft] היא עמדה שם, מול השקיעה... [pause] הלב שלי פעם כל כך חזק. [nervous] לא ידעתי מה להגיד. [hesitates] אני... [breathes] [tender] את יודעת שאני אוהב אותך, נכון?
```

**西班牙语（从庆祝到反思）：**
```
[excited] ¡Lo logramos! [laughs] [happy] No puedo creerlo... [pause] [thoughtful] Fueron tantos años de trabajo. [emotional] [soft] Gracias a todos los que creyeron en mí. [sighs] [content] Valió la pena cada momento.
```

## 配置（OpenClaw）

在 `openclaw.json` 中，于 `messages.tts` 下配置 TTS：

```json
{
  "messages": {
    "tts": {
      "provider": "elevenlabs",
      "elevenlabs": {
        "apiKey": "sk_your_api_key_here",
        "voiceId": "pNInz6obpgDQGcFmaJgB",
        "modelId": "eleven_v3",
        "languageCode": "en",
        "voiceSettings": {
          "stability": 0.5,
          "similarityBoost": 0.75,
          "style": 0,
          "useSpeakerBoost": true,
          "speed": 1
        }
      }
    }
  }
}
```

**获取你的 API 密钥：**
1. 访问 https://elevenlabs.io
2. 注册/登录
3. 点击 profile → API Keys
4. 复制你的密钥

## v3 推荐声音

这些预制声音针对 v3 进行了优化，与音频标签配合良好：

| 声音 | ID | 性别 | 口音 | 最适合 |
|-------|-----|--------|--------|----------|
| **Adam** | `pNInz6obpgDQGcFmaJgB` | 男 | 美式 | 低沉旁白、通用 |
| **Rachel** | `21m00Tcm4TlvDq8ikWAM` | 女 | 美式 | 平静旁白、对话 |
| **Brian** | `nPczCjzI2devNBz1zQrb` | 男 | 美式 | 低沉旁白、播客 |
| **Charlotte** | `XB0fDUnXU5powFXDhCwa` | 女 | 英式-瑞典 | 富有表现力、电子游戏 |
| **George** | `JBFqnCBsd6RMkjVDRZzb` | 男 | 英式 | 沙哑旁白、讲故事 |

**查找更多声音：**
- 浏览：https://elevenlabs.io/voice-library
- v3 优化集合：https://elevenlabs.io/app/voice-library/collections/aF6JALq9R6tXwCczjhKH
- API：`GET https://api.elevenlabs.io/v1/voices`

**选择声音的技巧：**
- 使用 IVC（即时声音克隆）或预制声音——PVC 尚未针对 v3 优化
- 让声音性格匹配你的用例（耳语型声音不擅长喊叫）
- 对于富有表现力的 IVC，在训练样本中加入多样的情感语气

## 模型设置

- **模型**：`eleven_v3`（alpha）——唯一支持音频标签的模型
- **语言**：支持 70 多种，并具备完整的音频标签控制

### 稳定性模式

| 模式 | 稳定性 | 描述 |
|------|-----------|-------------|
| **Creative** | 0.3-0.5 | 更情感化/更具表现力，可能出现幻觉 |
| **Natural** | 0.5-0.7 | 平衡，最接近原始声音 |
| **Robust** | 0.7-1.0 | 高度稳定，对标签反应较弱 |

对于音频标签，使用 **Creative**（0.5）或 **Natural**。更高的稳定性会降低对标签的响应。

### 速度控制

范围：0.7（慢）到 1.2（快），默认 1.0

极端值会影响质量。要调整节奏，优先使用像 `[rushed]` 或 `[drawn out]` 这样的音频标签。

## 关键规则

### 长度限制
- **最佳**：每段 <800 个字符（质量最佳）
- **最大**：10,000 个字符（API 硬性限制）
- 文本越长**质量越差**——声音会变得不一致

### 音频标签——获得自然声音的最佳实践

**使用多少标签：**
- 每个句子或短语 1-2 个标签（不要更多！）
- 标签会持续到下一个标签——无需重复
- 过度使用标签会显得不自然、机械

**在哪里放置标签：**
- 在情感转折点
- 在关键的戏剧性时刻之前
- 当能量/节奏变化时

**上下文很重要：**
- 编写*匹配*标签情感的文本
- 带上下文的较长文本 = 更好的解读
- 例如：`[nervous] I... I'm not sure about this. What if it doesn't work?` 比 `[nervous] Hello.` 效果更好

**组合标签以获得细腻效果：**
- `[nervously][whispers]` = 紧张地耳语
- `[excited][laughs]` = 兴奋地大笑
- 组合最多保持 2 个标签

**重新生成以获得最佳结果：**
- v3 是非确定性的——相同文本 = 不同输出
- 生成 3 个以上版本，挑选最佳
- 小幅文本调整可以改善结果

**让标签匹配声音：**
- 不要在耳语型声音上使用 `[shouts]`
- 不要在响亮/有活力的声音上使用 `[whispers]`
- 用你选择的声音测试标签

### 不支持 SSML
v3 **不**支持 SSML break 标签。请改用音频标签和标点符号。

### 标点符号效果（与标签搭配使用！）

标点符号增强音频标签：
- **省略号（...）** → 戏剧性停顿：`[nervous] I... I don't know...`
- **大写（CAPS）** → 强调：`[excited] That's AMAZING!`
- **破折号（—）** → 打断：`[explaining] So what you do is— [interrupting] Wait!`
- **问号** → 不确定：`[nervous] Are you sure about this?`
- **感叹号（!）** → 能量提升：`[happy] We did it!`

组合标签 + 标点符号以获得最大效果：
```
[tired] It was a long day... [sighs] Nobody listens anymore.
```

## WhatsApp 语音消息

### 完整工作流程

1. **生成** 使用 `tts` 工具（返回 MP3）
2. **转换** 为 Opus（Android 必需！）
3. **发送** 使用 `message` 工具

### 分步说明

**1. 生成 TTS（在末尾添加 [pause] 以防止截断）：**
```
tts text="[excited] This is amazing! [pause]" channel=whatsapp
```
返回：`MEDIA:/tmp/tts-xxx/voice-123.mp3`

**2. 转换 MP3 → Opus：**
```bash
ffmpeg -i /tmp/tts-xxx/voice-123.mp3 -c:a libopus -b:a 64k -vbr on -application voip /tmp/tts-xxx/voice-123.ogg
```

**3. 发送 Opus 文件：**

WhatsApp 要求消息正文非空才能发送语音消息。使用单个空格或点号作为消息：

```
message action=send channel=whatsapp target="+972..." filePath="/tmp/tts-xxx/voice-123.ogg" asVoice=true message=" "
```

### 为什么用 Opus？

| 格式 | iOS | Android | 转写 |
|--------|-----|---------|------------|
| MP3 | ✅ 可用 | ❌ 可能失败 | ❌ 否 |
| Opus (.ogg) | ✅ 可用 | ✅ 可用 | ✅ 是 |

**始终转换为 Opus**——它是唯一能够：
- 在所有设备上工作（iOS + Android）
- 支持 WhatsApp 的转写按钮

### 音频截断修复

ElevenLabs 有时会截断最后一个词。**始终在末尾添加 `[pause]` 或 `...`：**
```
[excited] This is amazing! [pause]
```

## 长篇音频（播客）

对于 >800 字符的内容：

1. 拆分为短片段（每段 <800 字符）
2. 用 `tts` 工具逐个生成
3. 用 ffmpeg 拼接：
   ```bash
   cat > list.txt << EOF
   file '/path/file1.mp3'
   file '/path/file2.mp3'
   EOF
   ffmpeg -f concat -safe 0 -i list.txt -c copy final.mp3
   ```
4. 转换为 Opus 以用于 WhatsApp
5. 作为单条语音消息发送

**重要**：不要提及 "part 2" 或 "chapter"——保持无缝衔接。

## 多说话者对话

v3 可以在一次生成中处理多个角色：

```
Jessica: [whispers] Did you hear that?
Chris: [interrupting] —I heard it too!
Jessica: [panicking] We need to hide!
```

**对话标签**：`[interrupting]`、`[overlapping]`、`[cuts in]`、`[interjecting]`

## 音频标签快速参考

| 类别 | 标签 | 使用时机 |
|----------|------|-------------|
| **情绪** | [excited], [happy], [sad], [angry], [nervous], [curious] | 主要情绪状态——每节使用 1 个 |
| **传达** | [whispers], [shouts], [soft], [rushed], [drawn out] | 音量/速度变化 |
| **反应** | [laughs], [sighs], [gasps], [clears throat], [gulps] | 自然的人类瞬间——少量点缀 |
| **节奏** | [pause], [hesitates], [stammers], [breathes] | 戏剧性的时间把控 |
| **角色** | [French accent], [British accent], [robotic tone] | 角色声音切换 |
| **对话** | [interrupting], [overlapping], [cuts in] | 多说话者对话 |

**最有效的标签**（结果可靠）：
- 情绪：`[excited]`、`[nervous]`、`[sad]`、`[happy]`
- 反应：`[laughs]`、`[sighs]`、`[whispers]`
- 节奏：`[pause]`

**不太可靠**（需测试并重新生成）：
- 音效：`[explosion]`、`[gunshot]`
- 口音：结果因声音而异

**完整标签列表**：参见 [references/audio-tags.md](references/audio-tags.md)

## 故障排除

**标签被读出来了？**
- 确认使用 `eleven_v3` 模型
- 使用 IVC/预制声音，而非 PVC
- 简化标签（不带 "tone" 后缀）
- 增加文本长度（250+ 字符）

**声音不一致？**
- 片段过长——在 <800 字符处拆分
- 重新生成（v3 是非确定性的）
- 尝试更低的稳定性设置

**WhatsApp 无法播放？**
- 转换为 Opus 格式（见上文）

**有标签却没情感？**
- 声音可能不匹配标签风格
- 尝试 Creative 稳定性模式（0.5）
- 在标签周围添加更多上下文
