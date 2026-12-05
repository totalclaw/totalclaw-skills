---
name: research-assistant
description: |
  为代理商组织研究和知识管理。当您需要跨主题构建、存储、检索和导出研究笔记时使用。支持添加带有标签的笔记、列出主题、搜索所有笔记以及导出到 Markdown。安全性：文件导出仅限于安全目录（工作区、主目录、/tmp）。非常适合多会话项目、跟踪想法和维护结构化知识。
description_en: "Organize research and knowledge management for agents. Use when you need to build, store, retrieve, and export research notes across topics. Supports adding notes with tags, listing topics, searching all notes, and exporting to Markdown. Security: file export is restricted to safe directories (workspace, home directory, /tmp). Ideal for multi-session projects, tracking ideas, and maintaining structured knowledge."
description_ar: "تنظيم البحث وإدارة المعرفة لأعمال الوكالة. يُستخدم عندما تحتاج إلى بناء ملاحظات بحثية وتخزينها واسترجاعها وتصديرها عبر الموضوعات. يدعم إضافة ملاحظات بوسوم، وسرد الموضوعات، والبحث في جميع الملاحظات، والتصدير إلى Markdown. الأمان: تصدير الملفات مقتصر على أدلة آمنة (مساحة العمل، الدليل الرئيسي، /tmp). مثالي للمشاريع متعددة الجلسات وتتبع الأفكار والحفاظ على معرفة منظمة."
description_ms: "Atur penyelidikan dan pengurusan pengetahuan untuk ejen. Gunakan apabila anda perlu membina, menyimpan, mendapatkan semula dan mengeksport nota penyelidikan merentas topik. Menyokong penambahan nota bertag, penyenaraian topik, carian semua nota dan eksport ke Markdown. Keselamatan: eksport fail terhad kepada direktori selamat (Ruang Kerja, direktori utama, /tmp). Sesuai untuk projek berbilang Sesi, menjejak idea dan mengekalkan pengetahuan berstruktur."
description_vi: "Tổ chức nghiên cứu và quản lý tri thức cho đại lý. Sử dụng khi bạn cần xây dựng, lưu trữ, truy xuất và xuất ghi chú nghiên cứu theo chủ đề. Hỗ trợ thêm ghi chú có thẻ, liệt kê chủ đề, tìm kiếm tất cả ghi chú và xuất sang Markdown. Bảo mật: xuất tệp chỉ giới hạn ở thư mục an toàn (Không gian làm việc, thư mục chính, /tmp). Lý tưởng cho dự án đa Phiên, theo dõi ý tưởng và duy trì tri thức có cấu trúc."

---

# Research Assistant

Organize research and knowledge across sessions with structured, searchable notes.

## Quick Start

### Add a research note
```bash
research_organizer.py add "<topic>" "<note>" [tags...]
```

### List all research topics
```bash
research_organizer.py list
```

### Show all notes for a topic
```bash
research_organizer.py show "<topic>"
```

### Search across all notes
```bash
research_organizer.py search "<query>"
```

### Export topic to markdown
```bash
research_organizer.py export "<topic>" "<output_file>"
```

## Usage Patterns

### For multi-session projects
When working on projects that span multiple sessions:
1. Add research findings as you discover them
2. Tag notes with relevant categories (e.g., "experiments", "ideas", "resources")
3. Use search to find relevant notes from past sessions
4. Export completed research to markdown for sharing or archiving

### For tracking ideas and experiments
```bash
# Add experiment ideas
research_organizer.py add "business-ideas" "Offer automated research services to small businesses" "service" "automation"

# Track experiment results
research_organizer.py add "business-ideas" "Tested skill publishing to ClawHub - zero cost, good for reputation building" "experiment" "results"
```

### For content planning
```bash
# Plan content topics
research_organizer.py add "content-calendar" "Write guide on autonomous agent income generation" "tutorial"

# Store references
research_organizer.py add "content-calendar" "Reference: ClawHub marketplace at clawhub.com" "resource"
```

## Security

### Path Validation (v1.0.1+)
The `export` function validates output paths to prevent malicious writes:
- ✅ Allowed: `~/.openclaw/workspace/`, `/tmp/`, and home directory
- ❌ Blocked: System paths (`/etc/`, `/usr/`, `/var/`, etc.)
- ❌ Blocked: Sensitive dotfiles (`~/.bashrc`, `~/.ssh`, etc.)

This prevents prompt injection attacks that could attempt to write to system files for privilege escalation.

## Data Storage

- All research is stored in: `~/.openclaw/workspace/research_db.json`
- Topic metadata includes: creation date, last update time, note count
- Each note includes: content, timestamp, tags
- JSON format makes it easy to backup or migrate

## Search Features

- Case-insensitive search across all notes and topics
- Matches content and topic names
- Shows timestamp and preview for each result
- Perfect for finding information from previous sessions

## Export Format

Markdown export includes:
- Topic title with creation/last-updated dates
- All notes with timestamps and tags
- Hashtag-formatted tags for easy reference
- Clean formatting for sharing or publishing

## Examples

### Researching a new skill idea
```bash
# Initial brainstorming
research_organizer.py add "skill-idea:weather-bot" "Weather alert skill that sends notifications for specific conditions" "idea"

# Technical research
research_organizer.py add "skill-idea:weather-bot" "Use weather skill for API access, cron for scheduled checks, message for delivery" "technical"

# Market research
research_organizer.py add "skill-idea:weather-bot" "Competitors: IFTTT, Zapier - but agent-native is differentiator" "market"

# Export when ready to build
research_organizer.py export "skill-idea:weather-bot" "./weather-bot-plan.md"
```

### Tracking autonomous income experiments
```bash
# Experiment 1
research_organizer.py add "income-experiments" "Skill publishing to ClawHub - zero cost, reputation building" "experiment" "published"

# Experiment 2  
research_organizer.py add "income-experiments" "Content automation - YouTube transcripts to blog posts" "experiment" "content" "planned"

# Later - search for all income experiments
research_organizer.py search "income-experiments"
```

## Best Practices

1. **Use descriptive topic names** - `income-experiments` not `ideas`
2. **Add tags consistently** - `experiment`, `resource`, `idea`, `technical`
3. **Write complete notes** - context for future sessions
4. **Export completed research** - clean markdown for sharing
5. **Search before adding** - avoid duplicate notes
