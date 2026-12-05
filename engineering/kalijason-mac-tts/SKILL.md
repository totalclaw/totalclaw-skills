---
name: mac-tts
description: 使用 macOS 内置的“say”命令进行文本转语音。用于语音通知、音频警报、大声朗读文本或通过 Mac 扬声器宣布消息。支持中文（普通话）、英语、日语等多种语言。
description_en: >-
  Use the macOS built-in "say" command for text-to-speech. Use for voice notifications, audio alerts, reading text aloud, or announcing messages through your Mac speakers. Supports Chinese (Mandarin), English, Japanese and other languages.
description_ar: >-
  استخدم الأمر macOS المدمج في "say" لتحويل النص إلى كلام. يُستخدم للإشعارات الصوتية، أو التنبيهات الصوتية، أو قراءة النص بصوت عالٍ، أو الإعلان عن الرسائل من خلال مكبرات صوت Mac. يدعم اللغة الصينية (الماندرين)، والإنجليزية، واليابانية، وغيرها من اللغات.
description_ms: >-
  Gunakan arahan terbina dalam "say" macOS untuk penukaran teks ke pertuturan. Untuk pemberitahuan suara, isyarat audio, membaca teks dengan kuat atau mengumumkan mesej melalui pembesar suara Mac. Menyokong pelbagai bahasa termasuk Cina (Mandarin), Inggeris, Jepun dan lain-lain.
description_vi: >-
  Sử dụng lệnh "say" tích hợp của macOS để chuyển văn bản thành giọng nói. Dùng cho thông báo bằng giọng nói, cảnh báo âm thanh, đọc to văn bản hoặc thông báo tin nhắn qua loa Mac. Hỗ trợ nhiều ngôn ngữ như tiếng Trung (Quan Thoại), tiếng Anh, tiếng Nhật, v.v.

---

# mac-tts

Use macOS built-in `say` command for text-to-speech output through system speakers.

## Basic Usage

```bash
say "Hello, this is a test"
```

## With Voice Selection

```bash
say -v "Meijia" "你好，這是測試"      # 台灣中文 (推薦)
say -v "Tingting" "你好，这是测试"    # 簡體中文
say -v "Samantha" "Hello world"       # 英文
```

## Common Chinese Voices (zh_TW)

| Voice | Description |
|-------|-------------|
| Meijia | 美佳 - 自然女聲 (推薦) |
| Flo | 年輕女聲 |
| Eddy | 男聲 |
| Reed | 男聲 |
| Sandy | 女聲 |
| Shelley | 女聲 |

## List All Available Voices

```bash
say -v "?"                           # 全部語音
say -v "?" | grep zh_TW              # 只列台灣中文
```

## Volume Control

Check/adjust system volume before speaking:

```bash
# Check current volume (0-100) and mute status
osascript -e "output volume of (get volume settings)"
osascript -e "output muted of (get volume settings)"

# Unmute
osascript -e "set volume without output muted"

# Set volume (0-100)
osascript -e "set volume output volume 70"
```

## Use Cases

- **通知**: `say -v "Meijia" "外送到了"`
- **提醒**: `say -v "Meijia" "會議即將開始"`
- **警告**: `say -v "Meijia" "注意，有新的緊急訊息"`

## Notes

- Runs synchronously (blocks until speech completes)
- Add `&` for async: `say "message" &`
- Works only on macOS
