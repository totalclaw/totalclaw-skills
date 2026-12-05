---
name: ai-writing-humanizer
description: 在发送之前，自动从面向用户的散文中去除人工智能写作模式和常用短语。在准备较长的文本时使用，以确保自然、人性化的语气，而没有明显的人工智能提示。
description_en: "Automatically strip AI writing patterns and common phrases from user-facing prose before sending. Use when preparing longer texts to ensure a natural, human tone without overt AI cues."
description_ar: "قم بإزالة أنماط الكتابة والعبارات الشائعة التي تعمل بالذكاء الاصطناعي تلقائيًا من النثر الذي يواجه المستخدم قبل الإرسال. استخدمه عند إعداد نصوص أطول لضمان نغمة بشرية طبيعية دون إشارات الذكاء الاصطناعي العلنية."
description_ms: "Sebelum menghantar, buang secara automatik corak penulisan AI dan frasa biasa daripada prosa yang menghadap pengguna. Digunakan semasa menyediakan teks yang panjang untuk memastikan nada semula jadi dan berperikemanusiaan, tanpa petunjuk AI yang jelas."
description_vi: "Tự động loại bỏ các mẫu văn phong AI và cụm từ thường gặp khỏi văn bản hướng tới người dùng trước khi gửi. Dùng khi chuẩn bị văn bản dài để đảm bảo giọng điệu tự nhiên, giống con người mà không có dấu hiệu AI rõ ràng."

---

# AI Writing Humanizer

Provide a cleaned, human-sounding version of input text by removing or rewriting common AI-generated writing patterns. Load this skill automatically for any user-facing prose longer than ~150 words.

## Patterns Covered

- Overuse of hedging phrases: "At the end of the day", "It's worth noting", "It is important to remember"
- Stock transitions and signposts: "First", "Secondly", "Finally"
- Structural markers: em dashes (—), parentheses for side notes, bullet-like serial lists
- Predictable rule-of-three constructs: "X, Y, and Z" used as checklist language
- Passive voice sections flagged by "was", "were", "has been"
- Performed authenticity cues: "I hope this helps", "Let me know if you have any questions"

## Usage

1. Pass input text to `scripts/humanize.py --input text.txt --output cleaned.txt`.
2. For integrations, import `humanize_text()` from the script and apply before sending.

## Bundled Resources

- scripts/humanize.py — Python script implementing regex-based pattern removal and light rewriting
- references/signs-of-ai-writing.md — List of AI writing signs based on Wikipedia
- tests/test_humanizer.py — Regression tests to detect patterns
