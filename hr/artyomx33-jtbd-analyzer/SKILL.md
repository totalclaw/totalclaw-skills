---
name: jtbd-analyzer
description: 揭示客户雇用您的产品来完成的真正“工作”。超越功能来理解功能、情感和社会动机。当用户说“要完成的工作”、“jtbd”、“客户为什么这样做”、“什么工作”、“客户动机”、“什么问题”、“用户需求”、“人们为什么购买”时使用。
description_en: >-
  Reveal the real “job” that customers hire your product to do. Go beyond functionality to understand functional, emotional, and social motivations. Used when users say "job to be done", "jtbd", "why customers do this", "what job", "customer motivation", "what problem", "user needs", "why people buy".
description_ar: >-
  اكشف عن "الوظيفة" الحقيقية التي يستأجر العملاء منتجك للقيام بها. تجاوز الوظيفة لفهم الدوافع الوظيفية والعاطفية والاجتماعية. يُستخدم عندما يقول المستخدمون "المهمة التي يتعين إنجازها"، "jtbd"، "لماذا يفعل العملاء هذا"، "ما الوظيفة"، "تحفيز العملاء"، "ما المشكلة"، "احتياجات المستخدم"، "لماذا يشتري الناس".
description_ms: >-
  Dedahkan "kerja" sebenar yang pelanggan upah produk anda untuk lakukan. Melangkaui ciri untuk memahami motivasi fungsi, emosi dan sosial. Gunakan apabila pengguna menyebut "kerja yang perlu dilakukan", "jtbd", "mengapa pelanggan berbuat demikian", "kerja apa", "motivasi pelanggan", "masalah apa", "keperluan pengguna", "mengapa orang membeli".
description_vi: "Khám phá “công việc” thực sự mà khách hàng thuê sản phẩm của bạn để hoàn thành. Vượt ra ngoài tính năng để hiểu động cơ chức năng, cảm xúc và xã hội. Dùng khi người dùng nói “công việc cần hoàn thành”, “jtbd”, “tại sao khách hàng làm vậy”, “công việc gì”, “động cơ khách hàng”, “vấn đề gì”, “nhu cầu người dùng”, “tại sao mọi người mua”."

---

# Jobs-To-Be-Done Analyzer

## The Core Concept

Customers don't buy products. They HIRE products to do a job.

"People don't want a quarter-inch drill. They want a quarter-inch hole."
Actually: They want a shelf → to display photos → to feel proud of family.

## The Three Job Dimensions

| Dimension | Question | Format |
|-----------|----------|--------|
| **Functional** | What task needs doing? | "Help me [verb] [object]" |
| **Emotional** | How do I want to feel? | "Make me feel [emotion]" |
| **Social** | How do I want to be seen? | "Help me be seen as [quality]" |

## The Process

1. **Job Statement:** "When [situation], I want to [motivation], so I can [outcome]"
2. **Map all 3 dimensions** for each user type
3. **Find real competition:** What ELSE could do this job?
4. **Prioritize:** Which jobs are most critical and underserved?

## Output Format

```
PRODUCT: [What you're analyzing]

For [User Type]:
JOB: "When [situation], I want [motivation], so I can [outcome]"

📋 FUNCTIONAL: [Task to accomplish]
💜 EMOTIONAL: [Feeling desired]
👥 SOCIAL: [Perception desired]

ALTERNATIVES: [What else could do this job?]
UNDERSERVED: [What part isn't done well?]
PRIORITY: Critical / Important / Nice-to-have
```

## Key Questions

1. "What were you trying to accomplish when you [action]?"
2. "Walk me through the last time you needed to [job]"
3. "What would you do if [product] didn't exist?"
4. "What's frustrating about how you currently [job]?"

## Integration

Compounds with:
- **first-principles-decomposer** → Decompose job to atomic need
- **cross-pollination-engine** → Find how others solve similar jobs
- **app-planning-skill** → Use JTBD to inform features

---
See references/examples.md for Artem-specific JTBD analyses
