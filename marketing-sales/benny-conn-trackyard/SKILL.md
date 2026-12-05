---
name: trackyard
description: |
  从 Trackyard 的 AI 支持目录中搜索并下载授权音乐。用于查找视频、社交内容、播客或任何需要免版税曲目的项目的背景音乐。支持自然语言搜索（“高科技视频的欢快电子音乐”）、通过命中点对齐将智能音频修剪到精确的持续时间，并按流派、情绪、BPM、人声、能量和乐器进行过滤。
description_en: >-
  Search and download licensed music from Trackyard's AI-powered catalog. Use to find background music for videos, social content, podcasts, or any project that needs royalty-free tracks. Supports natural language search ("upbeat electronic music for a tech video"), smart audio trimming to an exact duration via hit-point alignment, and filtering by genre, mood, BPM, vocals, energy, and instruments.
description_ar: >-
  البحث عن موسيقى مرخصة وتنزيلها من كتالوج الدعم بالذكاء الاصطناعي في Trackyard. يُستخدم للعثور على موسيقى خلفية للفيديو أو المحتوى الاجتماعي أو البودكاست أو أي مشروع يحتاج إلى مقاطع خالية من حقوق الملكية. يدعم البحث باللغة الطبيعية ("موسيقى إلكترونية مبهجة لفيديو تقني")، والقص الذكي للصوت إلى المدة الدقيقة عبر محاذاة نقاط الإيقاع، والتصفية حسب النوع والمزاج وBPM والصوت والطاقة والآلات.
description_ms: >-
  Cari dan muat turun muzik berlesen daripada katalog sokongan AI Trackyard. Gunakan untuk mencari muzik latar bagi video, kandungan sosial, podcast atau mana-mana projek yang memerlukan trek bebas royalti. Menyokong carian bahasa semula jadi ("muzik elektronik ceria untuk video teknologi tinggi"), pemangkasan audio pintar ke durasi tepat melalui penjajaran titik hentaman, dan penapisan mengikut genre, mood, BPM, vokal, tenaga dan instrumen.
description_vi: >-
  Tìm kiếm và tải xuống nhạc được cấp phép từ danh mục hỗ trợ AI của Trackyard. Dùng làm nhạc nền cho video, nội dung mạng xã hội, podcast hoặc bất kỳ dự án nào cần bản nhạc miễn phí bản quyền. Hỗ trợ tìm kiếm bằng ngôn ngữ tự nhiên ("nhạc điện tử vui vẻ cho video công nghệ cao"), cắt âm thanh thông minh đến thời lượng chính xác bằng căn chỉnh điểm nhấn, và lọc theo thể loại, cảm xúc, BPM, giọng hát, năng lượng và nhạc cụ.
homepage: https://trackyard.com
metadata: {"openclaw":{"emoji":"🎵","requires":{"bins":["curl","jq"],"env":["TRACKYARD_API_KEY"]},"primaryEnv":"TRACKYARD_API_KEY"}}
---

# Trackyard Music API

Trackyard gives you instant access to tens of thousands of curated tracks — every song 100% legally cleared for social media, YouTube, podcasts, and online content (non-film/TV). Three things make it stand out:

1. **Massive cleared catalog** — tens of thousands of hand-curated songs ready to use on any social platform, no licensing headaches.
2. **AI-powered search** — describe what you need in plain English ("moody lo-fi for a coffee shop vlog") and the API finds the right track, even inferring genre, mood, BPM, and instrumentation from your description.
3. **Smart clip downloader** — trim any track to an exact duration and the algorithm automatically finds the best-sounding segment. Optionally specify a hit point so the biggest moment in the song lands exactly where you need it in your video.

## Use Cases

- **Social media content farms** — automate music selection at scale for TikTok, Reels, and Shorts pipelines; search once per video brief and clip to the exact platform duration (15s, 30s, 60s)
- **Social media ads** — find brand-safe tracks that match your ad's energy, trimmed to exact ad lengths with the hook or drop landing right at the key visual moment
- **AI video generation** — pair AI-generated video with AI-selected music; feed the video description into search and clip the result to match the video length exactly
- **YouTube & podcast backgrounds** — find instrumental, low-energy tracks to sit under voiceover without competing with it
- **Product demo & unboxing videos** — match music energy to product vibe; minimal synth for a productivity app, high-energy for a fitness brand
- **Real estate & property walkthroughs** — calm, spacious ambient tracks that complement visuals without distraction
- **Corporate & training videos** — professional, neutral background music that keeps viewers engaged without distracting from content
- **App & game trailers** — build tension or excitement with the hit point placed exactly on the key reveal moment

## Setup

Requires `TRACKYARD_API_KEY` environment variable. Users get an API key at [trackyard.com](https://trackyard.com).

```bash
export TRACKYARD_API_KEY="trackyard_live_..."
```

Or add to OpenClaw config: `env.vars.TRACKYARD_API_KEY`

## Quick Reference

### Search for music

```bash
scripts/trackyard.sh search "upbeat electronic for tech startup video"
```

With filters:

```bash
scripts/trackyard.sh search "chill background music" --limit 5 --no-vocals --energy medium
```

### Download a track

Full track:

```bash
scripts/trackyard.sh download TRACK_ID
```

Trimmed to 22 seconds:

```bash
scripts/trackyard.sh download TRACK_ID --duration 22
```

With hit-point alignment (drop lands at 12s mark):

```bash
scripts/trackyard.sh download TRACK_ID --duration 22 --hit-point 12
```

### Check credits

```bash
scripts/trackyard.sh me
```

## Workflow

1. **Search** with natural language → get track IDs and metadata
2. **Download** the chosen track (1 credit), optionally trimmed

## Filter Options

| Filter | Values |
|--------|--------|
| `--genres` | electronicDance, pop, rock, hiphop, ambient, classical, jazz, etc. |
| `--moods` | happy, energetic, sad, calm, dramatic, mysterious, romantic |
| `--energy` | low, medium, high |
| `--min-bpm` / `--max-bpm` | 60-200 |
| `--no-vocals` | Instrumental only |
| `--instruments` | synthesizer, guitar, piano, drums, strings, etc. |

## Trimming

When downloading with `--duration`:
- Algorithm finds the most energetic segment with smooth cut points
- `--hit-point N` places the peak/drop at N seconds into the clip
- Perfect for syncing music hits to video moments

## Credits

- Search: 1 credit
- Download: 1 credit
- Account info: Free

## Output

- Search returns JSON with track metadata
- Downloads save as `.mp3` to current directory (filename from track title)
