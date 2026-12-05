---
name: ressemble
displayName: Ressemble - Adriano
version: 1.0.0
description: 使用 Resemble AI HTTP API 进行文本转语音和语音转文本集成。
description_en: "Use Resemble AI HTTP API for text-to-speech and speech-to-text integration."
description_ar: "استخدم Resemble AI HTTP API لتكامل تحويل النص إلى كلام وتحويل الكلام إلى نص."
description_ms: "Gunakan Resemble AI HTTP API untuk integrasi teks-ke-ucapan dan ucapan-ke-teks."
description_vi: "Tích hợp chuyển văn bản thành giọng nói và chuyển giọng nói thành văn bản bằng Resemble AI HTTP API."
author: Adriano Vargas
tags: [tts, stt, audio, ai, voice]
---

# Ressemble – Text & Voice AI Integration

This skill integrates OpenClaw with the Resemble AI HTTP API, enabling:

- 🎙 Speech-to-Text (audio transcription)
- 🔊 Text-to-Speech (voice synthesis)

It uses direct HTTP calls to Resemble's production endpoints and supports asynchronous transcription polling.

---

## Features

### resemble-tts
Generate high-quality speech audio from text input.

Supports:
- Custom `voice_uuid`
- MP3 output format
- Base64 audio return

### resemble-stt
Transcribe audio files to text using Resemble AI.

Supports:
- Multipart audio upload
- Automatic polling until transcription is complete
- Returns clean transcript text

---

## Requirements

You must define the environment variable:

```bash
export RESEMBLE_API_KEY="your_api_key_here"
