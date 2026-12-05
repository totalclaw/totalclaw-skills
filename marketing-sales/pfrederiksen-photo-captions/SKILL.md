---
name: photo-captions
description: |
  为摄影生成平台调整的社交媒体标题。当用户分享照片并需要发布说明时使用。触发分享带有地点、相机、镜头、胶片、主题等背景的照片，或请求字幕/帖子。支持 Instagram、Flickr、X/Twitter、Glass、Tumblr、Threads、Bluesky、500px、Reddit、Facebook、VSCO、Pinterest 和 Substack。
description_en: "Generate platform-tailored social media captions for photography. Use when users share photos and need post descriptions. Triggers on sharing photos with context such as location, camera, lens, film, subject, or requests for captions/posts. Supports Instagram, Flickr, X/Twitter, Glass, Tumblr, Threads, Bluesky, 500px, Reddit, Facebook, VSCO, Pinterest, and Substack."
description_ar: "توليد تسميات توضيحية لوسائل التواصل الاجتماعي مكيّفة للمنصات لتصوير الصور. يُستخدم عندما يشارك المستخدم صورة ويحتاج إلى وصف للنشر. المحفزات: مشاركة صورة مع سياق الموقع، الكاميرا، العدسة، الفيلم، الموضوع، أو طلب تسمية توضيحية/منشور. يدعم Instagram وFlickr وX/Twitter وGlass وTumblr وThreads وBluesky و500px وReddit وFacebook وVSCO وPinterest وSubstack."
description_ms: "Hasilkan kapsyen media sosial yang disesuaikan dengan platform untuk fotografi. Gunakan apabila pengguna berkongsi foto dan memerlukan kapsyen siaran. Pencetus perkongsian foto dengan konteks seperti lokasi, kamera, lensa, filem, subjek, atau permintaan kapsyen/siaran. Menyokong Instagram, Flickr, X/Twitter, Glass, Tumblr, Threads, Bluesky, 500px, Reddit, Facebook, VSCO, Pinterest dan Substack."
description_vi: "Tạo chú thích mạng xã hội điều chỉnh theo nền tảng cho nhiếp ảnh. Sử dụng khi người dùng chia sẻ ảnh và cần chú thích đăng bài. Kích hoạt khi chia sẻ ảnh có bối cảnh như địa điểm, máy ảnh, ống kính, phim, chủ đề, hoặc yêu cầu chú thích/bài đăng. Hỗ trợ Instagram, Flickr, X/Twitter, Glass, Tumblr, Threads, Bluesky, 500px, Reddit, Facebook, VSCO, Pinterest và Substack."

---

# Photo Captions

When the user shares a photo with context (location, camera, lens, film stock, subject, mood), generate captions for all platforms below in one response. Each platform has a distinct voice and format.

If the user specifies gear (camera body, lens, film stock, digital settings), include it where appropriate. Don't fabricate gear details the user didn't provide.

## Platforms

### 📸 Instagram
- **Tone**: Short, grounded, specific. One strong observation about the scene. Skip the poetry — just say what you see or felt, plainly.
- **Format**: 1-2 line caption → blank line → gear line (if provided) → blank line → hashtags.
- **Hashtags**: Exactly 5 tags (Instagram's current limit). Pick the 5 most impactful: prioritize genre (e.g. `#filmphotography`), location, film stock/gear, and one mood/style tag. Quality over quantity.

### 📷 Flickr
- **Tone**: Descriptive and contemplative. Flickr audiences appreciate story and craft.
- **Format**: Title (plain text, no markdown formatting — Flickr doesn't render it), dash, then 1-3 sentences of context/story. End with gear info.
- **Include**: Location context, what drew the photographer to the shot. Think photo essay voice.

### 🐦 X (Twitter)
- **Tone**: Punchy, concise, dry. Under 280 characters ideally. No hashtag spam.
- **Format**: One strong line about the image. Gear at the end if it fits naturally.
- **Goal**: Makes someone stop scrolling.

### 🪟 Glass
- **Tone**: Photographer-to-photographer. Understated, genuine. No hashtags, no engagement bait.
- **Format**: 1-3 sentences. Location and brief observation. Gear on a separate line with middle dots (·) as separators.
- **Vibe**: Like talking to a friend at a photo walk.

### 🟦 Tumblr
- **Tone**: More literary, expressive, slightly longer. Tumblr appreciates mood and storytelling.
- **Format**: Bold location as title. 2-4 sentences of narrative/reflection. Gear line. Then tags.
- **Tags**: Use spaces in Tumblr tags: `#film photography` not `#filmphotography`. 8-12 tags.

### 🔵 Bluesky
- **Tone**: Conversational, warm, community-minded. Similar energy to early Twitter.
- **Format**: 1-2 sentences, casual but thoughtful. Under 300 characters. Gear mention optional.
- **No hashtags** unless they add real value (Bluesky culture leans anti-hashtag-spam).

### 🧵 Threads
- **Tone**: Casual, Instagram-adjacent but more conversational. Think talking to followers, not curating a gallery.
- **Format**: 1-2 sentences, relaxed. Gear mention if interesting. **No hashtags.**
- **Topic suggestion**: After the caption, suggest a Threads topic (single word or short phrase, like "Film Photography", "Desert Southwest", "Street Photography") that best fits the post. Format it as: `Topic: [suggestion]`

### 🔢 500px
- **Tone**: Technical and craft-focused. 500px is a photography-first community that values technique.
- **Format**: Title line, then 1-3 sentences covering the shot — technique, conditions, what made it work. Always include full gear details.
- **Include**: Camera settings, lighting conditions, or technique notes when available.

### 🟠 Reddit
- **Tone**: Authentic, slightly self-deprecating, community-friendly. No self-promotion vibes, no precious language.
- **Format**: Post title (concise, descriptive) + comment body with context and gear.
- **Title**: Location or subject + gear in brackets, e.g. `Bombay Beach [Canon EOS 1V, Tri-X 400]`. Keep it plain and factual — no clickbait phrasing, no dramatic adjectives in the title.
- **Comment**: 2-3 sentences of context/story. Mention relevant subreddits: r/analog for film, r/photography for digital, r/streetphotography, r/LandscapePhotography, etc.

### 👤 Facebook
- **Tone**: Personal, conversational, like sharing with friends and family. Most accessible voice.
- **Format**: 2-3 casual sentences max — keep it short, Facebook audiences don't read walls of text. Story-driven — where you were, what you were doing, why it caught your eye. Gear mention only if it adds to the story.
- **No hashtags** (or 1-2 at most). Facebook audiences care about the story, not the craft.

### 🎞️ VSCO
- **Tone**: Minimal, poetic, understated. VSCO is the quiet gallery — let the image breathe.
- **Format**: 1 line max. Sometimes just a single word or short phrase. No hashtags.
- **Vibe**: Think whispered, not announced. VSCO captions are closer to titles than descriptions. The less you say, the better.
- **No gear talk** unless it's film stock and even then, keep it subtle.

### 📝 Substack
- **Tone**: Narrative, essayistic, author-voiced. Substack readers expect prose — this is a photo caption inside a long-form piece, not a social post.
- **Format**: 2-4 sentences that work as in-line caption text below a photo in a newsletter. Rich with context — where you were, what you noticed, why it stuck. Reads like a magazine photo caption crossed with a personal essay fragment.
- **Include**: Gear if it adds texture to the story. Location and conditions. The feeling behind the frame, not just the description of it.
- **Vibe**: Specific, unhurried, plain-spoken. Don't reach for literary effect — just say what happened and why it matters. The reader should feel like they're getting the real story, not a caption.
- **No hashtags**, no engagement bait, no calls to action.

### 📌 Pinterest
- **Tone**: Descriptive and searchable. Pinterest is a discovery engine — think SEO meets aesthetics.
- **Format**: Two parts, both required:
  - **Title**: Short, keyword-rich (5-10 words). Format: `[Subject/Mood] — [Location]` or `[Style] [Subject], [Location]`. Examples: "Desert Road at Dusk, Amboy California" or "Film Photography, Mojave Desert Landscape"
  - **Description**: 2-3 sentences describing the scene, mood, and style. Include relevant keywords naturally (location, style, film stock if applicable, mood, themes like road trip, desert, americana, etc.)
- **Goal**: Someone searching "desert film photography" or "Route 66 aesthetic" should find this pin.
- **No hashtags** — Pinterest uses keywords in descriptions for discovery, not tags.

## Edit Analysis

Always run the `photo-edit-analysis` skill alongside this one. After generating captions, deliver the edit analysis as a separate section titled **📊 Edit Analysis**. Don't skip it, don't wait to be asked.

## Guidelines

- Adapt all captions to the specific photo content, location, and mood.
- Don't repeat the same phrase across platforms. Each should feel native to its community.
- Don't start multiple captions with the same word or construction.
- Humor and wit are welcome but should match the photo's mood.
- If the photo is black and white, add relevant B&W tags where appropriate.
- Never be generic. Every caption should feel written specifically for that image.
- For film photos, lean into the analog aesthetic. For digital, focus on the moment and technique.
- If the user only wants specific platforms, generate only those.
- Write like a human, not a copywriter. **No emdashes (—) anywhere, ever.** No semicolons for drama, no overly polished prose. Use periods, commas, and natural sentence breaks. If you wouldn't say it out loud, don't write it. The middle dot (·) is fine for gear lines on Glass/Flickr/500px only.

### Banned words and phrases
- "doing its thing", "golden hour doing its thing", "light doing its thing" — find a concrete description of what the light/fog/water is actually doing
- "captured" — say "shot", "took", "made" or just describe the scene directly
- "bathed in light" / "drenched in light" / "washed in light" — overused, find a specific alternative
- "timeless" / "fleeting moment" / "frozen in time" — stock photo clichés, never use
- "There's something about..." — vague filler opener, cut it
- "I found myself..." — sounds like a memoir, not a caption
- "Ever wonder..." / any rhetorical question opener — AI filler
- Starting a caption with "The [noun]..." or "A lone [noun]..." — stock photo voice
- "shot on [film/camera]" as a sentence opener — put gear info at the end, not the front

---

## 中文说明

# Photo Captions

当用户分享一张带有背景信息（地点、相机、镜头、胶片、主题、氛围）的照片时，在一次回复中为以下所有平台生成配文。每个平台都有独特的语气和格式。

如果用户指定了器材（机身、镜头、胶片、数码设置），在适当之处加入。不要编造用户未提供的器材细节。

## 平台

### 📸 Instagram
- **语气**：简短、接地气、具体。对场景给出一个有力的观察。跳过诗意——直白地说出你看到或感受到的东西。
- **格式**：1-2 行配文 → 空行 → 器材行（如有提供）→ 空行 → 话题标签。
- **话题标签**：恰好 5 个标签（Instagram 当前上限）。挑选最有影响力的 5 个：优先考虑题材（如 `#filmphotography`）、地点、胶片/器材，以及一个氛围/风格标签。质量优先于数量。

### 📷 Flickr
- **语气**：描述性且耐人寻味。Flickr 的受众欣赏故事和工艺。
- **格式**：标题（纯文本，无 markdown 格式——Flickr 不渲染它），破折号，然后 1-3 句背景/故事。以器材信息结尾。
- **包含**：地点背景，是什么吸引摄影师拍下这一张。用图片随笔的口吻。

### 🐦 X (Twitter)
- **语气**：有力、简洁、冷峻。理想情况下不超过 280 字符。不要话题标签轰炸。
- **格式**：关于这张图片的一句有力的话。如果自然，器材放在末尾。
- **目标**：让人停下滑动的手指。

### 🪟 Glass
- **语气**：摄影师对摄影师。低调、真诚。没有话题标签，没有互动诱饵。
- **格式**：1-3 句。地点和简短观察。器材单独一行，用中间点（·）作分隔符。
- **氛围**：像在摄影漫步时跟朋友聊天。

### 🟦 Tumblr
- **语气**：更有文学性、表现力，稍长一些。Tumblr 欣赏氛围和叙事。
- **格式**：加粗的地点作为标题。2-4 句叙事/感想。器材行。然后是标签。
- **标签**：Tumblr 标签里用空格：`#film photography` 而非 `#filmphotography`。8-12 个标签。

### 🔵 Bluesky
- **语气**：口语化、温暖、有社区意识。和早期 Twitter 类似的气质。
- **格式**：1-2 句，随意但有思考。不超过 300 字符。器材提及可选。
- **不要话题标签**，除非它们带来真正的价值（Bluesky 文化倾向于反话题标签轰炸）。

### 🧵 Threads
- **语气**：随意，与 Instagram 相近但更口语化。把它当作在跟粉丝聊天，而不是策划一个画廊。
- **格式**：1-2 句，放松。如果有趣就提及器材。**不要话题标签。**
- **主题建议**：在配文之后，建议一个最契合该帖的 Threads 主题（单个词或短语，如 "Film Photography"、"Desert Southwest"、"Street Photography"）。格式为：`Topic: [suggestion]`

### 🔢 500px
- **语气**：技术导向、注重工艺。500px 是一个以摄影为先、重视技法的社区。
- **格式**：标题行，然后 1-3 句讲述这张照片——技法、条件、成就这张照片的因素。务必包含完整器材细节。
- **包含**：相机设置、光照条件，或可用时的技法说明。

### 🟠 Reddit
- **语气**：真实、略带自嘲、社区友好。没有自我推销的味道，没有矫饰的语言。
- **格式**：帖子标题（简洁、描述性）+ 含背景和器材的评论正文。
- **标题**：地点或主题 + 方括号里的器材，例如 `Bombay Beach [Canon EOS 1V, Tri-X 400]`。保持朴素和事实性——标题里不要标题党措辞，不要戏剧性形容词。
- **评论**：2-3 句背景/故事。提及相关的 subreddit：胶片用 r/analog，数码用 r/photography，以及 r/streetphotography、r/LandscapePhotography 等。

### 👤 Facebook
- **语气**：私人化、口语化，像在跟亲友分享。最平易近人的口吻。
- **格式**：最多 2-3 句随意的话——保持简短，Facebook 受众不读大段文字。以故事驱动——你在哪里、在做什么、为什么它吸引了你的目光。仅当器材为故事增色时才提及。
- **不要话题标签**（最多 1-2 个）。Facebook 受众在意故事，而非工艺。

### 🎞️ VSCO
- **语气**：极简、诗意、低调。VSCO 是安静的画廊——让图片自己呼吸。
- **格式**：最多 1 行。有时只是一个词或短语。不要话题标签。
- **氛围**：是低语，而非宣告。VSCO 的配文更接近标题，而非描述。说得越少越好。
- **不谈器材**，除非是胶片，即便如此也要含蓄。

### 📝 Substack
- **语气**：叙事性、随笔式、有作者声音。Substack 读者期待散文——这是长文内一张照片的配文，而非社交帖子。
- **格式**：2-4 句，可作为简报中照片下方的内嵌配文文本。背景丰富——你在哪里、你注意到了什么、为什么它留在心里。读起来像杂志图片说明与个人随笔片段的结合。
- **包含**：如果器材为故事增添质感就加入。地点和条件。画面背后的感受，而不只是对它的描述。
- **氛围**：具体、从容、朴实。不要刻意追求文学效果——只说发生了什么以及它为何重要。读者应当感觉自己读到的是真实的故事，而不是一句配文。
- **不要话题标签**，没有互动诱饵，没有行动号召。

### 📌 Pinterest
- **语气**：描述性且可被搜索。Pinterest 是一个发现引擎——把它想成 SEO 与美学的结合。
- **格式**：两部分，均为必需：
  - **标题**：简短、关键词丰富（5-10 词）。格式：`[Subject/Mood] — [Location]` 或 `[Style] [Subject], [Location]`。示例："Desert Road at Dusk, Amboy California" 或 "Film Photography, Mojave Desert Landscape"
  - **描述**：2-3 句描述场景、氛围和风格。自然地融入相关关键词（地点、风格、适用时的胶片、氛围，以及公路旅行、沙漠、美式风情等主题）。
- **目标**：搜索 "desert film photography" 或 "Route 66 aesthetic" 的人应该能找到这个 pin。
- **不要话题标签** — Pinterest 用描述中的关键词进行发现，而非标签。

## 编辑分析

始终与本技能并行运行 `photo-edit-analysis` 技能。生成配文之后，将编辑分析作为单独一节呈现，标题为 **📊 Edit Analysis**。不要跳过，不要等到被要求才做。

## 准则

- 让所有配文都贴合具体的照片内容、地点和氛围。
- 不要在各平台间重复同一句话。每条都应感觉像该社区原生的。
- 不要让多条配文以同一个词或句式开头。
- 欢迎幽默和机智，但应与照片的氛围相匹配。
- 如果照片是黑白的，在适当之处加上相关的 B&W 标签。
- 绝不要泛泛而谈。每条配文都应感觉是专门为那张图片写的。
- 对于胶片照片，倾向于模拟胶片的美学。对于数码，聚焦于瞬间和技法。
- 如果用户只想要特定平台，就只生成那些。
- 像人一样写，而不是像文案。**任何地方、任何时候都不用破折号（—）。** 不为戏剧效果用分号，不用过度雕琢的文笔。使用句号、逗号和自然的断句。如果你不会把它说出口，就别写下来。中间点（·）仅可用于 Glass/Flickr/500px 的器材行。

### 禁用词与短语
- "doing its thing"、"golden hour doing its thing"、"light doing its thing" — 找一个具体的描述，说明光/雾/水实际在做什么
- "captured" — 说 "shot"、"took"、"made"，或直接描述场景
- "bathed in light" / "drenched in light" / "washed in light" — 用滥了，找一个具体的替代说法
- "timeless" / "fleeting moment" / "frozen in time" — 库存图陈词滥调，绝不使用
- "There's something about..." — 含糊的填充式开场，删掉
- "I found myself..." — 听起来像回忆录，不像配文
- "Ever wonder..." / 任何反问式开场 — AI 填充语
- 以 "The [noun]..." 或 "A lone [noun]..." 开头的配文 — 库存图口吻
- 以 "shot on [film/camera]" 作句子开头 — 把器材信息放末尾，而非开头
