---
name: aimlapi-llm-reasoning
description: 通过重试、结构化输出和显式用户代理标头的聊天完成来运行 AIMLAPI LLM 和推理工作流程。当 Codex 需要针对 AIMLAPI 模型进行脚本化提示/推理调用时使用。
description_en: "Runs the AIMLAPI LLM and inference Workflow processes with chat completion with retries, structured output, and explicit user-agent headers. Used when the Codex requires scripted hinting/inference calls against the AIMLAPI model."
description_ar: "تشغيل سير عمل AIMLAPI LLM والاستدلال عبر إكمال الدردشة مع إعادة المحاولة، والإخراج المنظم، ورؤوس وكيل المستخدم الصريحة. يُستخدم عندما يتطلب Codex استدعاءات تلميح/استدلال مكتوبة مقابل نموذج AIMLAPI."
description_ms: "Jalankan LLM dan Aliran Kerja inferens AIMLAPI melalui penyiapan sembang dengan cubaan semula, output berstruktur dan pengepala ejen pengguna eksplisit. Gunakan apabila Codex memerlukan panggilan gesaan/inferens berskrip terhadap model AIMLAPI."
description_vi: "Chạy LLM AIMLAPI và quy trình suy luận qua chat completion với thử lại, đầu ra có cấu trúc và tiêu đề user agent rõ ràng. Dùng khi Codex cần thực hiện các lệnh gọi gợi ý/suy luận theo kịch bản đối với mô hình AIMLAPI."
env:
  - AIMLAPI_API_KEY
primaryEnv: AIMLAPI_API_KEY
---

# AIMLAPI LLM + Reasoning

## Overview

Use `run_chat.py` to call AIMLAPI chat completions with retries, optional API key file fallback, and a `User-Agent` header on every request.

## Quick start

```bash
export AIMLAPI_API_KEY="sk-aimlapi-..."
python3 {baseDir}/scripts/run_chat.py --model aimlapi/openai/gpt-5-nano-2025-08-07 --user "Summarize this in 3 bullets."
```

## Tasks

### Run a basic chat completion

```bash
python3 {baseDir}/scripts/run_chat.py \
  --model aimlapi/openai/gpt-5-nano-2025-08-07 \
  --system "You are a concise assistant." \
  --user "Draft a project kickoff checklist." \
  --user-agent "openclaw-custom/1.0"
```

### Add reasoning parameters

```bash
python3 {baseDir}/scripts/run_chat.py \
  --model aimlapi/openai/gpt-5-nano-2025-08-07 \
  --user "Plan a 5-step rollout for a new chatbot feature." \
  --extra-json '{"reasoning": {"effort": "medium"}, "temperature": 0.3}'
```

### Structured JSON output

```bash
python3 {baseDir}/scripts/run_chat.py \
  --model aimlapi/openai/gpt-5-nano-2025-08-07 \
  --user "Return a JSON array of 3 project risks with mitigation." \
  --extra-json '{"response_format": {"type": "json_object"}}' \
  --output ./out/risks.json
```

## References

- `references/aimlapi-llm.md`: payload and troubleshooting notes.
- `README.md`: changelog-style summary of new instructions.
