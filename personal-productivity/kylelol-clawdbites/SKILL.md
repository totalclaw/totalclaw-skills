---
name: clawdbites
description: 从 Instagram 卷轴中提取食谱。当用户发送 Instagram 卷轴链接并希望从标题中获取食谱时使用。将成分、说明和宏解析为干净的格式。
description_en: "Pull recipes from Instagram reels. Used when a user sends an Instagram reel link and wants to get the recipe from the caption. Parse ingredients, instructions, and macros into a clean format."
description_ar: "سحب الوصفات من بكرات Instagram. يتم استخدامه عندما يرسل المستخدم رابط Instagram reel ويريد الحصول على الوصفة من التسمية التوضيحية. تحليل المكونات والتعليمات ووحدات الماكرو إلى تنسيق نظيف."
description_ms: "Ekstrak resipi daripada reel Instagram. Gunakan apabila pengguna menghantar pautan reel Instagram dan ingin mendapatkan resipi daripada kapsyennya. Huraikan bahan, arahan dan makro ke dalam format yang bersih."
description_vi: "Trích xuất công thức nấu ăn từ Instagram Reels. Sử dụng khi người dùng gửi liên kết Instagram Reels và muốn lấy công thức từ chú thích. Phân tích nguyên liệu, hướng dẫn và macro thành định dạng gọn gàng."
homepage: https://github.com/kylelol/ClawdBites
metadata: {"clawdbot":{"emoji":"🦞","os":["darwin","linux"],"requires":{"bins":["yt-dlp","ffmpeg","whisper"]},"install":[{"id":"yt-dlp","kind":"brew","formula":"yt-dlp","bins":["yt-dlp"],"label":"Install yt-dlp via Homebrew"},{"id":"ffmpeg","kind":"brew","formula":"ffmpeg","bins":["ffmpeg"],"label":"Install ffmpeg via Homebrew"},{"id":"whisper","kind":"shell","command":"pip3 install --user openai-whisper","label":"Install Whisper (local, no API key)"}]}}
---

# Instagram Recipe Extractor

Extract recipes from Instagram reels using a multi-layered approach:
1. **Caption parsing** — Instant, check description first
2. **Audio transcription** — Whisper (local, no API key)
3. **Frame analysis** — Vision model for on-screen text

No Instagram login required. Works on public reels.

## When to Use

- User sends an Instagram reel link
- User mentions "recipe from Instagram" or "save this reel"
- User wants to extract recipe details from a video post

## How It Works (MANDATORY FLOW)

**ALWAYS follow this complete flow — do not stop after caption if instructions are missing:**

1. User sends Instagram reel URL
2. Extract metadata using yt-dlp (`--dump-json`)
3. Parse the caption for recipe details
4. **Check completeness:** Does caption have BOTH ingredients AND instructions?
   - ✅ **YES:** Present the recipe
   - ❌ **NO (missing instructions or incomplete):** **Automatically proceed to audio transcription** — do NOT stop or ask the user
5. If audio transcription needed:
   - Download video: `yt-dlp -o "/tmp/reel.mp4" "URL"`
   - Extract audio: `ffmpeg -y -i /tmp/reel.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 /tmp/reel.wav`
   - Transcribe: `whisper /tmp/reel.wav --model base --output_format txt --output_dir /tmp`
   - Merge caption ingredients with audio instructions
6. Present clean, formatted recipe (combining caption + audio as needed)
7. User decides what to do (save to notes, add to wishlist, etc.)

**Completeness check heuristics:**
- Has ingredients = contains 3+ quantity+item patterns (e.g., "1 cup flour", "2 lbs chicken")
- Has instructions = contains action verbs (blend, cook, bake, mix, pour, add) + sequence OR numbered steps

## Extraction Command

```bash
yt-dlp --dump-json "https://www.instagram.com/reel/SHORTCODE/" 2>/dev/null
```

**Key fields from JSON output:**
- `description` — The caption containing the recipe
- `uploader` — Creator's name
- `channel` — Creator's handle
- `webpage_url` — Original URL
- `like_count` — Popularity indicator

## Recipe Parsing

Look for these patterns in the caption:

**Macros:**
- "X Calories | Xg P | Xg C | Xg F"
- "Macros per serving"
- "Cal/Protein/Carbs/Fat"

**Ingredients:**
- Lines starting with quantities (1 cup, 2 tbsp, 24oz)
- Lines with measurement units
- Emoji bullet points (🥩 🌽 🧀 etc.)

**Sections:**
- "For the [component]:"
- "Ingredients:"
- "Instructions:"
- "Directions:"

## Output Format

Present extracted recipe cleanly:

```
## [Recipe Name]
*From @[handle]*

**Macros (per serving):** X cal | Xg P | Xg C | Xg F

### Ingredients
- [ingredient 1]
- [ingredient 2]
...

### Instructions
1. [step 1]
2. [step 2]
...

---
Source: [original URL]
```

## User Actions After Extraction

Let the user decide what to do:
- "Save to my recipes" → Save to Apple Notes (if meal-planner skill available)
- "Add to wishlist" → Save to `memory/recipe-wishlist.json`
- "Just show me" → Display only, no save
- "Plan this for next week" → Hand off to meal-planner skill

## Wishlist Storage

Optional storage for recipes user wants to try later:

**memory/recipe-wishlist.json:**
```json
{
  "recipes": [
    {
      "name": "Recipe Name",
      "source": "instagram",
      "sourceUrl": "https://instagram.com/reel/...",
      "handle": "@creator",
      "addedDate": "2026-01-26",
      "tried": false,
      "macros": {
        "calories": 585,
        "protein": 56,
        "carbs": 25,
        "fat": 28,
        "servings": 3
      },
      "ingredients": [...],
      "instructions": [...]
    }
  ]
}
```

## Error Handling

**If yt-dlp fails:**
- Check if URL is valid Instagram reel format
- May be a private account — inform user
- Suggest user paste caption text manually as fallback

**If no recipe found in caption (IMPORTANT):**

After extracting, scan the caption for recipe indicators:
- Ingredient quantities (numbers + units like oz, cups, tbsp, lbs)
- Recipe sections ("For the...", "Ingredients:", "Instructions:")
- Cooking verbs (bake, cook, sauté, mix, combine)
- Macro information (calories, protein, carbs, fat)

**If none found, tell the user clearly:**

> "I pulled the caption but it doesn't look like the recipe is there — it might just be a teaser or the recipe is only shown in the video itself. Here's what the caption says:
> 
> [show caption]
> 
> A few options:
> 1. Check the comments — sometimes creators post recipes there
> 2. Check their bio link — might lead to the full recipe
> 3. Describe what you saw in the video and I can help find a similar recipe"

**Recipe detection heuristics:**
```
HAS_RECIPE if caption contains:
- 3+ ingredient-like patterns (quantity + food item)
- OR "recipe" + ingredient list
- OR macro breakdown + ingredients
- OR numbered/bulleted instructions

NO_RECIPE if caption is:
- Mostly hashtags
- Just a description/teaser
- Under 100 characters
- No quantities or measurements
```

## Integration with meal-planner

The meal-planner skill can reference this skill:
- When planning meals, check wishlist for untried recipes
- Suggest wishlist recipes that match pantry items
- Mark recipes as "tried" after they're used in a meal plan

## Audio Transcription (V2) — MANDATORY FALLBACK

**When caption is missing instructions, ALWAYS transcribe the audio automatically.** Do not stop and ask the user — just do it. This is the most common case since creators often put ingredients in captions but speak the instructions.

**Step 1: Download video**
```bash
yt-dlp -o "/tmp/reel.mp4" "https://instagram.com/reel/XXX"
```

**Step 2: Extract audio**
```bash
ffmpeg -i /tmp/reel.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 /tmp/reel.wav
```

**Step 3: Transcribe with Whisper**
```bash
/Users/kylekirkland/Library/Python/3.14/bin/whisper /tmp/reel.wav --model base --output_format txt --output_dir /tmp
```

**Step 4: Parse transcript for recipe**
Look for cooking instructions, ingredients mentioned verbally.

## Inference for Missing Measurements

**ALWAYS infer quantities when not provided.** Never present a recipe without amounts — estimate based on context and standard package sizes.

### Vague Language → Specific Amounts

| What they say | Infer |
|--------------|-------|
| "some chicken" | ~1 lb |
| "a bit of garlic" | 2-3 cloves |
| "handful of spinach" | ~2 cups |
| "drizzle of oil" | 1-2 tbsp |
| "season to taste" | ½ tsp salt, ¼ tsp pepper |
| "splash of soy sauce" | 1-2 tbsp |
| "a few tablespoons" | 2-3 tbsp |
| "some rice" | 1 cup dry |
| "cheese on top" | ½ - 1 cup shredded |
| "diced onion" | 1 medium onion |
| "bell peppers" | 2 peppers |

### Standard Package Sizes (when item mentioned without amount)

| Ingredient | Standard Package | Infer |
|------------|------------------|-------|
| Puff pastry | 17oz sheet | 1 sheet |
| Ground beef/turkey | 1 lb pack | 1 lb |
| Chicken breast | ~1.5 lb pack | 1.5 lbs |
| Sausage links | 14oz / 4-5 links | 1 package |
| Bacon | 12oz / 12 slices | ½ package (6 slices) |
| Shredded cheese | 8oz bag | 1-2 cups |
| Tortillas | 8-10 count | 1 package |
| Canned beans | 15oz can | 1 can |
| Broth/stock | 32oz carton | 1-2 cups |
| Pasta | 16oz box | 8oz (half box) |
| Rice | 2 lb bag | 1-2 cups dry |

### Context-Aware Scaling

**By recipe type:**
- Stir fry for 2 → 1 lb protein, 4 cups veggies
- Soup/stew → 1.5-2 lbs protein, 4 cups broth
- Sheet pan meal → 1.5 lbs protein, 3-4 cups veggies
- Appetizers → smaller portions, estimate ~12-15 pieces per batch

**By servings mentioned:**
- "Serves 4" → Scale standard amounts for 4
- "Meal prep for the week" → Assume 5-8 servings
- No servings mentioned → Default to 4 servings

**By protein target (if user has macro goals):**
- 40-50g protein per serving → ~6-8oz cooked meat per portion
- Scale recipe protein accordingly

### Output Format

Always present inferred amounts clearly:
```
### Ingredients
- 1 lb ground turkey *(estimated)*
- 1 medium onion, diced *(estimated)*
- 2 cups broth *(estimated based on typical soup)*
```

Mark inferred quantities with *(estimated)* so user knows what came from the source vs inference.

## Combined Extraction Flow

```
1. TRY CAPTION (instant)
   └── yt-dlp --dump-json → parse description
   └── Recipe found? → DONE ✅
   └── Check for "pinned" / "in comments" / "check comments" → FLAG
   
2. IF FLAGGED: CHECK FOR CREATOR COMMENT
   └── Look through comments for creator's username
   └── If creator comment found with recipe → DONE ✅
   └── If not found → continue + notify user

3. TRY AUDIO (30-60 sec)
   └── Download video
   └── Extract audio with ffmpeg
   └── Transcribe with Whisper (base model)
   └── Parse transcript for recipe
   └── Infer missing measurements
   └── Recipe found? → DONE ✅

4. PRESENT RESULTS + PROMPT IF NEEDED
   └── Show what was extracted from audio
   └── If "pinned" was flagged, tell user:
       "The creator mentioned the full recipe is pinned in the comments.
        I extracted what I could from the audio, but if you want the 
        exact measurements, paste the pinned comment here and I'll 
        merge it with what I found."
   
5. TRY FRAME ANALYSIS (if audio incomplete)
   └── Extract 5-8 key frames with ffmpeg
   └── Send to Claude vision
   └── Ask: "Extract any recipe text, ingredients, or measurements shown"
   └── Merge findings with audio transcript
   
6. FALLBACK (nothing found)
   └── Inform user: "Recipe wasn't in caption or audio/video"
   └── Offer: search for similar recipe based on video title/description
```

## Frame Analysis

Extract key frames and analyze with vision model.

**Extract frames:**
```bash
# Extract 1 frame every 5 seconds
ffmpeg -i /tmp/reel.mp4 -vf "fps=1/5" /tmp/frame_%02d.jpg

# Or extract specific number of frames evenly distributed
ffmpeg -i /tmp/reel.mp4 -vf "select='not(mod(n,30))'" -vsync vfr /tmp/frame_%02d.jpg
```

**Send to vision model:**
Use Claude's image analysis to read each frame:
- Recipe cards / title screens
- Ingredient lists shown on screen
- Measurements in text overlays
- Step-by-step instructions displayed

**Vision prompt:**
```
Analyze this frame from a cooking video. Extract any:
- Recipe name or title
- Ingredients with quantities
- Cooking instructions
- Nutritional information / macros
- Any other recipe-related text shown

If no recipe text is visible, respond with "No recipe text found."
```

**Merge strategy:**
- Audio transcript = primary source (spoken instructions)
- Frame analysis = supplement (exact measurements, recipe cards)
- Combine both, prefer specific measurements from visual over inferred from audio

## Pinned Comment Detection

Scan caption for these phrases (case-insensitive):
- "recipe pinned"
- "pinned in comments"
- "check comments"
- "in the comments"
- "comment below"
- "recipe below"
- "full recipe in comments"

If detected, flag and notify user after extraction:

> "Heads up — the creator said the recipe is pinned in the comments. 
> I got what I could from the audio, but yt-dlp can't access pinned comments 
> without login. If you want the exact recipe, copy the pinned comment and 
> send it to me — I'll format it properly."

## Requirements

- `yt-dlp` — `brew install yt-dlp`
- `ffmpeg` — `brew install ffmpeg`
- `whisper` — `pip3 install openai-whisper` (runs locally, no API key)
- No Instagram login required for public reels

---

## 中文说明

# Instagram 食谱提取器

使用多层方法从 Instagram 卷轴（reels）中提取食谱：
1. **标题解析** —— 即时，先检查描述
2. **音频转录** —— Whisper（本地，无需 API 密钥）
3. **画面分析** —— 用视觉模型识别屏幕上的文字

无需 Instagram 登录。适用于公开的卷轴。

## 何时使用

- 用户发送 Instagram 卷轴链接
- 用户提到 "recipe from Instagram"（来自 Instagram 的食谱）或 "save this reel"（保存这个卷轴）
- 用户想从视频帖子中提取食谱细节

## 工作原理（强制流程）

**始终遵循这个完整流程 —— 如果缺少做法说明，不要在标题之后就停下：**

1. 用户发送 Instagram 卷轴 URL
2. 使用 yt-dlp（`--dump-json`）提取元数据
3. 解析标题中的食谱细节
4. **检查完整性：** 标题是否同时包含配料**和**做法说明？
   - ✅ **是：** 呈现食谱
   - ❌ **否（缺少做法说明或不完整）：** **自动继续进行音频转录** —— 不要停下或询问用户
5. 如果需要音频转录：
   - 下载视频：`yt-dlp -o "/tmp/reel.mp4" "URL"`
   - 提取音频：`ffmpeg -y -i /tmp/reel.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 /tmp/reel.wav`
   - 转录：`whisper /tmp/reel.wav --model base --output_format txt --output_dir /tmp`
   - 将标题中的配料与音频中的做法说明合并
6. 呈现干净、格式化的食谱（按需结合标题 + 音频）
7. 由用户决定如何处理（保存到笔记、加入愿望清单等）

**完整性检查启发式：**
- 有配料 = 包含 3 个以上的数量+物品模式（例如 "1 cup flour"、"2 lbs chicken"）
- 有做法说明 = 包含动作动词（blend、cook、bake、mix、pour、add）+ 顺序或编号步骤

## 提取命令

```bash
yt-dlp --dump-json "https://www.instagram.com/reel/SHORTCODE/" 2>/dev/null
```

**JSON 输出中的关键字段：**
- `description` —— 包含食谱的标题
- `uploader` —— 创作者的名字
- `channel` —— 创作者的账号
- `webpage_url` —— 原始 URL
- `like_count` —— 受欢迎程度指标

## 食谱解析

在标题中查找以下模式：

**宏量营养素（Macros）：**
- "X Calories | Xg P | Xg C | Xg F"
- "Macros per serving"
- "Cal/Protein/Carbs/Fat"

**配料：**
- 以数量开头的行（1 cup、2 tbsp、24oz）
- 带有计量单位的行
- 表情符号项目符号（🥩 🌽 🧀 等）

**章节：**
- "For the [component]:"
- "Ingredients:"
- "Instructions:"
- "Directions:"

## 输出格式

干净地呈现提取的食谱：

```
## [Recipe Name]
*From @[handle]*

**Macros (per serving):** X cal | Xg P | Xg C | Xg F

### Ingredients
- [ingredient 1]
- [ingredient 2]
...

### Instructions
1. [step 1]
2. [step 2]
...

---
Source: [original URL]
```

## 提取后的用户操作

让用户决定如何处理：
- "Save to my recipes" → 保存到 Apple Notes（如果有 meal-planner 技能可用）
- "Add to wishlist" → 保存到 `memory/recipe-wishlist.json`
- "Just show me" → 仅显示，不保存
- "Plan this for next week" → 交给 meal-planner 技能处理

## 愿望清单存储

用户想之后尝试的食谱的可选存储：

**memory/recipe-wishlist.json：**
```json
{
  "recipes": [
    {
      "name": "Recipe Name",
      "source": "instagram",
      "sourceUrl": "https://instagram.com/reel/...",
      "handle": "@creator",
      "addedDate": "2026-01-26",
      "tried": false,
      "macros": {
        "calories": 585,
        "protein": 56,
        "carbs": 25,
        "fat": 28,
        "servings": 3
      },
      "ingredients": [...],
      "instructions": [...]
    }
  ]
}
```

## 错误处理

**如果 yt-dlp 失败：**
- 检查 URL 是否为有效的 Instagram 卷轴格式
- 可能是私密账户 —— 告知用户
- 建议用户手动粘贴标题文本作为后备方案

**如果在标题中找不到食谱（重要）：**

提取后，扫描标题中的食谱指示：
- 配料数量（数字 + 单位，如 oz、cups、tbsp、lbs）
- 食谱章节（"For the..."、"Ingredients:"、"Instructions:"）
- 烹饪动词（bake、cook、sauté、mix、combine）
- 宏量营养素信息（卡路里、蛋白质、碳水、脂肪）

**如果均未找到，清楚地告诉用户：**

> "I pulled the caption but it doesn't look like the recipe is there — it might just be a teaser or the recipe is only shown in the video itself. Here's what the caption says:
> 
> [show caption]
> 
> A few options:
> 1. Check the comments — sometimes creators post recipes there
> 2. Check their bio link — might lead to the full recipe
> 3. Describe what you saw in the video and I can help find a similar recipe"

**食谱检测启发式：**
```
HAS_RECIPE if caption contains:
- 3+ ingredient-like patterns (quantity + food item)
- OR "recipe" + ingredient list
- OR macro breakdown + ingredients
- OR numbered/bulleted instructions

NO_RECIPE if caption is:
- Mostly hashtags
- Just a description/teaser
- Under 100 characters
- No quantities or measurements
```

## 与 meal-planner 的集成

meal-planner 技能可以引用本技能：
- 在规划膳食时，检查愿望清单中尚未尝试的食谱
- 推荐与现有食材相匹配的愿望清单食谱
- 在某个食谱被用于膳食计划后，将其标记为 "tried"（已尝试）

## 音频转录（V2）—— 强制后备方案

**当标题缺少做法说明时，始终自动转录音频。** 不要停下来询问用户 —— 直接去做。这是最常见的情况，因为创作者通常把配料放在标题里，而把做法说明用说的。

**第 1 步：下载视频**
```bash
yt-dlp -o "/tmp/reel.mp4" "https://instagram.com/reel/XXX"
```

**第 2 步：提取音频**
```bash
ffmpeg -i /tmp/reel.mp4 -vn -acodec pcm_s16le -ar 16000 -ac 1 /tmp/reel.wav
```

**第 3 步：用 Whisper 转录**
```bash
/Users/kylekirkland/Library/Python/3.14/bin/whisper /tmp/reel.wav --model base --output_format txt --output_dir /tmp
```

**第 4 步：解析转录文本中的食谱**
查找烹饪做法说明、口头提及的配料。

## 缺失计量的推断

**始终在未提供数量时推断数量。** 永远不要呈现没有用量的食谱 —— 根据上下文和标准包装规格进行估算。

### 模糊语言 → 具体用量

| 他们怎么说 | 推断 |
|--------------|-------|
| "some chicken" | 约 1 磅 |
| "a bit of garlic" | 2-3 瓣 |
| "handful of spinach" | 约 2 杯 |
| "drizzle of oil" | 1-2 汤匙 |
| "season to taste" | ½ 茶匙盐，¼ 茶匙胡椒 |
| "splash of soy sauce" | 1-2 汤匙 |
| "a few tablespoons" | 2-3 汤匙 |
| "some rice" | 1 杯干米 |
| "cheese on top" | ½ - 1 杯擦碎 |
| "diced onion" | 1 个中等洋葱 |
| "bell peppers" | 2 个甜椒 |

### 标准包装规格（当提到物品但未给用量时）

| 配料 | 标准包装 | 推断 |
|------------|------------------|-------|
| Puff pastry | 17oz 一张 | 1 张 |
| Ground beef/turkey | 1 磅一包 | 1 磅 |
| Chicken breast | 约 1.5 磅一包 | 1.5 磅 |
| Sausage links | 14oz / 4-5 根 | 1 包 |
| Bacon | 12oz / 12 片 | ½ 包（6 片） |
| Shredded cheese | 8oz 一袋 | 1-2 杯 |
| Tortillas | 8-10 张装 | 1 包 |
| Canned beans | 15oz 一罐 | 1 罐 |
| Broth/stock | 32oz 一盒 | 1-2 杯 |
| Pasta | 16oz 一盒 | 8oz（半盒） |
| Rice | 2 磅一袋 | 1-2 杯干米 |

### 上下文感知的缩放

**按食谱类型：**
- 2 人份炒菜 → 1 磅蛋白质，4 杯蔬菜
- 汤/炖菜 → 1.5-2 磅蛋白质，4 杯高汤
- 烤盘餐 → 1.5 磅蛋白质，3-4 杯蔬菜
- 开胃菜 → 较小的份量，每批约估 12-15 块

**按提到的份数：**
- "Serves 4" → 按 4 份缩放标准用量
- "Meal prep for the week" → 假设为 5-8 份
- 未提及份数 → 默认为 4 份

**按蛋白质目标（如果用户有宏量目标）：**
- 每份 40-50 克蛋白质 → 每份约 6-8oz 熟肉
- 相应地缩放食谱中的蛋白质

### 输出格式

始终清楚地呈现推断的用量：
```
### Ingredients
- 1 lb ground turkey *(estimated)*
- 1 medium onion, diced *(estimated)*
- 2 cups broth *(estimated based on typical soup)*
```

用 *(estimated)* 标记推断的数量，以便用户知道哪些来自来源、哪些来自推断。

## 综合提取流程

```
1. TRY CAPTION (instant)
   └── yt-dlp --dump-json → parse description
   └── Recipe found? → DONE ✅
   └── Check for "pinned" / "in comments" / "check comments" → FLAG
   
2. IF FLAGGED: CHECK FOR CREATOR COMMENT
   └── Look through comments for creator's username
   └── If creator comment found with recipe → DONE ✅
   └── If not found → continue + notify user

3. TRY AUDIO (30-60 sec)
   └── Download video
   └── Extract audio with ffmpeg
   └── Transcribe with Whisper (base model)
   └── Parse transcript for recipe
   └── Infer missing measurements
   └── Recipe found? → DONE ✅

4. PRESENT RESULTS + PROMPT IF NEEDED
   └── Show what was extracted from audio
   └── If "pinned" was flagged, tell user:
       "The creator mentioned the full recipe is pinned in the comments.
        I extracted what I could from the audio, but if you want the 
        exact measurements, paste the pinned comment here and I'll 
        merge it with what I found."
   
5. TRY FRAME ANALYSIS (if audio incomplete)
   └── Extract 5-8 key frames with ffmpeg
   └── Send to Claude vision
   └── Ask: "Extract any recipe text, ingredients, or measurements shown"
   └── Merge findings with audio transcript
   
6. FALLBACK (nothing found)
   └── Inform user: "Recipe wasn't in caption or audio/video"
   └── Offer: search for similar recipe based on video title/description
```

## 画面分析

提取关键帧并用视觉模型分析。

**提取帧：**
```bash
# Extract 1 frame every 5 seconds
ffmpeg -i /tmp/reel.mp4 -vf "fps=1/5" /tmp/frame_%02d.jpg

# Or extract specific number of frames evenly distributed
ffmpeg -i /tmp/reel.mp4 -vf "select='not(mod(n,30))'" -vsync vfr /tmp/frame_%02d.jpg
```

**发送给视觉模型：**
使用 Claude 的图像分析来读取每一帧：
- 食谱卡片/标题画面
- 屏幕上显示的配料清单
- 文字叠加层中的计量
- 显示的分步做法说明

**视觉提示词：**
```
Analyze this frame from a cooking video. Extract any:
- Recipe name or title
- Ingredients with quantities
- Cooking instructions
- Nutritional information / macros
- Any other recipe-related text shown

If no recipe text is visible, respond with "No recipe text found."
```

**合并策略：**
- 音频转录文本 = 主要来源（口述的做法说明）
- 画面分析 = 补充（精确的计量、食谱卡片）
- 将两者结合，优先采用画面中的具体计量，而非从音频推断的数值

## 置顶评论检测

扫描标题中的以下短语（不区分大小写）：
- "recipe pinned"
- "pinned in comments"
- "check comments"
- "in the comments"
- "comment below"
- "recipe below"
- "full recipe in comments"

如果检测到，在提取后标记并通知用户：

> "Heads up — the creator said the recipe is pinned in the comments. 
> I got what I could from the audio, but yt-dlp can't access pinned comments 
> without login. If you want the exact recipe, copy the pinned comment and 
> send it to me — I'll format it properly."

## 要求

- `yt-dlp` —— `brew install yt-dlp`
- `ffmpeg` —— `brew install ffmpeg`
- `whisper` —— `pip3 install openai-whisper`（本地运行，无需 API 密钥）
- 对于公开卷轴无需 Instagram 登录
