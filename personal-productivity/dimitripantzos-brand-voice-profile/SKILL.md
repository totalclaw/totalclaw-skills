---
name: brand-voice
description: 定义并存储您的品牌声音配置文件，以生成一致的内容。捕捉写作风格、词汇模式、语气偏好和内容规则。在生成与您的声音相匹配的内容、加入新的内容工作流程或确保跨平台的一致性时使用。
description_en: "Define and store your brand voice profile to generate consistent content. Capture writing style, vocabulary patterns, tone preferences, and content rules. Use when generating content that matches your voice, adding new content, or ensuring consistency across platforms."
description_ar: "حدد الملف الصوتي لعلامتك التجارية وقم بتخزينه لإنشاء محتوى متسق. التقط أسلوب الكتابة وأنماط المفردات وتفضيلات النغمات وقواعد المحتوى. استخدمه عند إنشاء محتوى يطابق صوتك، أو إضافة محتوى جديد، أو ضمان الاتساق عبر الأنظمة الأساسية."
description_ms: "Takrifkan dan simpan profil suara jenama anda untuk menjana kandungan yang konsisten. Tangkap gaya penulisan, corak kosa kata, keutamaan nada dan peraturan kandungan. Gunakan semasa menjana kandungan yang sepadan dengan suara anda, menyertai Aliran Kerja kandungan baharu atau memastikan konsistensi merentas platform."
description_vi: "Định nghĩa và lưu hồ sơ giọng điệu thương hiệu của bạn để tạo nội dung nhất quán. Ghi lại phong cách viết, mẫu từ vựng, sở thích giọng điệu và quy tắc nội dung. Sử dụng khi tạo nội dung phù hợp với giọng điệu của bạn, thêm quy trình nội dung mới Quy trình hoặc đảm bảo tính nhất quán trên các nền tảng."

---

# Brand Voice

Store your writing style so AI-generated content sounds like you, not a robot.

## Quick Start

### Create Your Voice Profile

Talk to your agent naturally:

> "Let's set up my brand voice. I write casually, use short sentences, and like to make technical topics accessible. I never use corporate jargon. My audience is indie developers and solopreneurs."

The agent should then:
1. Ask follow-up questions to understand your style
2. Create a profile at `brand-voice/profile.json`
3. Use it when generating content for you

## Profile Structure

```json
{
  "name": "Your Brand",
  "created": "2026-02-22",
  "updated": "2026-02-22",
  
  "voice": {
    "tone": "casual, direct, slightly irreverent",
    "personality": ["helpful", "opinionated", "no-BS"],
    "formality": "informal",
    "humor": "dry wit, occasional sarcasm"
  },
  
  "writing": {
    "sentenceLength": "short to medium, punchy",
    "paragraphLength": "2-3 sentences max",
    "structure": "lead with the point, then explain",
    "formatting": ["use headers", "bullet points over paragraphs", "bold key phrases"]
  },
  
  "vocabulary": {
    "use": ["ship", "build", "hack", "vibe", "solid"],
    "avoid": ["utilize", "leverage", "synergy", "best practices", "learnings"],
    "jargon": "minimal, explain when used",
    "contractions": true
  },
  
  "audience": {
    "who": "indie developers, solopreneurs, tech-curious founders",
    "assumes": "basic technical literacy",
    "explains": "complex concepts simply"
  },
  
  "content": {
    "topics": ["AI", "automation", "building in public", "productivity"],
    "avoid": ["politics", "controversial takes without data"],
    "cta_style": "soft, value-first",
    "hashtags": "minimal, 1-3 max"
  },
  
  "platforms": {
    "twitter": {
      "maxLength": 280,
      "style": "punchy, hook-first",
      "threads": "use for longer ideas, 3-7 tweets"
    },
    "linkedin": {
      "style": "slightly more professional but still human",
      "formatting": "line breaks for readability"
    },
    "blog": {
      "style": "conversational, like talking to a friend",
      "length": "800-1500 words typical"
    }
  },
  
  "examples": {
    "good": [
      "Shipped a thing. It's rough but it works. Feedback welcome.",
      "Hot take: most 'AI strategies' are just ChatGPT with extra steps.",
      "Here's what I learned building X for 6 months..."
    ],
    "bad": [
      "We are pleased to announce the launch of our innovative solution.",
      "Leveraging cutting-edge AI to drive synergies across the value chain.",
      "🚀🔥💯 HUGE NEWS!!! 🔥🚀💯"
    ]
  }
}
```

## Usage

### When Generating Content

Reference the voice profile before writing:

```
Before generating:
1. Read brand-voice/profile.json
2. Match tone, vocabulary, and style
3. Check examples for calibration
4. Adapt for specific platform if specified
```

### Voice Check Prompt

After generating content, self-check:
- Does this sound like the examples in "good"?
- Does this avoid the patterns in "bad"?
- Does this match the tone and vocabulary rules?
- Would this fit on the specified platform?

### Multi-Brand Support

For agencies or multiple projects:

```
brand-voice/
  profiles/
    personal.json
    company.json
    client-a.json
```

Reference by name: "Use the client-a voice profile for this post."

## Building Your Profile

### The Interview

Ask the user these questions (conversationally, not as a checklist):

1. **Tone**: How would you describe your writing style in 3 words?
2. **Audience**: Who are you writing for? What do they already know?
3. **Formality**: LinkedIn-formal or Twitter-casual? Somewhere in between?
4. **Humor**: Serious? Playful? Sarcastic? None?
5. **Words you love**: Any phrases or words that feel very "you"?
6. **Words you hate**: Corporate speak? Emoji overload? What to avoid?
7. **Examples**: Share 2-3 things you've written that feel authentic.
8. **Anti-examples**: Share something that feels "off" or too corporate.

### Analyze Existing Content

If they have existing content, analyze it:

```
Read their last 10 posts/articles. Look for:
- Sentence length patterns
- Opening hook style
- Common phrases
- Vocabulary choices
- Formatting preferences
- CTA patterns
```

### Iterate

The profile isn't static. Update it when:
- User says "that doesn't sound like me"
- New topics or platforms are added
- Writing style evolves

## Integration with Other Skills

### With RSS Reader
```
1. Check RSS for trending topics
2. Pick an angle
3. Generate post using brand voice
4. Review and schedule
```

### With Content Schedulers (Metricool, etc.)
```
1. Load voice profile
2. Generate week of content
3. Apply platform-specific formatting
4. Queue for posting
```

### With Image Generation
```
Voice profile can include visual style:
{
  "visual": {
    "aesthetic": "clean, minimal, lots of whitespace",
    "colors": ["#1a1a1a", "#f5f5f5", "#0066cc"],
    "avoid": ["stock photo vibes", "corporate clip art"]
  }
}
```

## Tips

1. **Start simple** — you can always add detail later
2. **Use real examples** — they calibrate better than descriptions
3. **Platform-specific rules** — what works on Twitter fails on LinkedIn
4. **Update regularly** — voices evolve
5. **Test with the user** — generate, show, iterate

---

## 中文说明

# Brand Voice

存储你的写作风格，让 AI 生成的内容听起来像你，而不是像机器人。

## 快速开始

### 创建你的声音配置文件

自然地与你的代理对话：

> "Let's set up my brand voice. I write casually, use short sentences, and like to make technical topics accessible. I never use corporate jargon. My audience is indie developers and solopreneurs."

代理随后应当：
1. 提出后续问题以理解你的风格
2. 在 `brand-voice/profile.json` 创建一个配置文件
3. 在为你生成内容时使用它

## 配置文件结构

```json
{
  "name": "Your Brand",
  "created": "2026-02-22",
  "updated": "2026-02-22",
  
  "voice": {
    "tone": "casual, direct, slightly irreverent",
    "personality": ["helpful", "opinionated", "no-BS"],
    "formality": "informal",
    "humor": "dry wit, occasional sarcasm"
  },
  
  "writing": {
    "sentenceLength": "short to medium, punchy",
    "paragraphLength": "2-3 sentences max",
    "structure": "lead with the point, then explain",
    "formatting": ["use headers", "bullet points over paragraphs", "bold key phrases"]
  },
  
  "vocabulary": {
    "use": ["ship", "build", "hack", "vibe", "solid"],
    "avoid": ["utilize", "leverage", "synergy", "best practices", "learnings"],
    "jargon": "minimal, explain when used",
    "contractions": true
  },
  
  "audience": {
    "who": "indie developers, solopreneurs, tech-curious founders",
    "assumes": "basic technical literacy",
    "explains": "complex concepts simply"
  },
  
  "content": {
    "topics": ["AI", "automation", "building in public", "productivity"],
    "avoid": ["politics", "controversial takes without data"],
    "cta_style": "soft, value-first",
    "hashtags": "minimal, 1-3 max"
  },
  
  "platforms": {
    "twitter": {
      "maxLength": 280,
      "style": "punchy, hook-first",
      "threads": "use for longer ideas, 3-7 tweets"
    },
    "linkedin": {
      "style": "slightly more professional but still human",
      "formatting": "line breaks for readability"
    },
    "blog": {
      "style": "conversational, like talking to a friend",
      "length": "800-1500 words typical"
    }
  },
  
  "examples": {
    "good": [
      "Shipped a thing. It's rough but it works. Feedback welcome.",
      "Hot take: most 'AI strategies' are just ChatGPT with extra steps.",
      "Here's what I learned building X for 6 months..."
    ],
    "bad": [
      "We are pleased to announce the launch of our innovative solution.",
      "Leveraging cutting-edge AI to drive synergies across the value chain.",
      "🚀🔥💯 HUGE NEWS!!! 🔥🚀💯"
    ]
  }
}
```

## 用法

### 生成内容时

在写作前参考声音配置文件：

```
Before generating:
1. Read brand-voice/profile.json
2. Match tone, vocabulary, and style
3. Check examples for calibration
4. Adapt for specific platform if specified
```

### 声音检查提示

生成内容后，自我检查：
- 这是否听起来像 "good" 中的示例？
- 这是否避免了 "bad" 中的模式？
- 这是否符合语气和词汇规则？
- 这是否适合指定的平台？

### 多品牌支持

针对代理机构或多个项目：

```
brand-voice/
  profiles/
    personal.json
    company.json
    client-a.json
```

按名称引用："Use the client-a voice profile for this post."

## 构建你的配置文件

### 访谈

向用户提出这些问题（以对话方式，而非清单式）：

1. **语气**：你会用 3 个词来形容你的写作风格吗？
2. **受众**：你为谁而写？他们已经知道什么？
3. **正式程度**：LinkedIn 那样正式，还是 Twitter 那样随意？还是介于两者之间？
4. **幽默**：严肃？俏皮？讽刺？没有？
5. **你喜欢的词**：有没有让你觉得非常“像你”的短语或词？
6. **你讨厌的词**：企业腔？表情符号泛滥？需要避免什么？
7. **示例**：分享 2-3 段你写过的、感觉真实的内容。
8. **反面示例**：分享一些感觉“不对劲”或太企业化的内容。

### 分析现有内容

如果他们有现成的内容，就分析它：

```
Read their last 10 posts/articles. Look for:
- Sentence length patterns
- Opening hook style
- Common phrases
- Vocabulary choices
- Formatting preferences
- CTA patterns
```

### 迭代

配置文件并非一成不变。在以下情况下更新它：
- 用户说 "that doesn't sound like me"
- 添加了新的主题或平台
- 写作风格发生演变

## 与其他技能的集成

### 与 RSS Reader 配合
```
1. Check RSS for trending topics
2. Pick an angle
3. Generate post using brand voice
4. Review and schedule
```

### 与内容排程工具（Metricool 等）配合
```
1. Load voice profile
2. Generate week of content
3. Apply platform-specific formatting
4. Queue for posting
```

### 与图像生成配合
```
Voice profile can include visual style:
{
  "visual": {
    "aesthetic": "clean, minimal, lots of whitespace",
    "colors": ["#1a1a1a", "#f5f5f5", "#0066cc"],
    "avoid": ["stock photo vibes", "corporate clip art"]
  }
}
```

## 提示

1. **从简单开始** —— 你随时可以稍后添加细节
2. **使用真实示例** —— 它们比描述更能精准校准
3. **平台专属规则** —— 在 Twitter 上有效的东西在 LinkedIn 上会失败
4. **定期更新** —— 声音会演变
5. **与用户一起测试** —— 生成、展示、迭代
