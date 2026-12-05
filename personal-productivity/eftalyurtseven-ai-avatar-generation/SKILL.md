---
name: ai-avatar-generation
description: "使用每个::sense 从照片或文本描述生成 AI 头像。创建专业头像、卡通头像、3D角色、奇幻角色、游戏头像以及各平台一致的角色设计。"
description_en: "Use each ::sense to generate an AI avatar from a photo or text description. Create professional avatars, cartoon avatars, 3D, fantasy, game avatars and consistent designs across platforms."
description_ar: "استخدم كل ::sense لإنشاء صورة رمزية للذكاء الاصطناعي من صورة أو وصف نصي. قم بإنشاء صور رمزية احترافية، وصور رمزية للرسوم المتحركة، وصور ثلاثية الأبعاد، وخيالية، وصور رمزية للألعاب، وتصميمات متسقة عبر الأنظمة الأساسية."
description_ms: "Jana avatar AI daripada foto atau penerangan teks dengan setiap::sense. Cipta potret profesional, avatar kartun, Peranan 3D, Peranan fantasi, avatar permainan dan reka bentuk Peranan yang konsisten merentas platform."
description_vi: "Tạo hình đại diện AI từ ảnh hoặc mô tả văn bản bằng mỗi::sense. Tạo ảnh chân dung chuyên nghiệp, hình đại diện hoạt hình, Vai trò 3D, Vai trò giả tưởng, hình đại diện trò chơi và thiết kế Vai trò nhất quán trên các nền tảng."
metadata:
  author: eachlabs
  version: "1.0"
---

# AI Avatar Generation

Generate stunning AI avatars using each::sense. Transform selfies into professional headshots, create cartoon or 3D avatars, design fantasy characters, and generate consistent avatars for gaming, social media, and professional use.

## Features

- **Professional Avatars**: Transform casual photos into polished headshots
- **Cartoon Avatars**: Convert photos to various cartoon and illustration styles
- **3D Avatars**: Generate 3D character renders from photos or descriptions
- **Fantasy Avatars**: Create wizard, knight, elf, and other fantasy personas
- **Sci-Fi Avatars**: Design futuristic, cyberpunk, and space-themed characters
- **Social Media Profiles**: Platform-optimized avatars for LinkedIn, Instagram, etc.
- **Gaming Avatars**: RPG characters, streamers, and gaming personas
- **Consistent Characters**: Generate the same character across multiple poses and styles

## Quick Start

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a professional avatar from this selfie, make it look like a corporate headshot with studio lighting",
    "mode": "max",
    "image_urls": ["https://example.com/my-selfie.jpg"]
  }'
```

## Avatar Styles & Use Cases

| Style | Best For | Output Quality |
|-------|----------|----------------|
| Professional Headshot | LinkedIn, corporate profiles, resumes | Photorealistic |
| Cartoon/Illustration | Social media, casual platforms, personal branding | Stylized |
| 3D Render | Gaming, metaverse, virtual worlds | 3D Character |
| Fantasy/Themed | Gaming profiles, creative communities, RPG | Artistic |
| Anime/Manga | Discord, streaming, anime communities | Anime style |
| Pixel Art | Gaming, retro platforms, NFTs | Pixel style |

## Use Case Examples

### 1. Professional Avatar from Selfie

Transform a casual selfie into a polished professional headshot suitable for LinkedIn or corporate profiles.

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Transform this selfie into a professional corporate headshot. Clean studio background (soft gray gradient), perfect lighting, slight smile, confident expression. Make it suitable for LinkedIn. Keep my facial features recognizable but enhance to look polished and professional.",
    "mode": "max",
    "image_urls": ["https://example.com/my-selfie.jpg"]
  }'
```

### 2. Cartoon Style Avatar

Convert a photo into a fun cartoon or illustrated avatar.

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Convert this photo into a Pixar-style cartoon avatar. Exaggerated friendly features, big expressive eyes, smooth colorful rendering. Keep the likeness recognizable but make it fun and animated. Bright cheerful background.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 3. 3D Avatar Generation

Create a 3D rendered avatar character from a photo or description.

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Generate a 3D rendered avatar based on this photo. Make it look like a high-quality video game character with clean topology, subsurface skin scattering, realistic hair rendering. Neutral pose, front-facing, clean dark studio background. Suitable for metaverse or gaming profile.",
    "mode": "max",
    "image_urls": ["https://example.com/reference-photo.jpg"]
  }'
```

### 4. Fantasy Themed Avatars (Wizard, Knight)

Create fantasy character avatars for gaming or creative communities.

```bash
# Wizard Avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Transform this photo into a powerful wizard avatar. Add a mystical purple cloak with glowing runes, a long silver beard (if male) or flowing magical hair, ancient staff, and magical energy particles around the hands. Fantasy art style, dramatic lighting with magical glow. Epic RPG character portrait.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Knight Avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Transform this photo into a noble knight avatar. Shining silver armor with gold accents, red cape, battle-worn but heroic appearance. Medieval castle background with dramatic sunset. Keep my facial features but make me look like a legendary warrior. High fantasy art style.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 5. Sci-Fi Themed Avatars

Design futuristic cyberpunk or space-themed character avatars.

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Transform this photo into a cyberpunk avatar. Add neon circuit tattoos, cybernetic eye implant with glowing blue iris, futuristic collar with LED strips, slick dark hair with neon highlights. Dark city background with rain and neon signs. Blade Runner aesthetic, dramatic lighting.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 6. Social Media Profile Avatars

Create platform-optimized avatars for various social networks.

```bash
# Instagram Profile Avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a trendy Instagram profile avatar from this photo. Modern aesthetic, soft warm filter, slight glow effect, friendly approachable expression. 1:1 square format optimized for circular crop. Pastel gradient background. Keep it authentic but polished, influencer-style.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Discord/Gaming Avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a cool Discord avatar from this photo. Anime-inspired style with bold outlines, vibrant colors, confident expression. Add gaming headphones, RGB lighting effects in the background. Square format, works well at small sizes. Energetic gamer aesthetic.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 7. Gaming Avatars

Generate character avatars for gaming profiles and streaming.

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create an epic gaming avatar from this photo. Transform me into an RPG hero character - detailed armor, confident battle-ready pose, dramatic lighting with volumetric rays. Style similar to League of Legends or Valorant character art. High detail, vibrant colors, professional esports team portrait quality.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 8. Multiple Avatar Variations

Generate several different style variations of the same person.

```bash
# Initial request - set up the session
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "I want to create multiple avatar variations from this photo. Start with a professional headshot version.",
    "mode": "max",
    "session_id": "avatar-variations-001",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Second variation - cartoon style
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Now create a cartoon/illustrated version of the same person",
    "session_id": "avatar-variations-001"
  }'

# Third variation - 3D render
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a 3D rendered version, like a video game character",
    "session_id": "avatar-variations-001"
  }'
```

### 9. Consistent Character Across Poses

Generate the same character in multiple poses while maintaining consistency.

```bash
# Define the character
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a character avatar based on this photo. Professional illustration style, clean lines, distinctive features. This will be my consistent character for multiple images. Front-facing portrait first.",
    "mode": "max",
    "session_id": "consistent-character-001",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Same character, different pose
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Generate the same character in a 3/4 side view, looking confident with arms crossed. Maintain exact same style, colors, and features.",
    "session_id": "consistent-character-001"
  }'

# Same character, action pose
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Now show the same character waving hello, friendly expression. Keep all features consistent with previous images.",
    "session_id": "consistent-character-001"
  }'
```

### 10. Avatar with Custom Backgrounds

Create avatars with specific themed backgrounds.

```bash
# Beach/Travel themed
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create an avatar from this photo with a beautiful tropical beach background. Sunset golden hour lighting, palm trees, ocean waves. Make it look like a premium travel profile picture. Professional color grading, dreamy atmosphere.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Studio with colored backdrop
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a professional avatar from this photo with a vibrant gradient background (purple to blue). Studio lighting setup, clean and modern. Perfect for a creative professional or designer profile.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Nature/Outdoor backdrop
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Generate an avatar with a mountain landscape background. Person in focus with bokeh effect on the scenic mountains behind. Adventure/outdoor enthusiast vibe. Natural lighting, authentic feel.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

## Best Practices

### Photo Input Tips
- **Clear face visibility**: Ensure face is well-lit and clearly visible
- **Front-facing preferred**: Best results with front or slight angle photos
- **Good resolution**: Higher resolution input = better output quality
- **Neutral background**: Simpler backgrounds help isolate the subject

### Prompt Tips for Avatars
1. **Specify style clearly**: Cartoon, 3D, realistic, anime, etc.
2. **Describe desired features**: Lighting, expression, pose
3. **Mention the platform**: LinkedIn, Instagram, gaming - affects optimization
4. **Include background preferences**: Studio, gradient, themed, etc.
5. **Request consistency**: For multiple avatars, use session_id and reference previous outputs

### Style Consistency
For creating multiple avatars of the same person:
- Use `session_id` to maintain context across requests
- Reference previous generations when requesting new poses
- Be specific about which features to keep consistent

## Mode Selection

Ask your users before generating:

**"Do you want fast & cheap, or high quality?"**

| Mode | Best For | Speed | Quality |
|------|----------|-------|---------|
| `max` | Final avatars, professional headshots, detailed fantasy characters | Slower | Highest |
| `eco` | Quick previews, style exploration, bulk variations | Faster | Good |

## Multi-Turn Avatar Refinement

Use `session_id` to iterate and refine your avatar:

```bash
# Initial avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a professional avatar from this photo",
    "session_id": "my-avatar-project",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Refine based on feedback
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Make the lighting warmer and add a slight smile",
    "session_id": "my-avatar-project"
  }'

# Try a different style
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Can you make a cartoon version of this same avatar?",
    "session_id": "my-avatar-project"
  }'
```

## Error Handling

| Error | Cause | Solution |
|-------|-------|----------|
| `Failed to create prediction: HTTP 422` | Insufficient balance | Top up at eachlabs.ai |
| Content policy violation | Prohibited content | Ensure photo and prompt comply with content policies |
| Timeout | Complex generation | Set client timeout to minimum 10 minutes |
| Poor likeness | Low quality input | Use higher resolution, well-lit photo with clear face |

## Related Skills

- `each-sense` - Core API documentation
- `product-photo-generation` - E-commerce product shots
- `meta-ad-creative-generation` - Social media ad creatives

---

## 中文说明

# AI 头像生成

使用 each::sense 生成令人惊艳的 AI 头像。将自拍转为专业证件照、创建卡通或 3D 头像、设计奇幻角色，并为游戏、社交媒体和专业用途生成一致的头像。

## 功能特性

- **专业头像**：将随手拍的照片转为精致的证件照
- **卡通头像**：将照片转换为各种卡通和插画风格
- **3D 头像**：从照片或描述生成 3D 角色渲染
- **奇幻头像**：创建巫师、骑士、精灵及其他奇幻人设
- **科幻头像**：设计未来感、赛博朋克和太空主题角色
- **社交媒体头像**：针对 LinkedIn、Instagram 等平台优化的头像
- **游戏头像**：RPG 角色、主播和游戏人设
- **一致角色**：在多种姿势和风格下生成同一角色

## 快速开始

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a professional avatar from this selfie, make it look like a corporate headshot with studio lighting",
    "mode": "max",
    "image_urls": ["https://example.com/my-selfie.jpg"]
  }'
```

## 头像风格与用例

| 风格 | 最适合 | 输出质量 |
|-------|----------|----------------|
| 专业证件照 | LinkedIn、企业资料、简历 | 照片级真实 |
| 卡通/插画 | 社交媒体、休闲平台、个人品牌 | 风格化 |
| 3D 渲染 | 游戏、元宇宙、虚拟世界 | 3D 角色 |
| 奇幻/主题 | 游戏资料、创意社区、RPG | 艺术化 |
| 动漫/漫画 | Discord、直播、动漫社区 | 动漫风格 |
| 像素艺术 | 游戏、复古平台、NFT | 像素风格 |

## 用例示例

### 1. 从自拍生成专业头像

将随手拍的自拍转为适合 LinkedIn 或企业资料的精致专业证件照。

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Transform this selfie into a professional corporate headshot. Clean studio background (soft gray gradient), perfect lighting, slight smile, confident expression. Make it suitable for LinkedIn. Keep my facial features recognizable but enhance to look polished and professional.",
    "mode": "max",
    "image_urls": ["https://example.com/my-selfie.jpg"]
  }'
```

### 2. 卡通风格头像

将照片转换为有趣的卡通或插画头像。

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Convert this photo into a Pixar-style cartoon avatar. Exaggerated friendly features, big expressive eyes, smooth colorful rendering. Keep the likeness recognizable but make it fun and animated. Bright cheerful background.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 3. 3D 头像生成

从照片或描述创建 3D 渲染头像角色。

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Generate a 3D rendered avatar based on this photo. Make it look like a high-quality video game character with clean topology, subsurface skin scattering, realistic hair rendering. Neutral pose, front-facing, clean dark studio background. Suitable for metaverse or gaming profile.",
    "mode": "max",
    "image_urls": ["https://example.com/reference-photo.jpg"]
  }'
```

### 4. 奇幻主题头像（巫师、骑士）

为游戏或创意社区创建奇幻角色头像。

```bash
# Wizard Avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Transform this photo into a powerful wizard avatar. Add a mystical purple cloak with glowing runes, a long silver beard (if male) or flowing magical hair, ancient staff, and magical energy particles around the hands. Fantasy art style, dramatic lighting with magical glow. Epic RPG character portrait.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Knight Avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Transform this photo into a noble knight avatar. Shining silver armor with gold accents, red cape, battle-worn but heroic appearance. Medieval castle background with dramatic sunset. Keep my facial features but make me look like a legendary warrior. High fantasy art style.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 5. 科幻主题头像

设计未来感的赛博朋克或太空主题角色头像。

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Transform this photo into a cyberpunk avatar. Add neon circuit tattoos, cybernetic eye implant with glowing blue iris, futuristic collar with LED strips, slick dark hair with neon highlights. Dark city background with rain and neon signs. Blade Runner aesthetic, dramatic lighting.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 6. 社交媒体头像

为各种社交网络创建针对平台优化的头像。

```bash
# Instagram Profile Avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a trendy Instagram profile avatar from this photo. Modern aesthetic, soft warm filter, slight glow effect, friendly approachable expression. 1:1 square format optimized for circular crop. Pastel gradient background. Keep it authentic but polished, influencer-style.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Discord/Gaming Avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a cool Discord avatar from this photo. Anime-inspired style with bold outlines, vibrant colors, confident expression. Add gaming headphones, RGB lighting effects in the background. Square format, works well at small sizes. Energetic gamer aesthetic.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 7. 游戏头像

为游戏资料和直播生成角色头像。

```bash
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create an epic gaming avatar from this photo. Transform me into an RPG hero character - detailed armor, confident battle-ready pose, dramatic lighting with volumetric rays. Style similar to League of Legends or Valorant character art. High detail, vibrant colors, professional esports team portrait quality.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

### 8. 多种头像变体

生成同一人物的多种不同风格变体。

```bash
# Initial request - set up the session
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "I want to create multiple avatar variations from this photo. Start with a professional headshot version.",
    "mode": "max",
    "session_id": "avatar-variations-001",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Second variation - cartoon style
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Now create a cartoon/illustrated version of the same person",
    "session_id": "avatar-variations-001"
  }'

# Third variation - 3D render
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a 3D rendered version, like a video game character",
    "session_id": "avatar-variations-001"
  }'
```

### 9. 跨姿势的一致角色

在保持一致性的同时，以多种姿势生成同一角色。

```bash
# Define the character
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a character avatar based on this photo. Professional illustration style, clean lines, distinctive features. This will be my consistent character for multiple images. Front-facing portrait first.",
    "mode": "max",
    "session_id": "consistent-character-001",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Same character, different pose
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Generate the same character in a 3/4 side view, looking confident with arms crossed. Maintain exact same style, colors, and features.",
    "session_id": "consistent-character-001"
  }'

# Same character, action pose
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Now show the same character waving hello, friendly expression. Keep all features consistent with previous images.",
    "session_id": "consistent-character-001"
  }'
```

### 10. 带自定义背景的头像

创建带有特定主题背景的头像。

```bash
# Beach/Travel themed
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create an avatar from this photo with a beautiful tropical beach background. Sunset golden hour lighting, palm trees, ocean waves. Make it look like a premium travel profile picture. Professional color grading, dreamy atmosphere.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Studio with colored backdrop
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a professional avatar from this photo with a vibrant gradient background (purple to blue). Studio lighting setup, clean and modern. Perfect for a creative professional or designer profile.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Nature/Outdoor backdrop
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Generate an avatar with a mountain landscape background. Person in focus with bokeh effect on the scenic mountains behind. Adventure/outdoor enthusiast vibe. Natural lighting, authentic feel.",
    "mode": "max",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'
```

## 最佳实践

### 照片输入提示
- **清晰的面部可见度**：确保面部光照良好且清晰可见
- **优先正面**：正面或略带角度的照片效果最佳
- **良好分辨率**：输入分辨率越高，输出质量越好
- **中性背景**：更简洁的背景有助于将主体分离出来

### 头像提示词技巧
1. **清楚指定风格**：卡通、3D、写实、动漫等
2. **描述期望特征**：光照、表情、姿势
3. **注明平台**：LinkedIn、Instagram、游戏 —— 会影响优化方向
4. **包含背景偏好**：影棚、渐变、主题等
5. **要求一致性**：对于多个头像，使用 session_id 并引用此前的输出

### 风格一致性
为同一人物创建多个头像时：
- 使用 `session_id` 在多次请求间维持上下文
- 在请求新姿势时引用此前的生成结果
- 明确指出要保持一致的特征

## 模式选择

在生成前询问用户：

**"你想要快速且便宜，还是高质量？"**

| 模式 | 最适合 | 速度 | 质量 |
|------|----------|-------|---------|
| `max` | 最终头像、专业证件照、精细奇幻角色 | 较慢 | 最高 |
| `eco` | 快速预览、风格探索、批量变体 | 较快 | 良好 |

## 多轮头像优化

使用 `session_id` 来迭代和优化你的头像：

```bash
# Initial avatar
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Create a professional avatar from this photo",
    "session_id": "my-avatar-project",
    "image_urls": ["https://example.com/my-photo.jpg"]
  }'

# Refine based on feedback
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Make the lighting warmer and add a slight smile",
    "session_id": "my-avatar-project"
  }'

# Try a different style
curl -X POST https://sense.eachlabs.run/chat \
  -H "Content-Type: application/json" \
  -H "X-API-Key: $EACHLABS_API_KEY" \
  -H "Accept: text/event-stream" \
  -d '{
    "message": "Can you make a cartoon version of this same avatar?",
    "session_id": "my-avatar-project"
  }'
```

## 错误处理

| 错误 | 原因 | 解决方案 |
|-------|-------|----------|
| `Failed to create prediction: HTTP 422` | 余额不足 | 在 eachlabs.ai 充值 |
| Content policy violation | 违禁内容 | 确保照片和提示词符合内容政策 |
| Timeout | 生成复杂 | 将客户端超时设为至少 10 分钟 |
| Poor likeness | 输入质量低 | 使用更高分辨率、光照良好且面部清晰的照片 |

## 相关技能

- `each-sense` - 核心 API 文档
- `product-photo-generation` - 电商产品图
- `meta-ad-creative-generation` - 社交媒体广告创意
