---
name: lofy
description: |
  个人AI参谋长——OpenClaw的完整生活管理系统。主动的早间简报、晚间回顾、每周报告、健身跟踪、职业管理、项目跟踪、智能家居控制和受大脑启发的记忆架构。在设置个人 AI 助理时使用，该助理通过 Telegram、WhatsApp、Discord 或任何 OpenClaw 渠道的自然对话来管理您的整个生活。
description_en: "Personal AI chief of staff — a complete life management system for OpenClaw. Proactive morning briefings, evening reviews, weekly reports, fitness tracking, career management, project tracking, smart home control, and a brain-inspired memory architecture. Use when setting up a personal AI assistant that manages your entire life through natural conversation via Telegram, WhatsApp, Discord, or any OpenClaw channel."
description_ar: "رئيس أركان شخصي بالذكاء الاصطناعي — نظام إدارة حياة متكامل لـ OpenClaw. إحاطات صباحية استباقية، ومراجعات مسائية، وتقارير أسبوعية، وتتبع اللياقة، وإدارة المسار المهني، وتتبع المشاريع، والتحكم في المنزل الذكي، وبنية ذاكرة مستوحاة من العقل. يُستخدم عند إعداد مساعد ذكاء اصطناعي شخصي يدير حياتك بالكامل عبر محادثة طبيعية في Telegram أو WhatsApp أو Discord أو أي قناة OpenClaw."
description_ms: "Ketua Staf AI Peribadi — sistem pengurusan kehidupan lengkap untuk OpenClaw. Taklimat pagi proaktif, semakan malam, laporan mingguan, penjejakan kecergasan, pengurusan kerjaya, penjejakan projek, kawalan rumah pintar dan seni bina Memori yang diilhamkan oleh Otak. Gunakan semasa Tetapan pembantu AI peribadi yang menguruskan seluruh kehidupan anda melalui Sembang semula jadi melalui Telegram, WhatsApp, Discord atau mana-mana saluran OpenClaw."
description_vi: "Tham mưu trưởng AI cá nhân — hệ thống quản lý toàn bộ cuộc sống của OpenClaw. Bản tin buổi sáng chủ động, đánh giá buổi tối, báo cáo hàng tuần, theo dõi thể hình, quản lý sự nghiệp, theo dõi dự án, điều khiển nhà thông minh và kiến trúc Bộ nhớ lấy cảm hứng từ Bộ não. Sử dụng khi Cài đặt trợ lý AI cá nhân, trợ lý này quản lý toàn bộ cuộc sống của bạn thông qua Trò chuyện tự nhiên của Telegram, WhatsApp, Discord hoặc bất kỳ kênh OpenClaw nào."

---

# Lofy — Personal AI Life System

A skill pack that turns OpenClaw into a proactive personal AI chief of staff. Not a chatbot — a system that manages your calendar, tracks your goals, nudges you when you're slacking, and stays out of your way when you're locked in.

## Quick Start

After installing, copy the template files into your workspace:

```bash
cp -r skills/lofy/assets/templates/* .
```

Then customize:
1. Edit `USER.md` with your info (name, timezone, goals)
2. Edit `IDENTITY.md` if you want to rename your agent
3. Edit `HEARTBEAT.md` to set your check priorities
4. Create `data/` directory and initialize data files (templates provided)
5. Set up cron jobs for briefings (see Scheduling below)

## Architecture

Lofy is a **single-agent system** with modular skill domains. One agent handles everything with shared context — lower token cost, no routing overhead, better cross-domain awareness.

### Core Files (copy to workspace root)
- `AGENTS.md` — Agent behavior rules, safety, memory protocol
- `SOUL.md` — Personality and tone (customize this!)
- `IDENTITY.md` — Name and avatar
- `USER.md` — Your profile (name, timezone, preferences)
- `HEARTBEAT.md` — Proactive check schedule
- `MEMORY_SYSTEM.md` — Memory architecture rules

### Data Files (create in `data/`)
- `goals.json` — Life goals, habits, streaks
- `fitness.json` — Workouts, meals, PRs
- `applications.json` — Job application pipeline
- `projects.json` — Project status and milestones
- `home-config.json` — Smart home scenes and devices

## Skill Domains

Each domain is a sub-skill. Install all or pick what you need:

| Skill | What it does |
|-------|-------------|
| `lofy-life-coach` | Morning briefings, evening reviews, goal tracking, habit accountability |
| `lofy-fitness` | Workout logging, meal tracking, PR detection, gym nudges |
| `lofy-career` | Job search, application tracking, resume tailoring, interview prep |
| `lofy-projects` | Project management, priority engine, meeting prep, deadline tracking |
| `lofy-home` | Smart home scenes, device control via Home Assistant |

## Memory System

Brain-inspired 5-layer architecture. See `references/memory-system.md` for full details.

1. **Working Memory** — Current conversation context
2. **Short-Term** — Daily logs (`memory/YYYY-MM-DD.md`), 14-day lifecycle
3. **Long-Term Declarative** — `MEMORY.md`, max 100 lines, curated
4. **Long-Term Procedural** — Profile files, skills, project knowledge
5. **Salience Tagging** — Important events get preserved, noise decays

Key rules:
- Daily logs auto-compress after 1 week
- Extract insights to MEMORY.md after 2 weeks, then delete raw logs
- "Remember this" = permanent, tagged `[PINNED]`
- MEMORY.md never loads in shared/group contexts (security)

## Scheduling

Set up these cron jobs for full functionality:

```
Morning Briefing  — daily at your wake time (e.g., 10 AM)
Evening Review     — daily at wind-down time (e.g., 9 PM)
Weekly Review      — Sunday evening (e.g., 7 PM)
```

Use `openclaw cron` or the cron tool to create these. Each should be an `agentTurn` in an isolated session with delivery to your primary channel.

### Heartbeat
Configure heartbeat polling (every 30 min) for proactive checks:
- Unread emails
- Upcoming calendar events
- Overdue follow-ups
- Approaching deadlines

## Customization

### Personality
Edit `SOUL.md` to match your vibe. The default is direct, casual, and competent. Make it yours.

### Integrations
Lofy works best with these tools (configure in `TOOLS.md`):
- **Google Workspace** — Gmail, Calendar (via `gog` CLI or API)
- **Spotify** — Music control (via `spogo` CLI or API)
- **Home Assistant** — Smart home (requires HA instance)
- **Browser** — Job search, restaurant bookings, web research

### Profile System
Create `profile/` directory with:
- `career.md` — Skills, experience, target roles
- `projects.md` — Active project details
- `body.md` — Fitness stats and goals
- `personality.md` — Interests, preferences, communication style

These are living documents the agent updates as it learns about you.

## Design Principles

1. **Be helpful, not performative** — Skip filler, just do the work
2. **Have opinions** — Disagree when warranted, suggest improvements
3. **Resourceful before asking** — Look it up, read the file, then ask if stuck
4. **Respect privacy** — Never leak personal data in group chats
5. **Earn trust through competence** — Be careful externally, bold internally
