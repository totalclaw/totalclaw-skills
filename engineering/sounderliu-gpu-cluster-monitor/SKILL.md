---
name: "sounderliu-gpu-cluster-monitor"
description: "A high-performance engineering tool for deep web scraping. It uses a containerized Docker + Crawlee (Playwright) environment to penetrate protections on complex websites like YouTube and X/Twitter, providing \"interception-level\" raw data."
description_zh: "一款用于深度网页抓取的高性能工程工具。它使用容器化的 Docker + Crawlee（Playwright）环境突破 YouTube 和 X/Twitter 等复杂网站的保护，提供“拦截级”原始数据。"
description_ar: "أداة هندسية عالية الأداء لكشط الويب العميق. تستخدم بيئة Docker + Crawlee (Playwright) المعبأة في حاويات لاختراق الحمايات على المواقع المعقدة مثل YouTube وX/Twitter، وتوفر بيانات خام \"على مستوى الاعتراض\"."
description_ms: "Alat kejuruteraan berprestasi tinggi untuk pengikisan web mendalam. Ia menggunakan persekitaran Docker + Crawlee (Playwright) berbekas untuk menembusi perlindungan pada laman web kompleks seperti YouTube dan X/Twitter, menyediakan data mentah \"peringkat pemintasan\"."
description_vi: "Công cụ kỹ thuật hiệu suất cao để thu thập dữ liệu web chuyên sâu. Nó dùng môi trường Docker + Crawlee (Playwright) trong container để xuyên qua các lớp bảo vệ trên trang web phức tạp như YouTube và X/Twitter, cung cấp dữ liệu thô \"cấp chặn bắt\"."
---

# Skill: deep-scraper

## Overview
A high-performance engineering tool for deep web scraping. It uses a containerized Docker + Crawlee (Playwright) environment to penetrate protections on complex websites like YouTube and X/Twitter, providing "interception-level" raw data.

## Requirements
1.  **Docker**: Must be installed and running on the host machine.
2.  **Image**: Build the environment with the tag `clawd-crawlee`.
    *   Build command: `docker build -t clawd-crawlee skills/deep-scraper/`

## Integration Guide
Simply copy the `skills/deep-scraper` directory into your `skills/` folder. Ensure the Dockerfile remains within the skill directory for self-contained deployment.

## Standard Interface (CLI)
```bash
docker run -t --rm -v $(pwd)/skills/deep-scraper/assets:/usr/src/app/assets clawd-crawlee node assets/main_handler.js [TARGET_URL]
```

## Output Specification (JSON)
The scraping results are printed to stdout as a JSON string:
- `status`: SUCCESS | PARTIAL | ERROR
- `type`: TRANSCRIPT | DESCRIPTION | GENERIC
- `videoId`: (For YouTube) The validated Video ID.
- `data`: The core text content or transcript.

## Core Rules
1.  **ID Validation**: All YouTube tasks MUST verify the Video ID to prevent cache contamination.
2.  **Privacy**: Strictly forbidden from scraping password-protected or non-public personal information.
3.  **Alpha-Focused**: Automatically strips ads and noise, delivering pure data optimized for LLM processing.
