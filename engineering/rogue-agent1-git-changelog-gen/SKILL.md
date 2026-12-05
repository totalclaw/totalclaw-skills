---
name: git-changelog
description: 从 git 提交生成变更日志。支持带有日期范围和基于标签的过滤的 Markdown、纯文本和 JSON 输出。
description_en: "Generate changelog from git commits. Supports Markdown, plain text, and JSON output with date range and tag-based filtering."
description_ar: "إنشاء سجل التغيير من التزامات git. يدعم Markdown، والنص العادي، وإخراج JSON مع النطاق الزمني والتصفية القائمة على العلامات."
description_ms: "Jana changelog daripada commit git. Menyokong output Markdown, teks biasa dan JSON dengan julat tarikh dan penapisan berasaskan tag."
description_vi: "Tạo nhật ký thay đổi từ commit git. Hỗ trợ đầu ra Markdown, văn bản thuần và JSON với phạm vi ngày và lọc dựa trên thẻ."

---

# Git Changelog

## When to use

Generate a human-readable changelog from git commit history. Works with any git repository.

## Setup

No dependencies required. Uses only git and bash.

## How to

### Basic changelog (last 30 days or since last tag)

```bash
bash scripts/changelog.sh --repo /path/to/repo
```

### Since a specific date

```bash
bash scripts/changelog.sh --repo /path/to/repo --since "2026-01-01"
```

### Date range

```bash
bash scripts/changelog.sh --repo /path/to/repo --since "2026-01-01" --until "2026-02-01"
```

### JSON output (for programmatic use)

```bash
bash scripts/changelog.sh --repo /path/to/repo --format json
```

### Plain text output

```bash
bash scripts/changelog.sh --repo /path/to/repo --format plain
```

## Output Formats

| Format | Description |
|--------|-------------|
| `markdown` | Default. Headers, commit hashes, authors, dates |
| `plain` | Simple bullet list |
| `json` | Array of commit objects with hash, subject, author, date, type |

## Options

| Flag | Description | Default |
|------|-------------|---------|
| `--repo <path>` | Repository path | Current directory |
| `--since <date>` | Start date | Last tag or 30 days ago |
| `--until <date>` | End date | Now |
| `--format <fmt>` | Output format | markdown |
| `--group` | Group by conventional commit type | Off (needs bash 4+) |

## Notes

- Automatically detects the last git tag and uses it as the start point
- Excludes merge commits for cleaner output
- Conventional commit types (feat/fix/docs/etc) are extracted for JSON output
- `--group` mode requires bash 4+ (macOS ships with 3.2; install via `brew install bash`)
