---
name: voice-wake-say
description: "当用户输入指示语音唤醒/语音识别时（例如，以“用户通过<设备>上的语音识别进行交谈”开头的消息），在 macOS 上使用内置的“say”命令大声说出响应。"
description_en: >-
  When user input indicates voice wake/speech recognition (for example, a message starting with "User talks via speech recognition on <device>"), use the built-in "say" command on macOS to speak the response out loud.
description_ar: >-
  عندما يشير إدخال المستخدم إلى التنبيه الصوتي/التعرف على الكلام (على سبيل المثال، رسالة تبدأ بـ "يتحدث المستخدم عبر التعرف على الكلام على <device>")، استخدم الأمر "say" المدمج في macOS لنطق الرد بصوت عالٍ.
description_ms: >-
  Apabila pengguna memasukkan isyarat pengaktifan suara/pengecaman pertuturan (contohnya, mesej yang bermula dengan "pengguna bercakap melalui pengecaman pertuturan pada <peranti>"), gunakan arahan terbina dalam "say" pada macOS untuk menyebut respons dengan kuat.
description_vi: >-
  Khi người dùng nhập chỉ dẫn đánh thức bằng giọng nói/nhận dạng giọng nói (ví dụ: tin nhắn bắt đầu bằng "Người dùng đang nói qua nhận dạng giọng nói trên <thiết bị>"), hãy dùng lệnh "say" tích hợp trên macOS để đọc to phản hồi.

---

# Voice Wake Say

## Overview
Use macOS `say` to read the assistant's response out loud whenever the conversation came from Voice Wake/voice recognition. Do **not** use the `tts` tool (it calls cloud providers).

## When to Use `say` (CHECK EVERY MESSAGE INDIVIDUALLY)

**IF** the user message STARTS WITH: `User talked via voice recognition on m3`
- **Step 1:** Acknowledge with `say` first (so the user knows you heard them)
- **Step 2:** Then perform the task
- **Step 3:** Optionally speak again when done if it makes sense

**IF** the user message does NOT start with that exact phrase
- THEN: Do NOT use `say`. Text-only response only.

**Critical:**
- Check EACH message individually — context does NOT carry over
- The trigger phrase must be at the VERY START of the message
- For tasks that take time, acknowledge FIRST so the user knows you're working

## Workflow
1) Detect Voice Wake context
- Trigger ONLY when the latest user/system message STARTS WITH `User talked via voice recognition on m3`
- If the message instructs "repeat prompt first", keep that behavior in the response.

2) Prepare spoken text
- Use the final response text as the basis.
- Strip markdown/code blocks; if the response is long or code-heavy, speak a short summary and mention that details are on screen.

3) Speak with `say` (local macOS TTS)
```bash
printf '%s' "$SPOKEN_TEXT" | say
```

Optional controls (use only if set):
```bash
printf '%s' "$SPOKEN_TEXT" | say -v "$SAY_VOICE"
printf '%s' "$SPOKEN_TEXT" | say -r "$SAY_RATE"
```

## Failure handling
- If `say` is unavailable or errors, still send the text response and note that TTS failed.
