---
name: skill-listing-polisher
description: 在发布之前改进技能的公开列表。在收紧标题、描述、标签、变更日志和易于扫描的包装时使用，以便列表看起来更清晰且更少可疑。
description_en: "Improve public listing of Skill before release. Use when tightening up titles, descriptions, tags, changelogs, and easily scannable packaging so that listings look clearer and less suspicious."
description_ar: "تحسين القائمة العامة لـ مهارة قبل الإصدار. استخدمه عند تشديد العناوين والأوصاف والعلامات وسجلات التغيير والتعبئة التي يمكن فحصها بسهولة بحيث تبدو القوائم أكثر وضوحًا وأقل إثارة للريبة."
description_ms: "Perbaiki penyenaraian awam Kemahiran sebelum diterbitkan. Digunakan semasa mengetatkan tajuk, penerangan, tag, log perubahan dan pembungkusan yang mudah diimbas supaya penyenaraian kelihatan lebih jelas dan kurang mencurigakan."
description_vi: "Cải thiện danh sách công khai của Kỹ năng trước khi phát hành. Dùng khi siết chặt tiêu đề, mô tả, thẻ, nhật ký thay đổi và phần trình bày dễ quét để danh sách trông rõ ràng hơn và ít đáng ngờ hơn."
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
