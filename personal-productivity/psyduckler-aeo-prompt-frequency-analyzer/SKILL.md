---
name: aeo-prompt-frequency-analyzer
description: 通过使用 Google 搜索基础多次运行并报告频率分布，分析 Gemini 在回答提示时使用的搜索查询。在调查 AEO 查询模式、了解 AI 模型如何在网络上搜索某个主题或研究 AI 触发的搜索查询的概率性质时使用。
description_en: "Analyze the search queries used by Gemini in answering prompts by running multiple runs using Google Search Basics and reporting frequency distributions. Use when investigating AEO query patterns, understanding how an AI model searches for a topic on the web, or studying the probabilistic nature of AI-triggered search queries."
description_ar: "قم بتحليل استعلامات البحث المستخدمة بواسطة Gemini في الرد على المطالبات عن طريق تشغيل عمليات تشغيل متعددة باستخدام أساسيات بحث Google وتوزيعات تكرار التقارير. يُستخدم عند التحقق من أنماط استعلام AEO، أو فهم كيفية بحث نموذج الذكاء الاصطناعي عن موضوع ما على الويب، أو دراسة الطبيعة الاحتمالية لاستعلامات البحث التي يتم تشغيلها بواسطة الذكاء الاصطناعي."
description_ms: "Analisis pertanyaan carian yang digunakan oleh Gemini semasa menjawab gesaan dengan menjalankan berbilang kali menggunakan asas Carian Google dan melaporkan taburan kekerapan. Digunakan semasa menyiasat corak pertanyaan AEO, memahami cara model AI mencari topik di web atau mengkaji sifat kebarangkalian pertanyaan carian yang dicetuskan AI."
description_vi: "Phân tích các truy vấn tìm kiếm mà Gemini sử dụng khi trả lời prompt bằng cách chạy nhiều lần với Google Search grounding và báo cáo phân bố tần suất. Dùng khi điều tra mẫu truy vấn AEO, tìm hiểu cách mô hình AI tìm kiếm một chủ đề trên web hoặc nghiên cứu tính xác suất của các truy vấn tìm kiếm do AI kích hoạt."

---

# Prompt Frequency Analyzer

Run a prompt N times against Gemini with Google Search grounding enabled. Collect and report the frequency of search queries Gemini generates across all runs.

## Usage

```bash
GEMINI_API_KEY=$(security find-generic-password -s "nano-banana-pro" -w) \
  python3 scripts/analyze.py "your prompt here" [--runs 10] [--model gemini-2.5-pro] [--concurrency 5] [--output text|json]
```

Run from the skill directory. Resolve `scripts/analyze.py` relative to this SKILL.md.

## Options

- `--runs N` — Number of times to run the prompt (default: 10)
- `--model NAME` — Gemini model to use (default: gemini-2.5-pro)
- `--concurrency N` — Max parallel API calls (default: 5; keep ≤5 to avoid rate limits)
- `--output text|json` — Output format (default: text)

## Output

Reports for each unique search query:
- Frequency percentage (how many runs used that query)
- Raw count
- Top web sources referenced

## Notes

- Gemini API key must be in `GEMINI_API_KEY` env var (stored in macOS Keychain under `nano-banana-pro`)
- Each run is independent — Gemini may use different search queries each time
- Retries failed requests up to 3 times with exponential backoff
- Use `--output json` for programmatic consumption
