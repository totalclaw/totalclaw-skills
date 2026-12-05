---
name: personality-dynamics
description: OpenClaw 代理的动态个性演化。学习交互模式、适应语气和模式切换。
description_en: "OpenClaw Dynamic personality evolution of agents. Learn interaction patterns, adapt to tone, and mode switching."
description_ar: "OpenClaw تطور الشخصية الديناميكية للوكلاء. تعلم أنماط التفاعل، والتكيف مع النغمة، وتبديل الأوضاع."
description_ms: "Evolusi personaliti dinamik untuk ejen OpenClaw. Mempelajari corak interaksi, menyesuaikan nada dan pertukaran mod."
description_vi: "Sự phát triển tính cách động của đại lý OpenClaw. Học các mẫu tương tác, thích ứng giọng điệu và chuyển đổi chế độ."
metadata: { "openclaw": { "requires": { "bins": ["node"], "files": ["SOUL.md", "MEMORY.md"] } } }
---

# Personality Dynamics

Transform your OpenClaw agent from a static assistant into a dynamic companion that learns your preferences and adapts to your communication style.

## What It Does

### 1. Pattern Recognition
Tracks how you interact:
- Communication style (bullet points vs paragraphs)
- Response preferences (autonomous vs ask first)
- Engagement topics (what excites you vs bores you)

### 2. Mode Switching
Explicit personas for different contexts:
- **Professional Mode** — Work communications, formal contexts
- **Creative Mode** — Brainstorming, building, experimental
- **Casual Mode** — Late night, relaxed, friendly banter
- **Focus Mode** — Minimal chatter, maximum efficiency

### 3. Auto-Evolution
Weekly analysis generates suggestions for SOUL.md updates.

## Quick Start

```bash
# Initialize
npx personality-dynamics init

# Generate AI-powered persona
npx personality-dynamics generate
```

## Commands

- `init` - Initialize PERSONA folder
- `generate` - AI-powered persona generation
- `analyze` - Analyze session patterns
- `report` - Weekly evolution report
- `mode [set/get]` - Switch personality modes

## Configuration

Enable via OpenClaw config:

```json
{
  "personality": {
    "enabled": true,
    "evolution_frequency": "weekly"
  }
}
```

## License

MIT
