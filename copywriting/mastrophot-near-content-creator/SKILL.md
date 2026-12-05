---
name: near-content-creator
description: 生成 NEAR 重点内容（话题、市场更新、生态系统新闻、教程）。
description_en: "Generate NEAR focused content (topics, market updates, ecosystem news, tutorials)."
description_ar: "قم بإنشاء محتوى يركز على NEAR (المواضيع، تحديثات السوق، أخبار النظام البيئي، البرامج التعليمية)."
description_ms: "Jana kandungan berfokus NEAR (topik, kemas kini pasaran, berita ekosistem, tutorial)."
description_vi: "Tạo nội dung trọng tâm NEAR (chủ đề, cập nhật thị trường, tin tức hệ sinh thái, hướng dẫn)."
metadata: {"author":"mastrophot","version":"0.1.0","homepage":"https://github.com/mastrophot/near-content-creator"}
---

# NEAR Content Creator Skill

Generate publication-ready NEAR content in multiple formats for social and educational use.

Implementation entrypoint: `{baseDir}/dist/index.js`

## When to Use

Use this skill when you need:
- Educational social content for NEAR audience (threads).
- Daily NEAR market digest with timestamped metrics.
- Curated ecosystem news with links.
- Tutorial draft for a specific NEAR topic.

## Commands

```python
@skill.command("near_content_thread")
async def generate_thread(topic: str) -> list:
    """Generate educational Twitter thread"""

@skill.command("near_content_update")
async def market_update() -> str:
    """Generate daily market update"""

@skill.command("near_content_news")
async def ecosystem_news() -> list:
    """Compile ecosystem news"""

@skill.command("near_content_tutorial")
async def generate_tutorial(topic: str) -> str:
    """Generate tutorial content"""
```

## Notes

- Market updates include timestamped metrics and are informational only.
- News compilation prefers official NEAR and NEAR-adjacent sources with links, deduplication, and source ranking.
- Tutorials are structured for practical execution, not generic copywriting.
- Thread output is normalized into stable `1/8` ... `8/8` structure for direct publishing.
