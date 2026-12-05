---
name: foam-notes
description: 使用 Foam 笔记存储库。创建、编辑、链接和标记注释。获取智能维基链接和标签建议。 Skill 支持反向链接发现、每日笔记、模板、图形可视化、笔记删除和重命名。包含完整的泡沫文档，方便查询。
description_en: "Use the Foam note repository. Create, edit, link and tag comments. Get smart wiki link and tag suggestions. Skill supports backlink discovery, daily notes, templates, graph visualization, note deletion and renaming. Contains complete foam documentation for easy query."
description_ar: "استخدم مستودع الملاحظات الرغوية. إنشاء التعليقات وتعديلها وربطها ووضع علامة عليها. احصل على رابط wiki الذكي واقتراحات العلامات. تدعم المهارة اكتشاف الروابط الخلفية والملاحظات اليومية والقوالب وتصور الرسم البياني وحذف الملاحظات وإعادة التسمية. يحتوي على وثائق رغوة كاملة لسهولة الاستعلام."
description_ms: "Gunakan repositori nota Foam. Cipta, edit, pautkan dan tandakan anotasi. Dapatkan cadangan pautan wiki dan tag pintar. Skill menyokong penemuan pautan balik, nota harian, templat, visualisasi graf, pemadaman dan penamaan semula nota. Termasuk dokumentasi Foam penuh untuk pertanyaan mudah."
description_vi: "Sử dụng kho ghi chú Foam. Tạo, chỉnh sửa, liên kết và gắn thẻ ghi chú. Nhận gợi ý liên kết wiki và thẻ thông minh. Skill hỗ trợ phát hiện backlink, ghi chú hàng ngày, mẫu, trực quan hóa đồ thị, xóa và đổi tên ghi chú. Bao gồm tài liệu Foam đầy đủ để tra cứu nhanh."

---

# Foam Notes

Work with Foam note-taking workspaces in VS Code. [Foam](https://foamnotes.com) is a free, open-source personal knowledge management system using standard Markdown files with wikilinks.

## Quick Reference

- **Wikilinks**: `[[note-name]]` — connect notes bidirectionally
- **Embeds**: `![[note-name]]` — include content from other notes
- **Backlinks**: Automatically discovered connections to current note
- **Tags**: `#tag` or frontmatter `tags: [tag1, tag2]`
- **Daily Notes**: `Alt+D` or command "Foam: Open Daily Note"

## Configuration

Copy `config.json.template` to `config.json` and edit to taste:

```json
{
  "foam_root": "/path/to/your/foam-workspace",
  "default_template": "new-note",
  "default_notes_folder": "notes",
  "daily_note_folder": "journals",
  "author": "Your Name",
  "wikilinks": {
    "title_stopwords": ["home", "index", "readme", "draft", "template"],
    "suffixes": ["-hub"],
    "min_length": 3
  },
  "tags": {
    "editorial_stopwords": ["notes", "note", "foam", "markdown", "file", "page", "section"]
  }
}
```

**Location**: `config.json` in the skill directory (next to `SKILL.md`).

### Config keys

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `foam_root` | string | `""` (auto-detect) | Path to your Foam workspace |
| `default_template` | string | `"new-note"` | Template for new notes |
| `default_notes_folder` | string | `"notes"` | Subfolder for new notes |
| `daily_note_folder` | string | `"journals"` | Subfolder for daily notes |
| `author` | string | `""` | Author name for note creation |
| `wikilinks.title_stopwords` | list | `[]` | Note titles to never match as wikilinks (e.g. `"home"`, `"index"`, `"todo"`). Add any generic filenames from your workspace that produce false positives. |
| `wikilinks.suffixes` | list | `[]` | Filename suffixes whose base stem should also register as a match key. For example, if you name your hub/MOC notes `docker-hub.md`, add `"-hub"` here so that "docker" in prose matches `docker-hub.md`. |
| `wikilinks.min_length` | int | `3` | Minimum key length to consider for wikilink matching |
| `tags.editorial_stopwords` | list | `[]` | Domain-specific words to exclude from tag suggestions (in addition to standard English stopwords). |

### Foam root priority order (highest to lowest)

1. `--foam-root` CLI argument
2. `FOAM_WORKSPACE` environment variable
3. `foam_root` in config.json
4. Auto-detect by finding `.foam` or `.vscode` directory
5. Current working directory

See references/configuration.md for complete documentation.

## Scripts

All scripts support `--foam-root` to override the workspace path.

### init_templates.py

Initialize `.foam/templates/` with starter templates from the official Foam template:

```bash
python3 scripts/init_templates.py              # Copy to current workspace
python3 scripts/init_templates.py --foam-root ~/notes
python3 scripts/init_templates.py --list      # Show available templates
python3 scripts/init_templates.py --force     # Overwrite existing
python3 scripts/init_templates.py --dry-run   # Preview what would be copied
```

**Templates included:**
- `new-note.md` — Default template for new notes
- `daily-note.md` — Template for daily notes
- `your-first-template.md` — Example template demonstrating VS Code snippets

### create_note.py

Create a new note from template:

```bash
python3 scripts/create_note.py "My New Idea"
python3 scripts/create_note.py "Meeting Notes" --template meeting
python3 scripts/create_note.py "Research Topic" --dir research/
```

### find_backlinks.py

Find all notes that link to a given note:

```bash
python3 scripts/find_backlinks.py "Machine Learning"
python3 scripts/find_backlinks.py "ml-basics" --format json
```

### search_tags.py

Find notes by tag:

```bash
python3 scripts/search_tags.py "#research"
python3 scripts/search_tags.py machine-learning --include-frontmatter
```

### list_tags.py

List all tags with usage counts:

```bash
python3 scripts/list_tags.py
python3 scripts/list_tags.py --hierarchy --min-count 3
```

### graph_summary.py

Analyze the knowledge graph:

```bash
python3 scripts/graph_summary.py
python3 scripts/graph_summary.py --format json
```

### daily_note.py

Create daily notes:

```bash
python3 scripts/daily_note.py
python3 scripts/daily_note.py --yesterday
python3 scripts/daily_note.py --template custom-daily
python3 scripts/daily_note.py --print-path   # Just output the path
```

### suggest_wikilinks.py

Suggest wikilinks by finding text in a note that matches existing note titles:

```bash
python3 scripts/suggest_wikilinks.py my-note.md              # Interactive mode
python3 scripts/suggest_wikilinks.py my-note.md --apply 1,3,5  # Auto-apply
python3 scripts/suggest_wikilinks.py my-note.md --auto-apply   # Apply all
python3 scripts/suggest_wikilinks.py my-note.md --dry-run      # Preview only
python3 scripts/suggest_wikilinks.py my-note.md --with-aliases # Create [[target|text]] format
```

The script scans the note content and identifies words/phrases that match existing note titles in the archive. It presents them as a numbered list:

```
1. Line 12, col 8
   Text: "machine learning"
   Link to: [[machine-learning]]
   Context: ...working on machine learning projects...
```

**Wikilink formats:**
- **Default**: `[[target]]` — clean, simple links
- **With `--with-aliases`**: `[[target|display text]]` — preserves original text as alias

Respond with:
- Numbers to implement (e.g., `1 3 5`)
- `all` to apply all suggestions
- `none` to cancel

### suggest_tags.py

Suggest tags for a note based on content and existing tags in the archive:

```bash
python3 scripts/suggest_tags.py my-note.md              # Interactive mode
python3 scripts/suggest_tags.py my-note.md --apply all  # Add all suggested
python3 scripts/suggest_tags.py my-note.md --apply existing  # Only existing tags
python3 scripts/suggest_tags.py my-note.md --frontmatter     # Add to frontmatter
```

The script:
1. Extracts keywords from note content
2. Finds matching existing tags (with usage counts)
3. Suggests new tags based on content analysis

Presented as numbered list with two sections:
- **Existing Tags** — Already used in your archive
- **New Suggestions** — Extracted from current note content

Respond with:
- Numbers (e.g., `1 3 5`)
- `all` — all suggestions
- `existing` — only existing tags
- `new` — only new suggestions
- `none` — cancel
- Or type custom tags: `#mytag #project`

### delete_note.py

Delete notes with optional backup and automatic backlink handling:

```bash
python3 scripts/delete_note.py "Old Note"                    # Interactive deletion
python3 scripts/delete_note.py "Old Note" --force          # Skip confirmation
python3 scripts/delete_note.py "Old Note" --backup         # Move to .foam/trash/
python3 scripts/delete_note.py "Old Note" --fix-links      # Remove wikilinks from other notes
```

**Features:**
- **Backup mode**: Moves note to `.foam/trash/` instead of permanent deletion
- **Backlink detection**: Shows which notes link to the one being deleted
- **Link fixing**: Automatically removes wikilinks from other notes
- **Confirmation**: Prompts before deletion (skip with `--force`)

### rename_note.py

Rename notes and automatically update all wikilinks:

```bash
python3 scripts/rename_note.py "Old Name" "New Name"       # Interactive rename
python3 scripts/rename_note.py "Old Name" "New Name" --force  # Skip confirmation
```

**Features:**
- **Automatic wikilink updates**: Finds and updates all `[[old-name]]` references
- **File rename**: Changes filename from `old-name.md` to `new-name.md`
- **Title preservation**: Keeps note content intact, only updates links
- **Confirmation**: Shows affected notes before proceeding

## When to Use This Skill

Use this skill when:
- Creating or editing notes in a Foam workspace
- Working with wikilinks, backlinks, or the knowledge graph
- Analyzing note relationships and connections
- Setting up or configuring Foam templates
- Working with daily notes or tags
- Publishing Foam workspaces to static sites

## Foam Workspace Structure

```
foam-workspace/
├── .vscode/
│   ├── extensions.json      # Recommended extensions
│   └── settings.json        # VS Code settings
├── .foam/
│   └── templates/           # Note templates (.md and .js)
├── journals/                # Daily notes (default location)
├── attachments/             # Images and files
├── *.md                     # Your notes
└── foam.json (optional)     # Foam configuration
```

## Core Concepts

### Wikilinks

Create connections between notes using double brackets:

```markdown
See also [[related-concept]] for more information.
```

- Autocomplete with `[[` + type note name
- Navigate with `Ctrl+Click` (or `Cmd+Click` on Mac)
- Create new notes by clicking non-existent links
- Link to sections: `[[note-name#Section Title]]`

See references/wikilinks.md for complete documentation.

### Backlinks

Backlinks show which notes reference the current note — discovered automatically by Foam.

Access via:
- Command palette: "Explorer: Focus on Connections"
- Shows forward links, backlinks, or both

Use backlinks for:
- Finding unexpected connections between ideas
- Identifying hub concepts (notes with many backlinks)
- Building context around ideas across domains

See references/backlinks.md for complete documentation.

### Tags

Organize notes beyond wikilinks:

```markdown
# Inline tags
#machine-learning #research #in-progress

# Frontmatter tags
---
tags: [machine-learning, research, in-progress]
---
```

- Hierarchical: `#programming/python`
- Browse in Tag Explorer panel
- Search: "Foam: Search Tag"

See references/tags.md for complete documentation.

### Daily Notes

Quick daily journaling:

- **Shortcut**: `Alt+D`
- **Command**: "Foam: Open Daily Note"
- **Snippets**: `/today`, `/yesterday`, `/tomorrow`

Template: `.foam/templates/daily-note.md`

See references/daily-notes.md for complete documentation.

### Templates

Customize note creation. Foam looks for templates in `.foam/templates/`.

**To initialize starter templates:**

```bash
python3 scripts/init_templates.py
```

This copies official Foam templates to your workspace:
- `new-note.md` — Default template
- `daily-note.md` — Daily notes template
- `your-first-template.md` — Example with VS Code snippets

**Markdown templates** (`.md`):
```markdown
---
foam_template:
  filepath: '$FOAM_CURRENT_DIR/$FOAM_SLUG.md'
---

# $FOAM_TITLE

Created: $FOAM_DATE_YEAR-$FOAM_DATE_MONTH-$FOAM_DATE_DATE

$FOAM_SELECTED_TEXT
```

**JavaScript templates** (`.js`) — for smart, context-aware templates.

See references/templates.md for complete documentation.

## Common Tasks

### Creating a New Note

When creating notes programmatically (not via VS Code), always read the workspace template in `.foam/templates/new-note.md` first and follow its structure exactly.

In VS Code:
1. Use "Foam: Create New Note" for default template
2. Use "Foam: Create New Note From Template" to choose template
3. Or click a non-existent wikilink `[[new-note]]`

### Finding Note Relationships

1. **Backlinks**: Check Connections panel for linked notes
2. **Graph View**: Command "Foam: Show Graph" for visual network
3. **Tag Explorer**: Browse notes by tag

### Working with Embeds

Include content from other notes:

```markdown
![[glossary]]

See the full definition above.
```

### Publishing

Foam can publish to static sites:
- GitHub Pages (built-in template)
- Netlify
- Vercel
- GitLab Pages
- Custom static site generators (Gatsby, MkDocs, etc.)

See recipes in Foam documentation for publishing options.

## Foam vs Obsidian

| Feature | Foam | Obsidian |
|---------|------|----------|
| Wikilinks | `[[note]]` | `[[note]]` |
| Embeds | `![[note]]` | `![[note]]` |
| Platform | VS Code | Dedicated app |
| Plugin ecosystem | Minimal (VS Code extensions) | Extensive |
| File format | Standard Markdown | Markdown with extensions |
| Configuration | `.vscode/settings.json` | `.obsidian/` folder |
| Price | Free | Freemium |

Both use the same core linking syntax. Foam prioritizes simplicity and standard formats.

## Configuration

Key `.vscode/settings.json` options:

```json
{
  "foam.openDailyNote.onStartup": true,
  "foam.dateSnippets.format": "yyyy-mm-dd",
  "markdown.styles": [".foam/css/custom.css"]
}
```

## Foam CLI Commands

Key VS Code commands:

- `Foam: Open Daily Note` — Create/open today's note
- `Foam: Create New Note` — Create from default template
- `Foam: Create New Note From Template` — Choose template
- `Foam: Create New Template` — Create new template
- `Foam: Show Graph` — Visualize knowledge graph
- `Foam: Search Tag` — Search for tagged notes
- `Explorer: Focus on Connections` — Show backlinks panel

## Reference Documentation

- **foam-overview.md** — General Foam introduction and philosophy
- **wikilinks.md** — Complete wikilinks guide
- **backlinks.md** — Backlinks and knowledge discovery
- **tags.md** — Tag organization and filtering
- **daily-notes.md** — Daily note workflows
- **templates.md** — Template creation (Markdown and JavaScript)

Read these files for detailed information on specific features.

## External Resources

- **Official site**: https://foamnotes.com
- **GitHub**: https://github.com/foambubble/foam
- **Discord**: https://foambubble.github.io/join-discord/w

## Tips

1. **Start small**: Foam works best with consistent note-taking habits
2. **Link liberally**: Create wikilinks even to non-existent notes (placeholders)
3. **Use the graph**: Visualize your knowledge network to find gaps
4. **Trust the process**: Backlinks reveal connections you didn't plan
5. **Keep it standard**: Foam uses standard Markdown — your notes remain portable

---

## 中文说明

# Foam Notes

在 VS Code 中使用 Foam 笔记工作区。[Foam](https://foamnotes.com) 是一个免费、开源的个人知识管理系统，使用带有 wikilink 的标准 Markdown 文件。

## 快速参考

- **Wikilinks**：`[[note-name]]` —— 双向连接笔记
- **Embeds**：`![[note-name]]` —— 引入其他笔记的内容
- **Backlinks**：自动发现指向当前笔记的连接
- **Tags**：`#tag` 或 frontmatter 中的 `tags: [tag1, tag2]`
- **Daily Notes**：`Alt+D` 或命令 "Foam: Open Daily Note"

## 配置

将 `config.json.template` 复制为 `config.json` 并按需编辑：

```json
{
  "foam_root": "/path/to/your/foam-workspace",
  "default_template": "new-note",
  "default_notes_folder": "notes",
  "daily_note_folder": "journals",
  "author": "Your Name",
  "wikilinks": {
    "title_stopwords": ["home", "index", "readme", "draft", "template"],
    "suffixes": ["-hub"],
    "min_length": 3
  },
  "tags": {
    "editorial_stopwords": ["notes", "note", "foam", "markdown", "file", "page", "section"]
  }
}
```

**位置**：技能目录中的 `config.json`（与 `SKILL.md` 相邻）。

### 配置键

| Key | Type | Default | Description |
|-----|------|---------|-------------|
| `foam_root` | string | `""` (auto-detect) | Foam 工作区的路径 |
| `default_template` | string | `"new-note"` | 新笔记使用的模板 |
| `default_notes_folder` | string | `"notes"` | 新笔记的子文件夹 |
| `daily_note_folder` | string | `"journals"` | 每日笔记的子文件夹 |
| `author` | string | `""` | 创建笔记时的作者名 |
| `wikilinks.title_stopwords` | list | `[]` | 永不作为 wikilink 匹配的笔记标题（例如 `"home"`、`"index"`、`"todo"`）。添加你工作区中任何会产生误匹配的通用文件名。 |
| `wikilinks.suffixes` | list | `[]` | 文件名后缀，其基础词干也应注册为匹配键。例如，如果你将 hub/MOC 笔记命名为 `docker-hub.md`，在此添加 `"-hub"`，这样正文中的 "docker" 就能匹配到 `docker-hub.md`。 |
| `wikilinks.min_length` | int | `3` | 进行 wikilink 匹配时考虑的最小键长度 |
| `tags.editorial_stopwords` | list | `[]` | 要从标签建议中排除的特定领域词汇（在标准英语停用词之外）。 |

### Foam root 优先级顺序（从高到低）

1. `--foam-root` CLI 参数
2. `FOAM_WORKSPACE` 环境变量
3. config.json 中的 `foam_root`
4. 通过查找 `.foam` 或 `.vscode` 目录自动检测
5. 当前工作目录

完整文档参见 references/configuration.md。

## 脚本

所有脚本都支持 `--foam-root` 来覆盖工作区路径。

### init_templates.py

使用官方 Foam 模板初始化 `.foam/templates/` 中的起始模板：

```bash
python3 scripts/init_templates.py              # Copy to current workspace
python3 scripts/init_templates.py --foam-root ~/notes
python3 scripts/init_templates.py --list      # Show available templates
python3 scripts/init_templates.py --force     # Overwrite existing
python3 scripts/init_templates.py --dry-run   # Preview what would be copied
```

**包含的模板：**
- `new-note.md` —— 新笔记的默认模板
- `daily-note.md` —— 每日笔记的模板
- `your-first-template.md` —— 演示 VS Code 代码片段的示例模板

### create_note.py

从模板创建新笔记：

```bash
python3 scripts/create_note.py "My New Idea"
python3 scripts/create_note.py "Meeting Notes" --template meeting
python3 scripts/create_note.py "Research Topic" --dir research/
```

### find_backlinks.py

查找所有链接到指定笔记的笔记：

```bash
python3 scripts/find_backlinks.py "Machine Learning"
python3 scripts/find_backlinks.py "ml-basics" --format json
```

### search_tags.py

按标签查找笔记：

```bash
python3 scripts/search_tags.py "#research"
python3 scripts/search_tags.py machine-learning --include-frontmatter
```

### list_tags.py

列出所有标签及其使用次数：

```bash
python3 scripts/list_tags.py
python3 scripts/list_tags.py --hierarchy --min-count 3
```

### graph_summary.py

分析知识图谱：

```bash
python3 scripts/graph_summary.py
python3 scripts/graph_summary.py --format json
```

### daily_note.py

创建每日笔记：

```bash
python3 scripts/daily_note.py
python3 scripts/daily_note.py --yesterday
python3 scripts/daily_note.py --template custom-daily
python3 scripts/daily_note.py --print-path   # Just output the path
```

### suggest_wikilinks.py

通过查找笔记中与现有笔记标题匹配的文本来建议 wikilink：

```bash
python3 scripts/suggest_wikilinks.py my-note.md              # Interactive mode
python3 scripts/suggest_wikilinks.py my-note.md --apply 1,3,5  # Auto-apply
python3 scripts/suggest_wikilinks.py my-note.md --auto-apply   # Apply all
python3 scripts/suggest_wikilinks.py my-note.md --dry-run      # Preview only
python3 scripts/suggest_wikilinks.py my-note.md --with-aliases # Create [[target|text]] format
```

该脚本扫描笔记内容，识别与归档中现有笔记标题匹配的单词/短语。它以编号列表的形式呈现它们：

```
1. Line 12, col 8
   Text: "machine learning"
   Link to: [[machine-learning]]
   Context: ...working on machine learning projects...
```

**Wikilink 格式：**
- **默认**：`[[target]]` —— 简洁、简单的链接
- **使用 `--with-aliases`**：`[[target|display text]]` —— 将原始文本保留为别名

回复方式：
- 要实施的编号（例如 `1 3 5`）
- `all` 应用所有建议
- `none` 取消

### suggest_tags.py

根据内容和归档中的现有标签为笔记建议标签：

```bash
python3 scripts/suggest_tags.py my-note.md              # Interactive mode
python3 scripts/suggest_tags.py my-note.md --apply all  # Add all suggested
python3 scripts/suggest_tags.py my-note.md --apply existing  # Only existing tags
python3 scripts/suggest_tags.py my-note.md --frontmatter     # Add to frontmatter
```

该脚本：
1. 从笔记内容中提取关键词
2. 查找匹配的现有标签（带使用次数）
3. 基于内容分析建议新标签

以编号列表形式呈现，包含两个部分：
- **Existing Tags** —— 已在你的归档中使用过的
- **New Suggestions** —— 从当前笔记内容中提取的

回复方式：
- 编号（例如 `1 3 5`）
- `all` —— 所有建议
- `existing` —— 仅现有标签
- `new` —— 仅新建议
- `none` —— 取消
- 或输入自定义标签：`#mytag #project`

### delete_note.py

删除笔记，可选备份和自动处理反向链接：

```bash
python3 scripts/delete_note.py "Old Note"                    # Interactive deletion
python3 scripts/delete_note.py "Old Note" --force          # Skip confirmation
python3 scripts/delete_note.py "Old Note" --backup         # Move to .foam/trash/
python3 scripts/delete_note.py "Old Note" --fix-links      # Remove wikilinks from other notes
```

**功能：**
- **备份模式**：将笔记移动到 `.foam/trash/` 而非永久删除
- **反向链接检测**：显示哪些笔记链接到即将被删除的笔记
- **链接修复**：自动从其他笔记中移除 wikilink
- **确认**：删除前提示确认（使用 `--force` 跳过）

### rename_note.py

重命名笔记并自动更新所有 wikilink：

```bash
python3 scripts/rename_note.py "Old Name" "New Name"       # Interactive rename
python3 scripts/rename_note.py "Old Name" "New Name" --force  # Skip confirmation
```

**功能：**
- **自动更新 wikilink**：查找并更新所有 `[[old-name]]` 引用
- **文件重命名**：将文件名从 `old-name.md` 改为 `new-name.md`
- **保留标题**：保持笔记内容不变，仅更新链接
- **确认**：在继续之前显示受影响的笔记

## 何时使用本技能

在以下情况下使用本技能：
- 在 Foam 工作区中创建或编辑笔记
- 处理 wikilink、反向链接或知识图谱
- 分析笔记之间的关系和连接
- 设置或配置 Foam 模板
- 处理每日笔记或标签
- 将 Foam 工作区发布到静态站点

## Foam 工作区结构

```
foam-workspace/
├── .vscode/
│   ├── extensions.json      # Recommended extensions
│   └── settings.json        # VS Code settings
├── .foam/
│   └── templates/           # Note templates (.md and .js)
├── journals/                # Daily notes (default location)
├── attachments/             # Images and files
├── *.md                     # Your notes
└── foam.json (optional)     # Foam configuration
```

## 核心概念

### Wikilinks

使用双方括号在笔记之间创建连接：

```markdown
See also [[related-concept]] for more information.
```

- 输入 `[[` + 笔记名进行自动补全
- 使用 `Ctrl+Click`（Mac 上为 `Cmd+Click`）进行导航
- 通过点击不存在的链接来创建新笔记
- 链接到章节：`[[note-name#Section Title]]`

完整文档参见 references/wikilinks.md。

### Backlinks

反向链接显示哪些笔记引用了当前笔记 —— 由 Foam 自动发现。

访问方式：
- 命令面板："Explorer: Focus on Connections"
- 显示正向链接、反向链接或两者

反向链接的用途：
- 发现想法之间意想不到的连接
- 识别枢纽概念（拥有许多反向链接的笔记）
- 围绕跨领域的想法构建上下文

完整文档参见 references/backlinks.md。

### Tags

在 wikilink 之外组织笔记：

```markdown
# Inline tags
#machine-learning #research #in-progress

# Frontmatter tags
---
tags: [machine-learning, research, in-progress]
---
```

- 层级化：`#programming/python`
- 在 Tag Explorer 面板中浏览
- 搜索："Foam: Search Tag"

完整文档参见 references/tags.md。

### Daily Notes

快速的每日记录：

- **快捷键**：`Alt+D`
- **命令**："Foam: Open Daily Note"
- **代码片段**：`/today`、`/yesterday`、`/tomorrow`

模板：`.foam/templates/daily-note.md`

完整文档参见 references/daily-notes.md。

### Templates

自定义笔记创建。Foam 在 `.foam/templates/` 中查找模板。

**初始化起始模板：**

```bash
python3 scripts/init_templates.py
```

这会将官方 Foam 模板复制到你的工作区：
- `new-note.md` —— 默认模板
- `daily-note.md` —— 每日笔记模板
- `your-first-template.md` —— 带 VS Code 代码片段的示例

**Markdown 模板**（`.md`）：
```markdown
---
foam_template:
  filepath: '$FOAM_CURRENT_DIR/$FOAM_SLUG.md'
---

# $FOAM_TITLE

Created: $FOAM_DATE_YEAR-$FOAM_DATE_MONTH-$FOAM_DATE_DATE

$FOAM_SELECTED_TEXT
```

**JavaScript 模板**（`.js`）—— 用于智能、上下文感知的模板。

完整文档参见 references/templates.md。

## 常见任务

### 创建新笔记

以编程方式创建笔记时（而非通过 VS Code），务必先读取工作区模板 `.foam/templates/new-note.md`，并严格遵循其结构。

在 VS Code 中：
1. 使用 "Foam: Create New Note" 应用默认模板
2. 使用 "Foam: Create New Note From Template" 选择模板
3. 或点击不存在的 wikilink `[[new-note]]`

### 查找笔记关系

1. **Backlinks**：在 Connections 面板中查看链接的笔记
2. **Graph View**：命令 "Foam: Show Graph" 查看可视化网络
3. **Tag Explorer**：按标签浏览笔记

### 使用 Embeds

引入其他笔记的内容：

```markdown
![[glossary]]

See the full definition above.
```

### 发布

Foam 可以发布到静态站点：
- GitHub Pages（内置模板）
- Netlify
- Vercel
- GitLab Pages
- 自定义静态站点生成器（Gatsby、MkDocs 等）

发布选项参见 Foam 文档中的配方。

## Foam vs Obsidian

| Feature | Foam | Obsidian |
|---------|------|----------|
| Wikilinks | `[[note]]` | `[[note]]` |
| Embeds | `![[note]]` | `![[note]]` |
| 平台 | VS Code | 专用应用 |
| 插件生态 | 极简（VS Code 扩展） | 丰富 |
| 文件格式 | 标准 Markdown | 带扩展的 Markdown |
| 配置 | `.vscode/settings.json` | `.obsidian/` 文件夹 |
| 价格 | 免费 | 免费增值 |

两者使用相同的核心链接语法。Foam 优先考虑简单性和标准格式。

## 配置

关键的 `.vscode/settings.json` 选项：

```json
{
  "foam.openDailyNote.onStartup": true,
  "foam.dateSnippets.format": "yyyy-mm-dd",
  "markdown.styles": [".foam/css/custom.css"]
}
```

## Foam CLI 命令

关键的 VS Code 命令：

- `Foam: Open Daily Note` —— 创建/打开今天的笔记
- `Foam: Create New Note` —— 从默认模板创建
- `Foam: Create New Note From Template` —— 选择模板
- `Foam: Create New Template` —— 创建新模板
- `Foam: Show Graph` —— 可视化知识图谱
- `Foam: Search Tag` —— 搜索带标签的笔记
- `Explorer: Focus on Connections` —— 显示反向链接面板

## 参考文档

- **foam-overview.md** —— Foam 的总体介绍与理念
- **wikilinks.md** —— 完整的 wikilink 指南
- **backlinks.md** —— 反向链接与知识发现
- **tags.md** —— 标签组织与过滤
- **daily-notes.md** —— 每日笔记工作流
- **templates.md** —— 模板创建（Markdown 和 JavaScript）

阅读这些文件以获取特定功能的详细信息。

## 外部资源

- **官方网站**：https://foamnotes.com
- **GitHub**：https://github.com/foambubble/foam
- **Discord**：https://foambubble.github.io/join-discord/w

## 提示

1. **从小处着手**：Foam 在持续的记笔记习惯下效果最佳
2. **自由链接**：即使是不存在的笔记也可以创建 wikilink（占位符）
3. **使用图谱**：可视化你的知识网络以发现空白
4. **相信过程**：反向链接会揭示你未曾规划的连接
5. **保持标准**：Foam 使用标准 Markdown —— 你的笔记保持可移植
