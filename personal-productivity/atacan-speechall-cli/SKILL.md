---
name: speechall-cli
description: |
  安装并使用 voiceall CLI 工具进行语音转文本转录。当用户想要执行以下操作时使用：(1) 将音频或视频文件转录为文本，(2) 在 macOS 或 Linux 上安装 Speechall，(3) 列出可用的 STT 模型及其功能，(4) 使用终端中的说话者分类、字幕或其他转录功能。在提及语音、音频转录 CLI 或命令行中的语音转文本时触发。
description_en: "Install and use the voiceall CLI tool for speech-to-text transcription. Use when the user wants to: (1) transcribe audio or video files to text, (2) install Speechall on macOS or Linux, (3) list available STT models and their capabilities, (4) use speaker diarization, subtitles, or other transcription features from the terminal. Triggers on mentions of speech, audio transcription CLI, or speech-to-text in the command line."
description_ar: "تثبيت واستخدام أداة voiceall CLI لتحويل الكلام إلى نص. يُستخدم عندما يريد المستخدم: (1) تحويل ملف صوتي أو فيديو إلى نص، (2) تثبيت Speechall على macOS أو Linux، (3) سرد نماذج STT المتاحة وقدراتها، (4) استخدام تصنيف المتحدثين أو الترجمة أو ميزات تحويل أخرى في الطرفية. يُفعّل عند ذكر الصوت أو تحويل الصوت CLI أو تحويل الكلام إلى نص في سطر الأوامر."
description_ms: "Pasang dan gunakan alat voiceall CLI untuk transkripsi pertuturan ke teks. Gunakan apabila pengguna ingin: (1) mentranskripsi fail audio atau video ke teks, (2) memasang Speechall pada macOS atau Linux, (3) menyenaraikan model STT yang tersedia dan keupayaannya, (4) menggunakan pengelasan penutur, sari kata atau ciri transkripsi lain dalam terminal. Dicetuskan apabila menyebut pertuturan, transkripsi audio CLI atau pertuturan ke teks dalam baris arahan."
description_vi: "Cài đặt và sử dụng công cụ voiceall CLI để chuyển giọng nói thành văn bản. Sử dụng khi người dùng muốn: (1) chuyển tệp âm thanh hoặc video thành văn bản, (2) cài đặt Speechall trên macOS hoặc Linux, (3) liệt kê các mô hình STT khả dụng và tính năng của chúng, (4) sử dụng phân loại người nói, phụ đề hoặc các tính năng chuyển đổi khác trong terminal. Kích hoạt khi nhắc đến giọng nói, chuyển âm thanh CLI hoặc chuyển giọng nói thành văn bản trong dòng lệnh."

---

# speechall-cli

CLI for speech-to-text transcription via the Speechall API. Supports multiple providers (OpenAI, Deepgram, AssemblyAI, Google, Gemini, Groq, ElevenLabs, Cloudflare, and more).

## Installation

### Homebrew (macOS and Linux)

```bash
brew install Speechall/tap/speechall
```

**Without Homebrew**: Download the binary for your platform from https://github.com/Speechall/speechall-cli/releases and place it on your `PATH`.

### Verify

```bash
speechall --version
```

## Authentication

An API key is required. Provide it via environment variable (preferred) or flag:

```bash
export SPEECHALL_API_KEY="your-key-here"
# or
speechall --api-key "your-key-here" audio.wav
```

The user can create an API key on https://speechall.com/console/api-keys

## Commands

### transcribe (default)

Transcribe an audio or video file. This is the default subcommand — `speechall audio.wav` is equivalent to `speechall transcribe audio.wav`.

```bash
speechall <file> [options]
```

**Options:**

| Flag | Description | Default |
|---|---|---|
| `--model <provider.model>` | STT model identifier | `openai.gpt-4o-mini-transcribe` |
| `--language <code>` | Language code (e.g. `en`, `tr`, `de`) | API default (auto-detect) |
| `--output-format <format>` | Output format (`text`, `json`, `verbose_json`, `srt`, `vtt`) | API default |
| `--diarization` | Enable speaker diarization | off |
| `--speakers-expected <n>` | Expected number of speakers (use with `--diarization`) | — |
| `--no-punctuation` | Disable automatic punctuation | — |
| `--temperature <0.0-1.0>` | Model temperature | — |
| `--initial-prompt <text>` | Text prompt to guide model style | — |
| `--custom-vocabulary <term>` | Terms to boost recognition (repeatable) | — |
| `--ruleset-id <uuid>` | Replacement ruleset UUID | — |
| `--api-key <key>` | API key (overrides `SPEECHALL_API_KEY` env var) | — |

**Examples:**

```bash
# Basic transcription
speechall interview.mp3

# Specific model and language
speechall call.wav --model deepgram.nova-2 --language en

# Speaker diarization with SRT output
speechall meeting.wav --diarization --speakers-expected 3 --output-format srt

# Custom vocabulary for domain-specific terms
speechall medical.wav --custom-vocabulary "myocardial" --custom-vocabulary "infarction"

# Transcribe a video file (macOS extracts audio automatically)
speechall presentation.mp4
```

### models

List available speech-to-text models. Outputs JSON to stdout. Filters combine with AND logic.

```bash
speechall models [options]
```

**Filter flags:**

| Flag | Description |
|---|---|
| `--provider <name>` | Filter by provider (e.g. `openai`, `deepgram`) |
| `--language <code>` | Filter by supported language (`tr` matches `tr`, `tr-TR`, `tr-CY`) |
| `--diarization` | Only models supporting speaker diarization |
| `--srt` | Only models supporting SRT output |
| `--vtt` | Only models supporting VTT output |
| `--punctuation` | Only models supporting automatic punctuation |
| `--streamable` | Only models supporting real-time streaming |
| `--vocabulary` | Only models supporting custom vocabulary |

**Examples:**

```bash
# List all available models
speechall models

# Models from a specific provider
speechall models --provider deepgram

# Models that support Turkish and diarization
speechall models --language tr --diarization

# Pipe to jq for specific fields
speechall models --provider openai | jq '.[].identifier'
```

## Tips

- On macOS, video files (`.mp4`, `.mov`, etc.) are automatically converted to audio before upload.
- On Linux, pass audio files directly (`.wav`, `.mp3`, `.m4a`, `.flac`, etc.).
- Output goes to stdout. Redirect to save: `speechall audio.wav > transcript.txt`
- Errors go to stderr, so piping stdout is safe.
- Run `speechall --help`, `speechall transcribe --help`, or `speechall models --help` to see all valid enum values for model identifiers, language codes, and output formats.
