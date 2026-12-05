---
name: "content-creator"
description: |
  已弃用的重定向技能，该技能将旧的“内容创建者”请求路由到正确的专家。当用户调用“内容创建者”，要求撰写博客文章、文章、指南或品牌声音分析（通往内容制作的路线），或要求规划内容、构建主题集群或创建内容日历（通往内容策略的路线）时使用。不直接处理请求 - 识别用户意图并重定向到用于写作/SEO/品牌声音任务的内容制作或用于规划任务的内容策略。
description_en: >-
  Deprecated redirect skill that routes legacy "content creator" requests to the correct expert. Use when the user invokes "content creator", asks to write a blog post, article, guide, or brand voice analysis (route to content production), or asks to plan content, build topic clusters, or create a content calendar (route to content strategy). Does not handle requests directly - identifies user intent and redirects to content production for writing/SEO/brand voice tasks or content strategy for planning tasks.
description_ar: >-
  مهارة إعادة توجيه مهجورة تُوجّه طلبات "منشئ المحتوى" القديمة إلى الخبير المناسب. تُستخدم عندما يستدعي المستخدم "منشئ المحتوى"، أو يطلب كتابة منشور مدونة أو مقال أو دليل أو تحليل نبرة العلامة التجارية (المسار إلى إنتاج المحتوى)، أو يطلب تخطيط المحتوى أو بناء عناقيد موضوعية أو إنشاء تقويم محتوى (المسار إلى استراتيجية المحتوى). لا تعالج الطلبات مباشرة - بل تحدد نية المستخدم وتعيد التوجيه إلى إنتاج المحتوى لمهام الكتابة/تحسين محركات البحث/نبرة العلامة التجارية أو إلى استراتيجية المحتوى لمهام التخطيط.
description_ms: >-
  Ubahan semula tidak digunakan lagi Kemahiran, Kemahiran ini menghalakan permintaan "pencipta kandungan" lama ke Pakar yang betul. Gunakan apabila pengguna memanggil "pencipta kandungan", meminta penulisan catatan blog, artikel, panduan atau analisis suara jenama (laluan ke penghasilan kandungan), atau meminta perancangan kandungan, pembinaan Kluster topik atau penciptaan kalendar kandungan (laluan ke strategi kandungan). Tidak mengendalikan permintaan secara langsung - kenal pasti niat pengguna dan halakan semula ke penghasilan kandungan untuk tugasan penulisan/SEO/suara jenama atau ke strategi kandungan untuk tugasan perancangan.
description_vi: >-
  Chuyển hướng đã ngừng dùng Kỹ năng, Kỹ năng này định tuyến yêu cầu "người tạo nội dung" cũ đến Chuyên gia đúng. Dùng khi người dùng gọi "người tạo nội dung", yêu cầu viết bài blog, bài viết, hướng dẫn hoặc phân tích giọng điệu thương hiệu (lộ trình đến sản xuất nội dung), hoặc yêu cầu lập kế hoạch nội dung, xây dựng Cụm chủ đề hoặc tạo lịch nội dung (lộ trình đến chiến lược nội dung). Không xử lý yêu cầu trực tiếp - nhận diện ý định người dùng và chuyển hướng đến sản xuất nội dung cho tác vụ viết/SEO/giọng điệu thương hiệu hoặc chiến lược nội dung cho tác vụ lập kế hoạch.
license: MIT
metadata:
  version: 2.0.0
  author: Alireza Rezvani
  category: marketing
  updated: 2026-03-06
  status: deprecated
---

# Content Creator → Redirected

> **This skill has been split into two specialist skills.** Use the one that matches your intent:

| You want to... | Use this instead |
|----------------|-----------------|
| **Write** a blog post, article, or guide | [content-production](../content-production/) |
| **Plan** what content to create, topic clusters, calendar | [content-strategy](../content-strategy/) |
| **Analyze brand voice** | [content-production](../content-production/) (includes `brand_voice_analyzer.py`) |
| **Optimize SEO** for existing content | [content-production](../content-production/) (includes `seo_optimizer.py`) |
| **Create social media content** | [social-content](../social-content/) |

## Why the Change

The original `content-creator` tried to do everything: planning, writing, SEO, social, brand voice. That made it a jack of all trades. The specialist skills do each job better:

- **content-production** — Full pipeline: research → brief → draft → optimize → publish. Includes all Python tools from the original content-creator.
- **content-strategy** — Strategic planning: topic clusters, keyword research, content calendars, prioritization frameworks.

## Proactive Triggers

- **User asks "content creator"** → Route to content-production (most likely intent is writing).
- **User asks "content plan" or "what should I write"** → Route to content-strategy.

## Output Artifacts

| When you ask for... | Routed to... |
|---------------------|-------------|
| "Write a blog post" | content-production |
| "Content calendar" | content-strategy |
| "Brand voice analysis" | content-production (`brand_voice_analyzer.py`) |
| "SEO optimization" | content-production (`seo_optimizer.py`) |

## Communication

This is a redirect skill. Route the user to the correct specialist — don't attempt to handle the request here.

## Related Skills

- **content-production**: Full content execution pipeline (successor).
- **content-strategy**: Content planning and topic selection (successor).
- **content-humanizer**: Post-processing AI content to sound authentic.
- **marketing-context**: Foundation context that both successors read.
