---
name: feast
description: |
  文化主题、正宗菜谱、智能购物、惊喜揭晓的综合膳食规划系统。使用时：
  - 计划每周膳食或菜单
  - 生成购物清单
  - 寻求食谱创意或烹饪帮助
  - 回顾过去的膳食或提前计划
  - 让新用户加入餐饮系统
  - 寻找美食灵感或文化美食活动
  - 跟踪饮食目标或营养
  - 管理最爱、失败或用餐历史
description_en: "A comprehensive meal planning system for cultural themes, authentic recipes, smart shopping, and surprise reveals. Use when: - Planning weekly meals or menus - Generating shopping lists - Seeking recipe ideas or cooking help - Reviewing past meals or planning ahead - Onboarding new users to the meal system - Finding food inspiration or cultural food events - Tracking dietary goals or nutrition - Managing favorites, failures, or meal history"
description_ar: "نظام تخطيط وجبات شامل للمواضيع الثقافية والوصفات الأصيلة والتسوق الذكي والكشف المفاجئ. يُستخدم عند: - تخطيط وجبات أو قوائم أسبوعية - إنشاء قوائم تسوق - البحث عن أفكار وصفات أو مساعدة في الطهي - مراجعة الوجبات السابقة أو التخطيط المسبق - إشراك مستخدمين جدد في نظام الوجبات - البحث عن إلهام غذائي أو فعاليات طعام ثقافية - تتبع أهداف النظام الغذائي أو التغذية - إدارة المفضلة أو الفاشلة أو سجل الوجبات"
description_ms: "Sistem perancangan hidangan menyeluruh dengan tema budaya, resipi autentik, beli-belah pintar dan kejutan. Penggunaan: - Rancang hidangan atau menu mingguan - Jana senarai beli-belah - Dapatkan idea resipi atau bantuan memasak - Semak semula hidangan lepas atau rancang lebih awal - Tambah pengguna baharu ke sistem katering - Cari inspirasi makanan atau acara makanan budaya - Jejak matlamat pemakanan atau nutrisi - Urus kegemaran, kegagalan atau sejarah hidangan"
description_vi: "Hệ thống lập kế hoạch bữa ăn tổng hợp gồm chủ đề văn hóa, công thức nấu ăn chính gốc, mua sắm thông minh và tiết lộ bất ngờ. Khi sử dụng: - Lập kế hoạch bữa ăn hoặc thực đơn hàng tuần - Tạo danh sách mua sắm - Tìm ý tưởng công thức hoặc trợ giúp nấu ăn - Xem lại bữa ăn trước hoặc lập kế hoạch trước - Cho người dùng mới tham gia hệ thống ăn uống - Tìm cảm hứng ẩm thực hoặc sự kiện ẩm thực văn hóa - Theo dõi mục tiêu ăn uống hoặc dinh dưỡng - Quản lý mục yêu thích, thất bại hoặc lịch sử bữa ăn"

---

# Feast

A meal planning skill that transforms weekly cooking into a cultural experience.

## Quick Start

1. **New user?** Run onboarding: "Let's set up Feast" or "Onboard me for meal planning"
2. **Returning user?** Check status: "What's the meal plan status?"
3. **Planning day?** Start planning: "Let's plan next week's meals"
4. **Cooking day?** Get reveal: "What's for dinner?"

## Core Files

User data lives in their workspace:

```
workspace/meals/
├── profile.yaml          # User preferences (created during onboarding)
├── history.yaml          # What they've eaten
├── favourites.yaml       # Loved recipes
├── failures.yaml         # Never again
└── weeks/
    └── YYYY-MM-DD.md     # Each week's plan (self-contained)
```

**Note:** Weekly plans are fully self-contained — each day's recipe, theme research, music playlist, and cultural context is embedded directly in the week file. There are no separate recipe or theme files.

## Weekly Cadence

Default schedule (user-configurable):

| Day | Activity | Trigger |
|-----|----------|---------|
| Thursday | Research & draft | "Let's plan next week" |
| Friday | Confirm plan | "Confirm the meal plan" |
| Saturday | Shopping list | "Generate shopping list" |
| Sunday | Shopping | User shops |
| Week | Daily reveals | "What's for dinner?" |
| End of week | Review | "Review this week's meals" |

## Notifications

Feast sends reminders at key moments: planning day, confirmation, shopping list, daily reveals, and week review. These are delivered via cron jobs that spawn isolated agents to send notifications.

### Notification Channels

Users configure their preferred channel in `profile.yaml` under `schedule.notifications.channel`:

| Channel | Delivery Method |
|---------|-----------------|
| `auto` | Delivers to the current session or first available channel |
| `telegram` | Sends via Telegram (requires Telegram channel configured in OpenClaw) |
| `discord` | Sends via Discord (requires Discord channel configured in OpenClaw) |
| `signal` | Sends via Signal (requires Signal channel configured in OpenClaw) |
| `webchat` | Outputs to the chat session |

### Push Notifications (Optional)

For notifications to mobile devices independent of chat channels, users can enable push notifications:

```yaml
schedule:
  notifications:
    push:
      enabled: true
      method: "pushbullet"    # or "ntfy"
```

**Supported methods:**

- **Pushbullet** — Requires the `pushbullet-notify` skill installed separately with API key configured
- **ntfy** — Uses ntfy.sh (or self-hosted); configure topic in profile

Push notifications are sent *in addition to* the primary channel, not instead of it. If push delivery fails, the notification still goes to the primary channel.

### Timing

Notifications are delivered via OpenClaw's cron system with `wakeMode: "next-heartbeat"`. This means notifications arrive within the heartbeat interval (typically up to 1 hour) after the scheduled time. For most meal planning purposes, this slight delay is acceptable.

### Managing Notifications

Users can adjust their notification preferences anytime:

- "Change my Feast notifications to Telegram"
- "Turn off morning hints"
- "Enable Pushbullet notifications"

When updating, remove old cron jobs using stored IDs and create new ones with updated settings.

## Workflows

### Onboarding

Read [references/onboarding.md](references/onboarding.md) for the full flow.

Essential questions:
1. Location (for seasonality, units, stores)
2. Household size & portion needs
3. Week structure (start day, cooking days, cheat day)
4. Dietary requirements & phase
5. Equipment & cooking confidence
6. Preferences (cuisines, spice, budget)

Save to `workspace/meals/profile.yaml`.

### Planning (Thursday)

1. Check user profile
2. Review history (avoid recent repeats)
3. Check upcoming cultural events (see [references/events.md](references/events.md))
4. Check seasonality for location
5. Select 6-7 meals with:
   - Cuisine variety
   - Ingredient overlap
   - Balanced nutrition
   - Mix of quick/involved
6. **For each meal, research and embed:**
   - **The Place:** Identify specific region of origin (drill down to province, city, or area). Research regional context, history, current events. Write an evocative description.
   - **The Dish:** Research authentic recipe from native sources (search in original language). Include origin story, cultural significance, full ingredients and method.
   - **The Soundtrack:** Curate a 1-2 hour playlist with contemporary hits + classic/traditional from the region (see [references/theme-research.md](references/theme-research.md)). Include full tracklist with links.
   - **Setting the Scene:** How to serve, what to drink, atmosphere tips.
7. Draft plan to `workspace/meals/weeks/YYYY-MM-DD.md` (all content embedded in this single file)
8. Present summary (themes only, not full reveals)

### Confirmation (Friday)

1. Present draft plan with themes
2. Allow amendments
3. Mark as confirmed
4. Set up daily reveal reminders

### Shopping List (Saturday)

1. Generate from confirmed plan
2. Optimise:
   - Group by category
   - Combine overlapping ingredients
   - Check pack sizes vs needs
   - Flag seasonal items
3. **Price check key ingredients** (see [references/price-checking.md](references/price-checking.md)):
   - Identify top 3-5 most expensive items (usually proteins, specialty ingredients)
   - Check prices across user's available stores
   - Note current deals, multi-buy offers, loyalty card prices
   - Add price recommendations to the shopping list
   - Suggest shopping strategy (single store or split if savings are significant)
4. Present for review with price guidance
5. Allow amendments
6. Mark as approved

### Daily Reveal

1. Check it's a cooking day
2. Reveal:
   - Full recipe (in user's units)
   - **Theme dossier highlights:**
     - The place: Regional context, history, and character
     - What's happening there now (current news/events from planning time)
     - The dish: Origin story, cultural significance, how it's eaten locally
   - **Curated playlist:**
     - Contemporary hits from the region (what people there listen to now)
     - Classic/traditional music from the region
     - Full tracklist with links (Spotify/YouTube)
     - The vibe and journey the playlist creates
   - Setting the scene: Serving suggestions, drinks pairings, atmosphere tips
3. Optional morning hint for anticipation

### Review (End of Week)

1. For each meal: rating (1-5), notes
2. Update history
3. Identify favourites → add to favourites
4. Identify failures → add to failures
5. Capture improvements for system
6. Save review to week file

## Recipe Regionalisation

All recipes stored in standardised internal units. On output, convert to user's preferred units:

- Temperature: Celsius / Fahrenheit / Gas Mark
- Weight: Metric (g/kg) / Imperial (oz/lb)
- Volume: Metric (ml/L) / Cups

See [references/conversions.md](references/conversions.md).

## Authenticity Guidelines

When researching cuisines:
1. Search in the original language where possible
2. Look for recipes from native sources, not just English food blogs
3. **Identify the specific region of origin** — not just "Thai food" but "Northern Thai, Chiang Mai style"
4. **Research music that's actually from the region:**
   - Find contemporary hits (what's charting there now)
   - Find classic/traditional music (legendary artists from the region)
   - Build a curated 1-2 hour playlist — not generic Spotify searches
   - See [references/theme-research.md](references/theme-research.md) for guidance
5. **Research the region itself** — history, current events, social context, what it's famous for
6. Note cultural context and any associated events
7. Respect dietary traditions (e.g., no pork in Middle Eastern themes)
8. **Embed everything in the week plan** — recipes, themes, music, and context all go in the single week file

See [references/cuisines/](references/cuisines/) for per-cuisine guides.

## Templates

- [templates/profile.yaml](templates/profile.yaml) — User profile
- [templates/week.md](templates/week.md) — Weekly plan with embedded recipes, themes, music, and shopping list
- [templates/shopping-list.md](templates/shopping-list.md) — Standalone shopping list format (for reference; usually embedded in week)

## References

- [references/onboarding.md](references/onboarding.md) — User onboarding guide
- [references/theme-research.md](references/theme-research.md) — How to research cultural themes and curate music
- [references/price-checking.md](references/price-checking.md) — Smart shopping and price comparison guidance
- [references/events.md](references/events.md) — Cultural events calendar for themed planning
- [references/nutrition.md](references/nutrition.md) — Dietary phases and balanced meal guidance
- [references/conversions.md](references/conversions.md) — Unit conversion tables
- [references/cuisines/](references/cuisines/) — Per-cuisine research guides
- [references/seasonality/](references/seasonality/) — Regional seasonal produce

## Scripts

### History Tracking

After a meal is revealed and cooked, update history:

```bash
python scripts/update-history.py \
    --meals-dir ~/.openclaw/workspace/meals \
    --date 2026-02-03 \
    --name "Thai Green Curry" \
    --cuisine "Thai" \
    --region "Central Thailand" \
    --week-file "2026-02-02.md" \
    --rating 4 \
    --notes "Great, maybe more chilli next time"
```

This updates `history.yaml` and recalculates statistics automatically.

When doing the daily reveal, after the user confirms they've cooked and optionally rated the meal, run this script to keep history current.

## Health & Nutrition

- Track calories per meal if user has a target
- Ensure weekly variety across food groups
- Respect dietary phases (weight loss = deficit, etc.)
- Flag any nutritional concerns

See [references/nutrition.md](references/nutrition.md).

## Seasonal Awareness

Check seasonality for user's location before suggesting ingredients. Seasonal produce is:
- Better quality
- Often cheaper
- More environmentally responsible

Not every ingredient needs to be in season, but prefer seasonal when possible.

See [references/seasonality/](references/seasonality/) for regional guides.

---

## 中文说明

# Feast

一个将每周烹饪转变为文化体验的膳食规划技能。

## 快速开始

1. **新用户？** 运行引导："Let's set up Feast" 或 "Onboard me for meal planning"
2. **回访用户？** 检查状态："What's the meal plan status?"
3. **规划日？** 开始规划："Let's plan next week's meals"
4. **烹饪日？** 获取揭晓："What's for dinner?"

## 核心文件

用户数据存放在他们的工作区中：

```
workspace/meals/
├── profile.yaml          # User preferences (created during onboarding)
├── history.yaml          # What they've eaten
├── favourites.yaml       # Loved recipes
├── failures.yaml         # Never again
└── weeks/
    └── YYYY-MM-DD.md     # Each week's plan (self-contained)
```

**注意：** 每周计划是完全自包含的 — 每天的食谱、主题研究、音乐播放列表和文化背景都直接嵌入在周文件中。没有单独的食谱或主题文件。

## 每周节奏

默认日程（用户可配置）：

| 日 | 活动 | 触发 |
|-----|----------|---------|
| 周四 | 研究与起草 | "Let's plan next week" |
| 周五 | 确认计划 | "Confirm the meal plan" |
| 周六 | 购物清单 | "Generate shopping list" |
| 周日 | 购物 | 用户购物 |
| 整周 | 每日揭晓 | "What's for dinner?" |
| 周末 | 回顾 | "Review this week's meals" |

## 通知

Feast 在关键时刻发送提醒：规划日、确认、购物清单、每日揭晓和每周回顾。这些通过生成隔离代理来发送通知的 cron 任务进行投递。

### 通知渠道

用户在 `profile.yaml` 的 `schedule.notifications.channel` 下配置他们偏好的渠道：

| 渠道 | 投递方式 |
|---------|-----------------|
| `auto` | 投递到当前会话或第一个可用渠道 |
| `telegram` | 通过 Telegram 发送（需要在 OpenClaw 中配置 Telegram 渠道） |
| `discord` | 通过 Discord 发送（需要在 OpenClaw 中配置 Discord 渠道） |
| `signal` | 通过 Signal 发送（需要在 OpenClaw 中配置 Signal 渠道） |
| `webchat` | 输出到聊天会话 |

### 推送通知（可选）

为了将通知发送到独立于聊天渠道的移动设备，用户可以启用推送通知：

```yaml
schedule:
  notifications:
    push:
      enabled: true
      method: "pushbullet"    # or "ntfy"
```

**支持的方法：**

- **Pushbullet** — 需要单独安装 `pushbullet-notify` 技能并配置 API 密钥
- **ntfy** — 使用 ntfy.sh（或自托管）；在个人资料中配置主题

推送通知是*在主渠道之外额外*发送的，而非取代主渠道。如果推送投递失败，通知仍会发送到主渠道。

### 时机

通知通过 OpenClaw 的 cron 系统以 `wakeMode: "next-heartbeat"` 投递。这意味着通知会在预定时间之后的心跳间隔内（通常最多 1 小时）到达。对于大多数膳食规划目的而言，这种轻微延迟是可以接受的。

### 管理通知

用户可以随时调整通知偏好：

- "Change my Feast notifications to Telegram"
- "Turn off morning hints"
- "Enable Pushbullet notifications"

更新时，使用存储的 ID 移除旧的 cron 任务，并使用更新后的设置创建新任务。

## 工作流

### 引导（Onboarding）

完整流程请阅读 [references/onboarding.md](references/onboarding.md)。

必要问题：
1. 位置（用于季节性、单位、商店）
2. 家庭规模和份量需求
3. 周结构（起始日、烹饪日、放纵日）
4. 饮食要求和阶段
5. 设备和烹饪自信度
6. 偏好（菜系、辣度、预算）

保存到 `workspace/meals/profile.yaml`。

### 规划（周四）

1. 检查用户个人资料
2. 回顾历史（避免近期重复）
3. 检查即将到来的文化活动（参见 [references/events.md](references/events.md)）
4. 检查所在位置的季节性
5. 选择 6-7 餐，具备：
   - 菜系多样性
   - 食材重叠
   - 均衡营养
   - 快捷/费工的搭配
6. **对于每一餐，研究并嵌入：**
   - **地点：** 确定具体的起源地区（深入到省、市或区域）。研究区域背景、历史、时事。撰写一段引人入胜的描述。
   - **菜肴：** 从本土来源研究正宗食谱（用原始语言搜索）。包括起源故事、文化意义、完整食材和方法。
   - **配乐：** 策划一个 1-2 小时的播放列表，包含当代热门曲目 + 该地区的经典/传统音乐（参见 [references/theme-research.md](references/theme-research.md)）。包含带链接的完整曲目列表。
   - **营造氛围：** 如何上菜、喝什么、氛围提示。
7. 起草计划到 `workspace/meals/weeks/YYYY-MM-DD.md`（所有内容嵌入在这单一文件中）
8. 呈现摘要（仅主题，不是完整揭晓）

### 确认（周五）

1. 呈现带主题的草案计划
2. 允许修改
3. 标记为已确认
4. 设置每日揭晓提醒

### 购物清单（周六）

1. 从已确认的计划生成
2. 优化：
   - 按类别分组
   - 合并重叠食材
   - 检查包装规格与需求
   - 标记季节性物品
3. **关键食材价格检查**（参见 [references/price-checking.md](references/price-checking.md)）：
   - 识别最贵的 3-5 个物品（通常是蛋白质、特色食材）
   - 在用户可用的商店中检查价格
   - 记录当前优惠、多买优惠、会员卡价格
   - 将价格建议添加到购物清单
   - 建议购物策略（单店或在节省可观时分店购买）
4. 呈现以供审查，附带价格指导
5. 允许修改
6. 标记为已批准

### 每日揭晓

1. 检查是否为烹饪日
2. 揭晓：
   - 完整食谱（使用用户的单位）
   - **主题档案要点：**
     - 地点：区域背景、历史和特色
     - 那里现在正在发生什么（来自规划时的时事新闻/活动）
     - 菜肴：起源故事、文化意义、当地如何食用
   - **精选播放列表：**
     - 该地区的当代热门曲目（那里的人现在听什么）
     - 该地区的经典/传统音乐
     - 带链接的完整曲目列表（Spotify/YouTube）
     - 播放列表营造的氛围和旅程
   - 营造氛围：上菜建议、饮品搭配、氛围提示
3. 可选的晨间提示以增添期待感

### 回顾（周末）

1. 对于每一餐：评分（1-5）、备注
2. 更新历史
3. 识别最爱 → 添加到 favourites
4. 识别失败 → 添加到 failures
5. 捕捉系统改进点
6. 将回顾保存到周文件

## 食谱区域化

所有食谱以标准化的内部单位存储。输出时，转换为用户偏好的单位：

- 温度：摄氏 / 华氏 / 燃气标号
- 重量：公制（g/kg）/ 英制（oz/lb）
- 容积：公制（ml/L）/ 杯

参见 [references/conversions.md](references/conversions.md)。

## 正宗性准则

研究菜系时：
1. 尽可能用原始语言搜索
2. 寻找来自本土来源的食谱，而不只是英文美食博客
3. **确定具体的起源地区** — 不只是 "Thai food" 而是 "Northern Thai, Chiang Mai style"
4. **研究真正来自该地区的音乐：**
   - 找到当代热门曲目（那里现在的排行榜）
   - 找到经典/传统音乐（该地区的传奇艺术家）
   - 构建一个精选的 1-2 小时播放列表 — 而非通用的 Spotify 搜索
   - 指导请参见 [references/theme-research.md](references/theme-research.md)
5. **研究该地区本身** — 历史、时事、社会背景、它以什么闻名
6. 记录文化背景和任何相关活动
7. 尊重饮食传统（例如，中东主题中不用猪肉）
8. **将所有内容嵌入周计划** — 食谱、主题、音乐和背景都放在单一周文件中

每种菜系的指南请参见 [references/cuisines/](references/cuisines/)。

## 模板

- [templates/profile.yaml](templates/profile.yaml) — 用户个人资料
- [templates/week.md](templates/week.md) — 带嵌入式食谱、主题、音乐和购物清单的每周计划
- [templates/shopping-list.md](templates/shopping-list.md) — 独立购物清单格式（供参考；通常嵌入在周文件中）

## 参考

- [references/onboarding.md](references/onboarding.md) — 用户引导指南
- [references/theme-research.md](references/theme-research.md) — 如何研究文化主题并策划音乐
- [references/price-checking.md](references/price-checking.md) — 智能购物和价格比较指导
- [references/events.md](references/events.md) — 主题规划的文化活动日历
- [references/nutrition.md](references/nutrition.md) — 饮食阶段和均衡膳食指导
- [references/conversions.md](references/conversions.md) — 单位换算表
- [references/cuisines/](references/cuisines/) — 每种菜系的研究指南
- [references/seasonality/](references/seasonality/) — 区域时令农产品

## 脚本

### 历史跟踪

在一餐被揭晓并烹饪后，更新历史：

```bash
python scripts/update-history.py \
    --meals-dir ~/.openclaw/workspace/meals \
    --date 2026-02-03 \
    --name "Thai Green Curry" \
    --cuisine "Thai" \
    --region "Central Thailand" \
    --week-file "2026-02-02.md" \
    --rating 4 \
    --notes "Great, maybe more chilli next time"
```

这会更新 `history.yaml` 并自动重新计算统计数据。

在进行每日揭晓时，在用户确认他们已烹饪并可选地对餐食评分后，运行此脚本以保持历史最新。

## 健康与营养

- 如果用户有目标，跟踪每餐卡路里
- 确保每周跨食物类别的多样性
- 尊重饮食阶段（减重 = 热量赤字等）
- 标记任何营养隐患

参见 [references/nutrition.md](references/nutrition.md)。

## 季节意识

在建议食材之前，检查用户所在位置的季节性。时令农产品：
- 质量更好
- 通常更便宜
- 更环保

并非每种食材都需要当季，但尽可能优先选择时令。

区域指南请参见 [references/seasonality/](references/seasonality/)。
