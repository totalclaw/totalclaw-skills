---
name: gemini
description: Gemini CLI for one-shot Q&A, summaries, and generation.
description_zh: "Gemini CLI，用于一次性问答、摘要和生成。"
description_ar: "Gemini CLI لأسئلة وأجوبة لمرة واحدة، والملخصات، والتوليد."
description_ms: "Gemini CLI untuk soal jawab sekali jalan, ringkasan, dan penjanaan."
description_vi: "Gemini CLI cho hỏi đáp một lần, tóm tắt và tạo nội dung."
homepage: https://ai.google.dev/
metadata: {"clawdbot":{"emoji":"♊️","requires":{"bins":["gemini"]},"install":[{"id":"brew","kind":"brew","formula":"gemini-cli","bins":["gemini"],"label":"Install Gemini CLI (brew)"}]}}
---

# Gemini CLI

Use Gemini in one-shot mode with a positional prompt (avoid interactive mode).

Quick start
- `gemini "Answer this question..."`
- `gemini --model <name> "Prompt..."`
- `gemini --output-format json "Return JSON"`

Extensions
- List: `gemini --list-extensions`
- Manage: `gemini extensions <command>`

Notes
- If auth is required, run `gemini` once interactively and follow the login flow.
- Avoid `--yolo` for safety.
