---
name: skill-publisher
description: |
  创建、验证、安全扫描并将技能发布到 ClawHub。当要求时使用
  “制作一项技能”、“发布一项技能”、“创建一项新技能”、“搭建一项技能”、
  “将其打包为一项技能”，或任何构建和分发代理功能的请求。
description_en: "Create, validate, security-scan and publish skills to ClawHub. Use when asked to “make a skill”, “publish a skill”, “create a new skill”, “build a skill”, “package this as a skill”, or for any request to build and distribute agent capabilities."
description_ar: >-
  إنشاء المهارات والتحقق منها وفحصها أمنيًا ونشرها إلى ClawHub. يُستخدم عند الطلب بـ "صنع مهارة" أو "نشر مهارة" أو "إنشاء مهارة جديدة" أو "إعداد مهارة" أو "حزمها كمهارة"، أو أي طلب لبناء وتوزيع قدرات الوكيل.
description_ms: >-
  Cipta, sahkan, imbas keselamatan dan terbitkan Kemahiran ke ClawHub. Gunakan apabila diminta "buat satu Kemahiran", "terbitkan satu Kemahiran", "cipta Kemahiran baharu", "sediakan satu Kemahiran", "bungkus sebagai satu Kemahiran", atau sebarang permintaan untuk membina dan mengedarkan keupayaan ejen.
description_vi: >-
  Tạo, xác minh, quét bảo mật và phát hành Kỹ năng lên ClawHub. Sử dụng khi được yêu cầu "làm một Kỹ năng", "phát hành một Kỹ năng", "tạo một Kỹ năng mới", "thiết lập một Kỹ năng", "đóng gói nó thành một Kỹ năng", hoặc bất kỳ yêu cầu xây dựng và phân phối chức năng tác nhân nào.

---

# Skill Publisher

Build and publish skills to ClawHub in one flow.

## Quick Start

### 1. Scaffold a new skill

```bash
bash {baseDir}/scripts/scaffold.sh <skill-name> [--dir <output-dir>]
```

Creates a new skill folder with SKILL.md template and scripts/ directory.
Default output: `./skills/<skill-name>`

### 2. Fill in the skill

Edit the generated SKILL.md:
- Set `name` and `description` in frontmatter (description is critical for triggering)
- Write clear instructions in the body
- Add scripts/ for executable code, references/ for docs, assets/ for templates

### 3. Validate

```bash
bash {baseDir}/scripts/validate.sh <skill-folder>
```

Checks:
- Required files exist (SKILL.md)
- Frontmatter has `name` and `description`
- Naming conventions (lowercase, hyphens)
- No forbidden files (README.md, CHANGELOG.md, etc.)

### 4. Security scan

```bash
bash {baseDir}/scripts/security-scan.sh <skill-folder>
```

Scans for red flags:
- Remote code execution / eval patterns
- Data exfiltration (curl to unknown hosts)
- Environment variable harvesting
- Prompt injection in markdown files
- Suspicious file permissions

### 5. Publish

```bash
bash {baseDir}/scripts/publish.sh <skill-folder> --slug <name> --version <x.y.z>
```

Pushes to ClawHub. Requires `clawhub login` first.

## One-liner (for simple skills)

```bash
bash {baseDir}/scripts/scaffold.sh my-skill && \
  # edit skills/my-skill/SKILL.md ... && \
  bash {baseDir}/scripts/validate.sh skills/my-skill && \
  bash {baseDir}/scripts/security-scan.sh skills/my-skill && \
  bash {baseDir}/scripts/publish.sh skills/my-skill --slug my-skill --version 1.0.0
```

## Skill Anatomy Reminder

```
my-skill/
├── SKILL.md          ← Required. Frontmatter (name, description) + instructions.
├── scripts/          ← Optional. Executable code (bash, python, etc.)
├── references/       ← Optional. Docs loaded on-demand into context.
└── assets/           ← Optional. Templates, images, files used in output.
```

**Key principles:**
- Be concise. Context window is shared real estate.
- Description in frontmatter is the trigger — make it comprehensive.
- Progressive disclosure: SKILL.md body only loads when triggered.
- Scripts > inline code for deterministic, repeated operations.
