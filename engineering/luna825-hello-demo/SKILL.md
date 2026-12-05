---
name: hello-openclaw
description: 一个简单的技能来问候用户并演示基本的 OpenCLAW 技能结构。当您想打招呼或了解技能如何发挥作用时，请使用此功能。
description_en: "A simple Skill to greet the user and demonstrate basic OpenCLAW Skill structures. Use this feature when you want to say hello or learn how Skill works."
description_ar: "مهارة بسيطة لتحية المستخدم وعرض البنية الأساسية لمهارات OpenCLAW. استخدم هذه الميزة عندما تريد إلقاء التحية أو التعرف على كيفية عمل المهارات."
description_ms: "Kemahiran ringkas untuk menyapa pengguna dan menunjukkan struktur Kemahiran OpenCLAW asas. Gunakan ini apabila anda ingin memberi salam atau memahami cara Kemahiran berfungsi."
description_vi: "Một Kỹ năng đơn giản để chào người dùng và minh họa cấu trúc Kỹ năng OpenCLAW cơ bản. Dùng tính năng này khi bạn muốn chào hỏi hoặc tìm hiểu cách Kỹ năng hoạt động."
triggers:
  - test openclaw
  - run test
  - hello test
user-invocable: true
---

# Hello OpenCLAW Skill

This is a simple skill that demonstrates the basic structure of an OpenCLAW skill.

## When to Use

Use this skill when:
- You want to greet someone with a friendly message
- You're learning how OpenCLAW skills work
- You need a starting point for creating new skills

## What This Skill Does

This skill will respond with a friendly greeting message and some basic information about OpenCLAW skills.

## Skill Structure

A basic OpenCLAW skill requires:

1. **SKILL.md** - The main skill file with:
   - YAML frontmatter (name, description)
   - Markdown instructions

2. Optional directories:
   - `scripts/` - Executable code (Python/Bash/etc.)
   - `references/` - Documentation
   - `assets/` - Files for output

## Example Script

You can run the included Python script:

```bash
python scripts/test.py
```

## Example Output

```
Hello! Welcome to OpenCLAW!

This is a demo skill showing how skills work.
Skills can respond to user requests with helpful information.
```

## How to Use

Simply trigger this skill by mentioning "hello" or "hello openclaw" in your conversation.
