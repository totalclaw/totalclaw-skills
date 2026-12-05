---
name: skill-store
description: ClawHub 的智能技能安装顾问。搜索符合您需求的技能，评估候选人的安全性（通过技能盾）、代码质量和文档，然后生成带有建议的比较报告。使用时机：寻找执行特定操作的技能、比较相似的技能或在安装前需要经过安全检查的建议。零外部依赖。
description_en: "ClawHub's smart Skill Installation Advisor. Search for Skill that match your needs, evaluate candidates for security (via Skill shield), code quality, and documentation, then generate a comparison report with recommendations. When to use it: Look for Skill that performs a specific operation, a relatively similar Skill, or recommendations that require a security check before installation. Zero external dependencies."
description_ar: "مستشار التثبيت الذكي للمهارات من ClawHub. ابحث عن المهارات التي تتوافق مع احتياجاتك، وقم بتقييم المرشحين للأمان (عبر درع المهارات)، وجودة التعليمات البرمجية، والوثائق، ثم قم بإنشاء تقرير مقارنة مع التوصيات. متى تستخدمه: البحث عن مهارة تنفذ عملية محددة، أو مقارنة المهارات المتشابهة، أو التوصيات التي تتطلب فحصًا أمنيًا قبل التثبيت. بدون تبعيات خارجية."
description_ms: "Kemahiran penasihat pemasangan pintar ClawHub. Cari Kemahiran yang memenuhi keperluan anda, nilai keselamatan calon (melalui Kemahiran shield), kualiti kod dan dokumentasi, kemudian jana laporan perbandingan dengan cadangan. Bila hendak guna: mencari Kemahiran yang melakukan tindakan tertentu, membandingkan Kemahiran yang serupa atau memerlukan cadangan yang telah melalui semakan keselamatan sebelum pemasangan. Sifar kebergantungan luaran."
description_vi: "Cố vấn cài đặt Kỹ năng thông minh của ClawHub. Tìm Kỹ năng phù hợp nhu cầu, đánh giá độ an toàn của ứng viên (qua Kỹ năng Shield), chất lượng mã và tài liệu, rồi tạo báo cáo so sánh kèm đề xuất. Dùng khi: tìm Kỹ năng thực hiện thao tác cụ thể, so sánh các Kỹ năng tương tự, hoặc cần đề xuất đã qua kiểm tra an toàn trước khi cài đặt. Không phụ thuộc bên ngoài."

---

# Skill Store — Smart Installation Advisor

Find the right skill without the guesswork. Searches ClawHub, evaluates candidates on security + quality, and recommends the best one.

## Usage

```bash
python3 scripts/evaluate.py "your search query" [options]
```

### Examples

```bash
# Find a weather skill
python3 scripts/evaluate.py "weather forecast"

# Evaluate top 3 only, save reports
python3 scripts/evaluate.py "image generation" --top 3 --output-dir ./reports

# Use a specific skills workspace for clawhub
python3 scripts/evaluate.py "security audit" --workdir /path/to/workspace
```

### Options

| Option | Default | Description |
|--------|---------|-------------|
| `--top N` | 5 | Number of candidates to evaluate |
| `--output-dir DIR` | (stdout) | Save report.md and report.json to DIR |
| `--workdir DIR` | /tmp/skill-store-eval-* | Working directory for clawhub install |
| `--scanner PATH` | auto-detect | Path to skill-shield's scan.py |
| `--keep-all` | false | Don't uninstall non-recommended candidates |

### Output

Prints a Markdown comparison report to stdout. With `--output-dir`, also writes:
- `report.md` — human-readable comparison
- `report.json` — structured evaluation data

## How It Works

1. Searches ClawHub for skills matching your query
2. Installs top N candidates into a temporary directory
3. Runs skill-shield security scan on each candidate
4. Evaluates code quality (lines of code, documentation, tests, structure)
5. Scores and ranks candidates (security 40%, quality 30%, relevance 30%)
6. Generates comparison report with recommendation
7. Uninstalls non-recommended candidates (unless `--keep-all`)

## Scoring

| Dimension | Weight | What's measured |
|-----------|--------|-----------------|
| Security | 40% | skill-shield rating, findings count, permission audit |
| Quality | 30% | Code lines, SKILL.md completeness, README, tests |
| Relevance | 30% | clawhub search score (normalized) |

## Requirements

- `clawhub` CLI installed and authenticated
- `skill-shield` scan.py accessible (auto-detected from sibling directory or via `--scanner`)
- Python 3.8+

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Recommendation made successfully |
| 1 | No candidates found or all evaluations failed |
