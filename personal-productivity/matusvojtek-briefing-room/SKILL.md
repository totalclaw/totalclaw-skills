---
name: Briefing Room
description: |
  每日新闻简报生成器 — 生成对话式广播主持人风格的音频简报 + DOCX 文档，涵盖天气、X/Twitter 趋势、网络趋势、世界新闻、政治、科技、当地新闻、体育、市场和加密货币。仅 macOS（使用 Apple TTS 和 afplay）。当用户请求新闻简报、早间简报、每日更新或类似内容时使用。
description_en: "Daily news briefing generator — produces a conversational broadcast-host-style audio briefing + DOCX document covering weather, X/Twitter trends, web trends, world news, politics, tech, local news, sports, markets, and crypto. macOS only (uses Apple TTS and afplay). Use when the user requests a news briefing, morning briefing, daily update, or similar."
description_ar: "مولّد النشرة الإخبارية اليومية — يولّد نشرة صوتية بأسلوب مذيع إذاعي حواري + مستند DOCX يغطي الطقس واتجاهات X/Twitter واتجاهات الويب والأخبار العالمية والسياسة والتقنية والأخبار المحلية والرياضة والأسواق والعملات المشفرة. macOS فقط (باستخدام Apple TTS وafplay). يُستخدم عندما يطلب المستخدم نشرة إخبارية أو موجز صباحي أو تحديثًا يوميًا أو ما شابه."
description_ms: "Penjana taklimat berita harian — menjana taklimat audio gaya penyampai radio Sembang + dokumen DOCX, merangkumi cuaca, trend X/Twitter, trend internet, berita dunia, politik, teknologi, berita tempatan, sukan, pasaran dan mata wang kripto. Hanya macOS (menggunakan Apple TTS dan afplay). Digunakan apabila pengguna meminta taklimat berita, taklimat pagi, kemas kini harian atau seumpamanya."
description_vi: "Trình tạo bản tin hàng ngày — tạo bản tin âm thanh theo phong cách người dẫn chương trình phát thanh kiểu Trò chuyện + tài liệu DOCX, bao gồm thời tiết, xu hướng X/Twitter, xu hướng mạng, tin tức thế giới, chính trị, công nghệ, tin tức địa phương, thể thao, thị trường và tiền mã hóa. Chỉ macOS (sử dụng Apple TTS và afplay). Sử dụng khi người dùng yêu cầu bản tin, bản tin buổi sáng, cập nhật hàng ngày hoặc nội dung tương tự."
metadata:
  {
    "openclaw":
      {
        "emoji": "📻",
        "requires": { "bins": ["curl"] }
      }
  }
---

# Briefing Room 📻

**Your personal daily news briefing — audio + document.**

On demand, research and compose a comprehensive ~10 minute news briefing in a conversational radio-host style. Output: audio file (MP3) + formatted document (DOCX).

### 💸 100% Free

- **No subscriptions, API keys, or paid services**
- Uses free public APIs (Open-Meteo weather, Coinbase prices, Google Trends RSS), web search, and local TTS
- TTS is fully local, no keys needed: MLX-Audio Kokoro (English) or Apple `say` (any language)
- Reads/writes: `~/.briefing-room/config.json` (settings) and `~/Documents/Briefing Room/` (output)

## First-Run Setup

On first use, check if `~/.briefing-room/config.json` exists. If not, run:

```bash
python3 SKILL_DIR/scripts/config.py init
```

This creates default config. The user can customize:
- **Location** — city, latitude, longitude, timezone (for weather)
- **Language** — `en`, `sk`, `de`, etc.
- **Voices** — per-language TTS engine and voice selection
- **Sections** — which news sections to include
- **Output folder** — where briefings are saved

Show setup status:
```bash
python3 SKILL_DIR/scripts/config.py status
```

## Quick Start

When user asks for a briefing (e.g. "give me a briefing", "morning update", "what's happening today"):

1. Check config exists (run setup if not)
2. Play notification sound: `afplay /System/Library/Sounds/Blow.aiff &`
3. Spawn a sub-agent with the full pipeline task **immediately**
4. Reply: "📻 Briefing Room is firing up — gathering today's news. I'll ping you when it's ready!"
5. **DO NOT BLOCK** — spawn and move on instantly

**Language override:** If user says "po slovensky", "v slovenčine", "auf deutsch", "en français", etc. → pass that to the sub-agent. Otherwise use the configured default language. Any language macOS supports will work — the agent writes the script in that language and TTS auto-detects a matching voice.

### Spawn Command

```
sessions_spawn(
  task="<full pipeline instructions — see below>",
  label="briefing-room",
  runTimeoutSeconds=600,
  cleanup="delete"
)
```

The task message should include ALL the pipeline steps below so the sub-agent is fully self-contained. **Replace all `SKILL_DIR` references with the actual absolute path to this skill's directory.**

**Host name:** Read `host.name` from config. If empty, use your own agent name (from your identity). Pass it to the sub-agent as the radio host name (e.g. "Good morning, I'm Jackie, and this is your Briefing Room...").

## Configuration

Config file: `~/.briefing-room/config.json`

Read values:
```bash
python3 SKILL_DIR/scripts/config.py get location.city
python3 SKILL_DIR/scripts/config.py get language
python3 SKILL_DIR/scripts/config.py get voices.en.mlx_voice
```

Set values:
```bash
python3 SKILL_DIR/scripts/config.py set location.city "Vienna"
python3 SKILL_DIR/scripts/config.py set location.latitude 48.21
python3 SKILL_DIR/scripts/config.py set location.longitude 16.37
python3 SKILL_DIR/scripts/config.py set language "de"
```

### Key Config Options

| Key | Default | Description |
|-----|---------|-------------|
| `location.city` | Bratislava | City name for weather + local news |
| `location.latitude` | 48.15 | Weather API latitude |
| `location.longitude` | 17.11 | Weather API longitude |
| `location.timezone` | Europe/Bratislava | Timezone for weather API |
| `language` | en | Default briefing language |
| `output.folder` | ~/Documents/Briefing Room | Output directory |
| `audio.enabled` | true | Generate audio |
| `audio.format` | mp3 | Audio format (mp3, wav, aiff) |
| `audio.tts_engine` | auto | TTS engine (auto, mlx, kokoro, builtin) |
| `sections` | all 11 (see below) | Which sections to include |
| `host.name` | (empty = agent name) | Radio host name for the briefing |
| `trends.regions` | united-states,united-kingdom, | X/Twitter trend regions (comma-separated, trailing comma = worldwide) |
| `webtrends.regions` | US,GB, | Google Trends regions (ISO codes, trailing comma = worldwide) |

### Voice Configuration Per Language

Each language can have its own TTS engine and voice:

```json
{
  "voices": {
    "en": {
      "engine": "mlx",
      "mlx_voice": "af_heart",
      "mlx_voice_blend": {"af_heart": 0.6, "af_sky": 0.4},
      "builtin_voice": "Samantha",
      "speed": 1.05
    },
    "sk": {
      "engine": "builtin",
      "builtin_voice": "Laura (Enhanced)",
      "builtin_rate": 220
    },
    "de": {
      "engine": "builtin",
      "builtin_voice": "Petra (Premium)",
      "builtin_rate": 200
    }
  }
}
```

**Engine priority (when `auto`):**
- English: mlx → kokoro → builtin
- Other languages: builtin (Apple TTS has good multilingual voices)

Users can add any language by adding a voices entry + a matching `builtin_voice` from `say -v '?'`.

## Output Structure

```
~/Documents/Briefing Room/YYYY-MM-DD/
├── briefing-YYYY-MM-DD-HHMM.docx    # Formatted document
└── briefing-YYYY-MM-DD-HHMM.mp3     # Audio briefing (~10 min)
```

**Do NOT save the .md working file in the output folder.** Use `/tmp/` for working files, delete after.

## Full Pipeline

### Step 0: Setup

```bash
# Read config
CITY=$(python3 SKILL_DIR/scripts/config.py get location.city)
LAT=$(python3 SKILL_DIR/scripts/config.py get location.latitude)
LON=$(python3 SKILL_DIR/scripts/config.py get location.longitude)
TZ=$(python3 SKILL_DIR/scripts/config.py get location.timezone)
LANG=$(python3 SKILL_DIR/scripts/config.py get language)
OUTPUT_FOLDER=$(python3 SKILL_DIR/scripts/config.py get output.folder)

DATE=$(date +%Y-%m-%d)
TIMESTAMP=$(date +%Y-%m-%d-%H%M)
OUTPUT_DIR="$OUTPUT_FOLDER/$DATE"
mkdir -p "$OUTPUT_DIR"
```

### Step 1: Gather Data — Weather

Use the configured location coordinates:

```bash
# Current weather
TZ_ENC="${TZ/\//%2F}"
BASE="https://api.open-meteo.com/v1/forecast"
CURRENT="temperature_2m,relative_humidity_2m"
CURRENT="$CURRENT,apparent_temperature,precipitation"
CURRENT="$CURRENT,weather_code,wind_speed_10m"
curl -s "$BASE?latitude=$LAT&longitude=$LON\
&current=$CURRENT&timezone=$TZ_ENC"

# 7-day forecast
DAILY="temperature_2m_max,temperature_2m_min"
DAILY="$DAILY,precipitation_sum,weather_code"
curl -s "$BASE?latitude=$LAT&longitude=$LON\
&daily=$DAILY&timezone=$TZ_ENC"
```

Or use the helper: `bash SKILL_DIR/scripts/briefing.sh weather`

Map `weather_code` to descriptions:
- 0: Clear sky ☀️
- 1-3: Partly cloudy ⛅
- 45-48: Fog 🌫️
- 51-55: Drizzle 🌦️
- 61-65: Rain 🌧️
- 71-75: Snow ❄️
- 80-82: Rain showers 🌦️
- 95-99: Thunderstorm ⛈️

### Step 2: Gather Data — News (Web Search)

Use `web_search` tool for each section. Add current date to queries for freshness. Use the configured `$CITY` for local news.

**X/Twitter Trends (from getdaytrends.com — real-time, no API key):**
```bash
bash SKILL_DIR/scripts/briefing.sh trends
```
This fetches top 25 trends from US, UK, and Worldwide. Use the output to:
- Identify the most interesting/newsworthy trends (skip generic ones like "Good Tuesday", "Taco Tuesday")
- Filter out non-Latin script trends unless they're globally significant
- Pick ~5-10 trends that overlap across regions or seem newsworthy
- Use `web_search` to get context on the top trends you selected

**Web Trends (from Google Trends RSS — what people are searching):**
```bash
bash SKILL_DIR/scripts/briefing.sh webtrends
```
This fetches trending Google searches from US, UK, and Worldwide with:
- Search term and approximate traffic volume
- Top news headline explaining why it's trending
Use this data for the Web Trends section. The headlines already provide context — no extra searching needed for most items.

**World News:**
```
web_search("top world news today {date}", count=8)
web_search("breaking news today", count=5)
```

**Politics:**
```
web_search("US politics news today {date}", count=5)
web_search("EU politics news today {date}", count=5)
web_search("geopolitics news today", count=5)
```

**⚠️ Source diversity:** All sources have bias. For balanced reporting:
- Search the same story with different framing
- Present what happened factually, note what each side says
- Don't adopt any outlet's framing as truth
- Stick to verifiable facts: numbers, dates, quotes, actions

**Tech & AI:**
```
web_search("tech news today {date}", count=5)
web_search("AI artificial intelligence news today {date}", count=5)
```

**Local news** (based on configured city):
```
web_search("$CITY news today {date}", count=5)
```
Also search in the configured language if not English:
```
web_search("$CITY [news today] in $LANG {date}", count=5)
```
Examples:
- Slovak: `"Bratislava správy dnes"`
- German: `"Wien Nachrichten heute"`
- Czech: `"Praha zprávy dnes"`

**Sports:**
```
web_search("sports news today {date}", count=5)
web_search("football soccer results today", count=5)
```

### Step 3: Gather Data — Markets & Crypto (APIs + Search)

```bash
# Or use helper:
bash SKILL_DIR/scripts/briefing.sh crypto
```

```bash
curl -s "https://api.coinbase.com/v2/prices/BTC-USD/spot"
curl -s "https://api.coinbase.com/v2/prices/ETH-USD/spot"
curl -s "https://api.coinbase.com/v2/prices/SOL-USD/spot"
curl -s "https://api.coinbase.com/v2/prices/XRP-USD/spot"
```

```
web_search("S&P 500 Dow Jones Nasdaq today {date}", count=5)
web_search("stock market today movers {date}", count=5)
web_search("gold price silver price today", count=3)
web_search("crypto market today {date}", count=5)
```

### Step 4: Compose the Briefing Script

Write as a **conversational radio-host monologue**.

**Style guidelines:**
- Write like a smart, engaging radio host — NOT a list of headlines
- **Use the host name** — introduce yourself: "Good morning, I'm [host name], and this is your Briefing Room for [date]..."
- Sprinkle the name naturally throughout (sign-off, transitions) — don't overdo it
- Do NOT start markdown with a `# Title` header — pandoc adds title from metadata
- Connect stories with transitions
- Add context: "here's why this matters"
- **Stay neutral and balanced** — report facts, present sides, let listener decide
- Target ~2,500-3,500 words for ~10 minutes
- No emojis in the script (break TTS)
- Write out numbers/abbreviations for TTS:
  - "$96,500" → "ninety-six thousand five hundred dollars"
  - "S&P 500" → "S and P 500"
  - "BTC" → "Bitcoin"
  - "°C" → "degrees celsius"

**If language is not English**, write the entire script in that language.

**Section order:**
1. **Opening** — Date, quick teaser of top stories
2. **Weather** — Current + week outlook for configured city
3. **Trending on X** — What's hot on X/Twitter
4. **Web Trends** — What people are searching (Google Trends)
5. **World** — Top 3-5 global stories
6. **Politics** — US, EU, geopolitics
7. **Tech & AI** — Launches, breakthroughs
8. **Local** — News for configured city/country
9. **Sports** — Headlines, results
10. **Markets** — S&P 500, Dow, Nasdaq, movers
11. **Crypto & Commodities** — BTC, ETH, alts, gold, silver
12. **This Day in History** — 1-2 interesting events that happened on this date
13. **Closing** — Wrap-up, sign-off

**This Day in History:** No research needed — use your own knowledge. Pick 1-2 interesting, surprising, or fun events that happened on today's date. Mix it up: science, culture, politics, weird stuff. Keep it conversational: "And before I let you go — did you know that on this day in 1996..."

Only include sections from the configured `sections` list. Skip sections the user has removed.

Save as `/tmp/briefing_draft_$TIMESTAMP.md` (working file).

**For the markdown**, include:
- Section headers with emojis: `## 🌤️ Weather`, `## 🌍 World`, `## 📜 This Day in History`, etc.
- Source links after key facts
- Key data in bold

### Step 5: Generate DOCX

```bash
pandoc "/tmp/briefing_draft_$TIMESTAMP.md" \
  -o "$OUTPUT_DIR/briefing-$TIMESTAMP.docx" \
  --metadata title="Briefing Room - $DATE"
```

If pandoc is not available, skip DOCX and note it.

### Step 6: Generate Audio

Read the config to determine TTS engine and voice for the current language.

**MLX-Audio (English, or if configured for language):**

```bash
python3 SKILL_DIR/scripts/config.py get voices.$LANG.engine
# → if "mlx":
```

```python
import os, re, glob, json, subprocess
from datetime import datetime

timestamp = datetime.now().strftime("%Y-%m-%d-%H%M")  # must match TIMESTAMP from Step 0

# Read config
config_path = os.path.expanduser("~/.briefing-room/config.json")
with open(config_path) as f:
    config = json.load(f)

lang = config.get("language", "en")
voices = config.get("voices", {})
voice_cfg = voices.get(lang, voices.get("en", {}))

# Read and strip markdown from draft
with open(f"/tmp/briefing_draft_{timestamp}.md", "r") as f:
    text = f.read()
text = re.sub(r'#+ ', '', text)
text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
text = re.sub(r'\*([^*]+)\*', r'\1', text)
text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
text = re.sub(r'---+', '', text)
text = re.sub(r'\n{3,}', '\n\n', text)

# Resolve voice
blend = voice_cfg.get("mlx_voice_blend")
voice = voice_cfg.get("mlx_voice", "af_heart")
if blend:
    model = config.get("mlx_audio", {}).get("model", "mlx-community/Kokoro-82M-bf16")
    model_slug = model.replace("/", "--")
    cache_dir = os.path.expanduser(f"~/.cache/huggingface/hub/models--{model_slug}")
    parts = []
    for v, w in sorted(blend.items(), key=lambda x: -x[1]):
        parts.append(f"{v}_{int(w * 100)}")
    blend_name = "_".join(parts) + ".safetensors"
    matches = glob.glob(os.path.join(cache_dir, "snapshots/*/voices", blend_name))
    if matches:
        voice = matches[0]

speed = voice_cfg.get("speed", 1.05)
lang_code = config.get("mlx_audio", {}).get("lang_code", "a")

# Find MLX-Audio
mlx_path = config.get("mlx_audio", {}).get("path", "")
if not mlx_path:
    for p in ["~/.openclaw/tools/mlx-audio", "~/.local/share/mlx-audio"]:
        ep = os.path.expanduser(p)
        if os.path.exists(os.path.join(ep, ".venv/bin/python3")):
            mlx_path = ep
            break

# Generate via subprocess (uses MLX-Audio's venv)
python_bin = os.path.join(mlx_path, ".venv/bin/python3")
# ... generate_audio call with resolved voice, speed, lang_code
```

**Built-in Apple TTS (any language):**

If there's no voice configured for the language, auto-detect one:
```bash
# Try to get configured voice, fall back to auto-detect
VOICE=$(python3 SKILL_DIR/scripts/config.py get voices.$LANG.builtin_voice)
if [ "$VOICE" = "None" ] || [ -z "$VOICE" ]; then
    # Auto-detect: match locale (e.g. sk_SK, de_DE, fr_FR)
    # Prefer Enhanced/Premium voices, fall back to any
    VOICE=$(say -v '?' | grep "${LANG}_" \
      | grep -i "Enhanced\|Premium" | head -1 \
      | sed 's/ *[a-z][a-z]_[A-Z][A-Z].*//' | xargs)
    [ -z "$VOICE" ] && VOICE=$(say -v '?' \
      | grep "${LANG}_" | head -1 \
      | sed 's/ *[a-z][a-z]_[A-Z][A-Z].*//' | xargs)
fi
RATE=$(python3 SKILL_DIR/scripts/config.py get voices.$LANG.builtin_rate)
# Strip markdown for TTS
DRAFT="/tmp/briefing_draft_$TIMESTAMP.md"
TTS_TXT="/tmp/briefing_tts_$TIMESTAMP.txt"
sed -E 's/#+//g; s/\*+//g; s/\[([^]]*)\]\([^)]*\)/\1/g' \
  "$DRAFT" > "$TTS_TXT"
say -v "$VOICE" ${RATE:+-r $RATE} \
  -o "$OUTPUT_DIR/briefing-$TIMESTAMP.aiff" \
  -f "$TTS_TXT"
rm -f "/tmp/briefing_tts_$TIMESTAMP.txt"
```

**Kokoro PyTorch (fallback):**

Similar to MLX but uses PyTorch backend. See TubeScribe skill for Kokoro usage patterns.

### Step 6b: Convert to MP3

```bash
# Find the raw audio file (MLX outputs .wav, Apple TTS outputs .aiff)
RAW=""
for ext in wav aiff; do
    if [ -f "$OUTPUT_DIR/briefing-$TIMESTAMP.$ext" ]; then
        RAW="$OUTPUT_DIR/briefing-$TIMESTAMP.$ext"
        break
    fi
done

if [ -n "$RAW" ]; then
    ffmpeg -y \
      -i "$RAW" \
      -codec:a libmp3lame -qscale:a 2 \
      "$OUTPUT_DIR/briefing-$TIMESTAMP.mp3"
    if [ -s "$OUTPUT_DIR/briefing-$TIMESTAMP.mp3" ]; then
        rm "$RAW"
    fi
fi
```

### Step 6c: Cleanup

```bash
rm -f "/tmp/briefing_draft_$TIMESTAMP.md"
```

### Step 7: Open Output Folder

```bash
open "$OUTPUT_DIR"
```

**Do NOT auto-play.** Briefings are long and need playback controls.

### Step 8: Report

Report back with:
- Date and language of briefing
- Sections covered
- Top 3-4 headlines
- Audio duration
- File locations

## Helper Script

```bash
bash SKILL_DIR/scripts/briefing.sh setup     # Check dependencies + config
bash SKILL_DIR/scripts/briefing.sh weather    # Fetch weather (uses config location)
bash SKILL_DIR/scripts/briefing.sh trends     # Fetch X/Twitter trends (US + UK + Worldwide)
bash SKILL_DIR/scripts/briefing.sh webtrends  # Fetch Google Trends (US + UK + Worldwide)
bash SKILL_DIR/scripts/briefing.sh crypto     # Fetch crypto prices
bash SKILL_DIR/scripts/briefing.sh open       # Open today's folder
bash SKILL_DIR/scripts/briefing.sh list       # List all briefings
bash SKILL_DIR/scripts/briefing.sh clean      # Remove briefings >30 days old
bash SKILL_DIR/scripts/briefing.sh config     # Show raw config JSON
```

## Tips

- Full pipeline takes 3-5 minutes (research + composition + TTS)
- For shorter briefing, say "quick briefing" — cover top 3 sections only
- If markets are closed (weekend/holiday), note it and skip detailed data
- The agent IS the intelligence — read search results, compose the script, decide what matters
- Users can add new languages by adding a `voices` entry + installing the voice via `say -v '?'`

## Dependencies

**Required:**
- `curl` — API calls (built into macOS)
- `web_search` tool — News research (OpenClaw built-in)

**Recommended:**
- MLX-Audio Kokoro — fast English TTS
- `pandoc` — DOCX generation: `brew install pandoc`
- `ffmpeg` — MP3 conversion: `brew install ffmpeg`

**Built-in (macOS):**
- Apple `say` — multilingual TTS (always available as fallback)

## Error Handling

| Issue | Action |
|-------|--------|
| No config file | Run `python3 SKILL_DIR/scripts/config.py init` |
| API timeout | Retry once, skip that source, note it |
| Web search empty | Try alternative query, note gaps |
| TTS fails | Fall back to Apple `say` (always available) |
| Pandoc not found | Skip DOCX, deliver MP3 only |
| No internet | Cannot generate — inform user |

---

## 中文说明

# Briefing Room 📻

**你的个人每日新闻简报——音频 + 文档。**

按需研究并撰写一份约 10 分钟、对话式广播主持人风格的全面新闻简报。输出：音频文件（MP3）+ 格式化文档（DOCX）。

### 💸 100% 免费

- **无订阅、无 API 密钥、无付费服务**
- 使用免费公共 API（Open-Meteo 天气、Coinbase 价格、Google Trends RSS）、网络搜索和本地 TTS
- TTS 完全在本地运行，无需密钥：MLX-Audio Kokoro（英语）或 Apple `say`（任意语言）
- 读写：`~/.briefing-room/config.json`（设置）和 `~/Documents/Briefing Room/`（输出）

## 首次运行设置

首次使用时，检查 `~/.briefing-room/config.json` 是否存在。如果不存在，运行：

```bash
python3 SKILL_DIR/scripts/config.py init
```

这会创建默认配置。用户可以自定义：
- **位置** — 城市、纬度、经度、时区（用于天气）
- **语言** — `en`、`sk`、`de` 等
- **声音** — 每种语言的 TTS 引擎和声音选择
- **板块** — 要包含哪些新闻板块
- **输出文件夹** — 简报的保存位置

显示设置状态：
```bash
python3 SKILL_DIR/scripts/config.py status
```

## 快速开始

当用户请求简报时（例如“给我一份简报”、“早间更新”、“今天有什么大事”）：

1. 检查配置是否存在（不存在则运行设置）
2. 播放通知音：`afplay /System/Library/Sounds/Blow.aiff &`
3. **立即**派生一个携带完整流水线任务的子代理
4. 回复：“📻 Briefing Room is firing up — gathering today's news. I'll ping you when it's ready!”
5. **不要阻塞** — 即刻派生并继续

**语言覆盖：** 如果用户说 “po slovensky”、“v slovenčine”、“auf deutsch”、“en français” 等 → 将其传给子代理。否则使用配置的默认语言。macOS 支持的任何语言都可以工作——代理用该语言撰写脚本，TTS 会自动检测匹配的声音。

### 派生命令

```
sessions_spawn(
  task="<full pipeline instructions — see below>",
  label="briefing-room",
  runTimeoutSeconds=600,
  cleanup="delete"
)
```

任务消息应包含下面所有的流水线步骤，使子代理完全自包含。**将所有 `SKILL_DIR` 引用替换为本技能目录的实际绝对路径。**

**主持人姓名：** 从配置中读取 `host.name`。如果为空，使用你自己的代理名称（来自你的身份）。将其作为广播主持人姓名传给子代理（例如 “Good morning, I'm Jackie, and this is your Briefing Room...”）。

## 配置

配置文件：`~/.briefing-room/config.json`

读取值：
```bash
python3 SKILL_DIR/scripts/config.py get location.city
python3 SKILL_DIR/scripts/config.py get language
python3 SKILL_DIR/scripts/config.py get voices.en.mlx_voice
```

设置值：
```bash
python3 SKILL_DIR/scripts/config.py set location.city "Vienna"
python3 SKILL_DIR/scripts/config.py set location.latitude 48.21
python3 SKILL_DIR/scripts/config.py set location.longitude 16.37
python3 SKILL_DIR/scripts/config.py set language "de"
```

### 关键配置选项

| 键 | 默认值 | 说明 |
|-----|---------|-------------|
| `location.city` | Bratislava | 用于天气 + 本地新闻的城市名 |
| `location.latitude` | 48.15 | 天气 API 纬度 |
| `location.longitude` | 17.11 | 天气 API 经度 |
| `location.timezone` | Europe/Bratislava | 天气 API 的时区 |
| `language` | en | 默认简报语言 |
| `output.folder` | ~/Documents/Briefing Room | 输出目录 |
| `audio.enabled` | true | 生成音频 |
| `audio.format` | mp3 | 音频格式（mp3、wav、aiff） |
| `audio.tts_engine` | auto | TTS 引擎（auto、mlx、kokoro、builtin） |
| `sections` | 全部 11 项（见下文） | 要包含哪些板块 |
| `host.name` | （空 = 代理名称） | 简报的广播主持人姓名 |
| `trends.regions` | united-states,united-kingdom, | X/Twitter 趋势地区（逗号分隔，结尾逗号 = 全球） |
| `webtrends.regions` | US,GB, | Google Trends 地区（ISO 代码，结尾逗号 = 全球） |

### 每种语言的声音配置

每种语言都可以有自己的 TTS 引擎和声音：

```json
{
  "voices": {
    "en": {
      "engine": "mlx",
      "mlx_voice": "af_heart",
      "mlx_voice_blend": {"af_heart": 0.6, "af_sky": 0.4},
      "builtin_voice": "Samantha",
      "speed": 1.05
    },
    "sk": {
      "engine": "builtin",
      "builtin_voice": "Laura (Enhanced)",
      "builtin_rate": 220
    },
    "de": {
      "engine": "builtin",
      "builtin_voice": "Petra (Premium)",
      "builtin_rate": 200
    }
  }
}
```

**引擎优先级（当为 `auto` 时）：**
- 英语：mlx → kokoro → builtin
- 其他语言：builtin（Apple TTS 拥有不错的多语言声音）

用户可以通过添加 voices 条目 + 一个来自 `say -v '?'` 的匹配 `builtin_voice` 来添加任何语言。

## 输出结构

```
~/Documents/Briefing Room/YYYY-MM-DD/
├── briefing-YYYY-MM-DD-HHMM.docx    # Formatted document
└── briefing-YYYY-MM-DD-HHMM.mp3     # Audio briefing (~10 min)
```

**不要将 .md 工作文件保存在输出文件夹中。** 工作文件使用 `/tmp/`，之后删除。

## 完整流水线

### 步骤 0：设置

```bash
# Read config
CITY=$(python3 SKILL_DIR/scripts/config.py get location.city)
LAT=$(python3 SKILL_DIR/scripts/config.py get location.latitude)
LON=$(python3 SKILL_DIR/scripts/config.py get location.longitude)
TZ=$(python3 SKILL_DIR/scripts/config.py get location.timezone)
LANG=$(python3 SKILL_DIR/scripts/config.py get language)
OUTPUT_FOLDER=$(python3 SKILL_DIR/scripts/config.py get output.folder)

DATE=$(date +%Y-%m-%d)
TIMESTAMP=$(date +%Y-%m-%d-%H%M)
OUTPUT_DIR="$OUTPUT_FOLDER/$DATE"
mkdir -p "$OUTPUT_DIR"
```

### 步骤 1：收集数据 — 天气

使用配置的位置坐标：

```bash
# Current weather
TZ_ENC="${TZ/\//%2F}"
BASE="https://api.open-meteo.com/v1/forecast"
CURRENT="temperature_2m,relative_humidity_2m"
CURRENT="$CURRENT,apparent_temperature,precipitation"
CURRENT="$CURRENT,weather_code,wind_speed_10m"
curl -s "$BASE?latitude=$LAT&longitude=$LON\
&current=$CURRENT&timezone=$TZ_ENC"

# 7-day forecast
DAILY="temperature_2m_max,temperature_2m_min"
DAILY="$DAILY,precipitation_sum,weather_code"
curl -s "$BASE?latitude=$LAT&longitude=$LON\
&daily=$DAILY&timezone=$TZ_ENC"
```

或使用辅助脚本：`bash SKILL_DIR/scripts/briefing.sh weather`

将 `weather_code` 映射为描述：
- 0: Clear sky ☀️
- 1-3: Partly cloudy ⛅
- 45-48: Fog 🌫️
- 51-55: Drizzle 🌦️
- 61-65: Rain 🌧️
- 71-75: Snow ❄️
- 80-82: Rain showers 🌦️
- 95-99: Thunderstorm ⛈️

### 步骤 2：收集数据 — 新闻（网络搜索）

对每个板块使用 `web_search` 工具。在查询中加入当前日期以保证新鲜度。对本地新闻使用配置的 `$CITY`。

**X/Twitter 趋势（来自 getdaytrends.com——实时，无需 API 密钥）：**
```bash
bash SKILL_DIR/scripts/briefing.sh trends
```
这会获取来自美国、英国和全球的前 25 个趋势。使用输出来：
- 识别最有趣/最有新闻价值的趋势（跳过 “Good Tuesday”、“Taco Tuesday” 等泛泛的）
- 过滤掉非拉丁文字的趋势，除非它们具有全球意义
- 挑选约 5-10 个在各地区间重叠或看起来有新闻价值的趋势
- 使用 `web_search` 获取你选中的热门趋势的背景

**网络趋势（来自 Google Trends RSS——人们在搜索什么）：**
```bash
bash SKILL_DIR/scripts/briefing.sh webtrends
```
这会获取来自美国、英国和全球的热门 Google 搜索，包含：
- 搜索词和大致流量
- 解释其为何走红的头条新闻
将这些数据用于网络趋势板块。头条已经提供了背景——大多数条目无需额外搜索。

**世界新闻：**
```
web_search("top world news today {date}", count=8)
web_search("breaking news today", count=5)
```

**政治：**
```
web_search("US politics news today {date}", count=5)
web_search("EU politics news today {date}", count=5)
web_search("geopolitics news today", count=5)
```

**⚠️ 信源多样性：** 所有信源都有偏见。为了平衡报道：
- 用不同的框定搜索同一个故事
- 客观陈述发生了什么，注明各方说法
- 不要把任何媒体的框定当作真相
- 坚持可核实的事实：数字、日期、引述、行动

**科技与 AI：**
```
web_search("tech news today {date}", count=5)
web_search("AI artificial intelligence news today {date}", count=5)
```

**本地新闻**（基于配置的城市）：
```
web_search("$CITY news today {date}", count=5)
```
如果不是英语，也用配置的语言搜索：
```
web_search("$CITY [news today] in $LANG {date}", count=5)
```
示例：
- 斯洛伐克语：`"Bratislava správy dnes"`
- 德语：`"Wien Nachrichten heute"`
- 捷克语：`"Praha zprávy dnes"`

**体育：**
```
web_search("sports news today {date}", count=5)
web_search("football soccer results today", count=5)
```

### 步骤 3：收集数据 — 市场与加密货币（API + 搜索）

```bash
# Or use helper:
bash SKILL_DIR/scripts/briefing.sh crypto
```

```bash
curl -s "https://api.coinbase.com/v2/prices/BTC-USD/spot"
curl -s "https://api.coinbase.com/v2/prices/ETH-USD/spot"
curl -s "https://api.coinbase.com/v2/prices/SOL-USD/spot"
curl -s "https://api.coinbase.com/v2/prices/XRP-USD/spot"
```

```
web_search("S&P 500 Dow Jones Nasdaq today {date}", count=5)
web_search("stock market today movers {date}", count=5)
web_search("gold price silver price today", count=3)
web_search("crypto market today {date}", count=5)
```

### 步骤 4：撰写简报脚本

写成一段**对话式广播主持人独白**。

**风格指南：**
- 像一位聪明、引人入胜的广播主持人那样写——而非一串头条列表
- **使用主持人姓名** — 介绍自己：“Good morning, I'm [host name], and this is your Briefing Room for [date]...”
- 在全文中自然地穿插姓名（结束语、过渡）——不要过度
- 不要以 `# Title` 标题开始 markdown——pandoc 会从元数据添加标题
- 用过渡语连接故事
- 添加背景：“here's why this matters”
- **保持中立和平衡** — 报道事实、呈现各方、让听众自行判断
- 目标约 2,500-3,500 词，约 10 分钟
- 脚本中不要有表情符号（会破坏 TTS）
- 为 TTS 把数字/缩写写成完整形式：
  - "$96,500" → "ninety-six thousand five hundred dollars"
  - "S&P 500" → "S and P 500"
  - "BTC" → "Bitcoin"
  - "°C" → "degrees celsius"

**如果语言不是英语**，用该语言撰写整个脚本。

**板块顺序：**
1. **开场** — 日期、热门故事的快速预告
2. **天气** — 配置城市的当前 + 一周展望
3. **X 上的热点** — X/Twitter 上的热门
4. **网络趋势** — 人们在搜索什么（Google Trends）
5. **世界** — 前 3-5 个全球故事
6. **政治** — 美国、欧盟、地缘政治
7. **科技与 AI** — 发布、突破
8. **本地** — 配置城市/国家的新闻
9. **体育** — 头条、赛果
10. **市场** — S&P 500、道指、纳指、领涨领跌
11. **加密货币与大宗商品** — BTC、ETH、山寨币、黄金、白银
12. **历史上的今天** — 1-2 个发生在今天日期的有趣事件
13. **结束** — 总结、结束语

**历史上的今天：** 无需研究——用你自己的知识。挑选 1-2 个发生在今天日期、有趣、令人惊讶或有意思的事件。多样化：科学、文化、政治、奇闻。保持对话感：“And before I let you go — did you know that on this day in 1996...”

只包含配置的 `sections` 列表中的板块。跳过用户已删除的板块。

保存为 `/tmp/briefing_draft_$TIMESTAMP.md`（工作文件）。

**对于 markdown**，包含：
- 带表情符号的板块标题：`## 🌤️ Weather`、`## 🌍 World`、`## 📜 This Day in History` 等
- 关键事实后的信源链接
- 加粗的关键数据

### 步骤 5：生成 DOCX

```bash
pandoc "/tmp/briefing_draft_$TIMESTAMP.md" \
  -o "$OUTPUT_DIR/briefing-$TIMESTAMP.docx" \
  --metadata title="Briefing Room - $DATE"
```

如果 pandoc 不可用，跳过 DOCX 并注明。

### 步骤 6：生成音频

读取配置以确定当前语言的 TTS 引擎和声音。

**MLX-Audio（英语，或为该语言配置时）：**

```bash
python3 SKILL_DIR/scripts/config.py get voices.$LANG.engine
# → if "mlx":
```

```python
import os, re, glob, json, subprocess
from datetime import datetime

timestamp = datetime.now().strftime("%Y-%m-%d-%H%M")  # must match TIMESTAMP from Step 0

# Read config
config_path = os.path.expanduser("~/.briefing-room/config.json")
with open(config_path) as f:
    config = json.load(f)

lang = config.get("language", "en")
voices = config.get("voices", {})
voice_cfg = voices.get(lang, voices.get("en", {}))

# Read and strip markdown from draft
with open(f"/tmp/briefing_draft_{timestamp}.md", "r") as f:
    text = f.read()
text = re.sub(r'#+ ', '', text)
text = re.sub(r'\*\*([^*]+)\*\*', r'\1', text)
text = re.sub(r'\*([^*]+)\*', r'\1', text)
text = re.sub(r'\[([^\]]+)\]\([^)]+\)', r'\1', text)
text = re.sub(r'---+', '', text)
text = re.sub(r'\n{3,}', '\n\n', text)

# Resolve voice
blend = voice_cfg.get("mlx_voice_blend")
voice = voice_cfg.get("mlx_voice", "af_heart")
if blend:
    model = config.get("mlx_audio", {}).get("model", "mlx-community/Kokoro-82M-bf16")
    model_slug = model.replace("/", "--")
    cache_dir = os.path.expanduser(f"~/.cache/huggingface/hub/models--{model_slug}")
    parts = []
    for v, w in sorted(blend.items(), key=lambda x: -x[1]):
        parts.append(f"{v}_{int(w * 100)}")
    blend_name = "_".join(parts) + ".safetensors"
    matches = glob.glob(os.path.join(cache_dir, "snapshots/*/voices", blend_name))
    if matches:
        voice = matches[0]

speed = voice_cfg.get("speed", 1.05)
lang_code = config.get("mlx_audio", {}).get("lang_code", "a")

# Find MLX-Audio
mlx_path = config.get("mlx_audio", {}).get("path", "")
if not mlx_path:
    for p in ["~/.openclaw/tools/mlx-audio", "~/.local/share/mlx-audio"]:
        ep = os.path.expanduser(p)
        if os.path.exists(os.path.join(ep, ".venv/bin/python3")):
            mlx_path = ep
            break

# Generate via subprocess (uses MLX-Audio's venv)
python_bin = os.path.join(mlx_path, ".venv/bin/python3")
# ... generate_audio call with resolved voice, speed, lang_code
```

**内置 Apple TTS（任意语言）：**

如果没有为该语言配置声音，自动检测一个：
```bash
# Try to get configured voice, fall back to auto-detect
VOICE=$(python3 SKILL_DIR/scripts/config.py get voices.$LANG.builtin_voice)
if [ "$VOICE" = "None" ] || [ -z "$VOICE" ]; then
    # Auto-detect: match locale (e.g. sk_SK, de_DE, fr_FR)
    # Prefer Enhanced/Premium voices, fall back to any
    VOICE=$(say -v '?' | grep "${LANG}_" \
      | grep -i "Enhanced\|Premium" | head -1 \
      | sed 's/ *[a-z][a-z]_[A-Z][A-Z].*//' | xargs)
    [ -z "$VOICE" ] && VOICE=$(say -v '?' \
      | grep "${LANG}_" | head -1 \
      | sed 's/ *[a-z][a-z]_[A-Z][A-Z].*//' | xargs)
fi
RATE=$(python3 SKILL_DIR/scripts/config.py get voices.$LANG.builtin_rate)
# Strip markdown for TTS
DRAFT="/tmp/briefing_draft_$TIMESTAMP.md"
TTS_TXT="/tmp/briefing_tts_$TIMESTAMP.txt"
sed -E 's/#+//g; s/\*+//g; s/\[([^]]*)\]\([^)]*\)/\1/g' \
  "$DRAFT" > "$TTS_TXT"
say -v "$VOICE" ${RATE:+-r $RATE} \
  -o "$OUTPUT_DIR/briefing-$TIMESTAMP.aiff" \
  -f "$TTS_TXT"
rm -f "/tmp/briefing_tts_$TIMESTAMP.txt"
```

**Kokoro PyTorch（后备）：**

与 MLX 类似，但使用 PyTorch 后端。Kokoro 用法模式参见 TubeScribe 技能。

### 步骤 6b：转换为 MP3

```bash
# Find the raw audio file (MLX outputs .wav, Apple TTS outputs .aiff)
RAW=""
for ext in wav aiff; do
    if [ -f "$OUTPUT_DIR/briefing-$TIMESTAMP.$ext" ]; then
        RAW="$OUTPUT_DIR/briefing-$TIMESTAMP.$ext"
        break
    fi
done

if [ -n "$RAW" ]; then
    ffmpeg -y \
      -i "$RAW" \
      -codec:a libmp3lame -qscale:a 2 \
      "$OUTPUT_DIR/briefing-$TIMESTAMP.mp3"
    if [ -s "$OUTPUT_DIR/briefing-$TIMESTAMP.mp3" ]; then
        rm "$RAW"
    fi
fi
```

### 步骤 6c：清理

```bash
rm -f "/tmp/briefing_draft_$TIMESTAMP.md"
```

### 步骤 7：打开输出文件夹

```bash
open "$OUTPUT_DIR"
```

**不要自动播放。** 简报很长，需要播放控制。

### 步骤 8：报告

回报内容包括：
- 简报的日期和语言
- 涵盖的板块
- 前 3-4 条头条
- 音频时长
- 文件位置

## 辅助脚本

```bash
bash SKILL_DIR/scripts/briefing.sh setup     # Check dependencies + config
bash SKILL_DIR/scripts/briefing.sh weather    # Fetch weather (uses config location)
bash SKILL_DIR/scripts/briefing.sh trends     # Fetch X/Twitter trends (US + UK + Worldwide)
bash SKILL_DIR/scripts/briefing.sh webtrends  # Fetch Google Trends (US + UK + Worldwide)
bash SKILL_DIR/scripts/briefing.sh crypto     # Fetch crypto prices
bash SKILL_DIR/scripts/briefing.sh open       # Open today's folder
bash SKILL_DIR/scripts/briefing.sh list       # List all briefings
bash SKILL_DIR/scripts/briefing.sh clean      # Remove briefings >30 days old
bash SKILL_DIR/scripts/briefing.sh config     # Show raw config JSON
```

## 提示

- 完整流水线耗时 3-5 分钟（研究 + 撰写 + TTS）
- 想要更短的简报，说 “quick briefing”——只涵盖前 3 个板块
- 如果市场休市（周末/节假日），注明并跳过详细数据
- 代理本身就是智能——阅读搜索结果、撰写脚本、决定什么重要
- 用户可以通过添加 `voices` 条目 + 通过 `say -v '?'` 安装声音来添加新语言

## 依赖

**必需：**
- `curl` — API 调用（macOS 内置）
- `web_search` 工具 — 新闻研究（OpenClaw 内置）

**推荐：**
- MLX-Audio Kokoro — 快速英语 TTS
- `pandoc` — DOCX 生成：`brew install pandoc`
- `ffmpeg` — MP3 转换：`brew install ffmpeg`

**内置（macOS）：**
- Apple `say` — 多语言 TTS（始终作为后备可用）

## 错误处理

| 问题 | 操作 |
|-------|--------|
| 无配置文件 | 运行 `python3 SKILL_DIR/scripts/config.py init` |
| API 超时 | 重试一次，跳过该信源并注明 |
| 网络搜索为空 | 尝试替代查询，注明缺口 |
| TTS 失败 | 回退到 Apple `say`（始终可用） |
| 找不到 Pandoc | 跳过 DOCX，仅交付 MP3 |
| 无网络 | 无法生成——告知用户 |
