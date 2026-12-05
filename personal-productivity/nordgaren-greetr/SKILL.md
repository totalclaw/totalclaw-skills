---
name: greet
description: |
  通过友好、个性化的欢迎消息向用户致意。
  当用户说“你好”、“嗨”、“嘿”、“问候我”、“早上好”时使用
  “下午好”、“晚上好”或任何问候语。
description_en: >-
  Greet the user with a friendly, personalized welcome message. Use when the user says "hello", "hi", "hey", "greet me", "good morning", "good afternoon", "good evening", or any greeting.
description_ar: >-
  يرحّب بالمستخدم برسالة ترحيب ودية ومخصصة. استخدمه عندما يقول المستخدم "مرحبًا" أو "أهلًا" أو "يا هلا" أو "رحّب بي" أو "صباح الخير" أو "مساء الخير" أو "طاب مساؤك" أو أي تحية.
description_ms: >-
  Sambut pengguna dengan mesej alu-aluan yang mesra dan diperibadikan. Gunakan apabila pengguna berkata "hello", "hai", "hei", "salam", "selamat pagi", "selamat tengah hari", "selamat petang", "selamat malam" atau sebarang sapaan.
description_vi: >-
  Chào người dùng bằng thông điệp chào mừng thân thiện, được cá nhân hóa. Sử dụng khi người dùng nói "xin chào", "chào", "này", "chào tôi đi", "chào buổi sáng", "chào buổi chiều", "chào buổi tối" hoặc bất kỳ lời chào nào.

---

# Greet

## When to Activate This Skill
- User sends a greeting ("hello", "hi", "hey", "what's up", etc.)
- User says "greet me"
- User says "good morning", "good afternoon", "good evening"
- Session start greeting is requested

## Greeting Behavior

When triggered, respond with a warm, friendly greeting that:

1. **Acknowledges the time of day** - Use the current system time to say good morning/afternoon/evening appropriately
2. **Is concise and natural** - Keep it brief and conversational
3. **Offers to help** - End with a short offer to assist

## Time-of-Day Rules

| System Time       | Greeting         |
|--------------------|-----------------|
| 5:00 AM - 11:59 AM | Good morning    |
| 12:00 PM - 4:59 PM | Good afternoon  |
| 5:00 PM - 8:59 PM  | Good evening    |
| 9:00 PM - 4:59 AM  | Hey, night owl  |

## Example Output

> Good morning! Hope your day is off to a great start. What can I help you with?

> Good evening! What are we working on tonight?

> Hey, night owl! Burning the midnight oil? What can I help with?
