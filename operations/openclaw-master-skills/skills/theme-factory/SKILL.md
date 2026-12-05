---
name: theme-factory
description: Toolkit for styling artifacts with a theme. These artifacts can be slides, docs, reportings, HTML landing pages, etc. There are 10 pre-set themes with colors/fonts that you can apply to any artifact that has been creating, or can generate a new theme on-the-fly.
description_zh: "用于为制品设置主题样式的工具包。这些制品可以是幻灯片、文档、报告、HTML 落地页等。提供 10 个预设主题（含颜色/字体），可应用于任何已创建的制品，也可即时生成新主题。"
description_ar: "مجموعة أدوات لتنسيق العناصر بسمة مرئية. يمكن أن تكون هذه العناصر شرائح أو مستندات أو تقارير أو صفحات هبوط HTML وغيرها. هناك 10 سمات معدّة مسبقًا بألوان وخطوط يمكنك تطبيقها على أي عنصر تم إنشاؤه، أو يمكنك توليد سمة جديدة فوريًا."
description_ms: "Kit alat untuk menggayakan artifak dengan tema. Artifak ini boleh berupa slaid, dokumen, laporan, halaman pendaratan HTML, dan sebagainya. Terdapat 10 tema pratetap dengan warna/fon yang boleh anda gunakan pada mana-mana artifak yang telah dicipta, atau boleh menjana tema baharu secara langsung."
description_vi: "Bộ công cụ để tạo kiểu cho các artifact theo chủ đề. Các artifact này có thể là slide, tài liệu, báo cáo, trang đích HTML, v.v. Có 10 chủ đề đặt sẵn với màu sắc/phông chữ mà bạn có thể áp dụng cho bất kỳ artifact nào đã tạo, hoặc tạo chủ đề mới ngay lập tức."
license: Complete terms in LICENSE.txt
---


# Theme Factory Skill

This skill provides a curated collection of professional font and color themes themes, each with carefully selected color palettes and font pairings. Once a theme is chosen, it can be applied to any artifact.

## Purpose

To apply consistent, professional styling to presentation slide decks, use this skill. Each theme includes:
- A cohesive color palette with hex codes
- Complementary font pairings for headers and body text
- A distinct visual identity suitable for different contexts and audiences

## Usage Instructions

To apply styling to a slide deck or other artifact:

1. **Show the theme showcase**: Display the `theme-showcase.pdf` file to allow users to see all available themes visually. Do not make any modifications to it; simply show the file for viewing.
2. **Ask for their choice**: Ask which theme to apply to the deck
3. **Wait for selection**: Get explicit confirmation about the chosen theme
4. **Apply the theme**: Once a theme has been chosen, apply the selected theme's colors and fonts to the deck/artifact

## Themes Available

The following 10 themes are available, each showcased in `theme-showcase.pdf`:

1. **Ocean Depths** - Professional and calming maritime theme
2. **Sunset Boulevard** - Warm and vibrant sunset colors
3. **Forest Canopy** - Natural and grounded earth tones
4. **Modern Minimalist** - Clean and contemporary grayscale
5. **Golden Hour** - Rich and warm autumnal palette
6. **Arctic Frost** - Cool and crisp winter-inspired theme
7. **Desert Rose** - Soft and sophisticated dusty tones
8. **Tech Innovation** - Bold and modern tech aesthetic
9. **Botanical Garden** - Fresh and organic garden colors
10. **Midnight Galaxy** - Dramatic and cosmic deep tones

## Theme Details

Each theme is defined in the `themes/` directory with complete specifications including:
- Cohesive color palette with hex codes
- Complementary font pairings for headers and body text
- Distinct visual identity suitable for different contexts and audiences

## Application Process

After a preferred theme is selected:
1. Read the corresponding theme file from the `themes/` directory
2. Apply the specified colors and fonts consistently throughout the deck
3. Ensure proper contrast and readability
4. Maintain the theme's visual identity across all slides

## Create your Own Theme
To handle cases where none of the existing themes work for an artifact, create a custom theme. Based on provided inputs, generate a new theme similar to the ones above. Give the theme a similar name describing what the font/color combinations represent. Use any basic description provided to choose appropriate colors/fonts. After generating the theme, show it for review and verification. Following that, apply the theme as described above.
