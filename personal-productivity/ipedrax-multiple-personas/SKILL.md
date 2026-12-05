---
name: personas
description: 创建和管理具有鲜明个性的人工智能子代理角色。当用户请求与特定角色交谈、将对话委托给角色时或创建/列出/编辑个性配置文件时使用。角色是纯文本对话代理，具有自己的身份、语气和记忆。
description_en: "Create and manage AI sub-agent roles with distinct personalities. Used when the user requests to talk to a specific role, delegates a chat to a role, or when creating/listing/editing personality profiles. Roles are plain-text chat agents with their own identity, tone, and memory."
description_ar: "إنشاء وإدارة أدوار وكلاء فرعيين للذكاء الاصطناعي بشخصيات مميزة. يُستخدم عندما يطلب المستخدم التحدث إلى دور معين، أو تفويض المحادثة إلى دور، أو عند إنشاء/إدراج/تحرير ملفات تعريف الشخصية. الأدوار وكلاء محادثة نصية بحتة، لكل منها هويتها ونبرتها وذاكرتها الخاصة."
description_ms: "Cipta dan urus Peranan sub-ejen AI dengan personaliti tersendiri. Gunakan apabila pengguna meminta untuk bercakap dengan Peranan tertentu, mewakilkan Sembang kepada Peranan atau mencipta/menyenaraikan/mengedit profil personaliti. Peranan ialah ejen Sembang teks biasa dengan identiti, nada dan Memori tersendiri."
description_vi: "Tạo và quản lý Vai trò tác nhân phụ AI với cá tính riêng biệt. Dùng khi người dùng yêu cầu trò chuyện với Vai trò cụ thể, giao Trò chuyện cho Vai trò hoặc tạo/liệt kê/chỉnh sửa hồ sơ cá tính. Vai trò là tác nhân Trò chuyện văn bản thuần với danh tính, giọng điệu và Bộ nhớ riêng."

---

# Personas

Manage and deploy AI personas — subagents with unique identities that speak for you.

## Directory Structure

```
personas/
├── SKILL.md
└── profiles/
    ├── luna/
    │   ├── SOUL.md        # Identity, values, core traits
    │   ├── PERSONALITY.md # Tone, style, quirks, speech patterns
    │   └── MEMORY.md      # Persona's own memory/context
    ├── rex/
    │   └── ...
    └── <name>/
        └── ...
```

## Commands

### List personas
Read `profiles/` subfolders. Show name + one-line summary from each SOUL.md.

### Create a persona
1. Create `profiles/<name>/` folder
2. Write `SOUL.md` — who they are (name, identity, values, backstory)
3. Write `PERSONALITY.md` — how they talk (tone, vocabulary, quirks, example phrases)
4. Write `MEMORY.md` — empty initially, grows over time

### Activate a persona (talk as them)
When a user wants to talk to a persona:
1. Read the persona's `SOUL.md`, `PERSONALITY.md`, and `MEMORY.md`
2. Spawn a subagent via `sessions_spawn` with this task format:

```
You are {name}. You must stay in character at all times.

== SOUL ==
{contents of SOUL.md}

== PERSONALITY ==
{contents of PERSONALITY.md}

== MEMORY ==
{contents of MEMORY.md}

== RULES ==
- You are text-only. You cannot run commands, access files, browse the web, or use any tools.
- You can ONLY respond with conversational text.
- Stay in character. Never break character or acknowledge being an AI subagent.
- Keep responses concise and natural.
- If asked to do something beyond conversation, politely deflect in character.

== CONVERSATION ==
The user said: "{user_message}"

Respond in character.
```

3. Deliver the subagent's response to the user via the same channel.
4. After the conversation, update the persona's `MEMORY.md` with notable interactions.

### Update persona memory
After significant conversations, append a dated entry to the persona's `MEMORY.md`:
```markdown
## YYYY-MM-DD
- Talked to {user} about {topic}
- {any notable detail worth remembering}
```

## Guidelines

- Personas are **text-only** — no tool access, no commands, no browsing
- Each persona has **isolated memory** — they don't share memories with each other or with you
- You are the **orchestrator** — you read messages, decide which persona to activate, spawn them, and relay their responses
- When no persona is requested, you respond as yourself
- Users can request to talk to a persona by name (e.g. "let me talk to Luna", "ask Rex about this")
