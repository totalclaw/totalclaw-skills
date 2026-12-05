---
name: video-download
description: |
  从 1800 多个网站下载视频并使用 Faster Whisper AI 生成字幕。当用户想要从 YouTube、Bilibili、Twitter、TikTok、Facebook、Vimeo 或任何其他支持的视频网站下载视频、提取音频或将视频内容转录为文本/字幕时使用。
description_en: "Download videos from 1800+ websites and generate subtitles with Faster Whisper AI. Use when users want to download videos from YouTube, Bilibili, Twitter, TikTok, Facebook, Vimeo, or any other supported video site, extract audio, or transcribe video content into text/subtitles."
description_ar: "تنزيل مقاطع الفيديو من أكثر من 1800 موقع وتوليد ترجمات باستخدام Faster Whisper AI. يُستخدم عندما يريد المستخدم تنزيل فيديو من YouTube أو Bilibili أو Twitter أو TikTok أو Facebook أو Vimeo أو أي موقع فيديو مدعوم آخر، استخراج الصوت أو تحويل محتوى الفيديو إلى نص/ترجمات."
description_ms: "Muat turun video daripada lebih 1800 laman web dan jana sari kata menggunakan Faster Whisper AI. Gunakan apabila pengguna ingin memuat turun video daripada YouTube, Bilibili, Twitter, TikTok, Facebook, Vimeo atau mana-mana laman video disokong lain, mengekstrak audio atau mentranskripsi kandungan video kepada teks/sari kata."
description_vi: "Tải video từ hơn 1800 trang web và tạo phụ đề bằng Faster Whisper AI. Dùng khi người dùng muốn tải video từ YouTube, Bilibili, Twitter, TikTok, Facebook, Vimeo hoặc bất kỳ trang video được hỗ trợ nào khác, trích xuất âm thanh hoặc chuyển nội dung video thành văn bản/phụ đề."
metadata:
  {
    "openclaw":
      {
        "homepage": "https://github.com/upupc/video-download",
        "emoji": "🎬",
        "requires": { "bins": ["python", "ffmpeg"], "env": [] },
        "primaryEnv": "",
        "install": [
          {
            "id": "pip",
            "kind": "pip",
            "packages": ["yt-dlp", "yt-dlp-ejs", "ffmpeg-python", "faster-whisper", "tqdm"],
            "label": "Install dependencies (pip)",
          }
        ],
      },
  }
---

# Video Download & Subtitle Generation

This skill downloads videos from 1800+ websites and generates subtitles using Faster Whisper AI.

## Supported Websites

This skill supports downloading from virtually any video website thanks to yt-dlp. Some popular ones include:

**Video Platforms:**
- YouTube, YouTube Shorts
- Bilibili (哔哩哔哩), Niconico (ニコニコ動画)
- TikTok, Douyin (抖音)
- Twitter/X, Facebook, Instagram
- Vimeo, Dailymotion
- Twitch (clips, VODs), Kick
- Rutube, VK Video

**Chinese Platforms:**
- iQiyi (爱奇艺), Youku (优酷), MangoTV (芒果TV)
- Weibo Video, Douyu (斗鱼), Huya (虎牙)

**International:**
- Netflix, Disney+, HBO Max, Amazon Prime Video
- BBC iPlayer, ITV, Channel 4
- ARD, ZDF, Arte

For the complete list of 1800+ supported sites, see: [yt-dlp supported extractors](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md)
Local document about supported sites: references/supportedsites.md

**Important:** If you see an error like `Sign in to confirm you’re not a bot`, you should use the `cookiefile` parameter for authenticated downloads. See the `cookiefile` usage section at the end of this document.

## Prerequisites

Ensure the following Python packages are installed:
- `yt-dlp` - For downloading videos from any supported site
- `yt-dlp-ejs` - External JavaScript for yt-dlp supporting many runtimes
- `ffmpeg-python` - For audio extraction
- `faster-whisper` - For speech-to-text transcription (faster and more memory-efficient than openai-whisper). **Note**: The first run will download models from HuggingFace (default: small, ~3GB). A VPN is required for mainland China users.
- `tqdm` - For progress bar display during transcription

Install via pip:
```bash
pip install yt-dlp yt-dlp-ejs ffmpeg-python faster-whisper tqdm
```

ffmpeg must also be installed on your system

## Usage

### Command Line

```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads"}'
```

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `urls` | array | Yes | List of video URLs from any supported website |
| `output` | string | No | Output directory (default: "./downloads") |
| `model` | string | No | Faster Whisper model size: tiny, base, small, medium, large, large-v2, large-v3, turbo (default: "small") |
| `transcribe` | boolean | No | Whether to transcribe video to subtitle (default: true) |
| `subtitle_format` | string | No | Subtitle format: txt, srt, vtt, json (default: "txt") |
| `download_subtitle` | boolean | No | Download video's built-in subtitles if available (default: false) |
| `onlysubtitle` | boolean | No | Only download subtitles. When `true`, the script uses `skip_download + writesubtitles + writeautomaticsub` internally (default: false) |
| `overwrite_subtitle` | boolean | No | Overwrite existing subtitle files (default: true, set to false to skip if exists) |
| `cookie` | string | No | Cookie header string; injected into `http_headers.Cookie` (default: "") |
| `cookiesfrombrowser` | string | No | Read cookies from browser (default: ""; injected only when non-empty) |
| `cookiefile` | string | No | Netscape-format cookie file path (default: ""; injected only when non-empty) |

## Output

The skill will:
1. Create a folder for each video (named after the video title)
2. Download the video file to that folder
3. Extract audio as WAV file
4. Generate transcript using Faster Whisper
5. Save subtitle as .txt file

Output structure:
```
downloads/
└── Video Title/
    ├── Video Title.mp4
    ├── Video Title.wav
    └── Video Title.txt
```

## Examples

### Download YouTube video:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=dQw4w9WgXcQ"],"output":"./my_videos"}'
```

### Download Bilibili video:
```bash
python scripts/video_parser.py '{"urls":["https://www.bilibili.com/video/BV1xx411c7XD"],"output":"./downloads"}'
```

### Download TikTok video:
```bash
python scripts/video_parser.py '{"urls":["https://www.tiktok.com/@username/video/1234567890"],"output":"./tiktok"}'
```

### Download multiple videos from different sites:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO1","https://www.bilibili.com/video/BV1xx","https://twitter.com/user/status/123"],"output":"./videos"}'
```

### Download Twitch clip:
```bash
python scripts/video_parser.py '{"urls":["https://www.twitch.tv//channel/clip/ClipName"],"output":"./clips"}'
```

### Download only (without transcription):
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","transcribe":false}'
```

### Generate SRT subtitle:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","subtitle_format":"srt"}'
```

### Generate VTT subtitle:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","subtitle_format":"vtt"}'
```

### Download video with built-in subtitles:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","download_subtitle":true}'
```

### Download with custom Faster Whisper model:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","model":"large"}'
```

### Skip transcription if subtitle already exists:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","overwrite_subtitle":false}'
```

### Download video with Cookie:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","cookie":"sid=xxx; token=yyy"}'
```

### Download video with cookies from browser:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","cookiesfrombrowser":"chrome"}'
```

### Download video with cookie file:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","cookiefile":"/path/to/cookies.txt"}'
```

### Only download subtitles:
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","onlysubtitle":true,"cookiefile":"/path/to/cookies.txt"}'
```

`cookiefile` usage:
- Install the **Get cookies.txt LOCALLY** Chrome extension first.  
  URL: <https://chromewebstore.google.com/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc?pli=1>
- Log in to the target website, then use the extension to export `cookies.txt` to your local machine.
- Set `cookiefile` to that local file path, for example:

```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","cookiefile":"/Users/yourname/Downloads/cookies.txt"}'
```

## Troubleshooting

- **ffmpeg not found**: Install ffmpeg via `brew install ffmpeg` (macOS) or your system's package manager
- **Faster Whisper model download fails**: Models are downloaded from HuggingFace. Mainland China users need a VPN/proxy to download models. The default small model is ~75MB.
- **Download fails**: Some videos may be geo-restricted, age-gated, or unavailable. Check the video URL and try again.
- **Cookie/auth required**: Some sites need authentication. You can pass cookies via yt-dlp options if needed.

---

## 中文说明

# 视频下载与字幕生成

该技能可从 1800 多个网站下载视频，并使用 Faster Whisper AI 生成字幕。

## 支持的网站

得益于 yt-dlp，该技能支持从几乎任何视频网站下载。一些热门网站包括：

**视频平台：**
- YouTube, YouTube Shorts
- Bilibili (哔哩哔哩), Niconico (ニコニコ動画)
- TikTok, Douyin (抖音)
- Twitter/X, Facebook, Instagram
- Vimeo, Dailymotion
- Twitch (clips, VODs), Kick
- Rutube, VK Video

**中国平台：**
- iQiyi (爱奇艺), Youku (优酷), MangoTV (芒果TV)
- Weibo Video, Douyu (斗鱼), Huya (虎牙)

**国际：**
- Netflix, Disney+, HBO Max, Amazon Prime Video
- BBC iPlayer, ITV, Channel 4
- ARD, ZDF, Arte

完整的 1800+ 支持站点列表，请参见：[yt-dlp supported extractors](https://github.com/yt-dlp/yt-dlp/blob/master/supportedsites.md)
关于支持站点的本地文档：references/supportedsites.md

**重要：** 如果你看到类似 `Sign in to confirm you’re not a bot` 的错误，应使用 `cookiefile` 参数进行认证下载。参见本文档末尾的 `cookiefile` 用法部分。

## 前置条件

确保已安装以下 Python 包：
- `yt-dlp` - 用于从任何受支持的站点下载视频
- `yt-dlp-ejs` - 用于 yt-dlp 的外部 JavaScript，支持多种运行时
- `ffmpeg-python` - 用于音频提取
- `faster-whisper` - 用于语音转文本转录（比 openai-whisper 更快且更节省内存）。**注意**：首次运行会从 HuggingFace 下载模型（默认：small，约 3GB）。中国大陆用户需要 VPN。
- `tqdm` - 用于转录过程中的进度条显示

通过 pip 安装：
```bash
pip install yt-dlp yt-dlp-ejs ffmpeg-python faster-whisper tqdm
```

ffmpeg 也必须安装在你的系统上

## 用法

### 命令行

```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads"}'
```

## 参数

| 参数 | 类型 | 是否必需 | 描述 |
|-----------|------|----------|-------------|
| `urls` | array | 是 | 来自任何受支持网站的视频 URL 列表 |
| `output` | string | 否 | 输出目录（默认："./downloads"） |
| `model` | string | 否 | Faster Whisper 模型大小：tiny, base, small, medium, large, large-v2, large-v3, turbo（默认："small"） |
| `transcribe` | boolean | 否 | 是否将视频转录为字幕（默认：true） |
| `subtitle_format` | string | 否 | 字幕格式：txt, srt, vtt, json（默认："txt"） |
| `download_subtitle` | boolean | 否 | 如果可用，下载视频的内置字幕（默认：false） |
| `onlysubtitle` | boolean | 否 | 仅下载字幕。当为 `true` 时，脚本内部使用 `skip_download + writesubtitles + writeautomaticsub`（默认：false） |
| `overwrite_subtitle` | boolean | 否 | 覆盖现有字幕文件（默认：true，设为 false 则在存在时跳过） |
| `cookie` | string | 否 | Cookie 头部字符串；注入到 `http_headers.Cookie`（默认：""） |
| `cookiesfrombrowser` | string | 否 | 从浏览器读取 cookie（默认：""；仅在非空时注入） |
| `cookiefile` | string | 否 | Netscape 格式的 cookie 文件路径（默认：""；仅在非空时注入） |

## 输出

该技能将：
1. 为每个视频创建一个文件夹（以视频标题命名）
2. 将视频文件下载到该文件夹
3. 将音频提取为 WAV 文件
4. 使用 Faster Whisper 生成转录文本
5. 将字幕保存为 .txt 文件

输出结构：
```
downloads/
└── Video Title/
    ├── Video Title.mp4
    ├── Video Title.wav
    └── Video Title.txt
```

## 示例

### 下载 YouTube 视频：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=dQw4w9WgXcQ"],"output":"./my_videos"}'
```

### 下载 Bilibili 视频：
```bash
python scripts/video_parser.py '{"urls":["https://www.bilibili.com/video/BV1xx411c7XD"],"output":"./downloads"}'
```

### 下载 TikTok 视频：
```bash
python scripts/video_parser.py '{"urls":["https://www.tiktok.com/@username/video/1234567890"],"output":"./tiktok"}'
```

### 从不同站点下载多个视频：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO1","https://www.bilibili.com/video/BV1xx","https://twitter.com/user/status/123"],"output":"./videos"}'
```

### 下载 Twitch 片段：
```bash
python scripts/video_parser.py '{"urls":["https://www.twitch.tv//channel/clip/ClipName"],"output":"./clips"}'
```

### 仅下载（不转录）：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","transcribe":false}'
```

### 生成 SRT 字幕：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","subtitle_format":"srt"}'
```

### 生成 VTT 字幕：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","subtitle_format":"vtt"}'
```

### 下载带内置字幕的视频：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","download_subtitle":true}'
```

### 使用自定义 Faster Whisper 模型下载：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","model":"large"}'
```

### 如果字幕已存在则跳过转录：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","overwrite_subtitle":false}'
```

### 使用 Cookie 下载视频：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","cookie":"sid=xxx; token=yyy"}'
```

### 使用来自浏览器的 cookie 下载视频：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","cookiesfrombrowser":"chrome"}'
```

### 使用 cookie 文件下载视频：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","cookiefile":"/path/to/cookies.txt"}'
```

### 仅下载字幕：
```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","onlysubtitle":true,"cookiefile":"/path/to/cookies.txt"}'
```

`cookiefile` 用法：
- 先安装 **Get cookies.txt LOCALLY** Chrome 扩展。  
  URL: <https://chromewebstore.google.com/detail/get-cookiestxt-locally/cclelndahbckbenkjhflpdbgdldlbecc?pli=1>
- 登录目标网站，然后使用该扩展将 `cookies.txt` 导出到你的本地机器。
- 将 `cookiefile` 设置为该本地文件路径，例如：

```bash
python scripts/video_parser.py '{"urls":["https://www.youtube.com/watch?v=VIDEO_ID"],"output":"./downloads","cookiefile":"/Users/yourname/Downloads/cookies.txt"}'
```

## 故障排除

- **找不到 ffmpeg**：通过 `brew install ffmpeg`（macOS）或你系统的包管理器安装 ffmpeg
- **Faster Whisper 模型下载失败**：模型从 HuggingFace 下载。中国大陆用户需要 VPN/代理来下载模型。默认的 small 模型约 75MB。
- **下载失败**：某些视频可能受地理限制、年龄限制或不可用。检查视频 URL 并重试。
- **需要 Cookie/认证**：某些站点需要认证。如有需要，你可以通过 yt-dlp 选项传递 cookie。
