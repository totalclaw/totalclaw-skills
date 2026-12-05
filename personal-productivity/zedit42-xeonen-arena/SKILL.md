---
name: arena-system
description: 人工智能代理的对抗性自我改进。通过特工与反特工辩论循环减少幻觉。
description_en: "Adversarial self-improvement of artificial intelligence agents. Reducing hallucinations through agent vs. counter-agent debate loops."
description_ar: "التحسين الذاتي العدائي لعملاء الذكاء الاصطناعي. الحد من الهلوسة من خلال حلقات النقاش بين الوكيل والوكيل المضاد."
description_ms: "Penambahbaikan kendiri adversari untuk ejen AI. Mengurangkan halusinasi melalui gelung perdebatan ejen lawan ejen."
description_vi: "Tự cải thiện đối kháng của tác nhân AI. Giảm ảo giác thông qua vòng tranh luận tác nhân và phản tác nhân."

---

# Arena System

Adversarial self-improvement framework for AI agents.

## What it does

Give one agent two personas:
- **Agent** - Does the work, writes reports
- **Anti-Agent** - Questions everything, writes counter-reports

They take turns critiquing each other until you stop them.

## Why use it

AI agents are overconfident. They hallucinate. Arena forces them to question their own outputs by arguing with themselves.

## Setup

```bash
./setup.sh ~/my-arena
```

Creates:
```
my-arena/
├── state.json
├── prompts/agent.md
├── prompts/anti-agent.md
└── outputs/
```

## Usage

Add to HEARTBEAT.md:
1. Read `state.json` → whose turn?
2. Run that persona
3. Write to `outputs/{role}/iteration_N.md`
4. Switch turns, save state

## Config

`state.json`:
```json
{
  "current_turn": "agent",
  "iteration": 0,
  "topic": "my-project",
  "active": true,
  "max_iterations": 10
}
```

## Results

Prevents premature deployments, catches bugs, forces proper validation before going live.
