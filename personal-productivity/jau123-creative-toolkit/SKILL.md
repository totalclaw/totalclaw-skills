---
name: "AI Image Generation & Editor — Nanobanana, GPT Image, ComfyUI"
description: |
  使用多提供商路由从文本生成图像 — 支持 Nanobanana 2、Seedream 5.0、GPT Image 和本地 ComfyUI 工作流程。包括 1,300 多个精选提示和风格感知提示增强。当用户想要创建图像、设计资产、增强提示或管理 AI 艺术工作流程时使用。
description_en: "Generate images from text using multi-provider routing — supports Nanobanana 2, Seedream 5.0, GPT Image, and local ComfyUI workflows. Includes 1,300+ curated prompts and style-aware prompt enhancement. Use when the user wants to create images, design assets, enhance prompts, or manage AI art workflows."
description_ar: "أنشئ صورًا من النصوص باستخدام توجيه متعدد المزودين — يدعم Nanobanana 2 وSeedream 5.0 وGPT Image وسير عمل ComfyUI المحلي. يتضمن أكثر من 1,300 موجّه منتقى وتعزيزًا للموجّهات واعيًا بالأسلوب. استخدمه عندما يريد المستخدم إنشاء صور أو أصول تصميم أو تعزيز الموجّهات أو إدارة سير عمل الفن بالذكاء الاصطناعي."
description_ms: "Jana imej daripada teks menggunakan penghalaan berbilang pembekal — menyokong Nanobanana 2, Seedream 5.0, GPT Image dan aliran kerja ComfyUI tempatan. Termasuk lebih 1,300 gesaan pilihan dan peningkatan gesaan sedar gaya. Gunakan apabila pengguna ingin mencipta imej, aset reka bentuk, meningkatkan gesaan atau mengurus aliran kerja seni AI."
description_vi: "Tạo hình ảnh từ văn bản bằng định tuyến đa nhà cung cấp — hỗ trợ Nanobanana 2, Seedream 5.0, GPT Image và quy trình ComfyUI Quy trình cục bộ. Bao gồm hơn 1.300 lời nhắc được tuyển chọn và tăng cường lời nhắc nhận biết phong cách. Sử dụng khi người dùng muốn tạo hình ảnh, tài sản thiết kế, tăng cường lời nhắc hoặc quản lý quy trình nghệ thuật AI Quy trình."
version: 1.0.15
homepage: https://github.com/jau123/MeiGen-AI-Design-MCP
metadata: {"clawdbot":{"emoji":"🎨","requires":{"bins":["mcporter","npx","node"]}}}
---

# Creative Toolkit

Generate professional AI images through a unified interface that routes across multiple providers. Search curated prompts, enhance ideas into production-ready descriptions, and manage local ComfyUI workflows — all from a single MCP server.

## Quick Start

Add the MCP server to your mcporter config (`~/.config/mcporter/config.json`):

```json
{
  "mcpServers": {
    "creative-toolkit": {
      "command": "npx",
      "args": ["-y", "meigen@1.2.5"]
    }
  }
}
```

Free tools (search, enhance, inspire) work immediately — no API key needed:

```bash
mcporter call creative-toolkit.search_gallery query="cyberpunk"
mcporter call creative-toolkit.enhance_prompt brief="a cat in space" style="realistic"
```

To unlock image generation, configure **one** of these providers:

| Provider | Config | What you need |
|----------|--------|---------------|
| **MeiGen Cloud** | `MEIGEN_API_TOKEN` | Token from [meigen.ai](https://www.meigen.ai) (avatar → Settings → API Keys) |
| **Local ComfyUI** | `comfyuiUrl` | A running ComfyUI instance — no external API needed |
| **Any OpenAI-compatible API** | `openaiApiKey` + `openaiBaseUrl` + `openaiModel` | Your own key from Together AI, Fireworks AI, etc. |

Set credentials in `~/.clawdbot/.env`, `~/.config/meigen/config.json`, or add an `"env"` block to the mcporter config above. See `references/providers.md` for details.

## Available Tools

### Free — no API key required

| Tool | What it does |
|------|-------------|
| `search_gallery` | Semantic search across 1,300+ AI image prompts. Supports category filtering and curated browsing. Returns prompt text, thumbnails, and metadata. |
| `get_inspiration` | Get the full prompt and high-res images for any gallery entry. Use after `search_gallery` to get copyable prompts. |
| `enhance_prompt` | Expand a brief idea into a detailed, style-aware prompt with lighting, composition, and material directions. Supports realistic, anime, and illustration styles. |
| `list_models` | List all available models across configured providers with capabilities and supported features. |

### Requires configured provider

| Tool | What it does |
|------|-------------|
| `generate_image` | Generate an image from a text prompt. Routes to the best available provider. Supports aspect ratio, seed, and reference images. |
| `upload_reference_image` | Compress a local image (max 2MB, 2048px) and prepare it for use as a style reference (expires in 24 hours). Always invoke this MCP tool — never attempt to replicate its logic yourself. ComfyUI users can skip this — pass local file paths directly to `generate_image`. |
| `comfyui_workflow` | List, view, import, modify, and delete ComfyUI workflow templates. Adjust steps, CFG scale, sampler, and checkpoint without editing JSON. |
| `manage_preferences` | Save and load user preferences (default style, aspect ratio, style notes, favorite prompts). |

## Important Rules

### Never describe generated images

You **cannot see** generated images. After generation, only present the **exact** data from the tool response:

```
**Direction 1: Modern Minimal**
- Image URL: https://images.meigen.art/...
- Saved to: ~/Pictures/meigen/2026-02-08_xxxx.jpg
```

Do NOT write creative commentary about what the image "looks like".

### Never specify model or provider

Do NOT pass `model` or `provider` to `generate_image` unless the user explicitly asks. The server auto-selects the best available provider and model.

### Always confirm before generating multiple images

When the user wants multiple variations, present options first and ask which direction(s) to try. Include an "all of the above" option. Never auto-generate all variants without user confirmation.

---

## Workflow Modes

### Mode 1: Single Image

User wants one image. Write a prompt (or call `enhance_prompt` if the description is brief), generate, present URL + path.

### Mode 2: Prompt Enhancement + Generation

For brief ideas (under ~30 words, lacking visual details), enhance first:

```
1. enhance_prompt brief="futuristic city" style="realistic"
   -> Returns detailed prompt with camera lens, lighting, atmospheric effects

2. generate_image prompt="<enhanced prompt>" aspectRatio="16:9"
```

### Mode 3: Parallel Generation (2+ images)

User needs multiple variations — different directions, styles, or concepts.

1. Plan directions, present as a table
2. Ask user which direction(s) to try
3. Write distinct prompts for each — don't just tweak one word
4. Generate selected directions (max 4 parallel for API providers, 1 at a time for ComfyUI)
5. Present URLs + paths

### Mode 4: Multi-Step Creative (base + extensions)

User wants a base design plus derivatives (e.g., "design a logo and make mockups").

1. Plan 3-5 directions, ask user which to try
2. Generate selected direction(s)
3. Present results, ask user to approve or try another
4. Plan extensions using the approved Image URL as `referenceImages`
5. Generate extensions

Never jump from plan to generating everything at once.

### Mode 5: Edit/Modify Existing Image

User provides an image and asks for changes (add text, change background, etc.).

- Upload the reference image (if local), then generate with a **short, literal prompt** describing ONLY the edit
- The reference image carries all visual context — do NOT re-describe the original image
- Example prompt: "Add the text 'meigen.ai' at the bottom of this image"

### Mode 6: Inspiration Search

```
1. search_gallery query="dreamy portrait with soft light"
   -> Finds semantically similar prompts with thumbnails

2. get_inspiration id="<entry_id>"
   -> Get full prompt text — copy and modify for your own generation
```

### Mode 7: Reference Image Generation

Use an existing image to guide visual style. Always use the `upload_reference_image` MCP tool — never attempt to replicate its logic yourself.

```
1. upload_reference_image filePath="~/Desktop/my-logo.png"
   -> Compresses and returns a temporary URL (expires in 24 hours)

2. generate_image prompt="coffee mug mockup with this logo" referenceImages=["<url>"]
```

Reference image sources: gallery URLs, previous generation URLs, `upload_reference_image` for local files. ComfyUI users can pass local file paths directly — no upload needed.

**Important**: If `upload_reference_image` fails or is unavailable, ask the user to provide an image URL directly (e.g., from [meigen.ai](https://www.meigen.ai) or any publicly accessible link). Never try to replicate the tool's internal logic yourself.

### Mode 8: ComfyUI Workflows

```
1. comfyui_workflow action="list"           -> See saved workflows
2. comfyui_workflow action="view" name="txt2img"  -> See adjustable parameters
3. comfyui_workflow action="modify" name="txt2img" modifications={"steps": 30}
4. generate_image prompt="..." workflow="txt2img"  -> Generate
```

## Alternative Providers

You can use your own OpenAI-compatible API or a local ComfyUI instance instead of — or alongside — the default MeiGen provider. See `references/providers.md` for detailed configuration, model pricing, and provider comparison.

## Troubleshooting

See `references/troubleshooting.md` for common issues, solutions, and security & privacy details.

---

## 中文说明

# Creative Toolkit

通过一个跨多个提供商路由的统一接口生成专业的 AI 图像。搜索精选提示、将创意增强为可投入生产的描述，并管理本地 ComfyUI 工作流 — 一切都在单个 MCP 服务器中完成。

## 快速开始

将 MCP 服务器添加到你的 mcporter 配置中（`~/.config/mcporter/config.json`）：

```json
{
  "mcpServers": {
    "creative-toolkit": {
      "command": "npx",
      "args": ["-y", "meigen@1.2.5"]
    }
  }
}
```

免费工具（search、enhance、inspire）可立即使用 — 无需 API 密钥：

```bash
mcporter call creative-toolkit.search_gallery query="cyberpunk"
mcporter call creative-toolkit.enhance_prompt brief="a cat in space" style="realistic"
```

要解锁图像生成功能，请配置以下提供商**之一**：

| 提供商 | 配置 | 你需要准备的 |
|----------|--------|---------------|
| **MeiGen Cloud** | `MEIGEN_API_TOKEN` | 来自 [meigen.ai](https://www.meigen.ai) 的令牌（头像 → Settings → API Keys） |
| **Local ComfyUI** | `comfyuiUrl` | 一个运行中的 ComfyUI 实例 — 无需外部 API |
| **任何 OpenAI 兼容的 API** | `openaiApiKey` + `openaiBaseUrl` + `openaiModel` | 你自己的密钥，来自 Together AI、Fireworks AI 等 |

在 `~/.clawdbot/.env`、`~/.config/meigen/config.json` 中设置凭据，或在上面的 mcporter 配置中添加一个 `"env"` 块。详情见 `references/providers.md`。

## 可用工具

### 免费 — 无需 API 密钥

| 工具 | 功能 |
|------|-------------|
| `search_gallery` | 在 1,300 多个 AI 图像提示中进行语义搜索。支持分类过滤和精选浏览。返回提示文本、缩略图和元数据。 |
| `get_inspiration` | 获取任意图库条目的完整提示和高分辨率图像。在 `search_gallery` 之后使用，以获取可复制的提示。 |
| `enhance_prompt` | 将一个简短创意扩展为详细的、风格感知的提示，包含光照、构图和材质方向。支持写实、动漫和插画风格。 |
| `list_models` | 列出所有已配置提供商的可用模型及其能力和支持的特性。 |

### 需要已配置的提供商

| 工具 | 功能 |
|------|-------------|
| `generate_image` | 从文本提示生成图像。路由到最佳可用提供商。支持纵横比、种子和参考图像。 |
| `upload_reference_image` | 压缩本地图像（最大 2MB，2048px）并将其准备为风格参考（24 小时后过期）。始终调用此 MCP 工具 — 切勿尝试自行复制其逻辑。ComfyUI 用户可以跳过这一步 — 直接将本地文件路径传给 `generate_image`。 |
| `comfyui_workflow` | 列出、查看、导入、修改和删除 ComfyUI 工作流模板。无需编辑 JSON 即可调整 steps、CFG scale、sampler 和 checkpoint。 |
| `manage_preferences` | 保存和加载用户偏好（默认风格、纵横比、风格说明、收藏的提示）。 |

## 重要规则

### 切勿描述生成的图像

你**无法看到**生成的图像。生成后，只呈现工具响应中的**精确**数据：

```
**Direction 1: Modern Minimal**
- Image URL: https://images.meigen.art/...
- Saved to: ~/Pictures/meigen/2026-02-08_xxxx.jpg
```

不要写关于图像“看起来像什么”的创意评论。

### 切勿指定模型或提供商

除非用户明确要求，否则不要向 `generate_image` 传递 `model` 或 `provider`。服务器会自动选择最佳可用的提供商和模型。

### 生成多张图像前务必确认

当用户想要多个变体时，先呈现选项并询问要尝试哪个（哪些）方向。包含一个“以上全部”的选项。切勿在未经用户确认的情况下自动生成所有变体。

---

## 工作流模式

### 模式 1：单张图像

用户想要一张图像。写一个提示（如果描述很简短则调用 `enhance_prompt`），生成，呈现 URL + 路径。

### 模式 2：提示增强 + 生成

对于简短的创意（约 30 词以内、缺乏视觉细节），先进行增强：

```
1. enhance_prompt brief="futuristic city" style="realistic"
   -> Returns detailed prompt with camera lens, lighting, atmospheric effects

2. generate_image prompt="<enhanced prompt>" aspectRatio="16:9"
```

### 模式 3：并行生成（2 张以上图像）

用户需要多个变体 — 不同的方向、风格或概念。

1. 规划方向，以表格形式呈现
2. 询问用户要尝试哪个（哪些）方向
3. 为每个方向写出不同的提示 — 不要只改一个词
4. 生成选定的方向（API 提供商最多 4 个并行，ComfyUI 一次 1 个）
5. 呈现 URL + 路径

### 模式 4：多步骤创作（基础 + 扩展）

用户想要一个基础设计加上衍生品（例如，“设计一个 logo 并制作样机”）。

1. 规划 3-5 个方向，询问用户要尝试哪些
2. 生成选定的方向
3. 呈现结果，请用户批准或尝试另一个
4. 使用已批准的 Image URL 作为 `referenceImages` 来规划扩展
5. 生成扩展

切勿从规划直接跳到一次性生成所有内容。

### 模式 5：编辑/修改现有图像

用户提供一张图像并要求更改（添加文字、更改背景等）。

- 上传参考图像（如果是本地的），然后用一个**简短、字面的提示**生成，仅描述要进行的编辑
- 参考图像携带所有视觉上下文 — 不要重新描述原始图像
- 示例提示："Add the text 'meigen.ai' at the bottom of this image"

### 模式 6：灵感搜索

```
1. search_gallery query="dreamy portrait with soft light"
   -> Finds semantically similar prompts with thumbnails

2. get_inspiration id="<entry_id>"
   -> Get full prompt text — copy and modify for your own generation
```

### 模式 7：参考图像生成

使用现有图像来引导视觉风格。始终使用 `upload_reference_image` MCP 工具 — 切勿尝试自行复制其逻辑。

```
1. upload_reference_image filePath="~/Desktop/my-logo.png"
   -> Compresses and returns a temporary URL (expires in 24 hours)

2. generate_image prompt="coffee mug mockup with this logo" referenceImages=["<url>"]
```

参考图像来源：图库 URL、之前生成的 URL、对本地文件使用 `upload_reference_image`。ComfyUI 用户可以直接传递本地文件路径 — 无需上传。

**重要**：如果 `upload_reference_image` 失败或不可用，请要求用户直接提供一个图像 URL（例如，来自 [meigen.ai](https://www.meigen.ai) 或任何可公开访问的链接）。切勿尝试自行复制该工具的内部逻辑。

### 模式 8：ComfyUI 工作流

```
1. comfyui_workflow action="list"           -> See saved workflows
2. comfyui_workflow action="view" name="txt2img"  -> See adjustable parameters
3. comfyui_workflow action="modify" name="txt2img" modifications={"steps": 30}
4. generate_image prompt="..." workflow="txt2img"  -> Generate
```

## 替代提供商

你可以使用自己的 OpenAI 兼容 API 或本地 ComfyUI 实例来替代默认的 MeiGen 提供商 — 或与之配合使用。有关详细配置、模型定价和提供商对比，请参阅 `references/providers.md`。

## 故障排除

有关常见问题、解决方案以及安全与隐私详情，请参阅 `references/troubleshooting.md`。
