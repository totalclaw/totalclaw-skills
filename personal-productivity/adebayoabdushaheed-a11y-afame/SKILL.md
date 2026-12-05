---
name: creative-illustration
description: |
  通过 OpenAI Images API 生成多样化的创意插图。创建书籍插图、编辑艺术、儿童书籍艺术、概念插图和艺术场景。当用户需要故事、文章、演示文稿或艺术项目的创意视觉内容时使用（例如，“插图童话场景”、“创建有关技术的编辑艺术”、“设计儿童书籍插图”、“为故事生成概念艺术”）。
description_en: >-
  Generate diverse creative illustrations via OpenAI Images API. Create book illustrations, editorial art, children's book art, concept illustrations, and artistic scenes. Use when users need creative visuals for stories, articles, presentations, or art projects (e.g., "illustrate a fairy tale scene", "create editorial art about technology", "design a children's book illustration", "generate concept art for a story").
description_ar: >-
  توليد رسوم توضيحية إبداعية متنوعة عبر OpenAI Images API. إنشاء رسوم توضيحية للكتب، وفن تحريري، وفن كتب الأطفال، ورسوم مفاهيمية، ومشاهد فنية. يُستخدم عندما يحتاج المستخدم إلى محتوى بصري إبداعي لقصص أو مقالات أو عروض تقديمية أو مشاريع فنية (مثل "ارسم مشهدًا من حكاية خيالية"، "أنشئ فنًا تحريريًا عن التكنولوجيا"، "صمم رسومًا توضيحية لكتاب أطفال"، "ولّد فنًا مفاهيميًا لقصة").
description_ms: >-
  Hasilkan ilustrasi kreatif yang pelbagai melalui OpenAI Images API. Cipta ilustrasi buku, seni editorial, seni buku kanak-kanak, ilustrasi konsep dan pemandangan seni. Gunakan apabila pengguna memerlukan kandungan visual kreatif untuk cerita, artikel, pembentangan atau projek seni (contohnya, "ilustrasi pemandangan dongeng", "cipta seni editorial tentang teknologi", "reka ilustrasi buku kanak-kanak", "hasilkan seni konsep untuk cerita").
description_vi: >-
  Tạo hình minh họa sáng tạo đa dạng bằng OpenAI Images API. Tạo minh họa sách, nghệ thuật biên tập, nghệ thuật sách thiếu nhi, minh họa ý tưởng và cảnh nghệ thuật. Dùng khi người dùng cần nội dung hình ảnh sáng tạo cho câu chuyện, bài viết, bài thuyết trình hoặc dự án nghệ thuật (ví dụ: "minh họa cảnh cổ tích", "tạo nghệ thuật biên tập về công nghệ", "thiết kế minh họa sách thiếu nhi", "tạo nghệ thuật ý tưởng cho câu chuyện").

---

# Creative Illustration Factory

Generate professional illustrations for books, editorial content, children's stories, and creative projects.

## Setup

- Needs env: `OPENAI_API_KEY`

## Quick Start

Generate a simple illustration:

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "a cozy cottage in an enchanted forest"
```

Generate with specific style:

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "a robot learning to paint" \
  --style "watercolor" \
  --mood "whimsical"
```

Generate a story sequence:

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "Alice discovers a tiny door" \
  --subject "Alice shrinks down" \
  --subject "Alice enters Wonderland" \
  --style "whimsical illustration" \
  --mood "magical"
```

## Illustration Types

### Book Illustrations
- `chapter-opener` - Full-page chapter opening scene
- `character-intro` - Character introduction portrait
- `landscape-scene` - Wide landscape establishing shot
- `action-moment` - Dynamic action or pivotal moment
- `emotional-scene` - Emotional or dramatic scene
- `cover-art` - Book cover illustration style

### Editorial / Magazine Art
- `conceptual-art` - Abstract conceptual illustration
- `info-graphic` - Informational illustration style
- `portrait-editorial` - Editorial portrait
- `spot-illustration` - Small spot illustration
- `full-page-spread` - Magazine full-page spread

### Children's Book Art
- `picture-book` - Classic picture book illustration
- `whimsical` - Playful and imaginative style
- `educational` - Educational book illustration
- `bedtime-story` - Soft, calming bedtime story art
- `adventure-map` - Adventure map or treasure map

### Concept Art
- `environment-concept` - Environmental concept art
- `character-concept` - Character design concept
- `prop-concept` - Object or prop design
- `storyboard` - Storyboard panel style
- `mood-board` - Mood board aesthetic

## Styles

### Traditional Media
- `watercolor` - Watercolor painting with soft edges
- `oil-painting` - Rich oil painting texture
- `charcoal-sketch` - Charcoal drawing style
- `ink-wash` - Ink wash / sumi-e style
- `pastel` - Soft pastel drawing
- `colored-pencil` - Colored pencil illustration
- `gouache` - Gouache opaque watercolor
- `acrylic` - Acrylic painting style
- `lino-cut` - Linocut printmaking style
- `woodcut` - Woodcut print aesthetic

### Digital Styles
- `digital-painting` - Digital painting
- `vector-illustration` - Clean vector art
- `flat-design` - Flat design aesthetic
- `isometric` - Isometric perspective
- `pixel-art` - Retro pixel art
- `concept-art` - Game/film concept art style
- `cel-shaded` - Cel shaded animation style
- `low-poly` - Low poly 3D aesthetic

### Book & Print Styles
- `picture-book` - Classic picture book
- `storybook-illustration` - Vintage storybook art
- `editorial-illustration` - Magazine editorial
- `newspaper-engraving` - Newspaper engraving style
- `poster-art` - Vintage poster design
- `woodblock-print` - Japanese woodblock print
- `screen-print` - Screen print aesthetic

## Mood

- `whimsical` - Playful and imaginative
- `magical` - Magical and enchanting
- `mysterious` - Mysterious and intriguing
- `peaceful` - Calm and serene
- `dramatic` - Dramatic and intense
- `nostalgic` - Warm and nostalgic
- `gloomy` - Dark and atmospheric
- `vibrant` - Bright and energetic
- `romantic` - Soft and romantic
- `quirky` - Quirky and eccentric

## Parameters

- `--subject` - Illustration subject/description (repeatable for batch)
- `--type` - Illustration type (default: illustration)
- `--style` - Artistic style (default: watercolor)
- `--mood` - Mood/atmosphere (default: peaceful)
- `--palette` - Color palette suggestion
- `--composition` - Composition guidance (e.g., "wide shot", "close-up")
- `--count` - Number of variants per subject (default: 1)
- `--out-dir` - Output directory (default: ~/Projects/tmp/creative-illustration-*)
- `--size` - Image size: 1024x1024, 1792x1024, 1024x1792 (default: 1024x1024)
- `--quality` - high/standard (default: high)
- `--model` - OpenAI image model (default: gpt-image-1.5)
- `--api-key` - OpenAI API key (or use OPENAI_API_KEY env)

## Advanced Examples

Children's book page:

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "a curious rabbit with a pocket watch" \
  --type "picture-book" \
  --style "watercolor" \
  --mood "whimsical" \
  --palette "pastel"
```

Editorial concept art:

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "AI and humanity working together" \
  --type "conceptual-art" \
  --style "vector-illustration" \
  --mood "optimistic" \
  --composition "symbolic"
```

Story sequence:

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "Hero finds an ancient map" \
  --subject "Hero deciphers mysterious symbols" \
  --subject "Hero discovers a hidden passage" \
  --subject "Hero enters the forgotten temple" \
  --style "storybook-illustration" \
  --mood "mysterious" \
  --palette "earth tones"
```

Full custom prompt:

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --prompt "A magical treehouse library nestled among ancient redwoods, spiral staircase winding up the trunk, lanterns hanging from branches, books floating in mid-air, warm golden light streaming through leaves, detailed watercolor illustration style, whimsical and enchanting"
```

## Color Palettes

- `pastel` - Soft pastel colors
- `earth tones` - Natural browns, greens, golds
- `vibrant` - Bright saturated colors
- `muted` - Desaturated, subtle colors
- `monochrome` - Single color variations
- `jewel tones` - Rich ruby, emerald, sapphire
- `autumn` - Orange, red, yellow, brown
- `winter` - Blue, white, silver, purple
- `tropical` - Bright greens, teals, pinks
- `vintage` - Warm sepia, faded tones

## Composition

- `wide shot` - Wide establishing scene
- `close-up` - Intimate close-up
- `panoramic` - Panoramic landscape
- `rule-of-thirds` - Balanced rule of thirds
- `centered` - Centered subject
- `diagonal` - Dynamic diagonal composition
- `triangular` - Triangular composition
- `circular` - Circular / spiral composition
- `symmetrical` - Perfectly symmetrical
- `asymmetrical` - Asymmetrical balance

## Output

- `*.png` - Illustration images
- `prompts.json` - All prompts used
- `index.html` - Illustration gallery

## Project Templates

### Children's Book (4-6 images)

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "Girl finds a magical seed" \
  --subject "Seed grows into a glowing plant" \
  --subject "Plant reveals a tiny fairy" \
  --subject "Fairy shows girl a secret garden" \
  --subject "Girl shares garden with friends" \
  --type "picture-book" \
  --style "watercolor" \
  --mood "whimsical"
```

### Magazine Editorial (1-2 images)

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "The future of sustainable cities" \
  --type "conceptual-art" \
  --style "vector-illustration" \
  --mood "optimistic" \
  --count 2
```

### Fantasy Story Chapter Opener (1 image)

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "The dragon's treasure hoard under ancient runes" \
  --type "chapter-opener" \
  --style "oil-painting" \
  --mood "dramatic" \
  --palette "jewel tones"
```

---

## 中文说明

# 创意插图工厂

为书籍、编辑内容、儿童故事和创意项目生成专业插图。

## 设置

- 需要环境变量：`OPENAI_API_KEY`

## 快速开始

生成一张简单的插图：

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "a cozy cottage in an enchanted forest"
```

按指定风格生成：

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "a robot learning to paint" \
  --style "watercolor" \
  --mood "whimsical"
```

生成一个故事序列：

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "Alice discovers a tiny door" \
  --subject "Alice shrinks down" \
  --subject "Alice enters Wonderland" \
  --style "whimsical illustration" \
  --mood "magical"
```

## 插图类型

### 书籍插图
- `chapter-opener` - 整页章节开篇场景
- `character-intro` - 角色介绍肖像
- `landscape-scene` - 宽幅风景定场镜头
- `action-moment` - 动态动作或关键时刻
- `emotional-scene` - 情感或戏剧性场景
- `cover-art` - 书籍封面插图风格

### 编辑 / 杂志艺术
- `conceptual-art` - 抽象概念插图
- `info-graphic` - 信息图风格插图
- `portrait-editorial` - 编辑肖像
- `spot-illustration` - 小幅点缀插图
- `full-page-spread` - 杂志整页跨页

### 儿童书籍艺术
- `picture-book` - 经典绘本插图
- `whimsical` - 俏皮且富有想象力的风格
- `educational` - 教育书籍插图
- `bedtime-story` - 柔和、舒缓的睡前故事艺术
- `adventure-map` - 冒险地图或藏宝图

### 概念艺术
- `environment-concept` - 环境概念艺术
- `character-concept` - 角色设计概念
- `prop-concept` - 物件或道具设计
- `storyboard` - 分镜面板风格
- `mood-board` - 情绪板美学

## 风格

### 传统媒材
- `watercolor` - 边缘柔和的水彩画
- `oil-painting` - 浓郁的油画质感
- `charcoal-sketch` - 炭笔素描风格
- `ink-wash` - 水墨 / 水墨画风格
- `pastel` - 柔和的粉彩画
- `colored-pencil` - 彩色铅笔插图
- `gouache` - 不透明水彩（水粉）
- `acrylic` - 丙烯画风格
- `lino-cut` - 油毡版画风格
- `woodcut` - 木刻版画美学

### 数字风格
- `digital-painting` - 数字绘画
- `vector-illustration` - 干净的矢量艺术
- `flat-design` - 扁平设计美学
- `isometric` - 等距视角
- `pixel-art` - 复古像素艺术
- `concept-art` - 游戏/电影概念艺术风格
- `cel-shaded` - 赛璐珞着色动画风格
- `low-poly` - 低多边形 3D 美学

### 书籍与印刷风格
- `picture-book` - 经典绘本
- `storybook-illustration` - 复古故事书艺术
- `editorial-illustration` - 杂志编辑插图
- `newspaper-engraving` - 报纸雕版风格
- `poster-art` - 复古海报设计
- `woodblock-print` - 日本木版画
- `screen-print` - 丝网印刷美学

## 氛围

- `whimsical` - 俏皮且富有想象力
- `magical` - 魔幻而迷人
- `mysterious` - 神秘而引人入胜
- `peaceful` - 平静而安详
- `dramatic` - 戏剧性而强烈
- `nostalgic` - 温暖而怀旧
- `gloomy` - 阴暗而富有氛围感
- `vibrant` - 明亮而充满活力
- `romantic` - 柔和而浪漫
- `quirky` - 古怪而别致

## 参数

- `--subject` - 插图主题/描述（可重复使用以批量生成）
- `--type` - 插图类型（默认：illustration）
- `--style` - 艺术风格（默认：watercolor）
- `--mood` - 氛围/气氛（默认：peaceful）
- `--palette` - 配色方案建议
- `--composition` - 构图指引（例如 "wide shot"、"close-up"）
- `--count` - 每个主题的变体数量（默认：1）
- `--out-dir` - 输出目录（默认：~/Projects/tmp/creative-illustration-*）
- `--size` - 图像尺寸：1024x1024、1792x1024、1024x1792（默认：1024x1024）
- `--quality` - high/standard（默认：high）
- `--model` - OpenAI 图像模型（默认：gpt-image-1.5）
- `--api-key` - OpenAI API 密钥（或使用 OPENAI_API_KEY 环境变量）

## 进阶示例

儿童书籍页面：

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "a curious rabbit with a pocket watch" \
  --type "picture-book" \
  --style "watercolor" \
  --mood "whimsical" \
  --palette "pastel"
```

编辑概念艺术：

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "AI and humanity working together" \
  --type "conceptual-art" \
  --style "vector-illustration" \
  --mood "optimistic" \
  --composition "symbolic"
```

故事序列：

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "Hero finds an ancient map" \
  --subject "Hero deciphers mysterious symbols" \
  --subject "Hero discovers a hidden passage" \
  --subject "Hero enters the forgotten temple" \
  --style "storybook-illustration" \
  --mood "mysterious" \
  --palette "earth tones"
```

完整自定义提示词：

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --prompt "A magical treehouse library nestled among ancient redwoods, spiral staircase winding up the trunk, lanterns hanging from branches, books floating in mid-air, warm golden light streaming through leaves, detailed watercolor illustration style, whimsical and enchanting"
```

## 配色方案

- `pastel` - 柔和的粉彩色
- `earth tones` - 自然的棕色、绿色、金色
- `vibrant` - 明亮饱和的色彩
- `muted` - 低饱和、柔和的色彩
- `monochrome` - 单色变化
- `jewel tones` - 浓郁的红宝石、祖母绿、蓝宝石色
- `autumn` - 橙、红、黄、棕
- `winter` - 蓝、白、银、紫
- `tropical` - 明亮的绿色、青色、粉色
- `vintage` - 温暖的棕褐色、褪色色调

## 构图

- `wide shot` - 宽幅定场场景
- `close-up` - 亲密的特写
- `panoramic` - 全景风景
- `rule-of-thirds` - 均衡的三分法
- `centered` - 居中主体
- `diagonal` - 动态对角线构图
- `triangular` - 三角形构图
- `circular` - 圆形 / 螺旋构图
- `symmetrical` - 完美对称
- `asymmetrical` - 非对称平衡

## 输出

- `*.png` - 插图图像
- `prompts.json` - 所用的全部提示词
- `index.html` - 插图画廊

## 项目模板

### 儿童书籍（4-6 张图像）

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "Girl finds a magical seed" \
  --subject "Seed grows into a glowing plant" \
  --subject "Plant reveals a tiny fairy" \
  --subject "Fairy shows girl a secret garden" \
  --subject "Girl shares garden with friends" \
  --type "picture-book" \
  --style "watercolor" \
  --mood "whimsical"
```

### 杂志编辑（1-2 张图像）

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "The future of sustainable cities" \
  --type "conceptual-art" \
  --style "vector-illustration" \
  --mood "optimistic" \
  --count 2
```

### 奇幻故事章节开篇（1 张图像）

```bash
python3 ~/Projects/agent-scripts/skills/creative-illustration/scripts/illustrate.py \
  --subject "The dragon's treasure hoard under ancient runes" \
  --type "chapter-opener" \
  --style "oil-painting" \
  --mood "dramatic" \
  --palette "jewel tones"
```
