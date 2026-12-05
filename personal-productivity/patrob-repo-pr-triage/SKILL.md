---
name: pr-triage
description: |
  使用基于视觉的评分对 GitHub PR 和问题进行分类。当用户想要根据其项目的使命和价值观对开放的拉取请求或问题进行优先级排序、评分、审查、重复数据删除或批量处理时使用。支持入职（采访存储库所有者以构建愿景文档）、扫描（使用标题对 PR 进行评分）和报告（生成可操作的降价报告）。通过 gh CLI 与任何 GitHub 存储库配合使用。
description_en: "Triage GitHub PRs and issues using vision-based scoring. Use when the user wants to prioritize, score, review, deduplicate, or batch-process open pull requests or issues based on their project's mission and values. Supports onboarding (interview the repository owner to build a vision document), scanning (score PRs using titles), and reporting (generate actionable markdown reports). Works with any GitHub repository via gh CLI."
description_ar: "استخدم التقييم القائم على الرؤية لتصنيف طلبات السحب (PR) والمسائل في GitHub. استخدمه عندما يريد المستخدم ترتيب أولويات طلبات السحب أو المسائل المفتوحة أو تقييمها أو مراجعتها أو إزالة تكرارها أو معالجتها دفعةً واحدة وفقًا لمهمة مشروعه وقيمه. يدعم الإعداد (مقابلة مالك المستودع لبناء وثيقة الرؤية) والمسح (تقييم طلبات السحب باستخدام العناوين) والتقارير (إنشاء تقارير Markdown قابلة للتنفيذ). يعمل مع أي مستودع GitHub عبر gh CLI."
description_ms: "Gunakan penarafan berasaskan visual untuk mengelaskan PR dan isu GitHub. Gunakan apabila pengguna ingin mengutamakan, menilai, menyemak, menyahduplikasi atau memproses secara pukal permintaan tarik atau isu terbuka berdasarkan misi dan nilai projek mereka. Menyokong onboarding (menemu bual pemilik repositori untuk membina dokumen visi), pengimbasan (menilai PR menggunakan tajuk) dan pelaporan (menjana laporan penurunan harga yang boleh diambil tindakan). Berfungsi dengan mana-mana repositori GitHub melalui gh CLI."
description_vi: "Phân loại PR và vấn đề GitHub bằng cách chấm điểm dựa trên hình ảnh. Sử dụng khi người dùng muốn ưu tiên, chấm điểm, xem xét, loại bỏ trùng lặp hoặc xử lý hàng loạt các yêu cầu kéo hoặc vấn đề đang mở dựa trên sứ mệnh và giá trị của dự án. Hỗ trợ giới thiệu (phỏng vấn chủ sở hữu kho lưu trữ để xây dựng tài liệu tầm nhìn), quét (chấm điểm PR bằng tiêu đề) và báo cáo (tạo báo cáo giảm giá có thể hành động). Hoạt động với bất kỳ kho lưu trữ GitHub nào thông qua gh CLI."

---

# PR Triage

Score and prioritize GitHub PRs against a project's vision document. Three-step workflow: onboard, scan, report.

## Quick Start

```bash
# 1. Onboard: gather repo context, interview the owner
python3 scripts/onboard.py https://github.com/owner/repo --output-dir ./triage-config

# 2. Scan: score open PRs against the vision
python3 scripts/scan.py https://github.com/owner/repo ./triage-config/vision.md --output scores.json

# 3. Report: generate markdown triage reports
python3 scripts/report.py scores.json --output-dir ./triage-reports
```

## Workflow

### Step 1: Onboard (one-time per repo)

Run `scripts/onboard.py` with a GitHub repo URL. It fetches the README, CONTRIBUTING.md, recent releases, and repo metadata via `gh` CLI, then outputs an interview prompt.

Use the interview prompt to ask the repo owner these questions:

**Identity & Mission:**
1. In one sentence, what is this project and who is it for?
2. What problem does it solve that alternatives do not?
3. What are your 3-5 non-negotiable principles?

**Priorities:**
4. Rank contribution areas by importance: security, bugs, features, performance, docs, tests, refactoring
5. What types of PRs would you auto-reject?
6. What types of PRs would you fast-track?

**Red/Green Flags:**
7. What patterns signal low-quality contributions?
8. What makes you excited to review a PR?
9. Specific areas where you want help?

**Context:**
10. Growth mode, maintenance mode, or transitioning?
11. Upcoming milestones affecting prioritization?
12. How do you handle breaking changes?

After the interview, generate two files in the output directory:
- `vision.md` - Project mission, identity, priorities, alignment signals
- `rubric.md` - Scoring rubric customized from `references/rubric-template.md`

### Step 2: Scan (run per triage session)

Run `scripts/scan.py` with the repo URL and vision doc path. It:
- Fetches open PRs via `gh pr list` (title, body, labels, stats, author, date)
- Applies rule-based scoring: base 50, with positive/negative modifiers
- Detects potential duplicates via title similarity
- Outputs JSON with scores, reasoning, and distribution

The scan uses heuristic scoring (keyword matching, diff size, test mentions). For deeper analysis, read the JSON output and apply additional LLM reasoning to ambiguous PRs (scores 40-60).

Options:
- `--count N` - Number of PRs to fetch (default: 100)
- `--output file.json` - Save to file instead of stdout

### Step 3: Report (run after scan)

Run `scripts/report.py` with the scan JSON. It generates four markdown files:
- `prioritize.md` - PRs scoring 80+ (fast-track for review)
- `review.md` - PRs scoring 50-79 (standard queue)
- `close.md` - PRs scoring below 50 (likely close or request changes)
- `summary.md` - Distribution, top 3, patterns, duplicates, active authors

## Scoring Overview

Base score: 50. Key modifiers:

| Signal | Points |
|--------|--------|
| Security fix | +20 |
| Bug fix with tests | +10 |
| Core functionality improvement | +10 |
| Performance (measured) | +8 |
| Small focused diff | +5 |
| Has tests | +5 |
| Spam/promotion | -30 |
| Unwanted dependency | -25 |
| Large diff, no tests | -15 |
| No description | -5 |

Full rubric: `references/rubric-template.md`
Example vision doc: `references/example-vision.md`

## Recurring Triage via Cron

Set up a cron job to scan weekly:

```
description: Weekly PR triage for owner/repo
schedule: "0 9 * * MON"
model: anthropic/claude-sonnet-4-20250514
channel: telegram
```

Cron prompt: "Run pr-triage scan on https://github.com/owner/repo using ./triage-config/vision.md, generate reports, and send the summary."

## Requirements

- `gh` CLI installed and authenticated (`gh auth login`)
- Python 3.10+
- No additional Python packages needed (stdlib only)
