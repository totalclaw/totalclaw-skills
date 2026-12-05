---
name: link-brain
version: 4.3.0
description: 链接的本地知识库。保存带有摘要和标签的 URL，稍后使用自然语言进行搜索，构建集合，并通过间隔重复查看积压工作。包括一个独立的 HTML 图形视图。
description_en: "Linked local knowledge base. Save URL with summaries and tags to search later using natural language, build collections, and review the backlog with spaced iterations. Includes a standalone HTML graphics view."
description_ar: "قاعدة المعرفة المحلية المرتبطة. احفظ URL بالملخصات والعلامات للبحث لاحقًا باستخدام اللغة الطبيعية، وقم ببناء المجموعات، ومراجعة الأعمال المتراكمة بتكرارات متباعدة. يتضمن طريقة عرض رسومات HTML مستقلة."
description_ms: "Pangkalan pengetahuan tempatan yang dipautkan. Simpan URL dengan ringkasan dan tag, cari kemudian menggunakan bahasa semula jadi, bina koleksi, dan semak tunggakan melalui pengulangan berselang. Termasuk paparan grafik HTML berasingan."
description_vi: "Cơ sở tri thức cục bộ được liên kết. Lưu URL có tóm tắt và nhãn, sau đó tìm kiếm bằng ngôn ngữ tự nhiên, xây dựng bộ sưu tập và xem tồn đọng qua lặp lại ngắt quãng. Bao gồm một chế độ xem đồ họa HTML độc lập."

---

# Link Brain

Your personal bookmark graveyard, except things actually come back.

## Quick Start

```bash
python3 scripts/brain.py quickstart           # auto-imports browser bookmarks + opens GUI
python3 scripts/brain.py save "https://example.com" --auto
python3 scripts/brain.py search "that article about sqlite"
```

### First Run

On first run, use `quickstart` instead of `setup`. It:
1. Creates the database
2. Scans Chrome, Safari, and Firefox for bookmarks
3. Imports everything it finds (skips duplicates)
4. Generates the visual GUI console
5. Returns JSON with import stats

`setup` also detects browsers and reports what it finds, but doesn't auto-import. Use `quickstart` when the user wants the fastest path to a working knowledge base.

## What It Does

- Saves URLs with titles, summaries, tags, and metadata
- Full-text search with natural language filters
- Auto-fetches and summarizes pages locally (no API keys)
- Spaced repetition so your saved links don't rot
- Collections for organizing reading lists
- Knowledge graph visualization
- Reading stats, streaks, and weekly digests
- Imports from Chrome, Safari, Firefox, Pocket, YouTube, Reddit
- Everything in SQLite. Everything on disk. No accounts. No telemetry.

Data lives in `~/.link-brain/`. Override with `LINK_BRAIN_DIR=/your/path`.

## Saving Links

### Manual

You know the title. You know what it's about. Just tell it.

```bash
python3 scripts/brain.py save "https://docs.python.org" \
  --title "Python docs" \
  --summary "Standard library reference." \
  --tags "python, docs"
```

### Auto

Point it at a URL. It fetches the page, extracts readable text, generates a summary, and suggests tags based on your existing collection. No LLM needed.

```bash
python3 scripts/brain.py auto-save "https://example.com"
```

Or equivalently:

```bash
python3 scripts/brain.py save "https://example.com" --auto
```

This is the only command that makes a network request. Everything else is local.

## Finding Stuff

### Search

SQLite FTS5 under the hood, but you can write queries like a person.

```bash
python3 scripts/brain.py search "last week unread from github"
python3 scripts/brain.py search "best rated rust"
python3 scripts/brain.py search "unrated videos from youtube"
python3 scripts/brain.py search "oldest unread" --limit 10
```

### Tags

```bash
python3 scripts/brain.py tags                    # list all tags
python3 scripts/brain.py tags python             # links tagged "python"
```

### Related

Find links that share tags with a specific one.

```bash
python3 scripts/brain.py related 42
```

### Tag Suggestions

Get tag ideas for a URL based on your patterns.

```bash
python3 scripts/brain.py suggest-tags "https://example.com"
```

## Discovery

When you don't know what to read next.

- `digest` pulls a batch of links for review
- `recommend` surfaces links based on your most-used tags
- `gems` shows your highest-rated links and hidden finds
- `random` grabs something from the backlog

```bash
python3 scripts/brain.py digest
python3 scripts/brain.py recommend
python3 scripts/brain.py gems
python3 scripts/brain.py random
```

## Reading Tracking

```bash
python3 scripts/brain.py read 42                # mark as read
python3 scripts/brain.py unread                  # show unread links
python3 scripts/brain.py rate 42 5               # rate 1-5
python3 scripts/brain.py streak                  # current streak and activity
python3 scripts/brain.py insights                # reading personality, analytics
python3 scripts/brain.py weekly                  # weekly summary, WhatsApp-ready
```

`streak` tracks consecutive days you've read something. `insights` tells you things like your most active hours and top domains. `weekly` is a formatted digest you can send straight to a chat.

## Collections

Reading lists that reference your saved links.

```bash
python3 scripts/brain.py collection create "Rust" --description "Systems stuff"
python3 scripts/brain.py collection add "Rust" 42
python3 scripts/brain.py collection show "Rust"
python3 scripts/brain.py collection list
python3 scripts/brain.py collection remove "Rust" 42
python3 scripts/brain.py collection export "Rust"            # markdown
python3 scripts/brain.py collection export "Rust" --html     # standalone HTML
```

## Review Queue

Spaced repetition for your bookmarks. Every saved link enters the queue. Intervals grow as you review: 1 day, 3 days, 7 days, and so on.

```bash
python3 scripts/brain.py review                  # next due item
python3 scripts/brain.py review done 42          # reviewed, advance interval
python3 scripts/brain.py review skip 42          # not now
python3 scripts/brain.py review reset 42         # back to 1-day interval
python3 scripts/brain.py review stats            # queue overview
```

## Auto-Save

The `--auto` flag on `save` (or the `auto-save` shortcut) handles fetching, summarizing, and tagging in one shot. It uses `urllib` to grab the page, extracts the readable content, and picks tags that match your existing vocabulary. No external services involved.

## Knowledge Graph

```bash
python3 scripts/brain.py graph --open
```

Generates a standalone HTML file at `~/.link-brain/graph.html` with an interactive canvas. Links are nodes. Shared tags are edges. No external JS libraries. Just open it in a browser.

## GUI Console

```bash
python3 scripts/brain.py gui
```

Opens `~/.link-brain/console.html` in your browser. Single self-contained HTML file, nothing external. Includes search, tag cloud, knowledge graph, collections, review queue, reading timeline, and dark/light mode.

Add `--no-open` to generate without launching.

## Importing

### Browsers

Pull bookmarks directly:

```bash
python3 scripts/brain.py scan chrome
python3 scripts/brain.py scan safari
python3 scripts/brain.py scan firefox
```

Reads from the browser's local bookmark storage. No export step needed.

### Platforms

Import from exported files:

```bash
python3 scripts/brain.py import pocket_export.html
python3 scripts/brain.py import youtube_history.json
python3 scripts/brain.py import reddit_saved.csv
```

**How to get your exports:**

- **Pocket**: Go to getpocket.com/export. You'll get an HTML file.
- **YouTube**: Use Google Takeout. Select YouTube, then pick watch history. You'll get a JSON file.
- **Reddit**: Go to reddit.com/prefs/data-request or old.reddit.com and export saved posts.

## Syncing

Check for bookmarks that have been removed from a browser source:

```bash
python3 scripts/brain.py sync chrome
python3 scripts/brain.py sources              # see connected sources and sync status
```

## Feedback

```bash
python3 scripts/brain.py feedback "your message"
python3 scripts/brain.py feedback --bug "something broke"
python3 scripts/brain.py feedback --idea "wouldn't it be cool if..."
python3 scripts/brain.py debug                # system info for bug reports
```

## Config

All data is stored in `~/.link-brain/`:

- `brain.db` (SQLite database)
- `graph.html` (knowledge graph output)
- `console.html` (GUI console)
- `collection-*.md` and `collection-*.html` (exported collections)

Override the directory:

```bash
LINK_BRAIN_DIR=/tmp/test-brain python3 scripts/brain.py setup
```

## Tips

- `search` understands time filters like "last week" and reading states like "unread" or "best rated"
- Use `--auto` on every save unless you have a specific summary in mind. It's fast and surprisingly good.
- `review stats` tells you how many links are overdue. Check it weekly.
- `gems` is great for rediscovering old links you forgot you loved
- Export a collection as HTML to share a reading list with someone
- The graph gets more interesting after about 50 links. Before that, it's a bit lonely.
- `random` is the "I'm bored" button
- Combine `scan` with `sync` to keep browser bookmarks in check

---

## 中文说明

# Link Brain

你的个人书签坟场，只不过这里的东西真的会回来。

## 快速开始

```bash
python3 scripts/brain.py quickstart           # auto-imports browser bookmarks + opens GUI
python3 scripts/brain.py save "https://example.com" --auto
python3 scripts/brain.py search "that article about sqlite"
```

### 首次运行

首次运行时，请使用 `quickstart` 而非 `setup`。它会：
1. 创建数据库
2. 扫描 Chrome、Safari 和 Firefox 的书签
3. 导入它找到的所有内容（跳过重复项）
4. 生成可视化 GUI 控制台
5. 返回包含导入统计的 JSON

`setup` 同样会检测浏览器并报告找到的内容，但不会自动导入。当用户希望以最快路径搭建一个可用的知识库时，请使用 `quickstart`。

## 它能做什么

- 保存带标题、摘要、标签和元数据的 URL
- 带自然语言过滤器的全文搜索
- 在本地自动抓取并摘要页面（无需 API 密钥）
- 间隔重复机制，让你保存的链接不会腐烂
- 用于整理阅读清单的集合
- 知识图谱可视化
- 阅读统计、连续打卡和每周摘要
- 从 Chrome、Safari、Firefox、Pocket、YouTube、Reddit 导入
- 一切都在 SQLite 中。一切都在磁盘上。无账户。无遥测。

数据存放在 `~/.link-brain/` 中。可通过 `LINK_BRAIN_DIR=/your/path` 覆盖。

## 保存链接

### 手动

你知道标题。你知道它讲的是什么。直接告诉它。

```bash
python3 scripts/brain.py save "https://docs.python.org" \
  --title "Python docs" \
  --summary "Standard library reference." \
  --tags "python, docs"
```

### 自动

把一个 URL 给它。它会抓取页面、提取可读文本、生成摘要，并基于你现有的集合建议标签。无需 LLM。

```bash
python3 scripts/brain.py auto-save "https://example.com"
```

或者等价地：

```bash
python3 scripts/brain.py save "https://example.com" --auto
```

这是唯一会发起网络请求的命令。其他一切都在本地进行。

## 查找内容

### 搜索

底层使用 SQLite FTS5，但你可以像正常人那样写查询。

```bash
python3 scripts/brain.py search "last week unread from github"
python3 scripts/brain.py search "best rated rust"
python3 scripts/brain.py search "unrated videos from youtube"
python3 scripts/brain.py search "oldest unread" --limit 10
```

### 标签

```bash
python3 scripts/brain.py tags                    # list all tags
python3 scripts/brain.py tags python             # links tagged "python"
```

### 相关

查找与某个特定链接共享标签的链接。

```bash
python3 scripts/brain.py related 42
```

### 标签建议

基于你的模式，为某个 URL 获取标签建议。

```bash
python3 scripts/brain.py suggest-tags "https://example.com"
```

## 发现

当你不知道接下来该读什么时。

- `digest` 拉取一批链接供你回顾
- `recommend` 基于你最常用的标签推荐链接
- `gems` 展示你评分最高的链接和被埋没的发现
- `random` 从积压中随机抓取一个

```bash
python3 scripts/brain.py digest
python3 scripts/brain.py recommend
python3 scripts/brain.py gems
python3 scripts/brain.py random
```

## 阅读跟踪

```bash
python3 scripts/brain.py read 42                # mark as read
python3 scripts/brain.py unread                  # show unread links
python3 scripts/brain.py rate 42 5               # rate 1-5
python3 scripts/brain.py streak                  # current streak and activity
python3 scripts/brain.py insights                # reading personality, analytics
python3 scripts/brain.py weekly                  # weekly summary, WhatsApp-ready
```

`streak` 跟踪你连续阅读的天数。`insights` 会告诉你诸如你最活跃的时段和访问最多的域名之类的信息。`weekly` 是一份格式化的摘要，你可以直接发到聊天里。

## 集合

引用你已保存链接的阅读清单。

```bash
python3 scripts/brain.py collection create "Rust" --description "Systems stuff"
python3 scripts/brain.py collection add "Rust" 42
python3 scripts/brain.py collection show "Rust"
python3 scripts/brain.py collection list
python3 scripts/brain.py collection remove "Rust" 42
python3 scripts/brain.py collection export "Rust"            # markdown
python3 scripts/brain.py collection export "Rust" --html     # standalone HTML
```

## 回顾队列

为你的书签提供间隔重复。每个保存的链接都会进入队列。随着你不断回顾，间隔会增长：1 天、3 天、7 天，依此类推。

```bash
python3 scripts/brain.py review                  # next due item
python3 scripts/brain.py review done 42          # reviewed, advance interval
python3 scripts/brain.py review skip 42          # not now
python3 scripts/brain.py review reset 42         # back to 1-day interval
python3 scripts/brain.py review stats            # queue overview
```

## 自动保存

`save` 上的 `--auto` 标志（或 `auto-save` 快捷方式）会一次性完成抓取、摘要和打标签。它使用 `urllib` 抓取页面，提取可读内容，并挑选与你现有词汇匹配的标签。不涉及任何外部服务。

## 知识图谱

```bash
python3 scripts/brain.py graph --open
```

在 `~/.link-brain/graph.html` 生成一个独立的 HTML 文件，带有交互式画布。链接是节点。共享的标签是边。无外部 JS 库。直接在浏览器中打开即可。

## GUI 控制台

```bash
python3 scripts/brain.py gui
```

在你的浏览器中打开 `~/.link-brain/console.html`。单个自包含的 HTML 文件，无任何外部依赖。包含搜索、标签云、知识图谱、集合、回顾队列、阅读时间线以及深色/浅色模式。

添加 `--no-open` 以只生成而不启动。

## 导入

### 浏览器

直接拉取书签：

```bash
python3 scripts/brain.py scan chrome
python3 scripts/brain.py scan safari
python3 scripts/brain.py scan firefox
```

从浏览器的本地书签存储中读取。无需导出步骤。

### 平台

从导出文件导入：

```bash
python3 scripts/brain.py import pocket_export.html
python3 scripts/brain.py import youtube_history.json
python3 scripts/brain.py import reddit_saved.csv
```

**如何获取你的导出文件：**

- **Pocket**：前往 getpocket.com/export。你会得到一个 HTML 文件。
- **YouTube**：使用 Google Takeout。选择 YouTube，然后选取观看历史。你会得到一个 JSON 文件。
- **Reddit**：前往 reddit.com/prefs/data-request 或 old.reddit.com 并导出已保存的帖子。

## 同步

检查哪些书签已从浏览器来源中被移除：

```bash
python3 scripts/brain.py sync chrome
python3 scripts/brain.py sources              # see connected sources and sync status
```

## 反馈

```bash
python3 scripts/brain.py feedback "your message"
python3 scripts/brain.py feedback --bug "something broke"
python3 scripts/brain.py feedback --idea "wouldn't it be cool if..."
python3 scripts/brain.py debug                # system info for bug reports
```

## 配置

所有数据都存储在 `~/.link-brain/` 中：

- `brain.db`（SQLite 数据库）
- `graph.html`（知识图谱输出）
- `console.html`（GUI 控制台）
- `collection-*.md` 和 `collection-*.html`（导出的集合）

覆盖目录：

```bash
LINK_BRAIN_DIR=/tmp/test-brain python3 scripts/brain.py setup
```

## 提示

- `search` 能理解诸如 "last week" 之类的时间过滤器，以及 "unread" 或 "best rated" 之类的阅读状态
- 除非你心里已有特定的摘要，否则每次保存都使用 `--auto`。它很快，而且效果出奇地好。
- `review stats` 会告诉你有多少链接已逾期。每周检查一次。
- `gems` 非常适合重新发现那些你忘记自己曾经喜爱的旧链接
- 将集合导出为 HTML，以便与他人分享阅读清单
- 图谱在大约 50 个链接之后会变得更有趣。在此之前，它有点冷清。
- `random` 是"我无聊了"按钮
- 将 `scan` 与 `sync` 结合，让浏览器书签保持同步
