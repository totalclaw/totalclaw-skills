---
name: ask-council
version: 1.0.3
description: |
  直接通过 Telegram/chat 向 LLM 委员会提出问题 — 获取主席的综合报告
  无需打开 Web UI 即可回答。快速、无头访问多模型共识。
description_en: "Ask the LLM Council a question directly via Telegram/chat — get the Chairman's synthesized report without opening the Web UI. Fast, headless access to multi-model consensus."
description_ar: "اطرح سؤالًا مباشرة على لجنة LLM عبر Telegram/chat — واحصل على تقرير الرئيس التجميعي للإجابة دون فتح واجهة الويب. وصول سريع وبلا واجهة إلى إجماع النماذج المتعددة."
description_ms: "Ajukan soalan kepada jawatankuasa LLM terus melalui Telegram/chat — dapatkan laporan komprehensif pengerusi tanpa membuka Web UI untuk dijawab. Akses pantas dan tanpa kepala kepada konsensus berbilang model."
description_vi: "Đặt câu hỏi trực tiếp cho hội đồng LLM qua Telegram/chat — nhận báo cáo tổng hợp của chủ tịch mà không cần mở Web UI. Truy cập nhanh, không giao diện, tới đồng thuận đa mô hình."
slash_command: /council
metadata: {"category":"productivity","tags":["llm","council","quick","telegram","cli"],"repo":"https://github.com/jeadland/llm-council"}
---

# Ask Council — Quick Headless Access

Get LLM Council's synthesized answer without leaving your chat.

## Usage

```
/council Should I invest in Tesla right now?
```

Returns the **Chairman's synthesized answer** after all models have debated.

## How It Works

1. Sends your question to the LLM Council backend
2. Waits for Stage 1 (all models respond)
3. Waits for Stage 2 (models rank each other)
4. Returns Stage 3 (Chairman's final synthesis)

**Takes 30-60 seconds** — models need time to deliberate.

## Prerequisites

LLM Council backend must be running:
```
/install-llm-council
```

## Two Ways to Use LLM Council

| Mode | Best For | Command |
|------|----------|---------|
| **Quick answer** (this skill) | Fast decisions, mobile, casual questions | `/council "question"` |
| **Full discussion** (web UI) | Deep research, exploring disagreements, seeing all model responses | `/install-llm-council` then open browser |

## Example

**Input:**
```
/council Is Python or Go better for a new microservice?
```

**Output:**
```
Council is deliberating... (this may take 30-60s)
................

═══════════════════════════════════════════════════════════════
                    CHAIRMAN'S ANSWER
═══════════════════════════════════════════════════════════════

Based on the council's deliberation, Python is recommended for rapid 
prototyping and team velocity, while Go excels for high-throughput 
services where performance is critical...

═══════════════════════════════════════════════════════════════

View full discussion: http://10.0.1.184:5173
```

## Agent Instructions

When user says `/council <question>` or "ask council":

```bash
bash ~/.openclaw/skills/ask-council/ask-council.sh "<question>"
```

The script handles:
- Creating a conversation
- Starting the council run
- Polling until complete
- Extracting the chairman's answer
- Showing progress dots while waiting

## Files

| File | Purpose |
|------|---------|
| `SKILL.md` | Documentation |
| `ask-council.sh` | Main script — queries API and returns answer |
| `_meta.json` | Skill metadata |

## Notes

- Timeout: 120 seconds
- If backend isn't running, suggests starting it
- Always includes link to full web UI for detailed exploration
- Creates a new conversation each time (no history)
