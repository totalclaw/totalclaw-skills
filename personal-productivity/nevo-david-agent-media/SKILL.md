---
name: agent-media
description: 使用“agent-media”CLI 从终端进行 AI UGC 视频制作。
description_en: >-
  AI UGC video production from terminal using "agent-media" CLI.
description_ar: >-
  إنتاج فيديو AI UGC من المحطة باستخدام "agent-media" CLI.
description_ms: >-
  Gunakan CLI "agent-media" untuk penghasilan video UGC AI daripada terminal.
description_vi: >-
  Sử dụng CLI "agent-media" để sản xuất video UGC AI từ terminal.
homepage: https://github.com/gitroomhq/agent-media
metadata: {"clawdbot":{"emoji":"🌎","requires":{"bins":[],"env":[]}}}
---

npm release: https://www.npmjs.com/package/agent-media-cli
agent-media cli github: https://github.com/gitroomhq/agent-media
official website: https://agent-media.ai

# agent-media — AI UGC Video Production & Media Generation

Produce complete UGC videos and SaaS review videos from the terminal using the `agent-media` CLI.

---

## MANDATORY RULES — READ BEFORE EVERY COMMAND

**You MUST follow ALL of these rules. Violating any rule produces a broken, unwatchable video.**

### Rule 1: ALWAYS use `--actor`
Every UGC video MUST include `--actor <slug>`. Without an actor, there is no talking head and no lip sync — the video will just be a static image with voiceover. If the user hasn't specified an actor, ask them to pick one or default to a popular one like `sofia` or `naomi`. Run `agent-media actor list` to browse options.

### Rule 2: ALWAYS count words — 2.5 words per second
Natural speech is 2.5 words/second. Scripts MUST match the target duration:
- **5s video** → ~12 words max
- **10s video** → ~25 words max
- **15s video** → ~37 words max

If the user provides a script that is too long, YOU MUST rewrite it to fit. A 73-word script crammed into 15 seconds will sound robotic and lose lip sync. NEVER submit a script that exceeds the word limit.

### Rule 3: SaaS reviews MUST have screenshots
For any SaaS/product review video, you MUST provide 1-3 product screenshots via `--broll --broll-images`. Without screenshots, the video has no product context — viewers see only a talking head with no evidence of the product.

`--broll-images` accepts both **HTTP/HTTPS URLs** and **local file paths** (local files are auto-uploaded). Images are **semantically matched** to the most relevant broll scene based on filename — so use descriptive filenames! Examples:
- `--broll-images ./dashboard.png,./calendar-view.png` (local files — descriptive names!)
- `--broll-images https://example.com/pricing-page.png,https://example.com/editor.png` (URLs)
- Mix of both works too

If the user provides a product URL but no screenshots, visit the site yourself and extract image URLs from the page.

### Rule 4: SaaS reviews MUST have the product name
Ask the user: "What SaaS product should I review?" Do NOT proceed without it. The product name must appear in the script so it shows up in subtitles.

### Rule 5: Always use `--sync`
Always append `--sync` to wait for the result and get the output URL.

### Rule 6: Name screenshot files descriptively
Broll images are **semantically matched** to scenes by filename. Use descriptive names so the AI assigns the right image to the right scene:
- **GOOD**: `dashboard.png`, `calendar-view.png`, `post-editor.png`
- **BAD**: `screenshot1.png`, `IMG_0042.png`, `image.png`

When saving screenshots for `--broll-images`, rename them to describe what they show.

---

## Prerequisites

The `agent-media` CLI must be installed and authenticated:

```bash
npm install -g agent-media-cli
agent-media login
```

Verify with `agent-media whoami`. If not logged in, run `agent-media login` and follow the OTP flow.

## UGC Pipeline (Flagship Feature)

The UGC pipeline turns a script into a complete video with AI talking heads, B-roll, voiceover, and animated subtitles — one command.

### Flow

Script → Scene splitting → TTS voiceover → AI talking heads + B-roll → Crossfade assembly → Animated subtitles → Background music → End screen CTA

### Basic UGC

```bash
# ALWAYS include --actor for talking heads + lip sync
agent-media ugc "Ever wonder why some videos go viral? Here's the secret..." --actor sofia --sync

# From file
agent-media ugc ./script.txt --actor naomi --sync

# AI-generated script from a product description
agent-media ugc -g "A fitness tracker that monitors sleep quality" --actor marcus --sync
```

### UGC with B-roll

```bash
# With B-roll cutaway scenes mixed in
agent-media ugc "Your script here..." --actor marcus --broll --sync

# With product screenshots as B-roll (REQUIRED for SaaS reviews)
agent-media ugc "Your script here..." --actor sofia --broll --broll-images https://example.com/screenshot1.png,https://example.com/screenshot2.png --sync
```

### UGC Flags

| Flag | Description | Example |
|------|-------------|---------|
| `--actor <slug>` | Library actor for talking heads | `--actor sofia` |
| `--persona <slug>` | Custom persona (cloned voice + face) | `--persona brand-voice` |
| `--face-url <url>` | Direct face photo URL or local file | `--face-url ./photo.png` |
| `--voice <name>` | TTS voice | `--voice nova` |
| `--tone <name>` | Voice tone: energetic, calm, confident, dramatic | `--tone energetic` |
| `--style <name>` | Subtitle style (default: hormozi) | `--style bold` |
| `-d, --duration <s>` | Target duration: 5, 10, or 15 seconds | `--duration 10` |
| `--aspect <ratio>` | Aspect ratio: 9:16, 16:9, 1:1 | `--aspect 16:9` |
| `--music <genre>` | Background music: chill, energetic, corporate, dramatic, upbeat | `--music chill` |
| `--cta <text>` | End screen call-to-action text | `--cta "Follow for more"` |
| `--broll` | Enable B-roll cutaway scenes | `--broll` |
| `--broll-images <urls>` | Comma-separated screenshot/image URLs for B-roll | `--broll-images url1,url2` |
| `--template <slug>` | Script template (see below) | `--template saas-review` |
| `-g, --generate-script <prompt>` | AI-generate script from description | `-g "yoga mat product"` |
| `--product-url <url>` | Product URL for script generation context | `--product-url https://...` |
| `-s, --sync` | Wait for completion and print output URL | `--sync` |

### Script Templates

| Template | Structure | Best For |
|----------|-----------|----------|
| `monologue` | Hook → Body → CTA | Direct-to-camera talking |
| `testimonial` | Problem → Solution → Result → CTA | Customer stories |
| `product-review` | Intro → Experience → Verdict → CTA | Product reviews |
| `problem-solution` | Hook → Pain → Solution → CTA | Before/after pain points |
| `saas-review` | Hook → Walkthrough → Opinion → CTA | SaaS/app reviews |
| `before-after` | Hook → Before → After → CTA | Transformations |
| `listicle` | Hook → Tip 1 → Tip 2 → Tip 3 + CTA | Tips and lists |
| `product-demo` | Intro → Demo → Recap → CTA | Product walkthroughs |

### Subtitle Styles

Available styles: `hormozi` (yellow karaoke highlight, default), `minimal`, `bold` (neon cyan), `karaoke` (green pop), `clean` (white on dark), `tiktok`, `neon`

## SaaS Review Videos

Generate a complete SaaS review video. **ALL FOUR are required — do NOT skip any:**
1. **Product name** in the script (so it appears in subtitles)
2. **`--actor`** (for talking head + lip sync)
3. **`--broll --broll-images`** with 1-3 product screenshot URLs
4. **Script word count** matching duration (2.5 words/sec)

### Step-by-Step Flow (FOLLOW THIS EXACTLY)

1. **Get product name** — ask user if not provided. STOP if missing.
2. **Get 1-3 screenshot URLs** — ask user, or if they give a URL, visit the site and extract `<img>` URLs showing the product dashboard/UI. STOP if no screenshots.
3. **Pick an actor** — ask user or default to `naomi` or `sofia`. Run `agent-media actor list` if they want to browse.
4. **Write the script** — MUST be ~25 words for 10s or ~37 words for 15s. Mention the product name 2-3 times. Count the words before submitting.
5. **Run the command** with ALL required flags:

```bash
# CORRECT — descriptive filenames so images match the right scenes
agent-media ugc "Postiz is the best social media tool I've used. Postiz schedules across twenty-five platforms with AI. Try Postiz today." \
  --actor naomi --duration 10 --style hormozi --broll \
  --broll-images ./postiz-dashboard.png,./postiz-calendar.png --sync

# CORRECT — URLs with descriptive paths work too
agent-media ugc "Postiz is the best social media tool I've used. Postiz schedules across twenty-five platforms with AI. Try Postiz today." \
  --actor naomi --duration 10 --style hormozi --broll \
  --broll-images "https://postiz.com/dashboard-screenshot.png,https://postiz.com/scheduling-view.png" --sync

# WRONG — no actor, no screenshots, script too long
agent-media ugc "Here's how to schedule a post in Postiz step by step..." --sync
```

### Review Flags

| Flag | Description | Example |
|------|-------------|---------|
| `--actor <slug>` | AI actor (**required**) | `--actor naomi` |
| `--broll` | Enable B-roll scenes (**required** for reviews) | `--broll` |
| `--broll-images <paths>` | Screenshot URLs or local files (**required**, 1-3) | `--broll-images ./img1.png,./img2.png` |
| `--duration <s>` | 5, 10, or 15 seconds | `--duration 10` |
| `--style <name>` | Subtitle style | `--style hormozi` |
| `--cta <text>` | End screen text | `--cta "Try it free"` |
| `-s, --sync` | Wait for result (**always use**) | `--sync` |

## Persona Management

Save voice + face combos for consistent UGC across videos:

```bash
# Create a persona from voice sample + face photo
agent-media persona create --name "brand-voice" --voice ./sample.mp3 --face ./photo.png

# List personas
agent-media persona list

# Use in UGC
agent-media ugc "Your script..." --persona brand-voice --sync

# Delete
agent-media persona delete <persona-id>
```

## Add Subtitles to Any Video

```bash
agent-media subtitle <video-path-or-job-id> --style hormozi --sync
agent-media subtitle ./my-video.mp4 --style bold --sync
```

## Pricing

| Plan | Price | Monthly Credits | ~10s Videos |
|------|-------|-----------------|-------------|
| Creator | $39/mo | 2,500 | ~3 |
| Pro | $69/mo | 5,000 | ~6 |
| Pro Plus | $129/mo | 10,000 | ~12 |

~800 credits per 10s video. Pay-as-you-go credit packs also available. Run `agent-media credits` to check balance.

## Job Management

```bash
agent-media status <job-id>     # Check job status
agent-media list                # List recent jobs
agent-media download <job-id>   # Download output media
agent-media cancel <job-id>     # Cancel and refund credits
agent-media retry <job-id>      # Retry a failed job
```

## Account

```bash
agent-media whoami              # Current user info
agent-media credits             # Credit balance
agent-media subscribe           # Manage subscription
agent-media login / logout      # Authentication
```

## Checklist Before Every UGC Command

Before running ANY `agent-media ugc` command, verify:
- [ ] `--actor` is included (no actor = no talking head = broken video)
- [ ] Script word count matches duration (count words: 5s=12, 10s=25, 15s=37)
- [ ] `--sync` is appended
- [ ] For SaaS reviews: `--broll --broll-images` with 1-3 screenshot URLs
- [ ] For SaaS reviews: product name appears 2-3 times in script
- [ ] Credits are sufficient (`agent-media credits`)

---

## 中文说明

npm release: https://www.npmjs.com/package/agent-media-cli
agent-media cli github: https://github.com/gitroomhq/agent-media
official website: https://agent-media.ai

# agent-media — AI UGC 视频制作与媒体生成

使用 `agent-media` CLI 从终端制作完整的 UGC 视频和 SaaS 评测视频。

---

## 强制规则 — 每次执行命令前必读

**你必须遵守以下所有规则。违反任何一条都会产出损坏、无法观看的视频。**

### 规则 1：始终使用 `--actor`
每个 UGC 视频都必须包含 `--actor <slug>`。没有演员就没有出镜口播头像、也没有对口型 — 视频将只是一张静态图片加配音。如果用户未指定演员，请让他们挑选一个，或默认使用热门演员如 `sofia` 或 `naomi`。运行 `agent-media actor list` 浏览可选项。

### 规则 2：始终数词数 — 每秒 2.5 个词
自然语速为每秒 2.5 个词。脚本必须匹配目标时长：
- **5 秒视频** → 最多约 12 个词
- **10 秒视频** → 最多约 25 个词
- **15 秒视频** → 最多约 37 个词

如果用户提供的脚本过长，你必须将其重写以适配时长。把 73 个词硬塞进 15 秒会听起来很机械并丢失对口型。绝不要提交超出词数限制的脚本。

### 规则 3：SaaS 评测必须有截图
对于任何 SaaS/产品评测视频，你必须通过 `--broll --broll-images` 提供 1-3 张产品截图。没有截图，视频就缺乏产品背景 — 观众只会看到一个口播头像，没有任何产品证据。

`--broll-images` 同时接受 **HTTP/HTTPS URL** 和 **本地文件路径**（本地文件会自动上传）。图片会根据文件名 **语义匹配** 到最相关的 broll 场景 — 所以请使用描述性文件名！示例：
- `--broll-images ./dashboard.png,./calendar-view.png`（本地文件 — 描述性命名！）
- `--broll-images https://example.com/pricing-page.png,https://example.com/editor.png`（URL）
- 两者混用也可以

如果用户提供了产品 URL 但没有截图，请自行访问该站点并从页面中提取图片 URL。

### 规则 4：SaaS 评测必须有产品名称
询问用户："我应该评测哪款 SaaS 产品？" 在没有得到答复前不要继续。产品名称必须出现在脚本中，以便显示在字幕里。

### 规则 5：始终使用 `--sync`
始终追加 `--sync` 以等待结果并获取输出 URL。

### 规则 6：为截图文件取描述性名称
Broll 图片会根据文件名 **语义匹配** 到场景。请使用描述性名称，以便 AI 将正确的图片分配到正确的场景：
- **好**：`dashboard.png`、`calendar-view.png`、`post-editor.png`
- **差**：`screenshot1.png`、`IMG_0042.png`、`image.png`

为 `--broll-images` 保存截图时，请将其重命名为能描述其内容的名称。

---

## 前置条件

必须已安装并完成认证的 `agent-media` CLI：

```bash
npm install -g agent-media-cli
agent-media login
```

用 `agent-media whoami` 验证。如果未登录，运行 `agent-media login` 并按照 OTP 流程操作。

## UGC 流水线（旗舰功能）

UGC 流水线只需一条命令，就能将脚本转化为包含 AI 口播头像、B-roll、配音和动画字幕的完整视频。

### 流程

脚本 → 场景切分 → TTS 配音 → AI 口播头像 + B-roll → 交叉淡入组装 → 动画字幕 → 背景音乐 → 结尾画面 CTA

### 基础 UGC

```bash
# ALWAYS include --actor for talking heads + lip sync
agent-media ugc "Ever wonder why some videos go viral? Here's the secret..." --actor sofia --sync

# From file
agent-media ugc ./script.txt --actor naomi --sync

# AI-generated script from a product description
agent-media ugc -g "A fitness tracker that monitors sleep quality" --actor marcus --sync
```

### 带 B-roll 的 UGC

```bash
# With B-roll cutaway scenes mixed in
agent-media ugc "Your script here..." --actor marcus --broll --sync

# With product screenshots as B-roll (REQUIRED for SaaS reviews)
agent-media ugc "Your script here..." --actor sofia --broll --broll-images https://example.com/screenshot1.png,https://example.com/screenshot2.png --sync
```

### UGC 参数

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--actor <slug>` | 口播头像所用的素材库演员 | `--actor sofia` |
| `--persona <slug>` | 自定义角色（克隆的声音 + 面孔） | `--persona brand-voice` |
| `--face-url <url>` | 直接的面孔照片 URL 或本地文件 | `--face-url ./photo.png` |
| `--voice <name>` | TTS 声音 | `--voice nova` |
| `--tone <name>` | 语音语气：energetic、calm、confident、dramatic | `--tone energetic` |
| `--style <name>` | 字幕样式（默认：hormozi） | `--style bold` |
| `-d, --duration <s>` | 目标时长：5、10 或 15 秒 | `--duration 10` |
| `--aspect <ratio>` | 宽高比：9:16、16:9、1:1 | `--aspect 16:9` |
| `--music <genre>` | 背景音乐：chill、energetic、corporate、dramatic、upbeat | `--music chill` |
| `--cta <text>` | 结尾画面行动号召文案 | `--cta "Follow for more"` |
| `--broll` | 启用 B-roll 切换场景 | `--broll` |
| `--broll-images <urls>` | 用于 B-roll 的逗号分隔截图/图片 URL | `--broll-images url1,url2` |
| `--template <slug>` | 脚本模板（见下文） | `--template saas-review` |
| `-g, --generate-script <prompt>` | 根据描述由 AI 生成脚本 | `-g "yoga mat product"` |
| `--product-url <url>` | 用于脚本生成上下文的产品 URL | `--product-url https://...` |
| `-s, --sync` | 等待完成并打印输出 URL | `--sync` |

### 脚本模板

| 模板 | 结构 | 最适用于 |
|----------|-----------|----------|
| `monologue` | Hook → Body → CTA | 直面镜头口播 |
| `testimonial` | Problem → Solution → Result → CTA | 客户故事 |
| `product-review` | Intro → Experience → Verdict → CTA | 产品评测 |
| `problem-solution` | Hook → Pain → Solution → CTA | 前后对比的痛点 |
| `saas-review` | Hook → Walkthrough → Opinion → CTA | SaaS/应用评测 |
| `before-after` | Hook → Before → After → CTA | 转变效果 |
| `listicle` | Hook → Tip 1 → Tip 2 → Tip 3 + CTA | 技巧与清单 |
| `product-demo` | Intro → Demo → Recap → CTA | 产品演示 |

### 字幕样式

可用样式：`hormozi`（黄色卡拉 OK 高亮，默认）、`minimal`、`bold`（霓虹青色）、`karaoke`（绿色弹跳）、`clean`（深色背景白字）、`tiktok`、`neon`

## SaaS 评测视频

生成完整的 SaaS 评测视频。**以下四项全部必需 — 不要跳过任何一项：**
1. 脚本中的 **产品名称**（以便出现在字幕中）
2. **`--actor`**（用于口播头像 + 对口型）
3. 带 1-3 张产品截图 URL 的 **`--broll --broll-images`**
4. 与时长匹配的 **脚本词数**（每秒 2.5 个词）

### 分步流程（请严格遵循）

1. **获取产品名称** — 若未提供则询问用户。缺失则停止。
2. **获取 1-3 张截图 URL** — 询问用户，或若他们给了一个 URL，访问该站点并提取展示产品仪表盘/界面的 `<img>` URL。无截图则停止。
3. **挑选演员** — 询问用户或默认使用 `naomi` 或 `sofia`。若他们想浏览可运行 `agent-media actor list`。
4. **撰写脚本** — 10 秒约 25 个词，15 秒约 37 个词。提及产品名称 2-3 次。提交前数词数。
5. **运行命令**，包含所有必需参数：

```bash
# CORRECT — descriptive filenames so images match the right scenes
agent-media ugc "Postiz is the best social media tool I've used. Postiz schedules across twenty-five platforms with AI. Try Postiz today." \
  --actor naomi --duration 10 --style hormozi --broll \
  --broll-images ./postiz-dashboard.png,./postiz-calendar.png --sync

# CORRECT — URLs with descriptive paths work too
agent-media ugc "Postiz is the best social media tool I've used. Postiz schedules across twenty-five platforms with AI. Try Postiz today." \
  --actor naomi --duration 10 --style hormozi --broll \
  --broll-images "https://postiz.com/dashboard-screenshot.png,https://postiz.com/scheduling-view.png" --sync

# WRONG — no actor, no screenshots, script too long
agent-media ugc "Here's how to schedule a post in Postiz step by step..." --sync
```

### 评测参数

| 参数 | 说明 | 示例 |
|------|-------------|---------|
| `--actor <slug>` | AI 演员（**必需**） | `--actor naomi` |
| `--broll` | 启用 B-roll 场景（评测 **必需**） | `--broll` |
| `--broll-images <paths>` | 截图 URL 或本地文件（**必需**，1-3 张） | `--broll-images ./img1.png,./img2.png` |
| `--duration <s>` | 5、10 或 15 秒 | `--duration 10` |
| `--style <name>` | 字幕样式 | `--style hormozi` |
| `--cta <text>` | 结尾画面文案 | `--cta "Try it free"` |
| `-s, --sync` | 等待结果（**务必使用**） | `--sync` |

## 角色管理

保存声音 + 面孔组合，以在多个视频间保持一致的 UGC：

```bash
# Create a persona from voice sample + face photo
agent-media persona create --name "brand-voice" --voice ./sample.mp3 --face ./photo.png

# List personas
agent-media persona list

# Use in UGC
agent-media ugc "Your script..." --persona brand-voice --sync

# Delete
agent-media persona delete <persona-id>
```

## 为任意视频添加字幕

```bash
agent-media subtitle <video-path-or-job-id> --style hormozi --sync
agent-media subtitle ./my-video.mp4 --style bold --sync
```

## 定价

| 套餐 | 价格 | 每月额度 | ~10 秒视频数 |
|------|-------|-----------------|-------------|
| Creator | $39/mo | 2,500 | ~3 |
| Pro | $69/mo | 5,000 | ~6 |
| Pro Plus | $129/mo | 10,000 | ~12 |

每个 10 秒视频约 800 额度。也提供按需购买的额度包。运行 `agent-media credits` 查看余额。

## 任务管理

```bash
agent-media status <job-id>     # Check job status
agent-media list                # List recent jobs
agent-media download <job-id>   # Download output media
agent-media cancel <job-id>     # Cancel and refund credits
agent-media retry <job-id>      # Retry a failed job
```

## 账户

```bash
agent-media whoami              # Current user info
agent-media credits             # Credit balance
agent-media subscribe           # Manage subscription
agent-media login / logout      # Authentication
```

## 每次执行 UGC 命令前的核查清单

在运行任何 `agent-media ugc` 命令之前，请确认：
- [ ] 已包含 `--actor`（无演员 = 无口播头像 = 损坏视频）
- [ ] 脚本词数与时长匹配（数词数：5 秒=12，10 秒=25，15 秒=37）
- [ ] 已追加 `--sync`
- [ ] 对于 SaaS 评测：带 1-3 张截图 URL 的 `--broll --broll-images`
- [ ] 对于 SaaS 评测：产品名称在脚本中出现 2-3 次
- [ ] 额度充足（`agent-media credits`）
