# Topview AI Skill

An AI agent skill that lets you generate professional videos, images, talking avatars, and audio by simply describing what you want in natural language — no manual operations, no learning curve.

This skill follows the [Agent Skills specification](https://agentskills.io/specification) and works with any compatible AI coding assistant (Cursor, Claude Code, etc.).

## What Can You Do With This?

Install the skill, then just tell the AI what you need. Here are some examples:

### One-Sentence Creation

| You say... | You get... |
|------------|------------|
| "Generate 5 product photos in different styles" | 5 AI-generated images, batch-produced in parallel |
| "Make a 10-second video of a cat walking on the beach at sunset" | An AI-generated video clip |
| "Use this photo to create a video of me introducing our new product" | A talking-head avatar video with lip-sync |
| "Put this water bottle on a fashion model" | A composite image of a model holding your product |
| "Read this paragraph in a warm female voice" | A text-to-speech audio file |
| "Clone my voice from this audio sample" | A custom voice ready to use for any future narration |
| "Remove the background from this product photo" | A clean cutout PNG |
| "Change the background of this photo to a tropical beach" | An AI-edited image |
| "Create a new video that mimics the style of this reference clip" | A style-transferred video |

### Combined Workflows

The real power is chaining these capabilities together. Describe a goal and the AI orchestrates the entire pipeline for you:

**E-commerce product launch kit** — "I have a product photo, help me create a full set of marketing materials." The AI will remove the background, generate product-on-model showcase images in multiple poses, create a talking-head avatar video announcing the product, and batch-generate social media banners in different aspect ratios. One conversation, a complete marketing asset library.

**Educational video series** — "Turn this article about climate change into a video series." The AI writes scripts for each segment, generates illustrations for key concepts, creates avatar presenter videos, and produces narration with a chosen voice. Multiple videos from a single article.

**Multilingual content** — "Take this product demo script and create versions in English, Japanese, and Spanish." The AI generates text-to-speech in each language with appropriate voices, then creates avatar videos with the same portrait but different audio tracks. Instant multi-language content from one script.

**Storyboard-to-video** — "I want a 30-second animated ad with these 4 scenes." The AI generates an image for each scene, animates each into a video clip, and delivers a set of sequential clips ready for editing. From text descriptions to motion in one session.

**Brand-consistent content batch** — "Generate 10 social media posts for this week, all in our brand style." The AI creates a reference image establishing the visual style, then batch-produces variations for different topics using the same style. Consistent branding across a whole content calendar.

**Digital spokesperson** — "I want to be the face of my channel without filming every episode." Upload one portrait and clone your voice, then just provide scripts for each episode. The AI generates avatar videos in your likeness and voice, with AI-generated illustrations as B-roll.

**Product demo with narration** — "Walk through the features of this app using these screenshots." The AI generates narration from your feature descriptions, animates each screenshot into video clips, and creates avatar intro/outro segments. A polished demo from static screenshots.

### How It Works

1. **Install** — `npx skills add topviewai/skill`
2. **Log in** — run `python scripts/auth.py login` (one-time setup)
3. **Create** — tell the AI what you want in plain language. It picks the right tools, models, and parameters automatically.

**Your imagination is the only limit** — the examples above are just starting points. You can freely combine image generation, video creation, avatar, voice cloning, background removal, and more into any workflow you can think of. Describe your creative vision in your own words, and the AI will figure out how to make it happen.

## Installation

```bash
npx skills add topviewai/skill
```

## Available Modules

Under the hood, the skill uses these modules. You don't need to call them directly — just describe what you want and the AI agent picks the right tool.

| Module | Script | Description |
|--------|--------|-------------|
| [Avatar4](references/avatar4.md) | `scripts/avatar4.py` | Talking avatar videos from a photo |
| [Video Gen](references/video_gen.md) | `scripts/video_gen.py` | Image-to-video, text-to-video, omni reference video generation |
| [AI Image](references/ai_image.md) | `scripts/ai_image.py` | Text-to-image and AI image editing (10+ models) |
| [Remove BG](references/remove_bg.md) | `scripts/remove_bg.py` | Remove image background |
| [Product Avatar](references/product_avatar.md) | `scripts/product_avatar.py` | Model showcase product image with avatar templates |
| [Text2Voice](references/text2voice.md) | `scripts/text2voice.py` | Text-to-speech audio generation |
| [Voice](references/voice.md) | `scripts/voice.py` | Voice list/search, voice cloning, delete custom voices |
| [Board](references/board.md) | `scripts/board.py` | Board management — organize and view results on web |
| [User](references/user.md) | `scripts/user.py` | Credit balance and usage history |

## Configuration

Requires Python 3.8+ and a Topview AI account. Authenticate via the device flow:

```bash
pip install -r scripts/requirements.txt
python scripts/auth.py login
```

This sets `TOPVIEW_UID` and `TOPVIEW_API_KEY` automatically. You can also set them manually:

```bash
export TOPVIEW_UID="your-uid"
export TOPVIEW_API_KEY="your-api-key"
```

## License

See [LICENSE.txt](LICENSE.txt).

---

## 中文说明

# Topview AI Skill

一个 AI 代理技能，让您只需用自然语言描述想要的内容，即可生成专业的视频、图像、数字人口播和音频——无需手动操作，没有学习曲线。

本技能遵循 [Agent Skills 规范](https://agentskills.io/specification)，可与任何兼容的 AI 编程助手（Cursor、Claude Code 等）配合使用。

## 你能用它做什么？

安装技能后，只需告诉 AI 你的需求即可。以下是一些示例：

### 一句话创作

| 你说…… | 你得到…… |
|------------|------------|
| "生成 5 张不同风格的产品照片" | 5 张 AI 生成的图像，并行批量产出 |
| "制作一段 10 秒的视频：一只猫在日落时分的海滩上行走" | 一段 AI 生成的视频片段 |
| "用这张照片制作一段我介绍新产品的视频" | 一段带唇形同步的数字人口播视频 |
| "把这个水瓶放到时尚模特身上" | 一张模特手持你产品的合成图像 |
| "用温暖的女声朗读这段文字" | 一个文本转语音的音频文件 |
| "从这段音频样本克隆我的声音" | 一个可用于今后任何旁白的自定义声音 |
| "去除这张产品照片的背景" | 一张干净的抠图 PNG |
| "把这张照片的背景换成热带海滩" | 一张经过 AI 编辑的图像 |
| "创建一段模仿这个参考片段风格的新视频" | 一段风格迁移后的视频 |

### 组合工作流

真正的强大之处在于把这些能力串联起来。描述一个目标，AI 会为你编排整个流水线：

**电商产品上新套件** — "我有一张产品照片，帮我制作一整套营销素材。" AI 会去除背景、生成多种姿势的模特上身展示图、制作一段宣布产品的数字人口播视频，并批量生成不同宽高比的社交媒体横幅。一次对话，一整套营销素材库。

**教育视频系列** — "把这篇关于气候变化的文章变成一个视频系列。" AI 会为每个片段编写脚本、为关键概念生成插图、制作数字人主讲视频，并用选定的声音生成旁白。从一篇文章生成多段视频。

**多语言内容** — "拿这份产品演示脚本，制作英语、日语和西班牙语版本。" AI 会用合适的声音为每种语言生成文本转语音，然后用相同的肖像但不同的音轨制作数字人视频。从一份脚本即时生成多语言内容。

**分镜到视频** — "我想要一段 30 秒、包含这 4 个场景的动画广告。" AI 会为每个场景生成一张图像，将每张图像动画化为视频片段，并交付一组可供剪辑的连续片段。在一次会话中从文字描述变为动态画面。

**品牌一致的内容批量生成** — "为本周生成 10 条社交媒体帖子，全部采用我们的品牌风格。" AI 会创建一张确立视觉风格的参考图像，然后用相同风格为不同主题批量产出变体。在整个内容日历中保持一致的品牌形象。

**数字代言人** — "我想成为我频道的门面，但不想每集都亲自拍摄。" 上传一张肖像并克隆你的声音，然后只需为每集提供脚本。AI 会用你的形象和声音生成数字人视频，并以 AI 生成的插图作为补充镜头。

**带旁白的产品演示** — "用这些截图来介绍这个 App 的各项功能。" AI 会根据你的功能描述生成旁白，将每张截图动画化为视频片段，并制作数字人的开场/结尾片段。从静态截图打造一段精致的演示。

### 工作原理

1. **安装** — `npx skills add topviewai/skill`
2. **登录** — 运行 `python scripts/auth.py login`（一次性设置）
3. **创作** — 用通俗的语言告诉 AI 你想要什么。它会自动挑选合适的工具、模型和参数。

**你的想象力是唯一的限制** — 上述示例只是起点。你可以自由地将图像生成、视频创作、数字人、声音克隆、背景去除等能力组合成任何你能想到的工作流。用你自己的话描述创意愿景，AI 会想办法把它实现。

## 安装

```bash
npx skills add topviewai/skill
```

## 可用模块

在底层，本技能使用以下模块。你无需直接调用它们——只需描述你想要的内容，AI 代理就会挑选合适的工具。

| 模块 | 脚本 | 说明 |
|--------|--------|-------------|
| [Avatar4](references/avatar4.md) | `scripts/avatar4.py` | 从一张照片生成数字人口播视频 |
| [Video Gen](references/video_gen.md) | `scripts/video_gen.py` | 图生视频、文生视频、omni 参考视频生成 |
| [AI Image](references/ai_image.md) | `scripts/ai_image.py` | 文生图与 AI 图像编辑（10+ 种模型） |
| [Remove BG](references/remove_bg.md) | `scripts/remove_bg.py` | 去除图像背景 |
| [Product Avatar](references/product_avatar.md) | `scripts/product_avatar.py` | 使用数字人模板生成模特展示产品图 |
| [Text2Voice](references/text2voice.md) | `scripts/text2voice.py` | 文本转语音音频生成 |
| [Voice](references/voice.md) | `scripts/voice.py` | 声音列表/搜索、声音克隆、删除自定义声音 |
| [Board](references/board.md) | `scripts/board.py` | 看板管理——在网页上组织和查看结果 |
| [User](references/user.md) | `scripts/user.py` | 积分余额与使用历史 |

## 配置

需要 Python 3.8+ 和一个 Topview AI 账户。通过设备流进行认证：

```bash
pip install -r scripts/requirements.txt
python scripts/auth.py login
```

这会自动设置 `TOPVIEW_UID` 和 `TOPVIEW_API_KEY`。你也可以手动设置它们：

```bash
export TOPVIEW_UID="your-uid"
export TOPVIEW_API_KEY="your-api-key"
```

## 许可证

参见 [LICENSE.txt](LICENSE.txt)。
