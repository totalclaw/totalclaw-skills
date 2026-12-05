---
name: canvas-design
description: 通过将原创设计理念表达为精心制作的 PNG 或 PDF 资源来生成视觉艺术和海报。在以下情况下使用：(1) 创作视觉艺术，(2) 设计海报，(3) 将设计理念表达为资产。
description_en: "Generate visual art and posters by expressing original design ideas into carefully crafted PNG or PDF assets. Use when: (1) creating visual art, (2) designing posters, (3) expressing design ideas as assets."
description_ar: "قم بإنشاء أعمال فنية مرئية وملصقات من خلال التعبير عن أفكار التصميم الأصلية في أصول PNG أو PDF مصممة بعناية. يُستخدم عندما: (1) إنشاء أعمال فنية مرئية، (2) تصميم الملصقات، (3) التعبير عن أفكار التصميم كأصول."
description_ms: "Hasilkan seni visual dan poster dengan menyatakan idea reka bentuk asli sebagai aset PNG atau PDF yang direka dengan teliti. Gunakan apabila: (1) mencipta seni visual, (2) mereka bentuk poster, (3) menyatakan idea reka bentuk sebagai aset."
description_vi: "Tạo nghệ thuật thị giác và áp phích bằng cách thể hiện ý tưởng thiết kế nguyên bản thành tài nguyên PNG hoặc PDF được chế tác tỉ mỉ. Sử dụng khi: (1) sáng tác nghệ thuật thị giác, (2) thiết kế áp phích, (3) thể hiện ý tưởng thiết kế thành tài nguyên."

---

# Canvas Design

Generates visual art and posters using design philosophies expressed as assets.

## Design Philosophies & Expression

### 1. Minimalism
- **Concept:** Simplicity, essential elements, negative space.
- **Expression:** Clean lines, limited color palette, ample white space.

### 2. Brutalism
- **Concept:** Raw, unrefined, stark contrast.
- **Expression:** Bold typography, clashing colors, rough textures.

### 3. Skeuomorphism
- **Concept:** Imitating real-world textures.
- **Expression:** Shadows, gradients, realistic textures.

### 4. Neumorphism
- **Concept:** Soft UI, extruded plastic look.
- **Expression:** Subtle shadows.

### 5. Glassmorphism
- **Concept:** Frosted glass effect.
- **Expression:** Blur, transparency, subtle border.

## Asset Generation

### Generating PNGs
```python 
from PIL import Image, ImageDraw, ImageFont
img = Image.new('RGB', (600, 400), color = 'white')
d = ImageDraw.Draw(img)
font = ImageFont.truetype("arial.ttf", 30)
d.text((10,10), "Hello World", fill=(0,0,0), font=font)
d.rectangle([(50, 50), (150, 150)], fill="blue")
img.save("poster.png")
```

### Generating PDFs
```python
from fpdf import FPDF
pdf = FPDF()
pdf.add_page()
pdf.set_font("Arial", size=12)
pdf.cell(200, 10, txt="Generated PDF", ln=True, align="C")
pdf.output("generated.pdf")
```

## Design Process Suggestions

1.  **Define Objective:** What's the purpose of the visual?
2.  **Gather Inspiration:** Look at design trends, competitor visuals.
3.  **Sketch Concepts:** Rough ideas for layout and elements.
4.  **Select Style:** Choose a design philosophy (minimalist, brutalist, etc.).
5.  **Develop Assets:** Generate images, text elements.
6.  **Assemble & Refine:** Combine assets, adjust spacing, colors, typography.
7.  **Export:** Save in required format (PNG, PDF).
