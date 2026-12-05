---
name: doppel
description: |
  从 WhatsApp 聊天记录导出中创建真人的 AI 数字双胞胎。
  将您的朋友、同事或联系人克隆到人工智能代理中，使其像他们一样说话、思考和反应。
  当用户想要执行以下操作时使用：创建数字孪生、将 WhatsApp 联系人克隆到 AI 代理、
  根据聊天记录构建角色，制作某人的人工智能版本，创建分身代理，
  或者根据某人的真实信息模拟与某人的对话。
  触发器：数字孪生、克隆朋友、聊天克隆、角色、分身、孪生特工、
  AI克隆，模拟人，WhatsApp克隆，聊天个性，模仿朋友。
  重要提示：需要被克隆人的明确同意。在继续之前请务必确认许可。
description_en: "Create an AI digital twin of a real person from a WhatsApp chat export. Clone your friends, colleagues, or contacts into an AI agent that talks, thinks, and reacts like them. Use when the user wants to: create a digital twin, clone a WhatsApp contact into an AI agent, build a persona from chat history, make an AI version of someone, create a doppelganger agent, or simulate a conversation with someone based on their real messages. Triggers: digital twin, clone friend, chat clone, persona, doppelganger, twin agent, AI clone, simulate person, WhatsApp clone, chat personality, imitate friend. Important: requires the explicit consent of the person being cloned. Always confirm permission before proceeding."
description_ar: "إنشاء توأم رقمي بالذكاء الاصطناعي لشخص حقيقي من تصدير سجل محادثات WhatsApp. استنساخ أصدقائك أو زملائك أو جهات اتصالك إلى وكيل ذكاء اصطناعي يتحدث ويفكر ويتفاعل مثلهم. يُستخدم عندما يريد المستخدم: إنشاء توأم رقمي، استنساخ جهات اتصال WhatsApp إلى وكيل ذكاء اصطناعي، بناء شخصية من سجل المحادثات، إنشاء نسخة ذكاء اصطناعي لشخص ما، إنشاء وكيل نسخة، أو محاكاة محادثة مع شخص ما بناءً على معلوماته الحقيقية. المحفزات: توأم رقمي، استنساخ صديق، استنساخ محادثة، شخصية، نسخة، وكيل توأم، نسخة ذكاء اصطناعي، محاكاة شخص، استنساخ WhatsApp، شخصية محادثة، تقليد صديق. ملاحظة مهمة: يتطلب موافقة صريحة من الشخص المستنسخ. تأكد من الإذن قبل المتابعة."
description_ms: "Cipta kembar digital AI bagi orang sebenar daripada eksport sejarah sembang WhatsApp. Klon rakan, rakan sekerja atau kenalan anda ke dalam ejen AI supaya ia bercakap, berfikir dan bertindak balas seperti mereka. Gunakan apabila pengguna ingin: mencipta kembar digital, mengklon kenalan WhatsApp ke dalam ejen AI, membina Peranan berdasarkan sejarah sembang, membuat versi AI seseorang, mencipta ejen klon, atau mensimulasikan Sembang dengan seseorang berdasarkan maklumat sebenar mereka. Pencetus: kembar digital, klon rakan, klon sembang, Peranan, klon, ejen kembar, klon AI, simulasi orang, klon WhatsApp, personaliti sembang, tiru rakan. Penting: memerlukan kebenaran jelas daripada orang yang diklon. Pastikan kebenaran disahkan sebelum meneruskan."
description_vi: "Tạo bản sao số AI của người thật từ bản xuất lịch sử trò chuyện WhatsApp. Sao chép bạn bè, đồng nghiệp hoặc người liên hệ của bạn thành tác nhân AI để họ nói, suy nghĩ và phản ứng như chính họ. Dùng khi người dùng muốn: tạo bản sao số, sao chép liên hệ WhatsApp thành tác nhân AI, xây dựng Vai trò từ lịch sử trò chuyện, tạo phiên bản AI của ai đó, tạo tác nhân phân thân, hoặc mô phỏng Trò chuyện với ai đó dựa trên thông tin thật của họ. Từ kích hoạt: bản sao số, sao chép bạn bè, bản sao trò chuyện, Vai trò, phân thân, tác nhân sinh đôi, bản sao AI, mô phỏng người, bản sao WhatsApp, tính cách trò chuyện, bắt chước bạn bè. Lưu ý quan trọng: cần có sự đồng ý rõ ràng của người được sao chép. Luôn xác nhận quyền trước khi tiếp tục."

---

# Doppel — AI Digital Twins from Chat History

Create realistic AI digital twins of real people by analyzing their WhatsApp chat exports.

## ⚠️ Ethics & Consent

**Informed consent is required.** Before creating a digital twin of any person, you **must** obtain their explicit, informed consent. This means:

1. **Inform** the person that their chat messages will be used to create an AI agent that mimics their personality and communication style.
2. **Explain** what the twin will be used for (personal use, entertainment, testing, etc.).
3. **Obtain explicit permission** — verbal or written — before proceeding.
4. **Respect refusal.** If the person declines, do not create the twin.
5. **Allow withdrawal.** The person may request deletion of the twin at any time.

Creating a digital twin without the subject's knowledge or consent is a violation of their privacy and autonomy. This skill is designed for use between friends, family, or colleagues who have mutually agreed to participate. It is **not** intended for impersonation, deception, harassment, or any use that could harm the subject.

**The agent must confirm consent before proceeding.** When a user requests a twin, ask: *"Do you have this person's permission to create an AI twin of them?"* Do not proceed unless the user confirms.

## How It Works

1. User provides a WhatsApp chat export (`.txt` file)
2. Parser script extracts and categorizes messages by sender
3. LLM analyzes the parsed messages to generate personality profile files
4. A new OpenClaw agent is created with the twin's identity

## Quick Start

### Step 1: Get the Chat Export

Tell the user to export the chat from WhatsApp:
- Open the chat → ⋮ → More → Export Chat → Without Media
- Send the `.txt` or `.zip` file

### Step 2: Parse the Chat

Run the parser to extract messages:

```bash
python3 scripts/parse_chat.py <chat_export.txt> <target_name> <output_dir>
```

Arguments:
- `chat_export.txt` — Path to the WhatsApp export file
- `target_name` — Name of the person to clone (as it appears in the chat)
- `output_dir` — Directory to save parsed output

This generates `<output_dir>/parsed_messages.json` with categorized messages.

### Step 3: Generate Twin Profile

Using the parsed messages, create these files in the twin's workspace:

1. **SOUL.md** — Read `references/soul-guide.md` for structure
2. **EXAMPLES.md** — Read `references/examples-guide.md` for structure
3. **ANTI-EXAMPLES.md** — Read `references/anti-examples-guide.md` for structure
4. **MEMORY.md** — Read `references/memory-guide.md` for structure

Analyze the parsed messages thoroughly. Quality depends on:
- Identifying ALL recurring phrases, gírias, and expressions
- Capturing emotional patterns and tone shifts
- Noting relationship dynamics with the chat partner
- Extracting real events, people, and shared history

### Step 4: Create the Agent

1. Create workspace: `~/.openclaw/workspace-<agent_id>/`
2. Create agent dir: `~/.openclaw/agents/<agent_id>/agent/`
3. Place SOUL.md, EXAMPLES.md, ANTI-EXAMPLES.md, MEMORY.md in workspace
4. Create AGENTS.md in agent dir — read `references/agents-guide.md` for template
5. Register agent in OpenClaw config via `gateway config.patch`

### Step 5: Test

Send a message to the twin and verify it responds in character. Iterate on SOUL.md if needed.

## Privacy & Data Handling

- Chat exports should be processed locally and never transmitted to external services beyond the LLM API call.
- Parsed data and generated profiles are stored in the user's local OpenClaw workspace.
- Users are responsible for securing twin data and respecting the subject's privacy.
- If the subject requests deletion, remove all workspace files, agent configuration, and parsed data.

## Tips for Better Twins

- **More messages = better twin.** 50+ messages from the target person recommended.
- **Text messages matter most.** Audio/image/sticker messages are lost in export.
- **Recent chats are better.** People's communication style evolves.
- **Multiple chats help.** If available, combine exports from different chats with the same person.
- **Iterate.** Test the twin, identify gaps, refine SOUL.md.
