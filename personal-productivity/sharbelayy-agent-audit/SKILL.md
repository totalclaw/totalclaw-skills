---
name: agent-audit
description: |
  审核您的 AI 代理设置的性能、成本和投资回报率。扫描 OpenClaw 配置、cron 作业、
  会话历史记录和模型使用情况以发现浪费并建议优化。
  可与任何模型提供商（Anthropic、OpenAI、Google、xAI 等）合作。
  在以下情况下使用：(1) 用户说“审核我的代理”、“优化我的成本”、“我在 AI 上是否超支”、
  “检查我的模型使用情况”、“代理审核”、“成本优化”、（2）用户想知道哪些
  cron 作业是昂贵还是便宜，(3) 用户想要模型任务匹配建议，
  (4) 用户想要对其代理设置进行 ROI 分析，(5) 用户说“我在哪里浪费了代币”。
description_en: >-
  Audit your AI agent setup's performance, cost, and ROI. Scan OpenClaw configs, cron jobs, session history, and model usage to find waste and suggest optimizations. Works with any model provider (Anthropic, OpenAI, Google, xAI, etc.). Use when: (1) the user says "audit my agent", "optimize my costs", "am I overspending on AI", "check my model usage", "agent audit", "cost optimization", (2) the user wants to know which cron jobs are expensive or cheap, (3) the user wants model-task matching suggestions, (4) the user wants an ROI analysis of their agent setup, (5) the user says "where am I wasting tokens".
description_ar: >-
  مراجعة أداء إعداد وكيل الذكاء الاصطناعي الخاص بك وتكلفته وعائد استثماره. افحص إعدادات OpenClaw، ومهام cron، وسجل الجلسات، واستخدام النماذج لاكتشاف الهدر واقتراح التحسينات. يعمل مع أي مزود نموذج (Anthropic، OpenAI، Google، xAI، إلخ). استخدمها في الحالات التالية: (1) يقول المستخدم "راجع وكيلي"، "حسّن تكلفتي"، "هل أنفق أكثر من اللازم على الذكاء الاصطناعي"، "افحص استخدام النماذج لدي"، "مراجعة الوكيل"، "تحسين التكلفة"، (2) يريد المستخدم معرفة مهام cron المكلفة أو الرخيصة، (3) يريد المستخدم اقتراحات لمطابقة المهام بالنماذج، (4) يريد المستخدم تحليل عائد الاستثمار لإعداد وكيله، (5) يقول المستخدم "أين أهدرت الرموز".
description_ms: >-
  Semak prestasi, kos dan ROI Tetapan ejen AI anda. Imbas konfigurasi OpenClaw, kerja cron, sejarah Sesi dan penggunaan model untuk menemui pembaziran dan cadangkan pengoptimuman. Berfungsi dengan mana-mana penyedia model (Anthropic, OpenAI, Google, xAI, dll.). Gunakan apabila: (1) pengguna berkata "semak ejen saya", "optimumkan kos saya", "adakah saya berbelanja berlebihan pada AI", "periksa penggunaan model saya", "semakan ejen", "pengoptimuman kos", (2) pengguna ingin tahu kerja cron mana yang mahal atau murah, (3) pengguna mahukan cadangan padanan tugas model, (4) pengguna mahukan analisis ROI untuk Tetapan ejen mereka, (5) pengguna berkata "di mana saya membazirkan token".
description_vi: >-
  Đánh giá hiệu suất, chi phí và ROI của Cài đặt tác nhân AI của bạn. Quét cấu hình OpenClaw, tác vụ cron, lịch sử Phiên và mức sử dụng mô hình để phát hiện lãng phí và đề xuất tối ưu hóa. Hoạt động với mọi nhà cung cấp mô hình (Anthropic, OpenAI, Google, xAI, v.v.). Dùng khi: (1) người dùng nói "đánh giá tác nhân của tôi", "tối ưu chi phí của tôi", "tôi có chi quá nhiều cho AI không", "kiểm tra mức sử dụng mô hình của tôi", "đánh giá tác nhân", "tối ưu chi phí", (2) người dùng muốn biết tác vụ cron nào đắt hay rẻ, (3) người dùng muốn gợi ý ghép mô hình với tác vụ, (4) người dùng muốn phân tích ROI cho Cài đặt tác nhân của mình, (5) người dùng nói "tôi lãng phí token ở đâu".

---

# Agent Audit

Scan your entire OpenClaw setup and get actionable cost/performance recommendations.

## What This Skill Does

1. **Scans config** — reads OpenClaw config to map models to agents/tasks
2. **Analyzes cron history** — checks every cron job's model, token usage, runtime, success rate
3. **Classifies tasks** — determines complexity level of each task
4. **Calculates costs** — per agent, per cron, per task type using provider pricing
5. **Recommends changes** — with confidence levels and risk warnings
6. **Generates report** — markdown report with specific savings estimates

## Running the Audit

```bash
python3 {baseDir}/scripts/audit.py
```

Options:
```bash
python3 {baseDir}/scripts/audit.py --format markdown    # Full report (default)
python3 {baseDir}/scripts/audit.py --format summary     # Quick summary only
python3 {baseDir}/scripts/audit.py --dry-run             # Show what would be analyzed
python3 {baseDir}/scripts/audit.py --output /path/to/report.md  # Save to file
```

## How It Works

### Phase 1: Discovery
- Read OpenClaw config (`~/.openclaw/openclaw.json` or similar)
- List all cron jobs and their configurations
- List all agents and their default models
- Detect provider (Anthropic, OpenAI, Google, xAI) from model names

### Phase 2: History Analysis
- Pull cron job run history (last 7 days by default)
- Calculate per-job: avg tokens, avg runtime, success rate, model used
- Pull session history where available
- Calculate total token spend by model tier

### Phase 3: Task Classification
Classify each task into complexity tiers:

| Tier | Examples | Recommended Models |
|------|----------|-------------------|
| **Simple** | Health checks, status reports, reminders, notifications | Cheapest tier (Haiku, GPT-4o-mini, Flash, Grok-mini) |
| **Medium** | Content drafts, research, summarization, data analysis | Mid tier (Sonnet, GPT-4o, Pro, Grok) |
| **Complex** | Coding, architecture, security review, nuanced writing | Top tier (Opus, GPT-4.5, Ultra, Grok-2) |

Classification signals:
- **Simple**: Short output (<500 tokens), low thinking requirement, repetitive pattern, status/health tasks
- **Medium**: Medium output, some reasoning needed, creative but templated, research tasks
- **Complex**: Long output, multi-step reasoning, code generation, security-critical, tasks that previously failed on weaker models

### Phase 4: Recommendations
For each task where the model tier doesn't match complexity:

```
⚠️ RECOMMENDATION: Downgrade "Knox Bot Health Check" from opus to haiku
   Current: anthropic/claude-opus-4 ($15/M input, $75/M output)
   Suggested: anthropic/claude-haiku ($0.25/M input, $1.25/M output)
   Reason: Simple status check averaging 300 output tokens
   Estimated savings: $X.XX/month
   Risk: LOW — task is simple pattern matching
   Confidence: HIGH
```

### Safety Rules — NEVER Recommend Downgrading:
- Coding/development tasks
- Security reviews or audits
- Tasks that have previously failed on weaker models
- Tasks where the user explicitly chose a higher model
- Complex multi-step reasoning tasks
- Anything the user flagged as critical

### Phase 5: Report Generation
Output a clean markdown report with:
1. **Overview** — total agents, crons, monthly spend estimate
2. **Per-agent breakdown** — model, usage, cost
3. **Per-cron breakdown** — model, frequency, avg tokens, cost
4. **Recommendations** — sorted by savings potential
5. **Total potential savings** — monthly estimate
6. **One-liner config changes** — exact model strings to swap

## Model Pricing Reference

See [references/model-pricing.md](references/model-pricing.md) for current pricing across all providers.
Update this file when prices change.

## Task Classification Details

See [references/task-classification.md](references/task-classification.md) for detailed heuristics
on how tasks are classified into complexity tiers.

## Important Notes

- This skill is **read-only** — it never changes your config automatically
- All recommendations include risk levels and confidence scores
- When unsure about a task's complexity, it defaults to keeping the current model
- The audit should be re-run periodically (monthly) as usage patterns change
- Token counts are estimates based on cron history — actual costs depend on your provider's billing
