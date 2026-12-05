---
name: bearblog
description: 在 Bear Blog (bearblog.dev) 上创建和管理博客文章。支持扩展 Markdown、自定义属性和基于浏览器的发布。
description_en: "Create and manage blog posts on Bear Blog (bearblog.dev). Supports extension Markdown, custom attributes, and browser-based publishing."
description_ar: "قم بإنشاء وإدارة منشورات المدونة على Bear Blog (bearblog.dev). يدعم الامتداد Markdown والسمات المخصصة والنشر المستند إلى المتصفح."
description_ms: "Cipta dan urus catatan blog pada Bear Blog (bearblog.dev). Menyokong sambungan Markdown, atribut tersuai dan penerbitan berasaskan pelayar."
description_vi: "Tạo và quản lý bài viết blog trên Bear Blog (bearblog.dev). Hỗ trợ tiện ích mở rộng Markdown, thuộc tính tùy chỉnh và xuất bản dựa trên trình duyệt."
metadata: {"clawdbot":{"emoji":"🐻","homepage":"https://bearblog.dev","requires":{"config":["browser.enabled"]}}}
---

# Bear Blog Skill

Create, edit, and manage posts on [Bear Blog](https://bearblog.dev) — a minimal, fast blogging platform.

## Authentication

Bear Blog requires browser-based authentication. Log in once via the browser tool, and cookies will persist.

```
browser action:navigate url:https://bearblog.dev/accounts/login/
```

## Creating a Post

### Step 1: Navigate to the post editor

```
browser action:navigate url:https://bearblog.dev/<subdomain>/dashboard/posts/new/
```


### Step 2: Fill the editor

Bear Blog uses a **plain text header format**.

The editor fields are:
- `div#header_content` (contenteditable): attributes (one per line)
- `textarea#body_content`: Markdown body

**Verified:** use `fill`/`type` on those two fields, then click **Publish** (or **Save as draft**). No `evaluate` needed.

**Header format:**
```
title: Your Post Title
link: custom-slug
published_date: 2026-01-05 14:00
tags: tag1, tag2, tag3
make_discoverable: true
is_page: false
class_name: custom-css-class
meta_description: SEO description for the post
meta_image: https://example.com/image.jpg
lang: en
canonical_url: https://original-source.com/post
alias: alternative-url
```

**Body format:** Standard Markdown with extensions (see below).

The separator `___` (three underscores) is used in templates to separate header from body.

### Step 3: Publish

Click the publish button or submit the form with `publish: true`.

## Post Attributes Reference

| Attribute | Description | Example |
|-----------|-------------|---------|
| `title` | Post title (required) | `title: My Post` |
| `link` | Custom URL slug | `link: my-custom-url` |
| `published_date` | Publication date/time | `published_date: 2026-01-05 14:30` |
| `tags` | Comma-separated tags | `tags: tech, ai, coding` |
| `make_discoverable` | Show in discovery feed | `make_discoverable: true` |
| `is_page` | Static page vs blog post | `is_page: false` |
| `class_name` | Custom CSS class (slugified) | `class_name: featured` |
| `meta_description` | SEO meta description | `meta_description: A post about...` |
| `meta_image` | Open Graph image URL | `meta_image: https://...` |
| `lang` | Language code | `lang: fr` |
| `canonical_url` | Canonical URL for SEO | `canonical_url: https://...` |
| `alias` | Alternative URL path | `alias: old-url` |

## Extended Markdown

Bear Blog uses [Mistune](https://github.com/lepture/mistune) with plugins:

### Text Formatting
- `~~strikethrough~~` → ~~strikethrough~~
- `^superscript^` → superscript
- `~subscript~` → subscript
- `==highlighted==` → highlighted (mark)
- `**bold**` and `*italic*` — standard

### Footnotes
```markdown
Here's a sentence with a footnote.[^1]

[^1]: This is the footnote content.
```

### Task Lists
```markdown
- [x] Completed task
- [ ] Incomplete task
```

### Tables
```markdown
| Header 1 | Header 2 |
|----------|----------|
| Cell 1   | Cell 2   |
```

### Code Blocks
````markdown
```python
def hello():
    print("Hello, world!")
```
````

Syntax highlighting via Pygments (specify language after ```).

### Math (LaTeX)
- Inline: `$E = mc^2$`
- Block: `$$\int_0^\infty e^{-x^2} dx$$`

### Abbreviations
```markdown
*[HTML]: Hypertext Markup Language
The HTML specification is maintained by the W3C.
```

### Admonitions
```markdown
.. note::
   This is a note admonition.

.. warning::
   This is a warning.
```

### Table of Contents
```markdown
.. toc::
```

## Dynamic Variables

Use `{{ variable }}` in your content:

### Blog Variables
- `{{ blog_title }}` — Blog title
- `{{ blog_description }}` — Blog meta description
- `{{ blog_created_date }}` — Blog creation date
- `{{ blog_last_modified }}` — Time since last modification
- `{{ blog_last_posted }}` — Time since last post
- `{{ blog_link }}` — Full blog URL
- `{{ tags }}` — Rendered tag list with links

### Post Variables (in post templates)
- `{{ post_title }}` — Current post title
- `{{ post_description }}` — Post meta description
- `{{ post_published_date }}` — Publication date
- `{{ post_last_modified }}` — Time since modification
- `{{ post_link }}` — Full post URL
- `{{ next_post }}` — Link to next post
- `{{ previous_post }}` — Link to previous post

### Post Listing
```markdown
{{ posts }}
{{ posts limit:5 }}
{{ posts tag:"tech" }}
{{ posts tag:"tech,ai" limit:10 order:asc }}
{{ posts description:True image:True content:True }}
```

Parameters:
- `tag:` — filter by tag(s), comma-separated
- `limit:` — max number of posts
- `order:` — `asc` or `desc` (default: desc)
- `description:True` — show meta descriptions
- `image:True` — show meta images
- `content:True` — show full content (only on pages)

### Email Signup (upgraded blogs only)
```markdown
{{ email-signup }}
{{ email_signup }}
```

## Links

### Standard Links
```markdown
[Link text](https://example.com)
[Link with title](https://example.com "Title text")
```

### Open in New Tab
Prefix URL with `tab:`:
```markdown
[External link](tab:https://example.com)
```

### Heading Anchors
Headings automatically get slugified IDs:
```markdown
## My Section Title
```
Links to: `#my-section-title`

## Typography

Automatic replacements:
- `(c)` → ©
- `(C)` → ©
- `(r)` → ®
- `(R)` → ®
- `(tm)` → ™
- `(TM)` → ™
- `(p)` → ℗
- `(P)` → ℗
- `+-` → ±

## Raw HTML

HTML is supported directly in Markdown:

```html
<div class="custom-class" style="text-align: center;">
  <p>Centered content with custom styling</p>
</div>
```

**Note:** `<script>`, `<object>`, `<embed>`, `<form>` are stripped for free accounts. Iframes are whitelisted (YouTube, Vimeo, Spotify, etc.).

## Whitelisted Iframe Sources

- youtube.com, youtube-nocookie.com
- vimeo.com
- soundcloud.com
- spotify.com
- codepen.io
- google.com (docs, drive, maps)
- bandcamp.com
- apple.com (music embeds)
- archive.org
- And more...

## Dashboard URLs

Replace `<subdomain>` with your blog subdomain:

- **Blog list:** `https://bearblog.dev/dashboard/`
- **Dashboard:** `https://bearblog.dev/<subdomain>/dashboard/`
- **Posts list:** `https://bearblog.dev/<subdomain>/dashboard/posts/`
- **New post:** `https://bearblog.dev/<subdomain>/dashboard/posts/new/`
- **Edit post:** `https://bearblog.dev/<subdomain>/dashboard/posts/<uid>/`
- **Styles:** `https://bearblog.dev/<subdomain>/dashboard/styles/`
- **Navigation:** `https://bearblog.dev/<subdomain>/dashboard/nav/`
- **Analytics:** `https://bearblog.dev/<subdomain>/dashboard/analytics/`
- **Settings:** `https://bearblog.dev/<subdomain>/dashboard/settings/`

## Example: Complete Post

**Header content:**
```
title: Getting Started with AI Assistants
link: ai-assistants-intro
published_date: 2026-01-05 15:00
meta_description: A beginner's guide to working with AI assistants
tags: ai, tutorial, tech
is_page: false
lang: en
```

**Body content:**
```markdown
AI assistants are changing how we work. Here's what you need to know.

## Why AI Assistants?

They help with:
- [x] Writing and editing
- [x] Research and analysis
- [ ] Making coffee (not yet!)

> "The best tool is the one you actually use." — Someone wise

## Getting Started

Check out [OpenAI](tab:https://openai.com) or [Anthropic](tab:https://anthropic.com) for popular options.

---

*What's your experience with AI? Let me know!*

{{ previous_post }} {{ next_post }}
```

## Tips

1. **Preview before publishing** — Use the preview button to check formatting
2. **Use templates** — Set up a post template in dashboard settings for consistent headers
3. **Schedule posts** — Set `published_date` in the future
4. **Draft mode** — Don't click publish to keep as draft
5. **Custom CSS** — Add `class_name` and style in your blog's CSS
6. **SEO** — Always set `meta_description` and `meta_image`

## Troubleshooting

- **Post not showing?** Check `publish` status and `published_date`
- **Tags not working?** Use comma separation, no quotes
- **Styling issues?** Check `class_name` is slugified (lowercase, hyphens)
- **Date format error?** Use `YYYY-MM-DD HH:MM`

---

## 中文说明

# Bear Blog 技能

在 [Bear Blog](https://bearblog.dev)（一个极简、快速的博客平台）上创建、编辑和管理文章。

## 认证

Bear Blog 需要基于浏览器的认证。通过浏览器工具登录一次，cookie 将会持久保留。

```
browser action:navigate url:https://bearblog.dev/accounts/login/
```

## 创建文章

### 步骤 1：导航到文章编辑器

```
browser action:navigate url:https://bearblog.dev/<subdomain>/dashboard/posts/new/
```


### 步骤 2：填写编辑器

Bear Blog 使用**纯文本头部格式**。

编辑器字段为：
- `div#header_content`（contenteditable）：属性（每行一个）
- `textarea#body_content`：Markdown 正文

**已验证：** 在这两个字段上使用 `fill`/`type`，然后点击 **Publish**（或 **Save as draft**）。无需使用 `evaluate`。

**头部格式：**
```
title: Your Post Title
link: custom-slug
published_date: 2026-01-05 14:00
tags: tag1, tag2, tag3
make_discoverable: true
is_page: false
class_name: custom-css-class
meta_description: SEO description for the post
meta_image: https://example.com/image.jpg
lang: en
canonical_url: https://original-source.com/post
alias: alternative-url
```

**正文格式：** 标准 Markdown 加扩展（见下文）。

分隔符 `___`（三个下划线）用于模板中分隔头部与正文。

### 步骤 3：发布

点击发布按钮，或以 `publish: true` 提交表单。

## 文章属性参考

| 属性 | 说明 | 示例 |
|-----------|-------------|---------|
| `title` | 文章标题（必填） | `title: My Post` |
| `link` | 自定义 URL slug | `link: my-custom-url` |
| `published_date` | 发布日期/时间 | `published_date: 2026-01-05 14:30` |
| `tags` | 逗号分隔的标签 | `tags: tech, ai, coding` |
| `make_discoverable` | 在发现信息流中显示 | `make_discoverable: true` |
| `is_page` | 静态页面 vs 博客文章 | `is_page: false` |
| `class_name` | 自定义 CSS 类（slug 化） | `class_name: featured` |
| `meta_description` | SEO meta 描述 | `meta_description: A post about...` |
| `meta_image` | Open Graph 图片 URL | `meta_image: https://...` |
| `lang` | 语言代码 | `lang: fr` |
| `canonical_url` | 用于 SEO 的规范 URL | `canonical_url: https://...` |
| `alias` | 备用 URL 路径 | `alias: old-url` |

## 扩展 Markdown

Bear Blog 使用带插件的 [Mistune](https://github.com/lepture/mistune)：

### 文本格式
- `~~strikethrough~~` → ~~strikethrough~~
- `^superscript^` → 上标
- `~subscript~` → 下标
- `==highlighted==` → 高亮（mark）
- `**bold**` 和 `*italic*` — 标准

### 脚注
```markdown
Here's a sentence with a footnote.[^1]

[^1]: This is the footnote content.
```

### 任务列表
```markdown
- [x] Completed task
- [ ] Incomplete task
```

### 表格
```markdown
| Header 1 | Header 2 |
|----------|----------|
| Cell 1   | Cell 2   |
```

### 代码块
````markdown
```python
def hello():
    print("Hello, world!")
```
````

通过 Pygments 进行语法高亮（在 ``` 后指定语言）。

### 数学公式（LaTeX）
- 行内：`$E = mc^2$`
- 块级：`$$\int_0^\infty e^{-x^2} dx$$`

### 缩写
```markdown
*[HTML]: Hypertext Markup Language
The HTML specification is maintained by the W3C.
```

### 提示框（Admonitions）
```markdown
.. note::
   This is a note admonition.

.. warning::
   This is a warning.
```

### 目录
```markdown
.. toc::
```

## 动态变量

在内容中使用 `{{ variable }}`：

### 博客变量
- `{{ blog_title }}` — 博客标题
- `{{ blog_description }}` — 博客 meta 描述
- `{{ blog_created_date }}` — 博客创建日期
- `{{ blog_last_modified }}` — 距上次修改的时间
- `{{ blog_last_posted }}` — 距上次发文的时间
- `{{ blog_link }}` — 完整博客 URL
- `{{ tags }}` — 带链接的渲染标签列表

### 文章变量（在文章模板中）
- `{{ post_title }}` — 当前文章标题
- `{{ post_description }}` — 文章 meta 描述
- `{{ post_published_date }}` — 发布日期
- `{{ post_last_modified }}` — 距修改的时间
- `{{ post_link }}` — 完整文章 URL
- `{{ next_post }}` — 指向下一篇文章的链接
- `{{ previous_post }}` — 指向上一篇文章的链接

### 文章列表
```markdown
{{ posts }}
{{ posts limit:5 }}
{{ posts tag:"tech" }}
{{ posts tag:"tech,ai" limit:10 order:asc }}
{{ posts description:True image:True content:True }}
```

参数：
- `tag:` — 按标签筛选，逗号分隔
- `limit:` — 最大文章数量
- `order:` — `asc` 或 `desc`（默认：desc）
- `description:True` — 显示 meta 描述
- `image:True` — 显示 meta 图片
- `content:True` — 显示完整内容（仅在页面上）

### 邮件订阅（仅限升级版博客）
```markdown
{{ email-signup }}
{{ email_signup }}
```

## 链接

### 标准链接
```markdown
[Link text](https://example.com)
[Link with title](https://example.com "Title text")
```

### 在新标签页打开
在 URL 前加 `tab:` 前缀：
```markdown
[External link](tab:https://example.com)
```

### 标题锚点
标题会自动获得 slug 化的 ID：
```markdown
## My Section Title
```
链接到：`#my-section-title`

## 排版

自动替换：
- `(c)` → ©
- `(C)` → ©
- `(r)` → ®
- `(R)` → ®
- `(tm)` → ™
- `(TM)` → ™
- `(p)` → ℗
- `(P)` → ℗
- `+-` → ±

## 原始 HTML

Markdown 中直接支持 HTML：

```html
<div class="custom-class" style="text-align: center;">
  <p>Centered content with custom styling</p>
</div>
```

**注意：** 对于免费账户，`<script>`、`<object>`、`<embed>`、`<form>` 会被剥除。iframe 在白名单内（YouTube、Vimeo、Spotify 等）。

## iframe 来源白名单

- youtube.com, youtube-nocookie.com
- vimeo.com
- soundcloud.com
- spotify.com
- codepen.io
- google.com（docs、drive、maps）
- bandcamp.com
- apple.com（音乐嵌入）
- archive.org
- 以及更多……

## 仪表盘 URL

将 `<subdomain>` 替换为你的博客子域名：

- **博客列表：** `https://bearblog.dev/dashboard/`
- **仪表盘：** `https://bearblog.dev/<subdomain>/dashboard/`
- **文章列表：** `https://bearblog.dev/<subdomain>/dashboard/posts/`
- **新建文章：** `https://bearblog.dev/<subdomain>/dashboard/posts/new/`
- **编辑文章：** `https://bearblog.dev/<subdomain>/dashboard/posts/<uid>/`
- **样式：** `https://bearblog.dev/<subdomain>/dashboard/styles/`
- **导航：** `https://bearblog.dev/<subdomain>/dashboard/nav/`
- **分析：** `https://bearblog.dev/<subdomain>/dashboard/analytics/`
- **设置：** `https://bearblog.dev/<subdomain>/dashboard/settings/`

## 示例：完整文章

**头部内容：**
```
title: Getting Started with AI Assistants
link: ai-assistants-intro
published_date: 2026-01-05 15:00
meta_description: A beginner's guide to working with AI assistants
tags: ai, tutorial, tech
is_page: false
lang: en
```

**正文内容：**
```markdown
AI assistants are changing how we work. Here's what you need to know.

## Why AI Assistants?

They help with:
- [x] Writing and editing
- [x] Research and analysis
- [ ] Making coffee (not yet!)

> "The best tool is the one you actually use." — Someone wise

## Getting Started

Check out [OpenAI](tab:https://openai.com) or [Anthropic](tab:https://anthropic.com) for popular options.

---

*What's your experience with AI? Let me know!*

{{ previous_post }} {{ next_post }}
```

## 提示

1. **发布前预览** — 使用预览按钮检查格式
2. **使用模板** — 在仪表盘设置中配置文章模板，以保持头部一致
3. **定时发布** — 将 `published_date` 设为未来时间
4. **草稿模式** — 不点击发布即保存为草稿
5. **自定义 CSS** — 添加 `class_name` 并在博客 CSS 中设置样式
6. **SEO** — 始终设置 `meta_description` 和 `meta_image`

## 故障排查

- **文章未显示？** 检查 `publish` 状态和 `published_date`
- **标签不生效？** 使用逗号分隔，不要加引号
- **样式问题？** 检查 `class_name` 是否已 slug 化（小写、连字符）
- **日期格式错误？** 使用 `YYYY-MM-DD HH:MM`
