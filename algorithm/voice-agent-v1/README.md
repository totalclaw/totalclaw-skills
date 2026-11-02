# voice-agent

🎙️ **Complete voice layer for Wesley — ElevenLabs + Twilio.**

Clones your voice. Generates audio. Makes and receives calls.
Self-configures by navigating elevenlabs.io autonomously — no manual setup.

---

## What It Does

- **Self-configuration** — logs into ElevenLabs via Google OAuth or email/password, creates API key, clones voice, all automatically
- **Voice cloning** — Instant Voice Clone from 3 MP3 samples (30 seconds each)
- **Text to Speech** — converts VSL scripts, podcast intros, video narrations to MP3
- **Outbound calls** — automated follow-up calls to leads in Wesley's voice
- **Inbound calls** — answers 24/7, qualifies prospects, books calls, reports outcomes
- **Telegram notifications** — alerts on hot leads, call summaries, audio ready

---

## Login Options

```
OPTION A (preferred) — Google OAuth
  No credentials needed
  virtual-desktop uses the active Google session
  → click "Continue with Google" on elevenlabs.io

OPTION B — Email / Password
  Add to .env:
    ELEVENLABS_EMAIL=your@email.com
    ELEVENLABS_PASSWORD=yourpassword
```

---

## What You Provide

```
Minimum (TTS only):
  → Google connected in virtual-desktop, OR email/password in .env
  → 3 MP3 voice samples in /workspace/voice/samples/

For calls (add):
  → TWILIO_ACCOUNT_SID + TWILIO_AUTH_TOKEN + TWILIO_PHONE_NUMBER
```

---

## What the Agent Retrieves Automatically

```
ELEVENLABS_API_KEY   → created in elevenlabs.io dashboard
ELEVENLABS_VOICE_ID  → created after uploading your samples
ELEVENLABS_AGENT_ID  → created if Twilio credentials present
```

---

## Files

| File | Role |
|---|---|
| `SKILL.md` | Full voice system — setup, TTS, calls |
| `README.md` | This file |
| `scripts/voice_generator.py` | Python CLI — TTS generation, call management |
| `templates/agent_prompt.md` | System prompt for the conversational agent |
| `templates/config.json` | Config structure template |

---

## Python CLI

```bash
# Generate audio from text
python3 voice_generator.py tts --text "Hello, this is Wesley." --output hello.mp3

# Generate audio from script file
python3 voice_generator.py tts --script /workspace/voice/scripts/vsl.md

# Check configuration status
python3 voice_generator.py status

# List pending calls
python3 voice_generator.py calls --action list

# Weekly call summary
python3 voice_generator.py calls --action summary
```

---

## Works Best Combined With

- **virtual-desktop** → required for self-configuration on elevenlabs.io
- **acquisition-master** → triggers calls when leads don't respond to email
- **funnel-builder** → triggers calls when leads visit pricing page
- **content-creator-pro** → provides scripts for audio content generation

---

## Author

Wesley Armando (Georges Andronescu)

---

## 中文说明

# voice-agent

🎙️ **为 Wesley 打造的完整语音层 —— ElevenLabs + Twilio。**

克隆你的声音。生成音频。拨打和接听电话。
通过自主导航 elevenlabs.io 完成自我配置 —— 无需手动设置。

---

## 功能介绍

- **自我配置** —— 通过 Google OAuth 或邮箱/密码登录 ElevenLabs，创建 API 密钥，克隆声音，全部自动完成
- **声音克隆** —— 使用 3 段 MP3 样本（每段 30 秒）进行即时声音克隆（Instant Voice Clone）
- **文本转语音** —— 将 VSL 脚本、播客片头、视频旁白转换为 MP3
- **外呼电话** —— 用 Wesley 的声音对潜在客户进行自动跟进呼叫
- **来电接听** —— 全天候 24/7 应答，筛选潜在客户，预约通话，汇报结果
- **Telegram 通知** —— 在出现高意向客户、通话摘要、音频就绪时发出提醒

---

## 登录选项

```
OPTION A (preferred) — Google OAuth
  No credentials needed
  virtual-desktop uses the active Google session
  → click "Continue with Google" on elevenlabs.io

OPTION B — Email / Password
  Add to .env:
    ELEVENLABS_EMAIL=your@email.com
    ELEVENLABS_PASSWORD=yourpassword
```

---

## 你需要提供的内容

```
Minimum (TTS only):
  → Google connected in virtual-desktop, OR email/password in .env
  → 3 MP3 voice samples in /workspace/voice/samples/

For calls (add):
  → TWILIO_ACCOUNT_SID + TWILIO_AUTH_TOKEN + TWILIO_PHONE_NUMBER
```

---

## 代理自动获取的内容

```
ELEVENLABS_API_KEY   → created in elevenlabs.io dashboard
ELEVENLABS_VOICE_ID  → created after uploading your samples
ELEVENLABS_AGENT_ID  → created if Twilio credentials present
```

---

## 文件

| 文件 | 作用 |
|---|---|
| `SKILL.md` | 完整语音系统 —— 设置、TTS、通话 |
| `README.md` | 本文件 |
| `scripts/voice_generator.py` | Python CLI —— TTS 生成、通话管理 |
| `templates/agent_prompt.md` | 对话代理的系统提示词 |
| `templates/config.json` | 配置结构模板 |

---

## Python CLI

```bash
# Generate audio from text
python3 voice_generator.py tts --text "Hello, this is Wesley." --output hello.mp3

# Generate audio from script file
python3 voice_generator.py tts --script /workspace/voice/scripts/vsl.md

# Check configuration status
python3 voice_generator.py status

# List pending calls
python3 voice_generator.py calls --action list

# Weekly call summary
python3 voice_generator.py calls --action summary
```

---

## 最佳组合使用

- **virtual-desktop** → 在 elevenlabs.io 上完成自我配置所必需
- **acquisition-master** → 当潜在客户不回复邮件时触发呼叫
- **funnel-builder** → 当潜在客户访问定价页面时触发呼叫
- **content-creator-pro** → 为音频内容生成提供脚本

---

## 作者

Wesley Armando (Georges Andronescu)
