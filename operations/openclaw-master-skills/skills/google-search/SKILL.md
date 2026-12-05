---
name: google-search
description: Search the web using Google Custom Search Engine (PSE). Use this when you need live information, documentation, or to research topics and the built-in web_search is unavailable.
description_zh: "使用 Google 自定义搜索引擎（PSE）进行网络搜索。当你需要实时信息、文档或研究主题，而内置的 web_search 不可用时使用此技能。"
description_ar: "ابحث في الويب باستخدام Google Custom Search Engine (PSE). استخدمها عندما تحتاج إلى معلومات حية أو وثائق أو للبحث في الموضوعات وكان web_search المدمج غير متاح."
description_ms: "Cari di web menggunakan Google Custom Search Engine (PSE). Gunakan apabila anda memerlukan maklumat langsung, dokumentasi, atau untuk menyelidik topik dan web_search terbina dalam tidak tersedia."
description_vi: "Tìm kiếm web bằng Google Custom Search Engine (PSE). Dùng khi bạn cần thông tin trực tiếp, tài liệu hoặc nghiên cứu chủ đề và web_search tích hợp không khả dụng."
---

# Google Search Skill

This skill allows OpenClaw agents to perform web searches via Google's Custom Search API (PSE).

## Setup

1.  **Google Cloud Console:** Create a project and enable the "Custom Search API".
2.  **API Key:** Generate an API Key.
3.  **Search Engine ID (CX):** Create a Programmable Search Engine at [cse.google.com](https://cse.google.com/cse/all), and get your CX ID.
4.  **Environment:** Store your credentials in a `.env` file in your workspace:
    ```
    GOOGLE_API_KEY=your_key_here
    GOOGLE_CSE_ID=your_cx_id_here
    ```

## Workflow
... (rest of file)

## Example Usage

```bash
GOOGLE_API_KEY=xxx GOOGLE_CSE_ID=yyy python3 skills/google-search/scripts/search.py "OpenClaw documentation"
```
