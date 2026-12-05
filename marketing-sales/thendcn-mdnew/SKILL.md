---
name: mdnew
description: 使用 markdown.new 服务从任何 URL 获取干净、经过代理优化的 Markdown。当 web_fetch 或浏览器无法提供干净的内容时，或者当您需要网页的令牌有效版本进行深入分析时使用。
description_en: "Use the markdown.new service to get a clean, proxy-optimized Markdown from any URL. Use when web_fetch or the browser cannot provide clean content, or when you need a token-valid version of a web page for in-depth analysis."
description_ar: "استخدم خدمة markdown.new للحصول على Markdown نظيف ومحسّن للوكيل من أي URL. يُستخدم عندما يتعذر على web_fetch أو المتصفح توفير محتوى نظيف، أو عندما تحتاج إلى إصدار صالح للرمز المميز لصفحة ويب لإجراء تحليل متعمق."
description_ms: "Gunakan perkhidmatan markdown.new untuk mendapatkan Markdown yang bersih dan dioptimumkan untuk ejen daripada mana-mana URL. Gunakan apabila web_fetch atau pelayar tidak dapat menyediakan kandungan bersih, atau apabila anda memerlukan versi halaman web yang cekap token untuk analisis mendalam."
description_vi: "Sử dụng dịch vụ markdown.new để lấy Markdown sạch, được tối ưu cho tác nhân từ bất kỳ URL nào. Dùng khi web_fetch hoặc trình duyệt không thể cung cấp nội dung sạch, hoặc khi bạn cần phiên bản trang web tiết kiệm token để phân tích chuyên sâu."

---

# mdnew

Fetch clean Markdown from any URL using the `markdown.new` three-tier conversion pipeline (Header Negotiation -> Workers AI -> Browser Rendering).

## Usage

Run the script with a target URL:

```bash
python3 scripts/mdnew.py <url>
```

## Why use mdnew?

1. **Token Efficiency**: Reduces content size by up to 80% compared to raw HTML.
2. **Clean Data**: Strips boilerplate, ads, and nav menus, leaving only core content.
3. **JS Execution**: Automatically handles JS-heavy pages via Cloudflare Browser Rendering fallback.
4. **Agent-First**: Includes `x-markdown-tokens` tracking to help manage context windows.
