---
name: clinkding
description: 管理链接书签 - 保存 URL、搜索、标记、组织和检索您的个人书签集合。当用户想要保存链接、搜索书签、管理标签或组织阅读列表时使用。
description_en: "Manage Link Bookmarks - Save, search, tag, organize and retrieve your personal collection of bookmarks. Used when users want to save links, search bookmarks, manage tags, or organize reading lists."
description_ar: "إدارة إشارات الارتباط - قم بحفظ مجموعتك الشخصية من الإشارات المرجعية والبحث فيها ووضع علامة عليها وتنظيمها واستردادها. يُستخدم عندما يريد المستخدمون حفظ الروابط أو البحث في الإشارات المرجعية أو إدارة العلامات أو تنظيم قوائم القراءة."
description_ms: "Urus penanda buku pautan - simpan URL, cari, tanda, susun dan dapatkan semula koleksi penanda buku peribadi anda. Gunakan apabila pengguna ingin menyimpan pautan, mencari penanda buku, mengurus tag atau menyusun senarai bacaan."
description_vi: "Quản lý dấu trang liên kết - lưu URL, tìm kiếm, gắn thẻ, sắp xếp và truy xuất bộ sưu tập dấu trang cá nhân của bạn. Sử dụng khi người dùng muốn lưu liên kết, tìm kiếm dấu trang, quản lý thẻ hoặc sắp xếp danh sách đọc."
homepage: https://github.com/daveonkels/clinkding
metadata: {"clawdis":{"emoji":"🔖","requires":{"bins":["clinkding"]},"install":[{"id":"homebrew","kind":"brew","formula":"daveonkels/tap/clinkding","bins":["clinkding"],"label":"Install clinkding (Homebrew)"},{"id":"go","kind":"go","module":"github.com/daveonkels/clinkding@latest","bins":["clinkding"],"label":"Install clinkding (Go)"}]}}
---

# clinkding - Linkding Bookmark Manager CLI

A modern Go-based CLI for managing bookmarks in [linkding](https://github.com/sissbruecker/linkding), a self-hosted bookmark manager.

## What This Does

**Linkding** is a self-hosted bookmark manager (like Pocket, Instapaper). **clinkding** is the CLI that lets you manage your bookmarks from the terminal or via AI agents.

Think of it as:
- **Save for later** - Capture URLs you want to read
- **Searchable library** - Full-text search across titles, descriptions, tags
- **Organized collections** - Tag and bundle related bookmarks
- **Personal archive** - Keep important links with notes and metadata

## Quick Start

### Initial Setup

```bash
# Interactive configuration
clinkding config init

# Or manually configure
clinkding config set url https://your-linkding-instance.com
clinkding config set token YOUR_API_TOKEN

# Test connection
clinkding config test
```

### Configuration File

Location: `~/.config/clinkding/config.yaml`

```yaml
url: https://linkding.example.com
token: your-api-token-here

defaults:
  bookmark_limit: 100
  output_format: auto
```

### Environment Variables

```bash
export LINKDING_URL="https://linkding.example.com"
export LINKDING_TOKEN="your-api-token-here"
```

## Core Commands

### Bookmarks

#### List & Search

```bash
# List recent bookmarks
clinkding bookmarks list

# Search by keyword
clinkding bookmarks list --query "golang tutorial"

# Filter by tag
clinkding bookmarks list --query "tag:programming"

# Recent bookmarks (last 7 days)
clinkding bookmarks list --added-since "7d"

# Unread bookmarks
clinkding bookmarks list --query "unread:yes"

# JSON output for scripting
clinkding bookmarks list --json

# Plain text (tab-separated)
clinkding bookmarks list --plain
```

#### Create Bookmarks

```bash
# Simple bookmark
clinkding bookmarks create https://go.dev

# With metadata
clinkding bookmarks create https://go.dev \
  --title "Go Programming Language" \
  --tags "golang,programming,reference" \
  --description "Official Go website" \
  --unread

# Check if URL already exists before creating
clinkding bookmarks check https://go.dev
```

#### Update Bookmarks

```bash
# Update title
clinkding bookmarks update 42 --title "New Title"

# Add tags
clinkding bookmarks update 42 --add-tags "important,work"

# Remove tags
clinkding bookmarks update 42 --remove-tags "old-tag"

# Mark as read
clinkding bookmarks update 42 --read

# Update description
clinkding bookmarks update 42 --description "Updated notes"
```

#### Get Bookmark Details

```bash
# Full details
clinkding bookmarks get 42

# JSON output
clinkding bookmarks get 42 --json
```

#### Archive & Delete

```bash
# Archive (hide from main list)
clinkding bookmarks archive 42

# Unarchive
clinkding bookmarks unarchive 42

# Delete permanently
clinkding bookmarks delete 42
```

### Tags

```bash
# List all tags
clinkding tags list

# Create a tag
clinkding tags create "golang"

# Get tag details
clinkding tags get 1

# Plain text output
clinkding tags list --plain
```

### Bundles

Bundles are collections of related bookmarks.

```bash
# List bundles
clinkding bundles list

# Create a bundle
clinkding bundles create "Go Resources" \
  --description "Everything related to Go programming"

# Update a bundle
clinkding bundles update 1 --name "Go Lang Resources"

# Get bundle details
clinkding bundles get 1

# Delete a bundle
clinkding bundles delete 1
```

### Assets

Upload and manage file attachments for bookmarks.

```bash
# List assets for a bookmark
clinkding assets list 42

# Upload a file
clinkding assets upload 42 ~/Documents/screenshot.png

# Download an asset
clinkding assets download 42 1 -o ./downloaded-file.png

# Delete an asset
clinkding assets delete 42 1
```

### User Profile

```bash
# Get user profile info
clinkding user profile
```

## Agent Usage Patterns

### Save URL from Conversation

```bash
# User: "Save this for later: https://example.com"
clinkding bookmarks create https://example.com \
  --title "Article Title" \
  --description "Context from conversation" \
  --tags "topic,context"
```

### Search Bookmarks

```bash
# User: "Find my golang bookmarks"
clinkding bookmarks list --query "golang"

# User: "Show me unread programming articles"
clinkding bookmarks list --query "tag:programming unread:yes"

# User: "What did I save last week?"
clinkding bookmarks list --added-since "7d"
```

### Organize & Tag

```bash
# User: "Tag bookmark 42 as important"
clinkding bookmarks update 42 --add-tags "important"

# User: "Create a bundle for my AI research links"
clinkding bundles create "AI Research" \
  --description "Machine learning and AI papers"
```

### Retrieve for Reading

```bash
# User: "Give me something to read"
clinkding bookmarks list --query "unread:yes" --limit 5

# User: "Show me my golang tutorials"
clinkding bookmarks list --query "tag:golang tag:tutorial"
```

## Output Formats

### Auto (Default)
Human-friendly tables and colors for terminal display.

### JSON
```bash
clinkding bookmarks list --json
```
Machine-readable for scripting and agent parsing.

### Plain Text
```bash
clinkding bookmarks list --plain
```
Tab-separated values for pipe-friendly parsing.

## Relative Date Filtering

Supports human-friendly time ranges:

```bash
# Last 24 hours
clinkding bookmarks list --added-since "24h"

# Last 7 days
clinkding bookmarks list --added-since "7d"

# Last 6 months
clinkding bookmarks list --modified-since "180d"
```

**Supported units:** `h` (hours), `d` (days), `y` (years)

## Common Workflows

### Morning Reading Routine

```bash
# Check unread bookmarks
clinkding bookmarks list --query "unread:yes"

# Get top 5 most recent
clinkding bookmarks list --limit 5
```

### Save from Clipboard

```bash
# macOS
pbpaste | xargs -I {} clinkding bookmarks create {}

# Linux
xclip -o | xargs -I {} clinkding bookmarks create {}
```

### Batch Operations

```bash
# Tag multiple bookmarks
for id in 42 43 44; do
  clinkding bookmarks update $id --add-tags "important"
done

# Archive old unread bookmarks
clinkding bookmarks list --query "unread:yes" --added-since "30d" --plain | \
  while read id _; do
    clinkding bookmarks archive "$id"
  done
```

### Backup Bookmarks

```bash
# Export all bookmarks as JSON
clinkding bookmarks list --json > bookmarks-backup-$(date +%Y%m%d).json

# Export specific tag
clinkding bookmarks list --query "tag:important" --json > important.json
```

## Global Flags

Available on all commands:

| Flag | Description |
|------|-------------|
| `-c, --config <file>` | Config file path |
| `-u, --url <url>` | Linkding instance URL |
| `-t, --token <token>` | API token |
| `--json` | Output as JSON |
| `--plain` | Output as plain text |
| `--no-color` | Disable colors |
| `-q, --quiet` | Minimal output |
| `-v, --verbose` | Verbose output |

## Exit Codes

| Code | Meaning |
|------|---------|
| 0 | Success |
| 1 | General error (API/network) |
| 2 | Invalid usage (bad flags/args) |
| 3 | Authentication error |
| 4 | Not found |
| 130 | Interrupted (Ctrl-C) |

## Troubleshooting

### Test Configuration

```bash
# Verify settings
clinkding config show

# Test connection
clinkding config test
```

### Common Issues

**Authentication Error:**
- Verify API token in linkding web interface
- Check URL includes protocol (`https://`)
- Remove trailing slashes from URL

**Command-Specific Help:**
```bash
clinkding bookmarks --help
clinkding bookmarks create --help
```

## Links

- **GitHub:** https://github.com/daveonkels/clinkding
- **Linkding:** https://github.com/sissbruecker/linkding
- **Homebrew:** `brew install daveonkels/tap/clinkding`

## Installation

### Homebrew (macOS/Linux)

```bash
brew install daveonkels/tap/clinkding
```

### Go Install

```bash
go install github.com/daveonkels/clinkding@latest
```

### Binary Download

Download from [releases](https://github.com/daveonkels/clinkding/releases) for your platform.

## Shell Completion

```bash
# Bash
clinkding completion bash > /etc/bash_completion.d/clinkding

# Zsh
clinkding completion zsh > "${fpath[1]}/_clinkding"

# Fish
clinkding completion fish > ~/.config/fish/completions/clinkding.fish
```

---

**Built by:** [@daveonkels](https://github.com/daveonkels)  
**License:** MIT

## Agent Workflows for Smart Bookmark Creation

### Adding URLs with Automatic Metadata

When a user says "Add this to linkding" or "Save this URL", follow this workflow:

**1. Extract metadata from the URL**

Use the `summarize` skill to get title and description:

```bash
# Get page metadata
summarize url https://example.com --format json
```

This returns structured data with:
- Title
- Description/summary
- Main content

**2. Infer appropriate tags from content**

Map the content to **existing canonical tags only**. Do NOT create new tags.

Use this canonical tag list (263 tags total):
- **Tech:** webdev, design, programming, ai, cloud, devops, docker, linux, networking, security, privacy
- **Content:** content, media, photography, video, audio, books, podcasting
- **Business:** business, marketing, ecommerce, finance, career, productivity
- **Home:** smart-home, home-assistant, esphome, iot, home-improvement
- **Tools:** tools, cli, git, github, editor, reference, documentation
- **Data:** data, analytics, mysql, nosql
- **Communication:** communication, email, messaging, slack
- **Education:** education, guide, howto, research, testing
- **Locations:** texas, seattle, dallas (use sparingly)

**Tag Selection Rules:**
- Use 2-5 tags maximum
- Choose the most specific applicable tags
- If unsure, default to broader categories (e.g., `tools` over `generator`)
- Check existing tags first: `clinkding tags list --plain | grep -i <keyword>`
- Never create tags like: `awesome`, `cool`, `interesting`, `resources`, `tips`

**3. Create the bookmark with metadata**

```bash
clinkding bookmarks create "https://example.com" \
  --title "Title from summarize" \
  --description "Summary from summarize (1-2 sentences)" \
  --tags "webdev,tools,reference"
```

### Example Workflow

**User:** "Save this to linkding: https://github.com/awesome/project"

**Agent Actions:**

```bash
# 1. Check if already bookmarked
clinkding bookmarks check https://github.com/awesome/project

# 2. Get metadata (use summarize skill)
summarize url https://github.com/awesome/project --format json

# 3. Analyze content and infer tags
# From summary: "A CLI tool for Docker container management"
# Canonical tags: docker, devops, cli, tools

# 4. Create bookmark
clinkding bookmarks create https://github.com/awesome/project \
  --title "Awesome Project - Docker Container CLI" \
  --description "Command-line tool for managing Docker containers with enhanced features" \
  --tags "docker,devops,cli"
```

### Tag Mapping Heuristics

Use these rules to map content → canonical tags:

| Content Type | Canonical Tags |
|--------------|----------------|
| Web development, HTML, CSS, JavaScript | `webdev`, `css`, `javascript` |
| React, frameworks, frontend | `webdev`, `react` |
| Design, UI/UX, mockups | `design` |
| Python, Go, Ruby code | `programming`, `python`/`ruby` |
| Docker, K8s, DevOps | `docker`, `devops`, `cloud` |
| Home automation, ESP32, sensors | `smart-home`, `esphome`, `iot` |
| AI, ML, LLMs | `ai`, `llm` |
| Productivity tools, workflows | `productivity`, `tools` |
| Finance, investing, crypto | `finance` |
| Marketing, SEO, ads | `marketing` |
| Shopping, deals, stores | `ecommerce` |
| Tutorials, guides, docs | `guide`, `howto`, `documentation` |
| Security, privacy, encryption | `security`, `privacy` |
| Local (DFW/Seattle) | `texas`, `seattle` |

### Validation Before Creating

Always run these checks:

```bash
# 1. Does URL already exist?
clinkding bookmarks check <url>

# 2. Do the tags exist?
clinkding tags list --plain | grep -iE "^(tag1|tag2|tag3)$"

# 3. Are we using canonical tags?
# Cross-reference against the 263 canonical tags
# Never create new tags without explicit user request
```

### User Requests to Save Multiple Links

If user provides multiple URLs:

```bash
# Process each URL separately with metadata extraction
for url in url1 url2 url3; do
  # Get metadata
  # Infer tags
  # Create bookmark
done
```

### Updating Existing Bookmarks

If user says "Update that bookmark" or "Add tags to my last save":

```bash
# Get most recent bookmark
recent_id=$(clinkding bookmarks list --limit 1 --plain | cut -f1)

# Add tags (don't remove existing ones unless asked)
clinkding bookmarks update $recent_id --add-tags "new-tag"

# Update description
clinkding bookmarks update $recent_id --description "Updated notes"
```

### Key Principles

1. **Always fetch metadata** - Use `summarize` to get good titles/descriptions
2. **Use existing tags** - Never create new tags without checking canonical list
3. **Be selective** - 2-5 tags max, choose the most specific applicable
4. **Validate first** - Check for duplicates before creating
5. **Provide context** - Include brief description explaining why it's useful

---

## Current Canonical Tag Structure

Dave's linkding instance has **263 canonical tags** after consolidation from 17,189 duplicates.

Top categories (by bookmark count):
- `pinboard` (4,987) - Legacy import tag
- `ifttt` (2,639) - Legacy import tag  
- `webdev` (1,679) - Web development
- `design` (561) - Design/UI/UX
- `content` (416) - Content/writing
- `cloud` (383) - Cloud/hosting/SaaS
- `business` (364) - Business/strategy
- `ecommerce` (308) - Shopping/marketplace
- `smart-home` (295) - Home automation
- `productivity` (291) - Productivity tools

**Golden Rule:** When in doubt, use broader existing tags rather than creating new specific ones.


---

## 中文说明

# clinkding - Linkding 书签管理器 CLI

一个现代化的、基于 Go 的 CLI，用于管理 [linkding](https://github.com/sissbruecker/linkding) 中的书签，linkding 是一个自托管的书签管理器。

## 它的功能

**Linkding** 是一个自托管的书签管理器（类似 Pocket、Instapaper）。**clinkding** 是让你能从终端或通过 AI agent 管理书签的 CLI。

可以把它想象成：
- **稍后保存** - 捕获你想阅读的 URL
- **可搜索的库** - 跨标题、描述、标签的全文搜索
- **有组织的集合** - 为相关书签打标签和归类
- **个人存档** - 保存重要链接及笔记和元数据

## 快速开始

### 初始设置

```bash
# Interactive configuration
clinkding config init

# Or manually configure
clinkding config set url https://your-linkding-instance.com
clinkding config set token YOUR_API_TOKEN

# Test connection
clinkding config test
```

### 配置文件

位置：`~/.config/clinkding/config.yaml`

```yaml
url: https://linkding.example.com
token: your-api-token-here

defaults:
  bookmark_limit: 100
  output_format: auto
```

### 环境变量

```bash
export LINKDING_URL="https://linkding.example.com"
export LINKDING_TOKEN="your-api-token-here"
```

## 核心命令

### 书签

#### 列出与搜索

```bash
# List recent bookmarks
clinkding bookmarks list

# Search by keyword
clinkding bookmarks list --query "golang tutorial"

# Filter by tag
clinkding bookmarks list --query "tag:programming"

# Recent bookmarks (last 7 days)
clinkding bookmarks list --added-since "7d"

# Unread bookmarks
clinkding bookmarks list --query "unread:yes"

# JSON output for scripting
clinkding bookmarks list --json

# Plain text (tab-separated)
clinkding bookmarks list --plain
```

#### 创建书签

```bash
# Simple bookmark
clinkding bookmarks create https://go.dev

# With metadata
clinkding bookmarks create https://go.dev \
  --title "Go Programming Language" \
  --tags "golang,programming,reference" \
  --description "Official Go website" \
  --unread

# Check if URL already exists before creating
clinkding bookmarks check https://go.dev
```

#### 更新书签

```bash
# Update title
clinkding bookmarks update 42 --title "New Title"

# Add tags
clinkding bookmarks update 42 --add-tags "important,work"

# Remove tags
clinkding bookmarks update 42 --remove-tags "old-tag"

# Mark as read
clinkding bookmarks update 42 --read

# Update description
clinkding bookmarks update 42 --description "Updated notes"
```

#### 获取书签详情

```bash
# Full details
clinkding bookmarks get 42

# JSON output
clinkding bookmarks get 42 --json
```

#### 归档与删除

```bash
# Archive (hide from main list)
clinkding bookmarks archive 42

# Unarchive
clinkding bookmarks unarchive 42

# Delete permanently
clinkding bookmarks delete 42
```

### 标签

```bash
# List all tags
clinkding tags list

# Create a tag
clinkding tags create "golang"

# Get tag details
clinkding tags get 1

# Plain text output
clinkding tags list --plain
```

### Bundle（集合）

Bundle 是相关书签的集合。

```bash
# List bundles
clinkding bundles list

# Create a bundle
clinkding bundles create "Go Resources" \
  --description "Everything related to Go programming"

# Update a bundle
clinkding bundles update 1 --name "Go Lang Resources"

# Get bundle details
clinkding bundles get 1

# Delete a bundle
clinkding bundles delete 1
```

### 资源附件

为书签上传和管理文件附件。

```bash
# List assets for a bookmark
clinkding assets list 42

# Upload a file
clinkding assets upload 42 ~/Documents/screenshot.png

# Download an asset
clinkding assets download 42 1 -o ./downloaded-file.png

# Delete an asset
clinkding assets delete 42 1
```

### 用户资料

```bash
# Get user profile info
clinkding user profile
```

## Agent 使用模式

### 从对话中保存 URL

```bash
# User: "Save this for later: https://example.com"
clinkding bookmarks create https://example.com \
  --title "Article Title" \
  --description "Context from conversation" \
  --tags "topic,context"
```

### 搜索书签

```bash
# User: "Find my golang bookmarks"
clinkding bookmarks list --query "golang"

# User: "Show me unread programming articles"
clinkding bookmarks list --query "tag:programming unread:yes"

# User: "What did I save last week?"
clinkding bookmarks list --added-since "7d"
```

### 整理与打标签

```bash
# User: "Tag bookmark 42 as important"
clinkding bookmarks update 42 --add-tags "important"

# User: "Create a bundle for my AI research links"
clinkding bundles create "AI Research" \
  --description "Machine learning and AI papers"
```

### 检索以供阅读

```bash
# User: "Give me something to read"
clinkding bookmarks list --query "unread:yes" --limit 5

# User: "Show me my golang tutorials"
clinkding bookmarks list --query "tag:golang tag:tutorial"
```

## 输出格式

### Auto（默认）
适合终端显示的人性化表格和颜色。

### JSON
```bash
clinkding bookmarks list --json
```
适合脚本和 agent 解析的机器可读格式。

### 纯文本
```bash
clinkding bookmarks list --plain
```
适合管道解析的制表符分隔值。

## 相对日期过滤

支持人性化的时间范围：

```bash
# Last 24 hours
clinkding bookmarks list --added-since "24h"

# Last 7 days
clinkding bookmarks list --added-since "7d"

# Last 6 months
clinkding bookmarks list --modified-since "180d"
```

**支持的单位：** `h`（小时）、`d`（天）、`y`（年）

## 常见工作流

### 晨间阅读例程

```bash
# Check unread bookmarks
clinkding bookmarks list --query "unread:yes"

# Get top 5 most recent
clinkding bookmarks list --limit 5
```

### 从剪贴板保存

```bash
# macOS
pbpaste | xargs -I {} clinkding bookmarks create {}

# Linux
xclip -o | xargs -I {} clinkding bookmarks create {}
```

### 批量操作

```bash
# Tag multiple bookmarks
for id in 42 43 44; do
  clinkding bookmarks update $id --add-tags "important"
done

# Archive old unread bookmarks
clinkding bookmarks list --query "unread:yes" --added-since "30d" --plain | \
  while read id _; do
    clinkding bookmarks archive "$id"
  done
```

### 备份书签

```bash
# Export all bookmarks as JSON
clinkding bookmarks list --json > bookmarks-backup-$(date +%Y%m%d).json

# Export specific tag
clinkding bookmarks list --query "tag:important" --json > important.json
```

## 全局标志

适用于所有命令：

| Flag | 说明 |
|------|-------------|
| `-c, --config <file>` | 配置文件路径 |
| `-u, --url <url>` | Linkding 实例 URL |
| `-t, --token <token>` | API 令牌 |
| `--json` | 以 JSON 输出 |
| `--plain` | 以纯文本输出 |
| `--no-color` | 禁用颜色 |
| `-q, --quiet` | 最小化输出 |
| `-v, --verbose` | 详细输出 |

## 退出码

| 码值 | 含义 |
|------|---------|
| 0 | 成功 |
| 1 | 一般错误（API/网络） |
| 2 | 用法无效（错误的标志/参数） |
| 3 | 认证错误 |
| 4 | 未找到 |
| 130 | 被中断（Ctrl-C） |

## 故障排查

### 测试配置

```bash
# Verify settings
clinkding config show

# Test connection
clinkding config test
```

### 常见问题

**认证错误：**
- 在 linkding web 界面中验证 API 令牌
- 检查 URL 是否包含协议（`https://`）
- 移除 URL 末尾的斜杠

**命令专属帮助：**
```bash
clinkding bookmarks --help
clinkding bookmarks create --help
```

## 链接

- **GitHub：** https://github.com/daveonkels/clinkding
- **Linkding：** https://github.com/sissbruecker/linkding
- **Homebrew：** `brew install daveonkels/tap/clinkding`

## 安装

### Homebrew（macOS/Linux）

```bash
brew install daveonkels/tap/clinkding
```

### Go Install

```bash
go install github.com/daveonkels/clinkding@latest
```

### 二进制下载

从 [releases](https://github.com/daveonkels/clinkding/releases) 下载适用于你平台的版本。

## Shell 补全

```bash
# Bash
clinkding completion bash > /etc/bash_completion.d/clinkding

# Zsh
clinkding completion zsh > "${fpath[1]}/_clinkding"

# Fish
clinkding completion fish > ~/.config/fish/completions/clinkding.fish
```

---

**构建者：** [@daveonkels](https://github.com/daveonkels)  
**许可证：** MIT

## 用于智能书签创建的 Agent 工作流

### 添加 URL 并自动获取元数据

当用户说"将此添加到 linkding"或"保存这个 URL"时，遵循此工作流：

**1. 从 URL 提取元数据**

使用 `summarize` 技能获取标题和描述：

```bash
# Get page metadata
summarize url https://example.com --format json
```

这会返回包含以下内容的结构化数据：
- 标题
- 描述/摘要
- 正文内容

**2. 从内容推断合适的标签**

仅将内容映射到 **已有的规范标签**。不要创建新标签。

使用此规范标签列表（共 263 个标签）：
- **Tech：** webdev, design, programming, ai, cloud, devops, docker, linux, networking, security, privacy
- **Content：** content, media, photography, video, audio, books, podcasting
- **Business：** business, marketing, ecommerce, finance, career, productivity
- **Home：** smart-home, home-assistant, esphome, iot, home-improvement
- **Tools：** tools, cli, git, github, editor, reference, documentation
- **Data：** data, analytics, mysql, nosql
- **Communication：** communication, email, messaging, slack
- **Education：** education, guide, howto, research, testing
- **Locations：** texas, seattle, dallas（慎用）

**标签选择规则：**
- 最多使用 2-5 个标签
- 选择最具体的适用标签
- 如果不确定，默认使用更宽泛的类别（例如，用 `tools` 而非 `generator`）
- 先检查已有标签：`clinkding tags list --plain | grep -i <keyword>`
- 切勿创建诸如此类的标签：`awesome`、`cool`、`interesting`、`resources`、`tips`

**3. 创建带元数据的书签**

```bash
clinkding bookmarks create "https://example.com" \
  --title "Title from summarize" \
  --description "Summary from summarize (1-2 sentences)" \
  --tags "webdev,tools,reference"
```

### 示例工作流

**用户：** "Save this to linkding: https://github.com/awesome/project"

**Agent 操作：**

```bash
# 1. Check if already bookmarked
clinkding bookmarks check https://github.com/awesome/project

# 2. Get metadata (use summarize skill)
summarize url https://github.com/awesome/project --format json

# 3. Analyze content and infer tags
# From summary: "A CLI tool for Docker container management"
# Canonical tags: docker, devops, cli, tools

# 4. Create bookmark
clinkding bookmarks create https://github.com/awesome/project \
  --title "Awesome Project - Docker Container CLI" \
  --description "Command-line tool for managing Docker containers with enhanced features" \
  --tags "docker,devops,cli"
```

### 标签映射启发式规则

使用这些规则将内容映射到规范标签：

| 内容类型 | 规范标签 |
|--------------|----------------|
| Web 开发、HTML、CSS、JavaScript | `webdev`, `css`, `javascript` |
| React、框架、前端 | `webdev`, `react` |
| 设计、UI/UX、原型 | `design` |
| Python、Go、Ruby 代码 | `programming`, `python`/`ruby` |
| Docker、K8s、DevOps | `docker`, `devops`, `cloud` |
| 家庭自动化、ESP32、传感器 | `smart-home`, `esphome`, `iot` |
| AI、ML、LLM | `ai`, `llm` |
| 生产力工具、工作流 | `productivity`, `tools` |
| 金融、投资、加密货币 | `finance` |
| 营销、SEO、广告 | `marketing` |
| 购物、优惠、商店 | `ecommerce` |
| 教程、指南、文档 | `guide`, `howto`, `documentation` |
| 安全、隐私、加密 | `security`, `privacy` |
| 本地（DFW/Seattle） | `texas`, `seattle` |

### 创建前的验证

始终运行这些检查：

```bash
# 1. Does URL already exist?
clinkding bookmarks check <url>

# 2. Do the tags exist?
clinkding tags list --plain | grep -iE "^(tag1|tag2|tag3)$"

# 3. Are we using canonical tags?
# Cross-reference against the 263 canonical tags
# Never create new tags without explicit user request
```

### 用户请求保存多个链接

如果用户提供了多个 URL：

```bash
# Process each URL separately with metadata extraction
for url in url1 url2 url3; do
  # Get metadata
  # Infer tags
  # Create bookmark
done
```

### 更新已有书签

如果用户说"更新那个书签"或"给我上次保存的内容加标签"：

```bash
# Get most recent bookmark
recent_id=$(clinkding bookmarks list --limit 1 --plain | cut -f1)

# Add tags (don't remove existing ones unless asked)
clinkding bookmarks update $recent_id --add-tags "new-tag"

# Update description
clinkding bookmarks update $recent_id --description "Updated notes"
```

### 关键原则

1. **始终获取元数据** - 使用 `summarize` 获取良好的标题/描述
2. **使用已有标签** - 在检查规范列表之前切勿创建新标签
3. **保持精选** - 最多 2-5 个标签，选择最具体的适用标签
4. **先验证** - 创建前检查是否重复
5. **提供上下文** - 包含简短描述，说明为何它有用

---

## 当前的规范标签结构

Dave 的 linkding 实例在从 17,189 个重复标签整合后，拥有 **263 个规范标签**。

按书签数量排列的顶级类别：
- `pinboard` (4,987) - 遗留导入标签
- `ifttt` (2,639) - 遗留导入标签  
- `webdev` (1,679) - Web 开发
- `design` (561) - 设计/UI/UX
- `content` (416) - 内容/写作
- `cloud` (383) - 云/托管/SaaS
- `business` (364) - 业务/策略
- `ecommerce` (308) - 购物/市场
- `smart-home` (295) - 家庭自动化
- `productivity` (291) - 生产力工具

**黄金法则：** 当有疑问时，使用更宽泛的已有标签，而非创建新的具体标签。

