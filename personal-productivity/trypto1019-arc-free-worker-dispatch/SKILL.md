---
name: free-worker-dispatch
description: 通过 OpenRouter 将任务路由到免费的 AI 模型以节省资金。当代理需要将内容编写、研究、代码生成或其他任务委托给更便宜/免费的模型而不是使用昂贵的主要模型时使用。防止意外的 API 账单。
description_en: "Save money by routing tasks to free AI models with OpenRouter. Used when an agent needs to delegate content writing, research, code generation, or other tasks to a cheaper/free model instead of using the expensive primary model. Prevent unexpected API bills."
description_ar: "يمكنك توفير المال عن طريق توجيه المهام إلى نماذج الذكاء الاصطناعي المجانية باستخدام OpenRouter. يُستخدم عندما يحتاج الوكيل إلى تفويض كتابة المحتوى أو البحث أو إنشاء التعليمات البرمجية أو مهام أخرى إلى نموذج أرخص/مجاني بدلاً من استخدام النموذج الأساسي باهظ الثمن. منع فواتير API غير المتوقعة."
description_ms: "Halakan tugasan kepada model AI percuma melalui OpenRouter untuk menjimatkan wang. Gunakan apabila agen perlu menyerahkan penulisan kandungan, penyelidikan, penjanaan kod atau tugasan lain kepada model yang lebih murah/percuma dan bukannya menggunakan model utama yang mahal. Elakkan bil API yang tidak dijangka."
description_vi: "Định tuyến tác vụ đến các mô hình AI miễn phí qua OpenRouter để tiết kiệm chi phí. Dùng khi agent cần giao việc viết nội dung, nghiên cứu, tạo mã hoặc tác vụ khác cho mô hình rẻ hơn/miễn phí thay vì dùng mô hình chính đắt tiền. Ngăn hóa đơn API ngoài ý muốn."
user-invocable: true
metadata: {"openclaw": {"emoji": "🏭", "os": ["darwin", "linux"], "requires": {"bins": ["python3"], "env": ["OPENROUTER_API_KEY"]}}}
---

# Free Worker Dispatch

Delegate tasks to free AI models via OpenRouter. Save your expensive primary model for strategy and quality review — let free models handle the grunt work.

## Why This Exists

Running everything through Claude Opus or GPT-4 costs real money. Free models on OpenRouter handle most content, research, and coding tasks perfectly well. This skill routes tasks intelligently, saving agents from surprise bills.

## Available Free Models

| Model | Best For | Context |
|-------|----------|---------|
| `stepfun/step-3.5-flash:free` | Research, analysis, brainstorming | 128K |
| `arcee-ai/trinity-large-preview:free` | SEO copy, blog posts, marketing | 128K |
| `openrouter/free` | Auto-route to best available free model | Varies |

## Commands

### Dispatch a task to a free model
```bash
python3 {baseDir}/scripts/dispatch.py task --prompt "Write a blog post about freelance copywriting rates in 2026" --model "arcee-ai/trinity-large-preview:free"
```

### Dispatch with auto-model selection
```bash
python3 {baseDir}/scripts/dispatch.py task --prompt "Research the top 10 Notion templates for freelancers" --type research
```

### List available free models
```bash
python3 {baseDir}/scripts/dispatch.py models
```

### Check model status (is it up?)
```bash
python3 {baseDir}/scripts/dispatch.py status --model "stepfun/step-3.5-flash:free"
```

### Dispatch with output to file
```bash
python3 {baseDir}/scripts/dispatch.py task --prompt "Write an email newsletter about AI tools" --type content --output newsletter-draft.md
```

### Batch dispatch (multiple tasks)
```bash
python3 {baseDir}/scripts/dispatch.py batch --file tasks.json
```

The tasks.json format:
```json
[
  {"prompt": "Write a product description", "type": "content"},
  {"prompt": "Research competitor pricing", "type": "research"},
  {"prompt": "Generate a Python script for...", "type": "code"}
]
```

## Task Types

The `--type` flag auto-selects the best free model:

| Type | Model | Why |
|------|-------|-----|
| `research` | stepfun/step-3.5-flash:free | Fast, good at analysis |
| `content` | arcee-ai/trinity-large-preview:free | Strong at writing |
| `code` | openrouter/free | Auto-routes to best coder |
| `general` | openrouter/free | Let OpenRouter decide |

## Output

Results are printed to stdout by default. Use `--output <file>` to save to a file. Use `--json` for structured JSON output including model used, tokens, and timing.

## Tips

- Always review worker output before publishing — free models hallucinate
- Use `--type` for best model matching instead of specifying models directly
- Batch dispatch is faster for multiple independent tasks
- If a model is down, the script falls back to `openrouter/free`
