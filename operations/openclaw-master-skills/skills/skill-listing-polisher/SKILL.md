---
name: skill-listing-polisher
description: Improve a skill's public listing before publish. Use when tightening title, description, tags, changelog, and scan-friendly packaging so the listing looks clearer and less suspicious.
description_zh: "在发布前改进技能的公开列表。适用于收紧标题、描述、标签、变更日志和便于扫描的打包方式，使列表看起来更清晰、更少可疑时。"
description_ar: "حسّن القائمة العامة للمهارة قبل النشر. استخدمها عند إحكام العنوان والوصف والوسوم وسجل التغييرات والتغليف السهل المسح حتى تبدو القائمة أوضح وأقل إثارة للشك."
description_ms: "Tingkatkan penyenaraian awam kemahiran sebelum diterbitkan. Digunakan apabila merapatkan tajuk, deskripsi, tag, changelog dan pembungkusan mesra-imbas supaya penyenaraian kelihatan lebih jelas dan kurang mencurigakan."
description_vi: "Cải thiện danh sách công khai của skill trước khi xuất bản. Dùng khi cần siết chặt tiêu đề, mô tả, thẻ, changelog và đóng gói thân thiện với quét nhanh để danh sách trông rõ ràng hơn và ít đáng ngờ hơn."
version: 0.1.0
---

# Skill Listing Polisher

Use this skill before publishing or updating a public ClawHub skill.

## What to improve

- title clarity
- description length and truncation risk
- tags that match the actual use case
- changelog that says what changed in plain language
- public package surface that looks normal in review

## Review order

1. shorten the public description if it gets cut off
2. remove internal-only scripts and private identifiers
3. tighten tags to actual buyer intent
4. make the changelog specific and boring
5. check that the package only contains user-facing files

## Fast checks

Run the bundled script:

```bash
./scripts/check-listing.sh /path/to/skill
```

## Output style

When reviewing a skill, return:

1. what weakens trust
2. what weakens discoverability
3. the smallest edit that improves both
