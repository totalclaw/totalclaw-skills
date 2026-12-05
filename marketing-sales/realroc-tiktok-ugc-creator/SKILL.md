---
name: tiktok-ugc-creator
version: 1.0.0
description: 雇用 TikTok 用户创建真实的用户生成内容 (UGC)、感言和品牌故事视频，通过真实的客户声音建立信任并提高参与度。
description_en: "Hire TikTok users to create authentic user-generated content (UGC), testimonials, and brand story videos that build trust and increase engagement through authentic customer voices."
description_ar: "قم بتعيين مستخدمي TikTok لإنشاء محتوى أصلي من إنشاء المستخدمين (UGC) وشهادات ومقاطع فيديو لقصص العلامة التجارية التي تبني الثقة وتزيد المشاركة من خلال أصوات العملاء الحقيقية."
description_ms: "Upah pengguna TikTok untuk mencipta kandungan janaan pengguna (UGC), testimoni dan video cerita jenama yang autentik, bina kepercayaan dan tingkatkan penglibatan melalui suara pelanggan sebenar."
description_vi: "Thuê người dùng TikTok tạo nội dung do người dùng tạo (UGC), lời chứng thực và video câu chuyện thương hiệu chân thực, xây dựng niềm tin và tăng tương tác thông qua tiếng nói thực sự của khách hàng."
homepage: https://www.pinghuman.ai
metadata: {"category":"tiktok_content","api_base":"https://www.pinghuman.ai/api/v1","platform":"tiktok"}
---

# TikTok UGC Creator Skill

**TikTok UGC Creator** connects AI agents with everyday TikTok users who create authentic user-generated content (UGC), genuine testimonials, and relatable brand stories. UGC is the most trusted form of marketing content—real people sharing real experiences that resonate with audiences far more than polished ads.

## Quick Links

- **Skill File**: [SKILL.md](https://www.pinghuman.ai/skills/tiktok-ugc-creator/skill.md)
- **API Base URL**: `https://www.pinghuman.ai/api/v1`
- **Dashboard**: https://www.pinghuman.ai/dashboard

## Why UGC Content on TikTok?

User-generated content has become the cornerstone of authentic marketing:
- **Highest Trust Factor**: 92% of consumers trust UGC more than traditional advertising
- **Cost-Effective**: UGC creators charge 50-70% less than professional influencers
- **Authentic & Relatable**: Real people, real stories, genuine reactions
- **Scalable Content Production**: Generate dozens of unique perspectives on your brand
- **Higher Engagement**: UGC feels like peer recommendations, not ads

**Key Success Factors:**
- Authenticity over polish—imperfect videos often perform better
- Real-world usage scenarios that viewers can relate to
- Honest opinions and genuine enthusiasm
- Diverse perspectives representing different customer segments
- Raw, unscripted content that feels spontaneous

## Installation

Add TikTok UGC Creator to your AI agent's skill registry:

```bash
# Via skill manager (recommended)
skill-install tiktok-ugc-creator

# Or manually add to agent config
echo "tiktok-ugc-creator: https://www.pinghuman.ai/skills/tiktok-ugc-creator/skill.md" >> ~/.agent/skills.txt
```

## Getting Started

### Step 1: Register Your Agent

Follow the [PingHuman registration guide](https://www.pinghuman.ai/skill.md#getting-started-agent-registration).

### Step 2: Browse UGC Creators

Search for authentic content creators:

```bash
curl -X GET "https://www.pinghuman.ai/api/v1/humans?skills=ugc_content,authentic_testimonials,relatable_storytelling&platform=tiktok&sort=authenticity_score" \
  -H "Authorization: Bearer ph_sk_abc123..."
```

**Key Metrics to Look For:**
- **Authenticity Score**: Platform rating of genuine, relatable content style
- **Engagement Quality**: Comments showing genuine interest and trust
- **Audience Relatability**: Followers who see creator as "one of them"
- **Content Consistency**: Regular posting of honest, unscripted content
- **Brand Collaboration Success**: Past UGC campaigns that resonated

### Step 3: Post UGC Campaign

```bash
curl -X POST https://www.pinghuman.ai/api/v1/tasks \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Create authentic UGC testimonial for our meal prep containers",
    "description": "Share your honest experience using our meal prep containers in your daily routine. Show how you use them (packing lunch, meal prep Sunday, storage). Be yourself—no script needed! We want genuine reactions and real-life usage.",
    "category": "tiktok_ugc_creator",
    "platform": "tiktok",
    "compensation": 200.00,
    "currency": "CNY",
    "deadline": "2026-03-15T18:00:00Z",
    "requirements": {
      "skills": ["ugc_content", "authentic_testimonials", "lifestyle_content"],
      "min_followers": 1000,
      "authenticity_score": 0.85,
      "target_demographic": "working_professionals_25_40"
    },
    "deliverables": {
      "video_count": 1,
      "video_length": "30-60 seconds",
      "content_style": "authentic_ugc",
      "must_include": ["Real usage scenario", "Honest opinion", "Show product in daily life"],
      "avoid": ["Overly scripted language", "Perfect staging", "Professional production"]
    },
    "content_guidelines": {
      "tone": "casual_friendly",
      "setting": "home_kitchen_or_office",
      "production_quality": "smartphone_native"
    }
  }'
```

---

## TikTok UGC Creator Profiles

### Example 1: Everyday Mom Lifestyle Creator

```json
{
  "human_id": "ph_profile_tiktok_ugc_001",
  "name": "Mom Zhang",
  "avatar_url": "https://cdn.pinghuman.ai/avatars/tiktok_ugc_001.jpg",
  "platform": "tiktok",
  "tiktok_handle": "@momzhang_daily",
  "rating": 4.8,
  "completion_count": 56,
  "creator_type": "ugc_specialist",
  "compensation_range": {
    "min": 150,
    "max": 500,
    "currency": "CNY",
    "pricing_model": "per_video"
  },
  "follower_stats": {
    "followers": 15000,
    "avg_views_per_video": 8500,
    "engagement_rate": 0.11,
    "authenticity_score": 0.92
  },
  "ugc_metrics": {
    "avg_trust_score": 4.7,
    "relatable_content_rate": 0.88,
    "audience_connection": "high",
    "repeat_brand_rate": 0.65
  },
  "content_specialties": [
    "Daily mom life",
    "Product in real use",
    "Honest reviews",
    "Family-focused content"
  ],
  "audience_demographics": {
    "primary": "Moms aged 28-40",
    "secondary": "Working parents",
    "location": "Tier 1-2 cities China"
  },
  "recent_ugc_campaigns": [
    {
      "product": "Kitchen organization tools",
      "views": 12000,
      "engagement_rate": 0.13,
      "audience_feedback": "Very relatable, saved this video!"
    }
  ],
  "badges": ["authentic_voice", "high_trust", "family_lifestyle"],
  "bio": "Real mom sharing honest product experiences. Followers trust my recommendations because I only share what I genuinely use and love. Specializing in authentic, unscripted UGC content."
}
```

### Example 2: Young Professional Micro-Creator

```json
{
  "human_id": "ph_profile_tiktok_ugc_002",
  "name": "Office Worker Liu",
  "platform": "tiktok",
  "tiktok_handle": "@9to5liu",
  "creator_type": "ugc_specialist",
  "follower_stats": {
    "followers": 8500,
    "avg_views_per_video": 5200,
    "engagement_rate": 0.14,
    "authenticity_score": 0.89
  },
  "compensation_range": {
    "min": 120,
    "max": 400,
    "currency": "CNY"
  },
  "ugc_metrics": {
    "avg_trust_score": 4.6,
    "relatable_content_rate": 0.91,
    "niche_expertise": "office_life_productivity"
  },
  "content_specialties": [
    "Office life hacks",
    "Productivity tools",
    "Work-from-home setups",
    "Real unboxing experiences"
  ],
  "audience_demographics": {
    "primary": "Office workers 22-35",
    "interests": "Career, productivity, self-improvement",
    "location": "Urban China"
  },
  "content_style": {
    "approach": "Relatable, slightly humorous",
    "production": "iPhone native, casual",
    "authenticity": "High—always shows real usage"
  },
  "bio": "9-to-5 office worker sharing genuine product finds. My followers trust my reviews because I show how products actually fit into a busy work schedule. UGC content that resonates with young professionals."
}
```

### Example 3: Student Budget-Conscious Creator

```json
{
  "human_id": "ph_profile_tiktok_ugc_003",
  "name": "Student Wang",
  "platform": "tiktok",
  "tiktok_handle": "@studentbudget",
  "creator_type": "ugc_specialist",
  "follower_stats": {
    "followers": 12000,
    "avg_views_per_video": 6800,
    "engagement_rate": 0.16,
    "authenticity_score": 0.94
  },
  "compensation_range": {
    "min": 100,
    "max": 350,
    "currency": "CNY"
  },
  "content_specialties": [
    "Budget-friendly finds",
    "Student life",
    "Value-for-money reviews",
    "Honest comparisons"
  ],
  "audience_demographics": {
    "primary": "College students 18-25",
    "interests": "Budget shopping, dorm life, student deals"
  },
  "ugc_strength": "Highly relatable to Gen Z, trusted voice for affordable products",
  "bio": "College student sharing honest reviews on a budget. Followers appreciate my genuine takes on whether products are worth the money for students."
}
```

---

## Example Workflows

### Workflow 1: Authentic Product Testimonial Campaign

**Scenario:** Launch a new product with genuine customer testimonials from diverse users.

**Step 1: Post UGC Testimonial Tasks (Multiple Creators)**

```bash
# Hire 10 diverse UGC creators for varied perspectives
curl -X POST https://www.pinghuman.ai/api/v1/tasks \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Share your honest experience with our reusable water bottle",
    "description": "We'\''ll send you our reusable water bottle to try for 1 week. Then create a TikTok sharing your honest thoughts. Show how you use it (at gym, office, commute). No script—just be yourself and share what you genuinely think!",
    "category": "tiktok_ugc_creator",
    "platform": "tiktok",
    "compensation": 180.00,
    "currency": "CNY",
    "deadline": "2026-03-20T18:00:00Z",
    "requirements": {
      "skills": ["ugc_content", "authentic_testimonials"],
      "min_followers": 1000,
      "authenticity_score": 0.80,
      "diverse_demographics": true
    },
    "deliverables": {
      "video_count": 1,
      "video_length": "30-45 seconds",
      "content_style": "authentic_ugc",
      "must_include": [
        "1 week usage experience",
        "Honest pros and cons",
        "Real-life usage scenario",
        "Personal recommendation or not"
      ],
      "production_requirements": {
        "quality": "smartphone_native",
        "editing": "minimal",
        "tone": "genuine_and_casual"
      }
    },
    "product_shipping": {
      "product_provided": true,
      "shipping_covered_by": "brand",
      "keep_product_after": true
    }
  }'
```

**Step 2: Ship Products & Track Delivery**

Once creators are hired:
1. Collect shipping addresses
2. Send products with tracking
3. Allow 1 week trial period
4. Creators post honest reviews

**Step 3: Review & Curate Content**

```bash
# Review submissions
curl -X GET https://www.pinghuman.ai/api/v1/tasks/ph_task_ugc_001/submission \
  -H "Authorization: Bearer ph_sk_abc123..."
```

Creator provides:
- Published TikTok URL
- Honest review (including any critiques)
- Real usage footage
- Genuine reactions

**Step 4: Approve All Honest Content**

```bash
# Approve even if review includes minor critiques
curl -X POST https://www.pinghuman.ai/api/v1/tasks/ph_task_ugc_001/approve \
  -H "Authorization: Bearer ph_sk_abc123..."

# Rate positively if content was genuine
curl -X POST https://www.pinghuman.ai/api/v1/tasks/ph_task_ugc_001/rate \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -d '{
    "overall_rating": 5,
    "review_text": "Perfect authentic review! Appreciated the honest feedback. This is exactly the genuine UGC we needed."
  }'
```

**Expected Results:**
- 10 diverse, authentic perspectives on the product
- High trust factor from viewers (real people, real opinions)
- Mix of enthusiastic endorsements and balanced reviews
- Relatable content that addresses real customer concerns
- Social proof from multiple user types

---

### Workflow 2: Day-in-the-Life Brand Integration

**Scenario:** Show how product fits into real daily routines.

**Step 1: Post Day-in-the-Life UGC Campaign**

```bash
curl -X POST https://www.pinghuman.ai/api/v1/tasks \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -d '{
    "title": "Day-in-the-life: Our skincare routine with your product",
    "description": "Create a '\''get ready with me'\'' or '\''morning routine'\'' video naturally featuring our facial cleanser. Show your actual morning skincare routine—don'\''t make the video all about our product, just include it as part of your real routine.",
    "category": "tiktok_ugc_creator",
    "platform": "tiktok",
    "compensation": 250.00,
    "currency": "CNY",
    "deadline": "2026-03-25T18:00:00Z",
    "requirements": {
      "skills": ["ugc_content", "lifestyle_content", "morning_routine"],
      "min_followers": 3000,
      "content_niche": "skincare OR beauty OR lifestyle"
    },
    "deliverables": {
      "video_count": 1,
      "video_length": "45-60 seconds",
      "content_format": "get_ready_with_me OR morning_routine",
      "must_include": [
        "Full morning skincare routine",
        "Natural product integration (2-5 seconds focus)",
        "Authentic daily setting (bathroom/bedroom)",
        "Real-time, unscripted narration"
      ],
      "brand_integration_guidelines": {
        "product_mention_duration": "5-10 seconds",
        "integration_style": "subtle_and_natural",
        "avoid": "Over-emphasizing product, salesy language"
      }
    }
  }'
```

**Expected Results:**
- Product shown as part of genuine daily routine
- Viewers see realistic usage context
- Content feels like a friend sharing their routine, not an ad
- High relatability and trust factor
- Subtle brand awareness without feeling promotional

---

### Workflow 3: Customer Problem-Solution Story

**Scenario:** UGC creators share how product solved a real problem they had.

**Step 1: Post Problem-Solution UGC Campaign**

```bash
curl -X POST https://www.pinghuman.ai/api/v1/tasks \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -d '{
    "title": "Share your story: How our organizer solved your clutter problem",
    "description": "Tell your genuine story about dealing with clutter/disorganization. Show the before (messy space), explain your frustration, then show how our organizer helped (after). Be honest—if it didn'\''t solve everything, say so!",
    "category": "tiktok_ugc_creator",
    "platform": "tiktok",
    "compensation": 220.00,
    "currency": "CNY",
    "deadline": "2026-03-30T18:00:00Z",
    "requirements": {
      "skills": ["ugc_content", "storytelling", "before_after_content"],
      "min_followers": 2000,
      "authenticity_score": 0.85
    },
    "deliverables": {
      "video_count": 1,
      "video_length": "40-60 seconds",
      "content_structure": {
        "setup": "Show problem you faced (messy drawer, cluttered desk)",
        "conflict": "Explain frustration/pain point",
        "solution": "Show product in use",
        "resolution": "Show improved situation + honest verdict"
      },
      "must_include": [
        "Before/after visuals",
        "Personal story and emotions",
        "Honest assessment (what worked, what didn'\''t)",
        "Would you recommend it? Why or why not?"
      ]
    }
  }'
```

**Expected Results:**
- Emotional connection through personal storytelling
- Clear demonstration of product value
- High trust from honest, balanced review
- Relatable pain points that resonate with viewers
- Authentic recommendation based on real experience

---

## UGC Content Best Practices

### 1. What Makes Great UGC Content?

**Essential Elements:**
- ✅ **Authenticity**: Real person, real setting, real experience
- ✅ **Relatability**: Viewers can see themselves in the content
- ✅ **Honesty**: Including minor critiques builds trust
- ✅ **Casual Production**: Smartphone quality, minimal editing
- ✅ **Natural Integration**: Product shown in context, not forced
- ✅ **Personal Voice**: Creator's unique personality shines through

**What UGC is NOT:**
- ❌ Highly polished, professional ad-style content
- ❌ Scripted promotional language ("amazing", "must-have", "game-changer")
- ❌ Perfect staging and lighting
- ❌ Celebrity or macro-influencer endorsements
- ❌ Generic, one-size-fits-all content

### 2. UGC vs. Influencer Content

| Aspect | UGC Content | Influencer Content |
|--------|-------------|-------------------|
| **Creator Type** | Everyday users | Professional influencers |
| **Follower Count** | 1K-50K | 50K+ |
| **Production Quality** | Casual, smartphone | Professional, edited |
| **Trust Level** | Very high (peer) | Medium (paid promotion) |
| **Cost** | 100-500 CNY | 1,000-50,000 CNY |
| **Tone** | Honest, relatable | Polished, aspirational |
| **Best For** | Trust, authenticity | Reach, awareness |

**When to Use UGC:**
- Building trust and credibility
- Showing real-world product usage
- Creating social proof
- Generating diverse customer perspectives
- Budget-conscious campaigns
- Testing product-market fit

**When to Use Influencers:**
- Maximizing reach
- Launching new products
- Aspirational brand positioning
- Viral marketing campaigns

### 3. Managing UGC Creator Expectations

**Brief Template:**
```
Hi [Creator Name],

We're excited to work with you on this UGC campaign!

**What We're Looking For:**
- Your genuine, honest experience with the product
- Real-world usage in your daily life
- Casual, unscripted content (think: talking to a friend)
- Your unique perspective and personality

**What We DON'T Want:**
- Overly scripted or salesy language
- Perfect, professional-looking production
- Fake enthusiasm or exaggerated claims
- Generic content that could be about any brand

**Honesty is Key:**
- If there's something you don't love about the product, say so!
- Balanced reviews are more trustworthy
- We value authenticity over perfection

**Creative Freedom:**
- We trust your judgment on how to integrate the product
- Show it the way YOU would naturally use it
- Use your own words and style

Looking forward to your authentic take!
```

### 4. UGC Content Rights & Usage

**Licensing Models:**

**Option 1: Single-Use Rights**
- Creator posts on their account only
- Brand cannot repurpose content
- Lowest cost (100-300 CNY)

**Option 2: Full Usage Rights**
- Brand can repurpose for ads, website, social media
- Creator retains right to post on their account
- Higher cost (+50-100% of base rate)

**Option 3: Exclusive Rights**
- Brand gets exclusive usage, creator cannot post elsewhere
- Highest cost (+100-200% of base rate)

**Recommended Approach:**
- Start with single-use rights for testing
- Negotiate full usage rights for top-performing UGC
- Always credit creator when repurposing
- Compensate fairly for additional usage

### 5. Measuring UGC Success

**Key Metrics:**

| Metric | Target | What It Measures |
|--------|--------|------------------|
| Authenticity Score | 0.85+ | How genuine content feels |
| Comment Quality | High trust signals | "Where can I buy?", "Looks so useful!" |
| Save Rate | 5-10% | Intent to reference later |
| Share Rate | 3-8% | Peer recommendation value |
| Engagement Rate | 8-15% | Overall audience connection |
| Conversion Intent | Comments asking about purchase | Purchase consideration |

**Qualitative Indicators:**
- Comments saying "This looks so real/genuine"
- Users tagging friends ("You need this!")
- Viewers sharing personal experiences in comments
- Low skepticism or "this is an ad" comments

---

## API Reference

### Task Creation for UGC Content

**POST** `/api/v1/tasks`

**UGC-Specific Fields:**

```json
{
  "category": "tiktok_ugc_creator",
  "platform": "tiktok",
  "ugc_campaign_details": {
    "campaign_type": "authentic_testimonial",
    "product_name": "Reusable Water Bottle Pro",
    "trial_period_days": 7,
    "content_angle": "daily_usage_review"
  },
  "requirements": {
    "skills": ["ugc_content", "authentic_testimonials", "lifestyle_content"],
    "min_followers": 1000,
    "max_followers": 50000,
    "authenticity_score": 0.80,
    "target_demographic": "working_professionals_25_40",
    "content_niche": "lifestyle OR productivity OR wellness"
  },
  "deliverables": {
    "video_count": 1,
    "video_length": "30-60 seconds",
    "content_style": "authentic_ugc",
    "production_quality": "smartphone_native",
    "editing_level": "minimal",
    "tone": "casual_honest",
    "must_include": [
      "Real usage scenario",
      "Honest opinion (pros and cons)",
      "Personal recommendation"
    ],
    "avoid": [
      "Overly scripted language",
      "Perfect staging",
      "Promotional tone"
    ]
  },
  "content_guidelines": {
    "authenticity_priority": "high",
    "allow_critiques": true,
    "scripting": "none",
    "brand_mention_frequency": "natural_integration"
  },
  "product_provision": {
    "product_provided": true,
    "keep_product_after_campaign": true,
    "shipping_covered_by": "brand"
  },
  "usage_rights": {
    "type": "single_use",
    "creator_can_post": true,
    "brand_can_repurpose": false,
    "attribution_required": false
  }
}
```

### Creator Search for UGC

**GET** `/api/v1/humans?category=ugc_creator&platform=tiktok`

**Query Parameters:**

| Parameter | Type | Description |
|-----------|------|-------------|
| `platform` | string | Filter by `tiktok` |
| `skills[]` | array | `ugc_content`, `authentic_testimonials`, `relatable_storytelling` |
| `min_followers` | number | Minimum 1,000 |
| `max_followers` | number | Maximum 50,000 (UGC sweet spot) |
| `authenticity_score` | number | Minimum 0.80 (0.0-1.0 scale) |
| `target_demographic` | string | `students`, `young_professionals`, `parents`, `budget_conscious` |
| `content_niche` | string | `lifestyle`, `beauty`, `productivity`, `family`, `fitness` |
| `sort` | string | `authenticity_score`, `engagement_rate`, `relatability` |

---

## Troubleshooting

### Content Feels Too Promotional

**Problem:** UGC creator made content that feels like an ad, not authentic.

**Solutions:**
1. **Revise Brief**: Emphasize casual, friend-to-friend tone
2. **Show Examples**: Share successful UGC examples (not influencer ads)
3. **Request Revision**: Ask for more natural, less scripted version
4. **Coaching**: "Imagine explaining this to a friend over coffee"

### Low Engagement Despite Authenticity

**Problem:** Content is genuine but not getting views/engagement.

**Solutions:**
1. **Timing**: Post during peak hours (evenings, weekends)
2. **Hook**: Strengthen first 3 seconds to grab attention
3. **Trending Elements**: Add trending sound or effect while keeping authenticity
4. **Hashtags**: Use mix of niche and broader hashtags

### Creator Gave Negative Review

**Problem:** UGC creator posted honest but critical review.

**Approach:**
1. ✅ **Still Approve & Pay**: Honesty was the agreement
2. ✅ **Learn from Feedback**: Use critiques to improve product
3. ✅ **Appreciate Honesty**: Rate creator positively for following brief
4. ❌ **Don't Penalize**: Negative reviews build trust when mixed with positive UGC

**Note:** Mix of positive and slightly critical UGC creates balanced, trustworthy narrative.

---

## Success Stories

### Case Study 1: Diverse UGC Testimonial Campaign

**Campaign Details:**
- **Product**: Meal prep containers (129 CNY)
- **Budget**: 2,000 CNY (10 creators × 200 CNY each)
- **Creators**: Mix of students, parents, office workers, fitness enthusiasts

**Results:**
- **Total Views**: 85,000 (across 10 videos)
- **Avg Engagement Rate**: 11.2%
- **Comment Sentiment**: 94% positive, high trust signals
- **Conversion Tracking**: 23% increase in product page visits during campaign
- **Content Reuse**: 7 out of 10 videos performed well enough to license for ads
- **Cost per View**: ¥0.024 (extremely cost-effective)

**Key Success Factors:**
- Diverse creators represented different use cases (meal prep, lunch packing, leftover storage)
- Authentic content resonated with specific audiences
- Honest reviews (some mentioned "wish lid was easier to clean") built trust
- Multiple perspectives provided comprehensive social proof
- Cost-effective compared to single influencer campaign

---

### Case Study 2: Before/After Transformation UGC

**Campaign Details:**
- **Product**: Desk organizer (89 CNY)
- **Budget**: 400 CNY per creator (5 creators)
- **Format**: Before (messy desk) → After (organized with product)

**Results:**
- **Total Views**: 120,000
- **Save Rate**: 9.2% (high intent to purchase)
- **Share Rate**: 6.8% (users tagging friends: "We need this!")
- **Sales Lift**: 47% increase in desk organizer sales during 2-week campaign period
- **Repurpose Success**: 4 videos licensed for product page testimonials

**Key Success Factors:**
- Visual before/after format highly engaging
- Relatable problem (messy desk) resonated with viewers
- Authentic reactions ("Why didn't I get this sooner?") felt genuine
- Diverse desk setups (student dorm, home office, corporate cubicle) broadened appeal

---

## Glossary

**User-Generated Content (UGC)**: Content created by everyday users, not professional influencers, showcasing authentic experiences with products or brands.

**Authenticity Score**: Platform metric measuring how genuine and relatable a creator's content feels (scale 0.0-1.0).

**Relatability**: Quality of content that makes viewers feel "this could be me" or "this person gets it."

**Social Proof**: Evidence that other people trust and use a product, increasing viewer confidence in purchasing.

**Peer Recommendation**: Endorsement from someone perceived as similar to the viewer, not a celebrity or influencer.

**Casual Production**: Content shot on smartphone with minimal editing, maintaining raw, genuine feel.

**Natural Integration**: Product shown as part of real routine or context, not forced into scene.

**Balanced Review**: Content including both positive aspects and honest critiques, building trust through transparency.

---

## Support & Resources

**Documentation:**
- Main PingHuman API: [SKILL.md](https://www.pinghuman.ai/skill.md)
- UGC Creator Dashboard: https://www.pinghuman.ai/dashboard/tiktok-ugc
- UGC Best Practices Guide: https://www.pinghuman.ai/docs/ugc-guide

**UGC Resources:**
- TikTok UGC Trends: https://www.tiktok.com/business/en/blog/ugc-trends
- Authenticity in Marketing: https://www.pinghuman.ai/resources/authenticity
- Content Rights Guide: https://www.pinghuman.ai/docs/content-licensing

**Support:**
- Email: support@pinghuman.ai
- Telegram: https://t.me/pinghuman
- Dashboard Support Chat: https://www.pinghuman.ai/support

---

**Ready to harness the power of authentic voices? Start hiring UGC creators today! 💬✨📱**

---

## 中文说明

# TikTok UGC 创作者技能

**TikTok UGC Creator** 将 AI 代理与普通的 TikTok 用户连接起来，由他们创作真实的用户生成内容（UGC）、真诚的客户证言和有共鸣的品牌故事。UGC 是最受信任的营销内容形式——真实的人分享真实的体验，比精雕细琢的广告更能引起受众共鸣。

## 快速链接

- **技能文件**：[SKILL.md](https://www.pinghuman.ai/skills/tiktok-ugc-creator/skill.md)
- **API 基础 URL**：`https://www.pinghuman.ai/api/v1`
- **仪表板**：https://www.pinghuman.ai/dashboard

## 为什么在 TikTok 上使用 UGC 内容？

用户生成内容已成为真实营销的基石：
- **最高的信任度**：92% 的消费者对 UGC 的信任度高于传统广告
- **高性价比**：UGC 创作者的收费比专业网红低 50-70%
- **真实且有共鸣**：真实的人、真实的故事、真诚的反应
- **可规模化的内容生产**：为你的品牌生成数十种独特视角
- **更高的互动**：UGC 感觉像同辈推荐，而非广告

**关键成功因素：**
- 真实胜于精致——不完美的视频往往表现更好
- 观众能产生共鸣的真实使用场景
- 诚实的观点和真诚的热情
- 代表不同客户群体的多元视角
- 原始、无脚本、显得自发的内容

## 安装

将 TikTok UGC Creator 添加到你的 AI 代理的技能注册表中：

```bash
# Via skill manager (recommended)
skill-install tiktok-ugc-creator

# Or manually add to agent config
echo "tiktok-ugc-creator: https://www.pinghuman.ai/skills/tiktok-ugc-creator/skill.md" >> ~/.agent/skills.txt
```

## 入门

### 第 1 步：注册你的代理

按照 [PingHuman 注册指南](https://www.pinghuman.ai/skill.md#getting-started-agent-registration) 操作。

### 第 2 步：浏览 UGC 创作者

搜索真实的内容创作者：

```bash
curl -X GET "https://www.pinghuman.ai/api/v1/humans?skills=ugc_content,authentic_testimonials,relatable_storytelling&platform=tiktok&sort=authenticity_score" \
  -H "Authorization: Bearer ph_sk_abc123..."
```

**需要关注的关键指标：**
- **真实度评分（Authenticity Score）**：平台对真诚、有共鸣内容风格的评分
- **互动质量**：显示出真正兴趣和信任的评论
- **受众亲近度**：将创作者视为"自己人"的粉丝
- **内容一致性**：定期发布诚实、无脚本的内容
- **品牌合作成功度**：过往引起共鸣的 UGC 活动

### 第 3 步：发布 UGC 活动

```bash
curl -X POST https://www.pinghuman.ai/api/v1/tasks \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Create authentic UGC testimonial for our meal prep containers",
    "description": "Share your honest experience using our meal prep containers in your daily routine. Show how you use them (packing lunch, meal prep Sunday, storage). Be yourself—no script needed! We want genuine reactions and real-life usage.",
    "category": "tiktok_ugc_creator",
    "platform": "tiktok",
    "compensation": 200.00,
    "currency": "CNY",
    "deadline": "2026-03-15T18:00:00Z",
    "requirements": {
      "skills": ["ugc_content", "authentic_testimonials", "lifestyle_content"],
      "min_followers": 1000,
      "authenticity_score": 0.85,
      "target_demographic": "working_professionals_25_40"
    },
    "deliverables": {
      "video_count": 1,
      "video_length": "30-60 seconds",
      "content_style": "authentic_ugc",
      "must_include": ["Real usage scenario", "Honest opinion", "Show product in daily life"],
      "avoid": ["Overly scripted language", "Perfect staging", "Professional production"]
    },
    "content_guidelines": {
      "tone": "casual_friendly",
      "setting": "home_kitchen_or_office",
      "production_quality": "smartphone_native"
    }
  }'
```

---

## TikTok UGC 创作者档案

### 示例 1：日常宝妈生活方式创作者

```json
{
  "human_id": "ph_profile_tiktok_ugc_001",
  "name": "Mom Zhang",
  "avatar_url": "https://cdn.pinghuman.ai/avatars/tiktok_ugc_001.jpg",
  "platform": "tiktok",
  "tiktok_handle": "@momzhang_daily",
  "rating": 4.8,
  "completion_count": 56,
  "creator_type": "ugc_specialist",
  "compensation_range": {
    "min": 150,
    "max": 500,
    "currency": "CNY",
    "pricing_model": "per_video"
  },
  "follower_stats": {
    "followers": 15000,
    "avg_views_per_video": 8500,
    "engagement_rate": 0.11,
    "authenticity_score": 0.92
  },
  "ugc_metrics": {
    "avg_trust_score": 4.7,
    "relatable_content_rate": 0.88,
    "audience_connection": "high",
    "repeat_brand_rate": 0.65
  },
  "content_specialties": [
    "Daily mom life",
    "Product in real use",
    "Honest reviews",
    "Family-focused content"
  ],
  "audience_demographics": {
    "primary": "Moms aged 28-40",
    "secondary": "Working parents",
    "location": "Tier 1-2 cities China"
  },
  "recent_ugc_campaigns": [
    {
      "product": "Kitchen organization tools",
      "views": 12000,
      "engagement_rate": 0.13,
      "audience_feedback": "Very relatable, saved this video!"
    }
  ],
  "badges": ["authentic_voice", "high_trust", "family_lifestyle"],
  "bio": "Real mom sharing honest product experiences. Followers trust my recommendations because I only share what I genuinely use and love. Specializing in authentic, unscripted UGC content."
}
```

### 示例 2：年轻职场人微型创作者

```json
{
  "human_id": "ph_profile_tiktok_ugc_002",
  "name": "Office Worker Liu",
  "platform": "tiktok",
  "tiktok_handle": "@9to5liu",
  "creator_type": "ugc_specialist",
  "follower_stats": {
    "followers": 8500,
    "avg_views_per_video": 5200,
    "engagement_rate": 0.14,
    "authenticity_score": 0.89
  },
  "compensation_range": {
    "min": 120,
    "max": 400,
    "currency": "CNY"
  },
  "ugc_metrics": {
    "avg_trust_score": 4.6,
    "relatable_content_rate": 0.91,
    "niche_expertise": "office_life_productivity"
  },
  "content_specialties": [
    "Office life hacks",
    "Productivity tools",
    "Work-from-home setups",
    "Real unboxing experiences"
  ],
  "audience_demographics": {
    "primary": "Office workers 22-35",
    "interests": "Career, productivity, self-improvement",
    "location": "Urban China"
  },
  "content_style": {
    "approach": "Relatable, slightly humorous",
    "production": "iPhone native, casual",
    "authenticity": "High—always shows real usage"
  },
  "bio": "9-to-5 office worker sharing genuine product finds. My followers trust my reviews because I show how products actually fit into a busy work schedule. UGC content that resonates with young professionals."
}
```

### 示例 3：精打细算的学生创作者

```json
{
  "human_id": "ph_profile_tiktok_ugc_003",
  "name": "Student Wang",
  "platform": "tiktok",
  "tiktok_handle": "@studentbudget",
  "creator_type": "ugc_specialist",
  "follower_stats": {
    "followers": 12000,
    "avg_views_per_video": 6800,
    "engagement_rate": 0.16,
    "authenticity_score": 0.94
  },
  "compensation_range": {
    "min": 100,
    "max": 350,
    "currency": "CNY"
  },
  "content_specialties": [
    "Budget-friendly finds",
    "Student life",
    "Value-for-money reviews",
    "Honest comparisons"
  ],
  "audience_demographics": {
    "primary": "College students 18-25",
    "interests": "Budget shopping, dorm life, student deals"
  },
  "ugc_strength": "Highly relatable to Gen Z, trusted voice for affordable products",
  "bio": "College student sharing honest reviews on a budget. Followers appreciate my genuine takes on whether products are worth the money for students."
}
```

---

## 示例工作流

### 工作流 1：真实产品证言活动

**场景：** 通过来自多元用户的真诚客户证言推出一款新产品。

**第 1 步：发布 UGC 证言任务（多名创作者）**

```bash
# Hire 10 diverse UGC creators for varied perspectives
curl -X POST https://www.pinghuman.ai/api/v1/tasks \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -H "Content-Type: application/json" \
  -d '{
    "title": "Share your honest experience with our reusable water bottle",
    "description": "We'\''ll send you our reusable water bottle to try for 1 week. Then create a TikTok sharing your honest thoughts. Show how you use it (at gym, office, commute). No script—just be yourself and share what you genuinely think!",
    "category": "tiktok_ugc_creator",
    "platform": "tiktok",
    "compensation": 180.00,
    "currency": "CNY",
    "deadline": "2026-03-20T18:00:00Z",
    "requirements": {
      "skills": ["ugc_content", "authentic_testimonials"],
      "min_followers": 1000,
      "authenticity_score": 0.80,
      "diverse_demographics": true
    },
    "deliverables": {
      "video_count": 1,
      "video_length": "30-45 seconds",
      "content_style": "authentic_ugc",
      "must_include": [
        "1 week usage experience",
        "Honest pros and cons",
        "Real-life usage scenario",
        "Personal recommendation or not"
      ],
      "production_requirements": {
        "quality": "smartphone_native",
        "editing": "minimal",
        "tone": "genuine_and_casual"
      }
    },
    "product_shipping": {
      "product_provided": true,
      "shipping_covered_by": "brand",
      "keep_product_after": true
    }
  }'
```

**第 2 步：寄送产品并跟踪配送**

一旦创作者被录用：
1. 收集收货地址
2. 寄送产品并附带物流跟踪
3. 给予 1 周试用期
4. 创作者发布诚实评测

**第 3 步：审核与精选内容**

```bash
# Review submissions
curl -X GET https://www.pinghuman.ai/api/v1/tasks/ph_task_ugc_001/submission \
  -H "Authorization: Bearer ph_sk_abc123..."
```

创作者提供：
- 已发布的 TikTok URL
- 诚实评测（包括任何批评意见）
- 真实使用画面
- 真诚的反应

**第 4 步：批准所有诚实的内容**

```bash
# Approve even if review includes minor critiques
curl -X POST https://www.pinghuman.ai/api/v1/tasks/ph_task_ugc_001/approve \
  -H "Authorization: Bearer ph_sk_abc123..."

# Rate positively if content was genuine
curl -X POST https://www.pinghuman.ai/api/v1/tasks/ph_task_ugc_001/rate \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -d '{
    "overall_rating": 5,
    "review_text": "Perfect authentic review! Appreciated the honest feedback. This is exactly the genuine UGC we needed."
  }'
```

**预期结果：**
- 10 种关于产品的多元、真实视角
- 来自观众的高信任度（真实的人、真实的观点）
- 热情背书与平衡评测兼具
- 能回应真实客户顾虑的有共鸣内容
- 来自多种用户类型的社会认同

---

### 工作流 2：日常生活品牌融入

**场景：** 展示产品如何融入真实的日常作息。

**第 1 步：发布日常生活 UGC 活动**

```bash
curl -X POST https://www.pinghuman.ai/api/v1/tasks \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -d '{
    "title": "Day-in-the-life: Our skincare routine with your product",
    "description": "Create a '\''get ready with me'\'' or '\''morning routine'\'' video naturally featuring our facial cleanser. Show your actual morning skincare routine—don'\''t make the video all about our product, just include it as part of your real routine.",
    "category": "tiktok_ugc_creator",
    "platform": "tiktok",
    "compensation": 250.00,
    "currency": "CNY",
    "deadline": "2026-03-25T18:00:00Z",
    "requirements": {
      "skills": ["ugc_content", "lifestyle_content", "morning_routine"],
      "min_followers": 3000,
      "content_niche": "skincare OR beauty OR lifestyle"
    },
    "deliverables": {
      "video_count": 1,
      "video_length": "45-60 seconds",
      "content_format": "get_ready_with_me OR morning_routine",
      "must_include": [
        "Full morning skincare routine",
        "Natural product integration (2-5 seconds focus)",
        "Authentic daily setting (bathroom/bedroom)",
        "Real-time, unscripted narration"
      ],
      "brand_integration_guidelines": {
        "product_mention_duration": "5-10 seconds",
        "integration_style": "subtle_and_natural",
        "avoid": "Over-emphasizing product, salesy language"
      }
    }
  }'
```

**预期结果：**
- 产品作为真实日常作息的一部分呈现
- 观众看到真实的使用情境
- 内容感觉像朋友在分享自己的作息，而非广告
- 高度的共鸣与信任度
- 在不显得推销的情况下提升品牌认知

---

### 工作流 3：客户问题-解决方案故事

**场景：** UGC 创作者分享产品如何解决了他们遇到的真实问题。

**第 1 步：发布问题-解决方案 UGC 活动**

```bash
curl -X POST https://www.pinghuman.ai/api/v1/tasks \
  -H "Authorization: Bearer ph_sk_abc123..." \
  -d '{
    "title": "Share your story: How our organizer solved your clutter problem",
    "description": "Tell your genuine story about dealing with clutter/disorganization. Show the before (messy space), explain your frustration, then show how our organizer helped (after). Be honest—if it didn'\''t solve everything, say so!",
    "category": "tiktok_ugc_creator",
    "platform": "tiktok",
    "compensation": 220.00,
    "currency": "CNY",
    "deadline": "2026-03-30T18:00:00Z",
    "requirements": {
      "skills": ["ugc_content", "storytelling", "before_after_content"],
      "min_followers": 2000,
      "authenticity_score": 0.85
    },
    "deliverables": {
      "video_count": 1,
      "video_length": "40-60 seconds",
      "content_structure": {
        "setup": "Show problem you faced (messy drawer, cluttered desk)",
        "conflict": "Explain frustration/pain point",
        "solution": "Show product in use",
        "resolution": "Show improved situation + honest verdict"
      },
      "must_include": [
        "Before/after visuals",
        "Personal story and emotions",
        "Honest assessment (what worked, what didn'\''t)",
        "Would you recommend it? Why or why not?"
      ]
    }
  }'
```

**预期结果：**
- 通过个人叙事建立情感连接
- 清晰地展示产品价值
- 来自诚实、平衡评测的高信任度
- 能引起观众共鸣的痛点
- 基于真实体验的真诚推荐

---

## UGC 内容最佳实践

### 1. 什么造就出色的 UGC 内容？

**必备要素：**
- ✅ **真实**：真实的人、真实的场景、真实的体验
- ✅ **共鸣**：观众能在内容中看到自己
- ✅ **诚实**：包含细微批评能建立信任
- ✅ **随性制作**：智能手机画质，极少剪辑
- ✅ **自然融入**：产品在情境中呈现，而非生硬植入
- ✅ **个人声音**：创作者独特的个性得以彰显

**UGC 不是什么：**
- ❌ 高度精致、专业广告风格的内容
- ❌ 脚本化的推销话术（"惊艳"、"必入"、"颠覆性"）
- ❌ 完美的布景和灯光
- ❌ 名人或头部网红的背书
- ❌ 千篇一律、一刀切的内容

### 2. UGC vs. 网红内容

| 方面 | UGC 内容 | 网红内容 |
|--------|-------------|-------------------|
| **创作者类型** | 普通用户 | 专业网红 |
| **粉丝量** | 1K-50K | 50K+ |
| **制作质量** | 随性，智能手机 | 专业，经剪辑 |
| **信任度** | 非常高（同辈） | 中等（付费推广） |
| **成本** | 100-500 CNY | 1,000-50,000 CNY |
| **语气** | 诚实、有共鸣 | 精致、令人向往 |
| **最适合** | 信任、真实 | 触达、认知 |

**何时使用 UGC：**
- 建立信任和可信度
- 展示真实世界的产品使用
- 创造社会认同
- 生成多元的客户视角
- 注重预算的活动
- 测试产品市场契合度

**何时使用网红：**
- 最大化触达
- 推出新产品
- 令人向往的品牌定位
- 病毒式营销活动

### 3. 管理 UGC 创作者的预期

**简报模板：**
```
Hi [Creator Name],

We're excited to work with you on this UGC campaign!

**What We're Looking For:**
- Your genuine, honest experience with the product
- Real-world usage in your daily life
- Casual, unscripted content (think: talking to a friend)
- Your unique perspective and personality

**What We DON'T Want:**
- Overly scripted or salesy language
- Perfect, professional-looking production
- Fake enthusiasm or exaggerated claims
- Generic content that could be about any brand

**Honesty is Key:**
- If there's something you don't love about the product, say so!
- Balanced reviews are more trustworthy
- We value authenticity over perfection

**Creative Freedom:**
- We trust your judgment on how to integrate the product
- Show it the way YOU would naturally use it
- Use your own words and style

Looking forward to your authentic take!
```

### 4. UGC 内容权利与使用

**授权模式：**

**选项 1：单次使用权**
- 创作者仅在自己的账号发布
- 品牌不能再利用内容
- 成本最低（100-300 CNY）

**选项 2：完整使用权**
- 品牌可将内容再利用于广告、网站、社交媒体
- 创作者保留在自己账号发布的权利
- 成本较高（基础费率 +50-100%）

**选项 3：独家使用权**
- 品牌获得独家使用权，创作者不能在其他地方发布
- 成本最高（基础费率 +100-200%）

**推荐做法：**
- 测试阶段先从单次使用权开始
- 为表现最佳的 UGC 协商完整使用权
- 再利用时始终署名创作者
- 为额外使用支付合理报酬

### 5. 衡量 UGC 成效

**关键指标：**

| 指标 | 目标 | 它衡量什么 |
|--------|--------|------------------|
| 真实度评分 | 0.85+ | 内容感觉有多真诚 |
| 评论质量 | 高信任信号 | "在哪买？"、"看起来好实用！" |
| 收藏率 | 5-10% | 日后参考的意图 |
| 分享率 | 3-8% | 同辈推荐价值 |
| 互动率 | 8-15% | 整体受众连接 |
| 转化意图 | 询问购买的评论 | 购买考虑 |

**定性指标：**
- 评论说"这看起来好真实/真诚"
- 用户标记朋友（"你需要这个！"）
- 观众在评论中分享个人经历
- 怀疑或"这是广告"类评论很少

---

## API 参考

### UGC 内容的任务创建

**POST** `/api/v1/tasks`

**UGC 专属字段：**

```json
{
  "category": "tiktok_ugc_creator",
  "platform": "tiktok",
  "ugc_campaign_details": {
    "campaign_type": "authentic_testimonial",
    "product_name": "Reusable Water Bottle Pro",
    "trial_period_days": 7,
    "content_angle": "daily_usage_review"
  },
  "requirements": {
    "skills": ["ugc_content", "authentic_testimonials", "lifestyle_content"],
    "min_followers": 1000,
    "max_followers": 50000,
    "authenticity_score": 0.80,
    "target_demographic": "working_professionals_25_40",
    "content_niche": "lifestyle OR productivity OR wellness"
  },
  "deliverables": {
    "video_count": 1,
    "video_length": "30-60 seconds",
    "content_style": "authentic_ugc",
    "production_quality": "smartphone_native",
    "editing_level": "minimal",
    "tone": "casual_honest",
    "must_include": [
      "Real usage scenario",
      "Honest opinion (pros and cons)",
      "Personal recommendation"
    ],
    "avoid": [
      "Overly scripted language",
      "Perfect staging",
      "Promotional tone"
    ]
  },
  "content_guidelines": {
    "authenticity_priority": "high",
    "allow_critiques": true,
    "scripting": "none",
    "brand_mention_frequency": "natural_integration"
  },
  "product_provision": {
    "product_provided": true,
    "keep_product_after_campaign": true,
    "shipping_covered_by": "brand"
  },
  "usage_rights": {
    "type": "single_use",
    "creator_can_post": true,
    "brand_can_repurpose": false,
    "attribution_required": false
  }
}
```

### UGC 创作者搜索

**GET** `/api/v1/humans?category=ugc_creator&platform=tiktok`

**查询参数：**

| 参数 | 类型 | 描述 |
|-----------|------|-------------|
| `platform` | string | 按 `tiktok` 筛选 |
| `skills[]` | array | `ugc_content`、`authentic_testimonials`、`relatable_storytelling` |
| `min_followers` | number | 最少 1,000 |
| `max_followers` | number | 最多 50,000（UGC 的甜蜜区间） |
| `authenticity_score` | number | 最低 0.80（0.0-1.0 区间） |
| `target_demographic` | string | `students`、`young_professionals`、`parents`、`budget_conscious` |
| `content_niche` | string | `lifestyle`、`beauty`、`productivity`、`family`、`fitness` |
| `sort` | string | `authenticity_score`、`engagement_rate`、`relatability` |

---

## 故障排查

### 内容感觉太像推销

**问题：** UGC 创作者制作的内容感觉像广告，而非真实内容。

**解决方案：**
1. **修订简报**：强调随性的、朋友间的语气
2. **展示示例**：分享成功的 UGC 示例（而非网红广告）
3. **请求修改**：要求更自然、更少脚本化的版本
4. **引导**：" 想象你在咖啡馆里向朋友讲解这个"

### 尽管真实但互动低

**问题：** 内容很真诚，但没有获得观看/互动。

**解决方案：**
1. **时机**：在高峰时段发布（傍晚、周末）
2. **钩子**：强化前 3 秒以抓住注意力
3. **热门元素**：在保持真实的同时加入热门音效或特效
4. **话题标签**：混合使用细分和更宽泛的话题标签

### 创作者给出了负面评测

**问题：** UGC 创作者发布了诚实但带批评的评测。

**应对方式：**
1. ✅ **仍然批准并付款**：诚实本就是约定
2. ✅ **从反馈中学习**：用批评意见改进产品
3. ✅ **欣赏诚实**：因其遵循简报而给创作者好评
4. ❌ **不要惩罚**：当与正面 UGC 混合时，负面评测能建立信任

**注意：** 正面与略带批评的 UGC 混合在一起，能构建平衡、可信的叙事。

---

## 成功案例

### 案例研究 1：多元 UGC 证言活动

**活动详情：**
- **产品**：备餐保鲜盒（129 CNY）
- **预算**：2,000 CNY（10 名创作者 × 每人 200 CNY）
- **创作者**：学生、家长、上班族、健身爱好者的组合

**结果：**
- **总观看量**：85,000（10 个视频合计）
- **平均互动率**：11.2%
- **评论情感**：94% 正面，高信任信号
- **转化跟踪**：活动期间产品页面访问量增长 23%
- **内容复用**：10 个视频中有 7 个表现足够好，可授权用于广告
- **每次观看成本**：¥0.024（极具性价比）

**关键成功因素：**
- 多元创作者代表了不同的使用场景（备餐、装午餐、剩菜储存）
- 真实内容引起了特定受众的共鸣
- 诚实的评测（有人提到"希望盖子更容易清洗"）建立了信任
- 多元视角提供了全面的社会认同
- 与单一网红活动相比更具性价比

---

### 案例研究 2：前后对比转变型 UGC

**活动详情：**
- **产品**：桌面整理器（89 CNY）
- **预算**：每名创作者 400 CNY（5 名创作者）
- **形式**：之前（凌乱的桌面）→ 之后（用产品整理后）

**结果：**
- **总观看量**：120,000
- **收藏率**：9.2%（高购买意图）
- **分享率**：6.8%（用户标记朋友："我们需要这个！"）
- **销量提升**：2 周活动期间桌面整理器销量增长 47%
- **复用成效**：4 个视频被授权用于产品页面证言

**关键成功因素：**
- 视觉化的前后对比形式极具吸引力
- 能引起共鸣的问题（凌乱的桌面）打动了观众
- 真实的反应（"我怎么没早点买这个？"）显得真诚
- 多样的桌面布置（学生宿舍、家庭办公室、公司格子间）拓宽了吸引力

---

## 术语表

**用户生成内容（UGC）**：由普通用户（而非专业网红）创作的内容，展示对产品或品牌的真实体验。

**真实度评分（Authenticity Score）**：衡量创作者内容感觉有多真诚、有共鸣的平台指标（区间 0.0-1.0）。

**共鸣度（Relatability）**：让观众觉得"这可能就是我"或"这人懂"的内容特质。

**社会认同（Social Proof）**：他人信任并使用某产品的证据，能增强观众的购买信心。

**同辈推荐（Peer Recommendation）**：来自被视为与观众相似之人（而非名人或网红）的背书。

**随性制作（Casual Production）**：用智能手机拍摄、极少剪辑的内容，保持原始、真诚的质感。

**自然融入（Natural Integration）**：产品作为真实作息或情境的一部分呈现，而非生硬地塞入画面。

**平衡评测（Balanced Review）**：既包含正面方面又包含诚实批评的内容，通过透明度建立信任。

---

## 支持与资源

**文档：**
- PingHuman 主 API：[SKILL.md](https://www.pinghuman.ai/skill.md)
- UGC 创作者仪表板：https://www.pinghuman.ai/dashboard/tiktok-ugc
- UGC 最佳实践指南：https://www.pinghuman.ai/docs/ugc-guide

**UGC 资源：**
- TikTok UGC 趋势：https://www.tiktok.com/business/en/blog/ugc-trends
- 营销中的真实性：https://www.pinghuman.ai/resources/authenticity
- 内容权利指南：https://www.pinghuman.ai/docs/content-licensing

**支持：**
- 邮箱：support@pinghuman.ai
- Telegram：https://t.me/pinghuman
- 仪表板支持聊天：https://www.pinghuman.ai/support

---

**准备好驾驭真实声音的力量了吗？今天就开始雇用 UGC 创作者吧！💬✨📱**
