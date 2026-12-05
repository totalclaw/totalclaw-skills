---
name: Landing Page Generator
version: 1.0.0
description: 根据产品名称、标语和描述生成完整、响应式的 HTML 登陆页面。简洁的 CSS，适合移动设备，包含英雄、功能、CTA 和页脚部分。
description_en: "Generate complete, responsive HTML landing pages based on product names, taglines, and descriptions. Clean CSS, mobile-friendly, with hero, features, CTA and footer sections."
description_ar: "أنشئ صفحات مقصودة بتنسيق HTML كاملة وسريعة الاستجابة استنادًا إلى أسماء المنتجات وشعاراتها وأوصافها. CSS نظيف، متوافق مع الجوّال، مع البطل والميزات وأقسام CTA والتذييل."
description_ms: "Jana halaman pendaratan HTML yang lengkap dan responsif berdasarkan nama produk, slogan dan penerangan. CSS ringkas, mesra peranti mudah alih, termasuk bahagian hero, ciri, CTA dan pengaki."
description_vi: "Tạo trang đích HTML đầy đủ, đáp ứng dựa trên tên sản phẩm, khẩu hiệu và mô tả. CSS gọn gàng, thân thiện với thiết bị di động, bao gồm phần chủ đạo, tính năng, CTA và chân trang."

---

# Landing Page Generator 🦞

Generate beautiful, responsive HTML landing pages instantly.

## Usage

```bash
bash generate.sh "Product Name" "Your Tagline" "A longer description of your product."
```

### Arguments

| # | Arg | Description |
|---|-----|-------------|
| 1 | Product Name | The name shown in the hero and title |
| 2 | Tagline | Short catchy phrase for the hero |
| 3 | Description | Longer text used in the features/about section |

### Output

Prints a complete, self-contained HTML file to stdout. Redirect to save:

```bash
bash generate.sh "Acme" "Build faster" "Acme helps you ship." > page.html
```

### Features of Generated Pages

- Responsive design (mobile-first)
- Hero section with CTA button
- Features grid (3 columns)
- Call-to-action banner
- Footer with copyright
- Modern gradient styling, no external dependencies
