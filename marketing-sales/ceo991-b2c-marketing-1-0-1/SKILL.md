---
name: b2c-marketing
description: |
  通过 TikTok、Instagram Reels 和 YouTube Shorts 上的短视频内容进行 B2C 移动应用营销。在为消费者应用程序创建、安排或制定有机社交媒体内容策略时使用。涵盖幻灯片生成、标题编写、格式研究、通过 Post Bridge API 发布以及内容性能分析。
description_en: "B2C mobile app marketing via short-form video content on TikTok, Instagram Reels and YouTube Shorts. Use when creating, scheduling or planning organic social media content strategy for consumer apps. Covers slideshow generation, caption writing, format research, publishing via Post Bridge API and content performance analysis."
description_ar: "تسويق تطبيقات الجوال B2C عبر محتوى فيديو قصير على TikTok وInstagram Reels وYouTube Shorts. استخدمها عند إنشاء أو جدولة أو وضع استراتيجية محتوى تسويق اجتماعي عضوي لتطبيقات المستهلكين. تشمل إنشاء الشرائح وكتابة العناوين وبحث التنسيقات والنشر عبر Post Bridge API وتحليل أداء المحتوى."
description_ms: "Pemasaran aplikasi mudah alih B2C melalui kandungan video pendek di TikTok, Instagram Reels dan YouTube Shorts. Gunakan semasa mencipta, menjadualkan atau merangka strategi kandungan media sosial organik untuk aplikasi pengguna. Merangkumi penjanaan slaid, penulisan tajuk, kajian format, penerbitan melalui Post Bridge API dan analisis prestasi kandungan."
description_vi: "Tiếp thị ứng dụng di động B2C qua nội dung video ngắn trên TikTok, Instagram Reels và YouTube Shorts. Sử dụng khi tạo, lên lịch hoặc xây dựng chiến lược nội dung mạng xã hội tự nhiên cho ứng dụng dành cho người tiêu dùng. Bao gồm tạo slide, viết tiêu đề, nghiên cứu định dạng, đăng qua Post Bridge API và phân tích hiệu suất nội dung."

---

# B2C Marketing — Short-Form Video Content Machine

Automate organic B2C app marketing through short-form video on TikTok, Instagram Reels, and YouTube Shorts. This skill is based on a proven method that drove 30,000 downloads in one month with zero ad spend.

## The Growth Playbook

### Phase 1: Account Warmup (Days 1-2)
- Create new account(s) on Instagram and/or TikTok
- Scroll 15 min/day in your target audience niche ONLY
- Follow, comment, and like posts that your app/product is relevant to
- This teaches the algorithm where to push your content — CRITICAL for TikTok especially
- Never buy old accounts — they suck and have a locked-in audience you can't change
- Same email for multiple TikTok accounts is fine

### Phase 2: Research (Ongoing)
- Save any videos you see that you could remake to promote your app
- Study what other apps in your niche are doing
- Browse competitor accounts — sort by Popular on TikTok to see their top performers
- Note caption patterns, video length, hooks, hashtags
- Think creatively about how existing viral formats can showcase YOUR app

### Phase 3: Start Posting (Day 3+)
- Start with 1 post/day per warmed account — quality over quantity
- Every post needs a CTA relevant to your app (in caption, comment, or end of video)
- Views without downloads are useless — always tie content back to your app
- If you can't break 500 views after consistent posting, pause 2-3 days and improve content quality

### Phase 4: Find Your Winner
- Each app's "winning format" is unique — this may take 300+ videos to find
- Keep testing new formats, hooks, and angles
- Once you find a format that pops, DOUBLE DOWN on it
- Make variations of your winner — same hook structure, different content

### Phase 5: Scale with Post Bridge
- Once you have a winning format, scale to 2-6 posts/day
- Use Post Bridge API to upload and schedule across IG, TikTok, YouTube simultaneously
- Instagram as main platform, then reupload to YouTube, TikTok, and others via Post Bridge
- This takes 10x less time than posting manually on each platform

## What the Algorithm Wants

The algo LOVES two things:
1. **Watch time** — short videos (under 10 seconds) get highest completion rates
2. **Comments** — make content that drives people to comment ("what app is this?")

Your two goals with every piece of content: maximize watch time and drive comments.

Don't name the app in the caption — let people ask in comments. This drives engagement AND the algo rewards comment activity.

## Content Strategy

### Key Principles
- Hook in first 1-2 seconds (text overlay or surprising visual)
- "POV:" captions drive curiosity and shares
- Show the app in action, not just talking about it
- Emotional triggers: love, FOMO, curiosity, relatability
- 1 creative, well-thought-out post > 5 pieces of slop
- Log every lesson, iterate on what works

### The Hook Formula

**WINNING formula:** [Another person] + [conflict/doubt] → showed them [app/result] → they changed their mind

- Creates a story in the viewer's head — they picture the reaction
- It's about the HUMAN MOMENT, not the app
- Self-focused hooks about features/price → dead
- Always ask: "Who's the other person, and what's the conflict?"

### Hook Templates (adapt to your niche)
- `pov: [relatable scenario involving your app]`
- `found the cutest/best/most useful [app type] for [audience]`
- `may this type of [emotion] find you [emoji]`
- `[person] didn't believe me until I showed them this`
- `this [feature] is actually insane`
- `how did I not know about this sooner`

### Hashtag Strategy
- Max 4-5 hashtags per post
- Mix broad (#fyp #viral) with niche (#yourappniche)
- Don't include app name in hashtags unless it's already known

### Slideshow Format
AI-generated slideshows for TikTok/Reels — see `references/slideshow-method.md`:
- Use AI image generation for frames
- Add text overlays programmatically
- Great for apps without visual demo content

## Posting via Post Bridge API

Base: `https://api.post-bridge.com` | Auth: `Authorization: Bearer <key>`

### Setup
1. Create Post Bridge account at post-bridge.com ($9/mo, API add-on $14/mo)
2. Connect your social accounts (TikTok, Instagram, YouTube, Twitter, etc.)
3. Get API key from Settings → API
4. Store in workspace `.env`: `POST_BRIDGE_API_KEY=pb_live_xxxxx`

### Posting Flow
1. `POST /v1/media/create-upload-url` → `{ "mime_type": "video/mp4", "size_bytes": <int>, "name": "file.mp4" }`
2. `PUT <upload_url>` with binary file
3. `POST /v1/posts` with caption, media IDs, social_account IDs, optional `scheduled_at`
4. `GET /v1/posts/<id>` to check status

### Platform Configs (pass in `platform_configurations`)
- **TikTok:** `{ draft: true, video_cover_timestamp_ms: 3000 }` — draft lets you add trending sound manually
- **Instagram:** `{ video_cover_timestamp_ms: 3000 }` — normal reel by default
- **YouTube:** `{ video_cover_timestamp_ms: 3000 }` — posts as Short automatically

### Scheduling
- Set `scheduled_at` (ISO 8601 UTC) to schedule ahead
- Omit for instant post
- Stagger posts throughout the day (e.g. 9am + 3pm)

## Performance Tracking

Track every post in a local file:
- Post ID, platform, caption, format type, date
- Check views by browsing platform pages
- Note which hooks/formats perform best
- Weekly review: double down on winners, try new variations of top performers
- If a format stops working, go back to research phase

## Daily Workflow

1. Pick next unposted video from content folder
2. Extract frame → read text overlay → write caption + hashtags
3. Upload media → create post → schedule or post instantly
4. Move video to `posted/` subfolder
5. Set cron to check post status 5 mins after scheduled time
6. Report results (include TikTok caption in copy-paste block if using draft mode)
7. Repeat for each daily post slot

---

## 中文说明

# B2C 营销 — 短视频内容机器

通过 TikTok、Instagram Reels 和 YouTube Shorts 上的短视频，实现 B2C 应用的有机营销自动化。本技能基于一套经过验证的方法，该方法在一个月内零广告投入实现了 30,000 次下载。

## 增长操作手册

### 第 1 阶段：账号预热（第 1-2 天）
- 在 Instagram 和/或 TikTok 上创建新账号
- 每天仅在你的目标受众细分领域中刷 15 分钟
- 关注、评论并点赞与你的应用/产品相关的帖子
- 这能教会算法将你的内容推送到哪里——尤其对 TikTok 至关重要
- 切勿购买旧账号——它们很糟糕，且有你无法改变的固定受众
- 多个 TikTok 账号使用同一个邮箱是可以的

### 第 2 阶段：调研（持续进行）
- 保存任何你看到的、可以重制来推广你应用的视频
- 研究你所在细分领域的其他应用在做什么
- 浏览竞争对手账号——在 TikTok 上按热门排序，查看他们表现最好的内容
- 记录标题模式、视频时长、钩子和话题标签
- 创造性地思考现有的爆款形式如何能展示你的应用

### 第 3 阶段：开始发布（第 3 天起）
- 每个已预热的账号从每天 1 条帖子开始——质量优于数量
- 每条帖子都需要一个与你应用相关的 CTA（在标题、评论或视频结尾处）
- 没有下载的播放量毫无意义——始终将内容与你的应用关联起来
- 如果在持续发布后仍无法突破 500 次播放，暂停 2-3 天并提升内容质量

### 第 4 阶段：找到你的爆款
- 每个应用的"爆款形式"都是独一无二的——可能需要 300 多条视频才能找到
- 持续测试新的形式、钩子和角度
- 一旦找到能爆的形式，就**加倍投入**
- 制作你爆款的变体——相同的钩子结构，不同的内容

### 第 5 阶段：通过 Post Bridge 扩展规模
- 一旦有了爆款形式，就扩展到每天 2-6 条帖子
- 使用 Post Bridge API 同时上传并安排在 IG、TikTok、YouTube 上发布
- 以 Instagram 为主平台，然后通过 Post Bridge 重新上传到 YouTube、TikTok 及其他平台
- 这比在每个平台上手动发布节省 10 倍时间

## 算法想要什么

算法喜欢两样东西：
1. **观看时长**——短视频（10 秒以内）的完播率最高
2. **评论**——制作能驱使人们评论的内容（"这是什么应用？"）

你每条内容的两个目标：最大化观看时长并驱动评论。

不要在标题中点名应用——让人们在评论中询问。这能驱动互动，同时算法会奖励评论活跃度。

## 内容策略

### 关键原则
- 在前 1-2 秒抓住注意力（文字叠加或令人惊讶的视觉效果）
- "POV:" 标题能激发好奇心和分享
- 展示应用的实际操作，而不只是谈论它
- 情感触发点：爱、FOMO（错失恐惧）、好奇心、共鸣感
- 1 条有创意、深思熟虑的帖子 > 5 条粗制滥造的内容
- 记录每条经验教训，对有效的内容进行迭代

### 钩子公式

**制胜公式：** [另一个人] + [冲突/怀疑] → 向他们展示了 [应用/结果] → 他们改变了想法

- 在观众脑海中构建一个故事——他们会想象那个反应
- 关键在于**人性化的时刻**，而非应用本身
- 关于功能/价格的自我中心型钩子 → 死路一条
- 永远问：「另一个人是谁，冲突是什么？」

### 钩子模板（根据你的细分领域调整）
- `pov: [relatable scenario involving your app]`
- `found the cutest/best/most useful [app type] for [audience]`
- `may this type of [emotion] find you [emoji]`
- `[person] didn't believe me until I showed them this`
- `this [feature] is actually insane`
- `how did I not know about this sooner`

### 话题标签策略
- 每条帖子最多 4-5 个话题标签
- 将宽泛标签（#fyp #viral）与细分标签（#yourappniche）混用
- 除非应用已为人所知，否则不要在话题标签中包含应用名称

### 幻灯片形式
为 TikTok/Reels 生成的 AI 幻灯片——参见 `references/slideshow-method.md`：
- 使用 AI 图像生成来制作帧
- 通过编程方式添加文字叠加
- 非常适合没有可视化演示内容的应用

## 通过 Post Bridge API 发布

基础地址：`https://api.post-bridge.com` | 鉴权：`Authorization: Bearer <key>`

### 设置
1. 在 post-bridge.com 创建 Post Bridge 账号（$9/月，API 附加组件 $14/月）
2. 连接你的社交账号（TikTok、Instagram、YouTube、Twitter 等）
3. 从 Settings → API 获取 API 密钥
4. 存储在工作区 `.env` 中：`POST_BRIDGE_API_KEY=pb_live_xxxxx`

### 发布流程
1. `POST /v1/media/create-upload-url` → `{ "mime_type": "video/mp4", "size_bytes": <int>, "name": "file.mp4" }`
2. `PUT <upload_url>` 携带二进制文件
3. `POST /v1/posts` 携带标题、媒体 ID、social_account ID 以及可选的 `scheduled_at`
4. `GET /v1/posts/<id>` 检查状态

### 平台配置（在 `platform_configurations` 中传入）
- **TikTok:** `{ draft: true, video_cover_timestamp_ms: 3000 }`——草稿模式允许你手动添加热门音效
- **Instagram:** `{ video_cover_timestamp_ms: 3000 }`——默认为普通 Reel
- **YouTube:** `{ video_cover_timestamp_ms: 3000 }`——自动以 Short 形式发布

### 排程
- 设置 `scheduled_at`（ISO 8601 UTC）以提前排程
- 省略则立即发布
- 将帖子分散到一天之内（例如上午 9 点 + 下午 3 点）

## 性能追踪

在本地文件中追踪每条帖子：
- 帖子 ID、平台、标题、形式类型、日期
- 通过浏览平台页面查看播放量
- 记录哪些钩子/形式表现最好
- 每周复盘：加倍投入爆款，尝试表现最佳内容的新变体
- 如果某个形式不再有效，回到调研阶段

## 每日工作流

1. 从内容文件夹中挑选下一个未发布的视频
2. 提取帧 → 读取文字叠加 → 撰写标题 + 话题标签
3. 上传媒体 → 创建帖子 → 排程或立即发布
4. 将视频移动到 `posted/` 子文件夹
5. 设置 cron 在排程时间后 5 分钟检查帖子状态
6. 报告结果（如果使用草稿模式，将 TikTok 标题包含在可复制粘贴的代码块中）
7. 为每个每日发布时段重复以上步骤
