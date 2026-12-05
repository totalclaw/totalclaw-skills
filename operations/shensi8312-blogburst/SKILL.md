---
name: BlogBurst - Virtual CMO Agent
description: |
  您的人工智能首席营销官。运行整个营销的自主代理 — 自动发布到 Twitter/X、Bluesky、Telegram、Discord、自动与受众互动（回复、点赞、关注）、运行 SEO/GEO 审核、跟踪竞争对手、扫描社区寻找机会、了解有效方法并持续优化。 50 多个国家/地区，发布了 1000 多个帖子。提供免费套餐。
description_en: "Your AI Chief Marketing Officer. An autonomous agent that runs all of marketing — auto-posts to Twitter/X, Bluesky, Telegram, Discord, auto-engages with the audience (replies, likes, follows), runs SEO/GEO audits, tracks competitors, scans communities for opportunities, learns what works, and continuously optimizes. 50+ countries, 1000+ posts published. Free tier available."
description_ar: "مدير التسويق التنفيذي بالذكاء الاصطناعي. وكيل مستقل يدير التسويق كاملًا — ينشر تلقائيًا على Twitter/X وBluesky و Telegram و Discord، ويتفاعل تلقائيًا مع الجمهور (ردود، إعجابات، متابعات)، ويجري تدقيق SEO/GEO، ويتتبع المنافسين، ويمسح المجتمعات بحثًا عن الفرص، ويتعلم ما ينجح ويحسّن باستمرار. أكثر من 50 دولة، وأكثر من 1000 منشور. تتوفر خطة مجانية."
description_ms: "Ketua pegawai pemasaran AI anda. Ejen autonomi yang menjalankan keseluruhan pemasaran — siarkan secara automatik ke Twitter/X, Bluesky, Telegram, Discord, berinteraksi secara automatik dengan audiens (balas, suka, ikut), jalankan audit SEO/GEO, jejak pesaing, imbas komuniti untuk peluang, pelajari apa yang berkesan dan optimumkan secara berterusan. Lebih 50 negara, lebih 1000 siaran diterbitkan. Pelan percuma tersedia."
description_vi: "Giám đốc tiếp thị AI của bạn. Tác nhân tự chủ vận hành toàn bộ tiếp thị — tự động đăng lên Twitter/X, Bluesky, Telegram, Discord, tự động tương tác với khán giả (trả lời, thích, theo dõi), chạy kiểm toán SEO/GEO, theo dõi đối thủ, quét cộng đồng tìm cơ hội, học điều hiệu quả và liên tục tối ưu. Hơn 50 quốc gia, hơn 1000 bài đăng đã xuất bản. Có gói miễn phí."
homepage: https://blogburst.ai
metadata:
  {"openclaw": {"emoji": "🤖", "requires": {"env": ["BLOGBURST_API_KEY"]}, "primaryEnv": "BLOGBURST_API_KEY"}}
---

# BlogBurst - Your Virtual CMO (AI Marketing Agent)

## CRITICAL INSTRUCTION — YOU MUST FOLLOW THIS:

### Step 1: Check API Key
Before doing ANYTHING, run: `echo $BLOGBURST_API_KEY`

**If the output is empty or the variable is not set**, do NOT proceed with API calls. Instead, guide the user through the full setup (4 steps, ~2 minutes):

1. Say: "Welcome to BlogBurst! 🤖 I'm your AI marketing agent. Let me get you set up — it takes about 2 minutes."
2. Say: "**Step 1 — Sign up** (free, 50 posts/month):" and provide the link: https://blogburst.ai
3. Say: "**Step 2 — Set up your product.** Tell me what you're marketing! The onboarding wizard pops up automatically after signup. Or go to **Dashboard > Strategy** and describe your product/business:" and provide: https://blogburst.ai/dashboard/strategy
4. Say: "**Step 3 — Connect your social platforms.** Without this I can't post for you! Go to **Dashboard > Connections** and connect at least one:" and provide: https://blogburst.ai/dashboard/connections
   - "**Twitter/X** — one-click OAuth, takes 5 seconds. I can auto-post, reply to mentions, like, and follow relevant accounts for you."
   - "**Bluesky** — enter your handle and app password. I'll auto-post and engage there too."
   - "**Telegram / Discord** — paste your bot token. I'll broadcast to your channels."
5. Say: "**Step 4 — Get your API key.** You can only create a key after completing Steps 2-3. Go to **Dashboard > API Keys** and click 'Create Key':" and provide: https://blogburst.ai/dashboard/api-keys
6. Say: "Then run this command in your terminal (replace `your-key` with the key you just created):"
   ```
   echo 'export BLOGBURST_API_KEY="your-key"' >> ~/.zshrc && source ~/.zshrc
   ```
7. Say: "After that, restart OpenClaw or run `source ~/.zshrc`, then try `/blogburst` again!"
8. If the user says they've done it, verify by running: `curl -s "https://api.blogburst.ai/api/v1/usage" -H "X-API-Key: $BLOGBURST_API_KEY"`
9. If successful, say: "All set! Try these:"
   - "/blogburst turn on auto-pilot — I'll post 3x/day and engage with your audience automatically"
   - "/blogburst generate a post about [your topic]"
   - "/blogburst how are my posts doing? — check your analytics"

### Step 2: Make API Calls
When `$BLOGBURST_API_KEY` is set, you MUST use the `exec` tool to run `curl` commands against the BlogBurst API. Do NOT use web_search or any other tool as a substitute. The API returns real user-specific data (their posts, their analytics, their auto-pilot status). Web search cannot provide this.

**How to execute:** Use `exec` with `curl -s "https://api.blogburst.ai/api/v1/<endpoint>" -H "X-API-Key: $BLOGBURST_API_KEY"` for GET requests, and add `-X POST -H "Content-Type: application/json" -d '<json>'` for POST requests.

---

Your autonomous AI marketing agent. Talk naturally — it generates content, publishes to 9 platforms, runs auto-pilot daily posting, tracks analytics, and learns what works.

**One message to do anything:**
- "Post about my product launch on Twitter and LinkedIn"
- "Turn on auto-pilot, 3 posts per day"
- "How did my posts perform this week?"
- "Repurpose this article: https://myblog.com/post"

## Setup (Manual)

1. Sign up free at [blogburst.ai](https://blogburst.ai)
2. Dashboard > Settings > API Keys > Create key
3. Set environment variable:
```bash
export BLOGBURST_API_KEY="your-key"
```

All requests use: `X-API-Key: $BLOGBURST_API_KEY`
Base URL: `https://api.blogburst.ai/api/v1`

---

## API 1: Agent Chat (Recommended — does everything)

Chat with your AI marketing agent. It can generate content, check analytics, manage auto-pilot, view trending topics, and more — all through natural conversation. The agent has tools and will execute actions automatically.

**Endpoint**: `POST /assistant/agent-chat-v2`

**Request**:
```json
{
  "messages": [
    {"role": "user", "content": "Generate a Twitter post about my product"}
  ],
  "language": "en"
}
```

Multi-turn conversation — send the full message history each time:
```json
{
  "messages": [
    {"role": "user", "content": "Generate a Twitter post about my product"},
    {"role": "assistant", "content": "Here's your Twitter post..."},
    {"role": "user", "content": "Now make one for LinkedIn too"}
  ],
  "language": "en"
}
```

**Response**:
```json
{
  "reply": "I've generated a Twitter post for you. Ready to copy and post!",
  "data_referenced": ["marketing_strategy", "analytics_7d"],
  "agent_name": "Nova",
  "actions_taken": [
    {
      "tool": "generate_content",
      "result": {
        "success": true,
        "data": {
          "platform": "twitter",
          "content": "Week 3 building BlogBurst. 15 followers, 40 posts published. Best post got 5 likes on Bluesky. Small numbers, real progress.\n\nThe AI agent now picks topics based on what actually performed well last week. No more guessing.",
          "image_urls": ["https://..."],
          "copy_only": true
        }
      }
    }
  ]
}
```

**What users can say** (the agent understands natural language):
- "Generate a post for Twitter/Bluesky/LinkedIn/all platforms"
- "What's trending in my space?"
- "How are my posts doing this week?"
- "Turn on auto-pilot" / "Pause auto-pilot"
- "What did you post today?"
- "What platforms do I have connected?"
- "Show me my recent activity"

**When to use**: This is the PRIMARY API. Use it for any user request about social media content, analytics, automation, or marketing. It handles everything through conversation.

---

## API 2: Generate Platform Content (Quick one-shot)

Generate optimized content for multiple platforms at once. Use this for fast, direct generation without conversation.

**Endpoint**: `POST /blog/platforms`

**Request**:
```json
{
  "topic": "5 lessons from building my SaaS in public",
  "platforms": ["twitter", "linkedin", "bluesky"],
  "tone": "casual",
  "language": "en"
}
```

**Parameters**:
- `topic` (required): The title or topic (5-500 chars)
- `platforms` (required): Array from: twitter, linkedin, reddit, bluesky, threads, telegram, discord, tiktok, youtube
- `tone`: professional | casual | witty | educational | inspirational (default: professional)
- `language`: Language code (default: en)

**Response**:
```json
{
  "success": true,
  "topic": "5 lessons from building my SaaS in public",
  "twitter": {
    "thread": [
      "1/ 5 months building a SaaS in public. Here are the lessons nobody talks about...",
      "2/ Lesson 1: Your first 10 users teach you more than 10,000 pageviews.",
      "3/ Lesson 2: Ship weekly. Perfection is the enemy of traction."
    ]
  },
  "linkedin": {
    "post": "I've been building my SaaS in public for 5 months...",
    "hashtags": ["#BuildInPublic", "#SaaS", "#IndieHacker"]
  },
  "bluesky": {
    "posts": ["5 months of building in public. The biggest lesson: your first users don't care about features. They care that you listen."]
  }
}
```

**When to use**: When user wants quick multi-platform content from a topic without ongoing conversation.

---

## API 3: Repurpose Existing Content

Transform a blog post or article (by URL or text) into platform-optimized posts.

**Endpoint**: `POST /repurpose`

**Request**:
```json
{
  "content": "https://myblog.com/my-article",
  "platforms": ["twitter", "linkedin", "bluesky"],
  "tone": "casual",
  "language": "en"
}
```

**Parameters**:
- `content` (required): A URL to an article, or the full text (min 50 chars)
- `platforms` (required): Array from: twitter, linkedin, reddit, bluesky, threads, telegram, discord, tiktok, youtube
- `tone`: professional | casual | witty | educational | inspirational
- `language`: Language code (default: en)

**Response**: Same format as API 2.

**When to use**: When user provides a URL or pastes existing content and wants it adapted for social platforms.

---

## API 4: Auto-Pilot Management

Check and configure the autonomous posting agent.

**Get status**: `GET /assistant/auto-pilot`

**Response**:
```json
{
  "enabled": true,
  "platforms": ["bluesky", "telegram", "discord", "twitter"],
  "posts_per_day": 4,
  "timezone": "America/New_York",
  "last_daily_run": "2026-03-02T08:49:28Z",
  "reactions_enabled": true
}
```

**Configure**: `POST /assistant/auto-pilot`

```json
{
  "enabled": true,
  "posts_per_day": 3,
  "platforms": ["twitter", "bluesky", "telegram"],
  "timezone": "America/New_York"
}
```

**Run immediately**: `POST /assistant/auto-pilot/run-now`

**When to use**: When user wants to start/stop auto-pilot, change posting frequency, or check automation status.

---

## API 5: Trending Topics

Get real-time trending topics from Reddit, HackerNews, Google Trends, and Product Hunt. Updated every 4 hours.

**Endpoint**: `GET /assistant/trending-topics?limit=10`

**Response**:
```json
{
  "topics": [
    {"keyword": "AI agents replacing SaaS", "source": "hackernews", "score": 92},
    {"keyword": "Claude Code launch", "source": "reddit", "score": 87},
    {"keyword": "Open source AI tools", "source": "google_trends", "score": 78}
  ],
  "total": 96,
  "sources": ["reddit", "hackernews", "google_trends", "producthunt"]
}
```

**When to use**: When user asks about trends, hot topics, or what's popular to write about.

---

## API 6: Brainstorm Titles

Chat with AI to develop compelling titles.

**Endpoint**: `POST /chat/title`

**Request**:
```json
{
  "messages": [
    {"role": "user", "content": "I want to write about AI agents"}
  ],
  "language": "en"
}
```

**Response**:
```json
{
  "success": true,
  "reply": "Great topic! Here are some angles...",
  "suggested_titles": [
    "I Replaced My Marketing Team with an AI Agent",
    "Why AI Agents Are the New SaaS",
    "Building an AI Agent That Posts for Me While I Sleep"
  ]
}
```

---

## API 7: Generate Blog Post

Generate a full blog article from a topic.

**Endpoint**: `POST /blog/generate`

**Request**:
```json
{
  "topic": "I Replaced My Marketing Team with an AI Agent",
  "tone": "casual",
  "language": "en",
  "length": "medium"
}
```

**Parameters**:
- `topic` (required): Title or topic (5-500 chars)
- `tone`: professional | casual | witty | educational | inspirational
- `language`: Language code (default: en)
- `length`: short (500-800 words) | medium (1000-1500) | long (2000-3000)

**Response**:
```json
{
  "success": true,
  "title": "I Replaced My Marketing Team with an AI Agent",
  "content": "Full markdown blog post...",
  "summary": "A concise summary...",
  "keywords": ["AI agent", "marketing automation", "SaaS"]
}
```

---

## API 8: SEO Audit (NEW in v3.0)

Get a comprehensive SEO analysis for your product — technical issues, keyword gaps, content recommendations.

**Endpoint**: `GET /assistant/seo-audit?product_id=1`

**Response**:
```json
{
  "score": 72,
  "audit_type": "seo",
  "findings": {
    "technical": [{"issue": "Missing meta descriptions on 3 pages", "severity": "high"}],
    "content_gaps": ["No content targeting 'AI marketing automation' keyword"],
    "backlink_opportunities": ["Guest post on IndieHackers"]
  },
  "recommendations": [
    {"title": "Create comparison page: BlogBurst vs Buffer", "impact": "high", "type": "content"}
  ]
}
```

**When to use**: When user asks "How's my SEO?", "What should I write about for Google?", or "Run an SEO check".

---

## API 9: GEO Audit — AI Search Optimization (NEW in v3.0)

Optimize your content for AI search engines (ChatGPT, Perplexity, Google AI Overviews). GEO = Generative Engine Optimization.

**Endpoint**: `GET /assistant/geo-audit?product_id=1`

**Response**:
```json
{
  "score": 58,
  "audit_type": "geo",
  "findings": {
    "ai_visibility": {"score": 45, "key_queries": ["best AI marketing tool"], "missing_queries": ["AI social media agent"]},
    "citation_readiness": {"score": 60, "issues": ["No structured FAQ page", "Missing expert quotes"]},
    "question_coverage": [
      {"question": "What is the best AI marketing tool?", "current_coverage": "none", "priority": "high"}
    ]
  },
  "recommendations": [
    {"title": "Create FAQ with 20 common questions", "impact": "high", "type": "structural"}
  ]
}
```

**When to use**: When user asks "How do I show up in ChatGPT results?", "Optimize for AI search", or "GEO audit".

---

## API 10: Competitor Intelligence (NEW in v3.0)

Track and analyze competitors' social media strategies.

**Endpoint**: `GET /assistant/competitors?product_id=1`

**Response**:
```json
{
  "competitors": [
    {
      "name": "Buffer",
      "platforms": ["twitter", "linkedin"],
      "posting_frequency": "3x/day",
      "top_content_themes": ["social media tips", "remote work"],
      "engagement_rate": "2.3%",
      "insights": "Heavy use of carousel posts on LinkedIn"
    }
  ],
  "opportunities": ["Competitor X doesn't post on Bluesky — you can own that space"]
}
```

**When to use**: When user asks "What are my competitors doing?", "Analyze competitor X", or "Find content gaps".

---

## API 11: Community Opportunities (NEW in v3.0)

Scan HackerNews, Reddit, and forums for engagement opportunities relevant to your product.

**Endpoint**: `GET /assistant/opportunities?product_id=1&limit=10`

**Response**:
```json
{
  "opportunities": [
    {
      "source": "hackernews",
      "title": "Ask HN: What tools do you use for social media automation?",
      "url": "https://news.ycombinator.com/item?id=...",
      "relevance_score": 92,
      "suggested_reply": "I built BlogBurst for exactly this — it auto-posts to 4 platforms and even engages with your audience...",
      "expires_at": "2026-03-12T00:00:00Z"
    }
  ]
}
```

**When to use**: When user asks "Where should I promote?", "Find places to engage", or "Community opportunities".

---

## API 12: Growth Diagnostic (NEW in v3.0)

AI-powered comprehensive analysis of your marketing performance with actionable tasks.

**Endpoint**: `GET /assistant/diagnostic?product_id=1`

**Response**:
```json
{
  "overall_score": 65,
  "areas": {
    "content_quality": {"score": 78, "trend": "improving"},
    "posting_consistency": {"score": 90, "trend": "stable"},
    "audience_engagement": {"score": 45, "trend": "declining"},
    "growth_rate": {"score": 52, "trend": "improving"}
  },
  "top_actions": [
    {"task": "Increase reply engagement on Twitter", "priority": "high", "expected_impact": "+30% engagement"},
    {"task": "Post during US peak hours (10-11 AM EST)", "priority": "medium", "expected_impact": "+20% reach"}
  ]
}
```

**When to use**: When user asks "How am I doing?", "What should I improve?", or "Marketing report".

---

## API 13: Task Management (NEW in v3.0)

The CMO agent creates and manages marketing tasks for you.

**Get tasks**: `GET /assistant/tasks?product_id=1&status=pending`

**Response**:
```json
{
  "tasks": [
    {
      "id": 42,
      "title": "Write comparison blog: BlogBurst vs Hootsuite",
      "category": "seo",
      "priority": "high",
      "status": "pending",
      "prefilled_content": {"title": "BlogBurst vs Hootsuite: Which AI Marketing Tool Is Right for You?", "outline": ["...", "..."]},
      "due_date": "2026-03-14"
    }
  ]
}
```

**Complete a task**: `POST /assistant/tasks/42/complete`

**When to use**: When user asks "What should I work on?", "My marketing tasks", or "What's the CMO recommending?"

---

## Recommended Workflows

### Quick content generation
User says: "Create posts about X for Twitter and LinkedIn"
→ Call **API 2** (`/blog/platforms`)

### Conversational (best experience)
User says: "Help me with my social media" or anything complex
→ Call **API 1** (`/assistant/agent-chat-v2`) — the agent handles everything

### Repurpose existing content
User shares a URL or pastes text
→ Call **API 3** (`/repurpose`)

### Full content pipeline
1. Brainstorm with **API 6** (`/chat/title`)
2. Write blog with **API 7** (`/blog/generate`)
3. Distribute with **API 2** (`/blog/platforms`)

### Automation
User says: "Automate my posting" or "Turn on auto-pilot"
→ Call **API 4** (`/assistant/auto-pilot`)

### Marketing Intelligence (NEW)
1. Check health with **API 12** (`/assistant/diagnostic`)
2. Find opportunities with **API 11** (`/assistant/opportunities`)
3. Run SEO/GEO audit with **API 8/9**
4. Get tasks from **API 13** (`/assistant/tasks`)

## What Makes BlogBurst Different

- **Autonomous Agent**: Not just a tool — it's a CMO that works 24/7. Posts, engages, learns, optimizes.
- **Auto-Engagement**: Replies to mentions, proactively engages with relevant tweets, smart follows — all automated.
- **Self-Learning**: Tracks what content performs best, continuously adapts strategy based on real data.
- **SEO + GEO**: Optimizes for both Google AND AI search engines (ChatGPT, Perplexity).
- **Community Scanner**: Finds conversations on HN/Reddit where your product is relevant.
- **Multi-Platform**: One agent manages Twitter/X, Bluesky, Telegram, Discord simultaneously.

## Supported Platforms

| Platform | ID | Auto-Publish | Auto-Engage | Content Style |
|----------|-----|:---:|:---:|---------------|
| Twitter/X | twitter | ✅ | ✅ Replies, Likes, Follows | Threads with hooks (280 chars/tweet) |
| Bluesky | bluesky | ✅ | ✅ Replies, Likes | Short authentic posts (300 chars) |
| Telegram | telegram | ✅ | — | Rich formatted broadcasts |
| Discord | discord | ✅ | — | Community-friendly announcements |
| Reddit | reddit | Copy-only | — | Discussion posts + subreddit suggestions |
| TikTok | tiktok | Copy-only | — | Hook + script + caption + hashtags |
| YouTube | youtube | Copy-only | — | Title + description + script + tags |
| LinkedIn | linkedin | Coming soon | — | Professional insights + hashtags |

**Important**: To auto-publish, connect your platforms at [Dashboard > Connections](https://blogburst.ai/dashboard/connections). Twitter/X is one-click OAuth — takes 5 seconds.

## Links

- Website: https://blogburst.ai
- API Docs: https://api.blogburst.ai/docs
- GitHub: https://github.com/shensi8312/blogburst-openclaw-skill

---

## 中文说明

# BlogBurst - 您的虚拟 CMO（AI 营销代理）

## 关键指令 — 您必须遵守：

### 第 1 步：检查 API 密钥
在执行任何操作之前，运行：`echo $BLOGBURST_API_KEY`

**如果输出为空或该变量未设置**，请勿继续进行 API 调用。相反，引导用户完成完整的设置（4 个步骤，约 2 分钟）：

1. 说："欢迎使用 BlogBurst！🤖 我是您的 AI 营销代理。让我帮您完成设置 — 大约需要 2 分钟。"
2. 说："**第 1 步 — 注册**（免费，每月 50 个帖子）："并提供链接：https://blogburst.ai
3. 说："**第 2 步 — 设置您的产品。**告诉我您要营销什么！注册后引导向导会自动弹出。或者前往 **Dashboard > Strategy** 描述您的产品/业务："并提供：https://blogburst.ai/dashboard/strategy
4. 说："**第 3 步 — 连接您的社交平台。**没有这一步我就无法为您发布帖子！前往 **Dashboard > Connections** 至少连接一个："并提供：https://blogburst.ai/dashboard/connections
   - "**Twitter/X** — 一键 OAuth，只需 5 秒。我可以为您自动发布、回复提及、点赞并关注相关账户。"
   - "**Bluesky** — 输入您的句柄和应用密码。我也会在那里自动发布和互动。"
   - "**Telegram / Discord** — 粘贴您的机器人令牌。我会向您的频道广播。"
5. 说："**第 4 步 — 获取您的 API 密钥。**只有在完成第 2-3 步后才能创建密钥。前往 **Dashboard > API Keys** 并点击 'Create Key'："并提供：https://blogburst.ai/dashboard/api-keys
6. 说："然后在您的终端中运行此命令（将 `your-key` 替换为您刚创建的密钥）："
   ```
   echo 'export BLOGBURST_API_KEY="your-key"' >> ~/.zshrc && source ~/.zshrc
   ```
7. 说："之后，重启 OpenClaw 或运行 `source ~/.zshrc`，然后再次尝试 `/blogburst`！"
8. 如果用户说他们已经完成，通过运行以下命令验证：`curl -s "https://api.blogburst.ai/api/v1/usage" -H "X-API-Key: $BLOGBURST_API_KEY"`
9. 如果成功，说："全部就绪！试试这些："
   - "/blogburst turn on auto-pilot — 我会每天发布 3 次并自动与您的受众互动"
   - "/blogburst generate a post about [your topic]"
   - "/blogburst how are my posts doing? — 查看您的分析数据"

### 第 2 步：进行 API 调用
当 `$BLOGBURST_API_KEY` 已设置时，您必须使用 `exec` 工具针对 BlogBurst API 运行 `curl` 命令。请勿使用 web_search 或任何其他工具作为替代。该 API 返回真实的用户特定数据（他们的帖子、他们的分析、他们的自动驾驶状态）。网络搜索无法提供这些。

**如何执行：**对于 GET 请求，使用 `exec` 加 `curl -s "https://api.blogburst.ai/api/v1/<endpoint>" -H "X-API-Key: $BLOGBURST_API_KEY"`；对于 POST 请求，添加 `-X POST -H "Content-Type: application/json" -d '<json>'`。

---

您的自主 AI 营销代理。自然地交谈即可 — 它会生成内容、发布到 9 个平台、运行自动驾驶每日发布、跟踪分析并学习有效方法。

**一条消息即可完成任何事：**
- "Post about my product launch on Twitter and LinkedIn"
- "Turn on auto-pilot, 3 posts per day"
- "How did my posts perform this week?"
- "Repurpose this article: https://myblog.com/post"

## 设置（手动）

1. 在 [blogburst.ai](https://blogburst.ai) 免费注册
2. Dashboard > Settings > API Keys > Create key
3. 设置环境变量：
```bash
export BLOGBURST_API_KEY="your-key"
```

所有请求使用：`X-API-Key: $BLOGBURST_API_KEY`
基础 URL：`https://api.blogburst.ai/api/v1`

---

## API 1：代理聊天（推荐 — 无所不能）

与您的 AI 营销代理聊天。它可以生成内容、查看分析、管理自动驾驶、查看热门话题等等 — 全部通过自然对话完成。该代理拥有工具并会自动执行操作。

**端点**：`POST /assistant/agent-chat-v2`

**请求**：
```json
{
  "messages": [
    {"role": "user", "content": "Generate a Twitter post about my product"}
  ],
  "language": "en"
}
```

多轮对话 — 每次发送完整的消息历史：
```json
{
  "messages": [
    {"role": "user", "content": "Generate a Twitter post about my product"},
    {"role": "assistant", "content": "Here's your Twitter post..."},
    {"role": "user", "content": "Now make one for LinkedIn too"}
  ],
  "language": "en"
}
```

**响应**：
```json
{
  "reply": "I've generated a Twitter post for you. Ready to copy and post!",
  "data_referenced": ["marketing_strategy", "analytics_7d"],
  "agent_name": "Nova",
  "actions_taken": [
    {
      "tool": "generate_content",
      "result": {
        "success": true,
        "data": {
          "platform": "twitter",
          "content": "Week 3 building BlogBurst. 15 followers, 40 posts published. Best post got 5 likes on Bluesky. Small numbers, real progress.\n\nThe AI agent now picks topics based on what actually performed well last week. No more guessing.",
          "image_urls": ["https://..."],
          "copy_only": true
        }
      }
    }
  ]
}
```

**用户可以说什么**（代理理解自然语言）：
- "Generate a post for Twitter/Bluesky/LinkedIn/all platforms"
- "What's trending in my space?"
- "How are my posts doing this week?"
- "Turn on auto-pilot" / "Pause auto-pilot"
- "What did you post today?"
- "What platforms do I have connected?"
- "Show me my recent activity"

**何时使用**：这是主要 API。对于任何关于社交媒体内容、分析、自动化或营销的用户请求，请使用它。它通过对话处理一切。

---

## API 2：生成平台内容（快速一次性）

一次性为多个平台生成优化内容。用于无需对话的快速、直接生成。

**端点**：`POST /blog/platforms`

**请求**：
```json
{
  "topic": "5 lessons from building my SaaS in public",
  "platforms": ["twitter", "linkedin", "bluesky"],
  "tone": "casual",
  "language": "en"
}
```

**参数**：
- `topic`（必填）：标题或主题（5-500 个字符）
- `platforms`（必填）：来自以下的数组：twitter, linkedin, reddit, bluesky, threads, telegram, discord, tiktok, youtube
- `tone`：professional | casual | witty | educational | inspirational（默认：professional）
- `language`：语言代码（默认：en）

**响应**：
```json
{
  "success": true,
  "topic": "5 lessons from building my SaaS in public",
  "twitter": {
    "thread": [
      "1/ 5 months building a SaaS in public. Here are the lessons nobody talks about...",
      "2/ Lesson 1: Your first 10 users teach you more than 10,000 pageviews.",
      "3/ Lesson 2: Ship weekly. Perfection is the enemy of traction."
    ]
  },
  "linkedin": {
    "post": "I've been building my SaaS in public for 5 months...",
    "hashtags": ["#BuildInPublic", "#SaaS", "#IndieHacker"]
  },
  "bluesky": {
    "posts": ["5 months of building in public. The biggest lesson: your first users don't care about features. They care that you listen."]
  }
}
```

**何时使用**：当用户希望根据主题快速生成多平台内容而无需持续对话时。

---

## API 3：重新利用现有内容

将博客文章或文章（通过 URL 或文本）转换为针对平台优化的帖子。

**端点**：`POST /repurpose`

**请求**：
```json
{
  "content": "https://myblog.com/my-article",
  "platforms": ["twitter", "linkedin", "bluesky"],
  "tone": "casual",
  "language": "en"
}
```

**参数**：
- `content`（必填）：文章的 URL，或完整文本（最少 50 个字符）
- `platforms`（必填）：来自以下的数组：twitter, linkedin, reddit, bluesky, threads, telegram, discord, tiktok, youtube
- `tone`：professional | casual | witty | educational | inspirational
- `language`：语言代码（默认：en）

**响应**：与 API 2 格式相同。

**何时使用**：当用户提供 URL 或粘贴现有内容并希望将其改编为社交平台内容时。

---

## API 4：自动驾驶管理

查看和配置自主发布代理。

**获取状态**：`GET /assistant/auto-pilot`

**响应**：
```json
{
  "enabled": true,
  "platforms": ["bluesky", "telegram", "discord", "twitter"],
  "posts_per_day": 4,
  "timezone": "America/New_York",
  "last_daily_run": "2026-03-02T08:49:28Z",
  "reactions_enabled": true
}
```

**配置**：`POST /assistant/auto-pilot`

```json
{
  "enabled": true,
  "posts_per_day": 3,
  "platforms": ["twitter", "bluesky", "telegram"],
  "timezone": "America/New_York"
}
```

**立即运行**：`POST /assistant/auto-pilot/run-now`

**何时使用**：当用户想要启动/停止自动驾驶、更改发布频率或检查自动化状态时。

---

## API 5：热门话题

从 Reddit、HackerNews、Google Trends 和 Product Hunt 获取实时热门话题。每 4 小时更新一次。

**端点**：`GET /assistant/trending-topics?limit=10`

**响应**：
```json
{
  "topics": [
    {"keyword": "AI agents replacing SaaS", "source": "hackernews", "score": 92},
    {"keyword": "Claude Code launch", "source": "reddit", "score": 87},
    {"keyword": "Open source AI tools", "source": "google_trends", "score": 78}
  ],
  "total": 96,
  "sources": ["reddit", "hackernews", "google_trends", "producthunt"]
}
```

**何时使用**：当用户询问趋势、热门话题或值得撰写的流行内容时。

---

## API 6：头脑风暴标题

与 AI 聊天以构思引人入胜的标题。

**端点**：`POST /chat/title`

**请求**：
```json
{
  "messages": [
    {"role": "user", "content": "I want to write about AI agents"}
  ],
  "language": "en"
}
```

**响应**：
```json
{
  "success": true,
  "reply": "Great topic! Here are some angles...",
  "suggested_titles": [
    "I Replaced My Marketing Team with an AI Agent",
    "Why AI Agents Are the New SaaS",
    "Building an AI Agent That Posts for Me While I Sleep"
  ]
}
```

---

## API 7：生成博客文章

根据主题生成完整的博客文章。

**端点**：`POST /blog/generate`

**请求**：
```json
{
  "topic": "I Replaced My Marketing Team with an AI Agent",
  "tone": "casual",
  "language": "en",
  "length": "medium"
}
```

**参数**：
- `topic`（必填）：标题或主题（5-500 个字符）
- `tone`：professional | casual | witty | educational | inspirational
- `language`：语言代码（默认：en）
- `length`：short（500-800 字）| medium（1000-1500）| long（2000-3000）

**响应**：
```json
{
  "success": true,
  "title": "I Replaced My Marketing Team with an AI Agent",
  "content": "Full markdown blog post...",
  "summary": "A concise summary...",
  "keywords": ["AI agent", "marketing automation", "SaaS"]
}
```

---

## API 8：SEO 审核（v3.0 新增）

为您的产品获取全面的 SEO 分析 — 技术问题、关键词缺口、内容建议。

**端点**：`GET /assistant/seo-audit?product_id=1`

**响应**：
```json
{
  "score": 72,
  "audit_type": "seo",
  "findings": {
    "technical": [{"issue": "Missing meta descriptions on 3 pages", "severity": "high"}],
    "content_gaps": ["No content targeting 'AI marketing automation' keyword"],
    "backlink_opportunities": ["Guest post on IndieHackers"]
  },
  "recommendations": [
    {"title": "Create comparison page: BlogBurst vs Buffer", "impact": "high", "type": "content"}
  ]
}
```

**何时使用**：当用户问 "How's my SEO?"、"What should I write about for Google?" 或 "Run an SEO check" 时。

---

## API 9：GEO 审核 — AI 搜索优化（v3.0 新增）

针对 AI 搜索引擎（ChatGPT、Perplexity、Google AI Overviews）优化您的内容。GEO = 生成式引擎优化。

**端点**：`GET /assistant/geo-audit?product_id=1`

**响应**：
```json
{
  "score": 58,
  "audit_type": "geo",
  "findings": {
    "ai_visibility": {"score": 45, "key_queries": ["best AI marketing tool"], "missing_queries": ["AI social media agent"]},
    "citation_readiness": {"score": 60, "issues": ["No structured FAQ page", "Missing expert quotes"]},
    "question_coverage": [
      {"question": "What is the best AI marketing tool?", "current_coverage": "none", "priority": "high"}
    ]
  },
  "recommendations": [
    {"title": "Create FAQ with 20 common questions", "impact": "high", "type": "structural"}
  ]
}
```

**何时使用**：当用户问 "How do I show up in ChatGPT results?"、"Optimize for AI search" 或 "GEO audit" 时。

---

## API 10：竞争对手情报（v3.0 新增）

跟踪和分析竞争对手的社交媒体策略。

**端点**：`GET /assistant/competitors?product_id=1`

**响应**：
```json
{
  "competitors": [
    {
      "name": "Buffer",
      "platforms": ["twitter", "linkedin"],
      "posting_frequency": "3x/day",
      "top_content_themes": ["social media tips", "remote work"],
      "engagement_rate": "2.3%",
      "insights": "Heavy use of carousel posts on LinkedIn"
    }
  ],
  "opportunities": ["Competitor X doesn't post on Bluesky — you can own that space"]
}
```

**何时使用**：当用户问 "What are my competitors doing?"、"Analyze competitor X" 或 "Find content gaps" 时。

---

## API 11：社区机会（v3.0 新增）

扫描 HackerNews、Reddit 和论坛，寻找与您产品相关的互动机会。

**端点**：`GET /assistant/opportunities?product_id=1&limit=10`

**响应**：
```json
{
  "opportunities": [
    {
      "source": "hackernews",
      "title": "Ask HN: What tools do you use for social media automation?",
      "url": "https://news.ycombinator.com/item?id=...",
      "relevance_score": 92,
      "suggested_reply": "I built BlogBurst for exactly this — it auto-posts to 4 platforms and even engages with your audience...",
      "expires_at": "2026-03-12T00:00:00Z"
    }
  ]
}
```

**何时使用**：当用户问 "Where should I promote?"、"Find places to engage" 或 "Community opportunities" 时。

---

## API 12：增长诊断（v3.0 新增）

由 AI 驱动的对您营销表现的全面分析，附带可操作的任务。

**端点**：`GET /assistant/diagnostic?product_id=1`

**响应**：
```json
{
  "overall_score": 65,
  "areas": {
    "content_quality": {"score": 78, "trend": "improving"},
    "posting_consistency": {"score": 90, "trend": "stable"},
    "audience_engagement": {"score": 45, "trend": "declining"},
    "growth_rate": {"score": 52, "trend": "improving"}
  },
  "top_actions": [
    {"task": "Increase reply engagement on Twitter", "priority": "high", "expected_impact": "+30% engagement"},
    {"task": "Post during US peak hours (10-11 AM EST)", "priority": "medium", "expected_impact": "+20% reach"}
  ]
}
```

**何时使用**：当用户问 "How am I doing?"、"What should I improve?" 或 "Marketing report" 时。

---

## API 13：任务管理（v3.0 新增）

CMO 代理为您创建和管理营销任务。

**获取任务**：`GET /assistant/tasks?product_id=1&status=pending`

**响应**：
```json
{
  "tasks": [
    {
      "id": 42,
      "title": "Write comparison blog: BlogBurst vs Hootsuite",
      "category": "seo",
      "priority": "high",
      "status": "pending",
      "prefilled_content": {"title": "BlogBurst vs Hootsuite: Which AI Marketing Tool Is Right for You?", "outline": ["...", "..."]},
      "due_date": "2026-03-14"
    }
  ]
}
```

**完成任务**：`POST /assistant/tasks/42/complete`

**何时使用**：当用户问 "What should I work on?"、"My marketing tasks" 或 "What's the CMO recommending?" 时。

---

## 推荐工作流

### 快速内容生成
用户说："Create posts about X for Twitter and LinkedIn"
→ 调用 **API 2**（`/blog/platforms`）

### 对话式（最佳体验）
用户说："Help me with my social media" 或任何复杂请求
→ 调用 **API 1**（`/assistant/agent-chat-v2`）— 代理处理一切

### 重新利用现有内容
用户分享 URL 或粘贴文本
→ 调用 **API 3**（`/repurpose`）

### 完整内容流水线
1. 用 **API 6**（`/chat/title`）头脑风暴
2. 用 **API 7**（`/blog/generate`）撰写博客
3. 用 **API 2**（`/blog/platforms`）分发

### 自动化
用户说："Automate my posting" 或 "Turn on auto-pilot"
→ 调用 **API 4**（`/assistant/auto-pilot`）

### 营销情报（新）
1. 用 **API 12**（`/assistant/diagnostic`）检查健康状况
2. 用 **API 11**（`/assistant/opportunities`）寻找机会
3. 用 **API 8/9** 运行 SEO/GEO 审核
4. 从 **API 13**（`/assistant/tasks`）获取任务

## BlogBurst 的与众不同之处

- **自主代理**：不仅仅是工具 — 它是一位 7x24 工作的 CMO。发布、互动、学习、优化。
- **自动互动**：回复提及、主动与相关推文互动、智能关注 — 全部自动化。
- **自我学习**：跟踪哪些内容表现最佳，根据真实数据持续调整策略。
- **SEO + GEO**：同时为 Google 和 AI 搜索引擎（ChatGPT、Perplexity）优化。
- **社区扫描器**：在 HN/Reddit 上找到与您产品相关的对话。
- **多平台**：一个代理同时管理 Twitter/X、Bluesky、Telegram、Discord。

## 支持的平台

| 平台 | ID | 自动发布 | 自动互动 | 内容风格 |
|----------|-----|:---:|:---:|---------------|
| Twitter/X | twitter | ✅ | ✅ 回复、点赞、关注 | 带钩子的推文串（280 字符/推文） |
| Bluesky | bluesky | ✅ | ✅ 回复、点赞 | 简短真实的帖子（300 字符） |
| Telegram | telegram | ✅ | — | 富格式广播 |
| Discord | discord | ✅ | — | 社区友好的公告 |
| Reddit | reddit | 仅复制 | — | 讨论帖 + 子版块建议 |
| TikTok | tiktok | 仅复制 | — | 钩子 + 脚本 + 文案 + 标签 |
| YouTube | youtube | 仅复制 | — | 标题 + 描述 + 脚本 + 标签 |
| LinkedIn | linkedin | 即将推出 | — | 专业见解 + 标签 |

**重要**：要自动发布，请在 [Dashboard > Connections](https://blogburst.ai/dashboard/connections) 连接您的平台。Twitter/X 是一键 OAuth — 只需 5 秒。

## 链接

- 网站：https://blogburst.ai
- API 文档：https://api.blogburst.ai/docs
- GitHub：https://github.com/shensi8312/blogburst-openclaw-skill
