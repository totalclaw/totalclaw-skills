---
name: elevenlabs-ai
description: ElevenLabs API 的 OpenClaw 技能：文本转语音、语音转语音、实时语音转文本、语音/模型和对话工作流程。
description_en: "ElevenLabs API's OpenClaw skill: text-to-speech, speech-to-speech, real-time speech-to-text, voices/models and conversation workflows."
description_ar: "مهارة OpenClaw لـ ElevenLabs API: تحويل النص إلى كلام، وتحويل الكلام إلى كلام، وتحويل الكلام إلى نص في الوقت الفعلي، والأصوات/النماذج، وسير عمل المحادثة."
description_ms: "Kemahiran OpenClaw untuk ElevenLabs API: teks ke pertuturan, pertuturan ke pertuturan, pertuturan ke teks masa nyata, suara/model dan aliran kerja sembang."
description_vi: "OpenClaw Kỹ năng của ElevenLabs API: chuyển văn bản thành giọng nói, chuyển giọng nói thành giọng nói, chuyển giọng nói thành văn bản thời gian thực, giọng nói/mô hình và quy trình Quy trình Trò chuyện."

---

# ElevenLabs API Skill (Advanced)

## Purpose
Provide a production-oriented guide for using ElevenLabs APIs via direct HTTPS (no SDK requirement), with clear auth, safety, and workflow guidance.

## Best fit
- You need text-to-speech or speech-to-speech conversion.
- You want realtime speech-to-text with low latency.
- You prefer direct HTTP calls with predictable outputs.

## Not a fit
- You require a full SDK integration and helpers.
- You need full conversational agents beyond audio I/O.

## Quick orientation
- Read `references/elevenlabs-authentication.md` for API keys and single-use tokens.
- Read `references/elevenlabs-text-to-speech.md` for TTS endpoints and payloads.
- Read `references/elevenlabs-speech-to-speech.md` for voice conversion.
- Read `references/elevenlabs-speech-to-text-realtime.md` for realtime STT WebSocket.
- Read `references/elevenlabs-text-to-dialogue.md` for multi-voice dialogue output.
- Read `references/elevenlabs-voices-models.md` for voice IDs and model discovery.
- Read `references/elevenlabs-safety-and-privacy.md` for zero-retention and safety rules.

## Required inputs
- API key (xi-api-key) or a single-use token when needed.
- Voice IDs and model IDs for your target use case.
- Output format choice (audio codec/sample rate/bitrate).

## Expected output
- A clear workflow plan, endpoint checklist, and operational guardrails.

## Operational notes
- Keep a strict allowlist for downstream destinations of audio output.
- Cache voice IDs and model IDs server-side.
- Keep payloads small and retry with backoff on throttling.

## Security notes
- Never log API keys or tokens.
- Use single-use tokens for client-side access.
