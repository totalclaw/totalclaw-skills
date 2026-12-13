---
name: "youtube-auto-captions"
description: "自动为 YouTube 视频生成字幕，支持多语言翻译、时间轴校准。提升视频可访问性和 SEO。"
description_en: "Automatically generate subtitles for YouTube videos, with multilingual translation and timeline alignment. Improve video accessibility and SEO."
description_ar: "أنشئ ترجمات تلقائيًا لمقاطع فيديو YouTube مع دعم الترجمة متعددة اللغات ومعايرة المخطط الزمني. عزّز إمكانية الوصول إلى الفيديو وتحسين محركات البحث."
description_ms: "Jana sari kata secara automatik untuk video YouTube, sokong terjemahan berbilang bahasa dan penjajaran garis masa. Tingkatkan kebolehcapaian dan SEO video."
description_vi: "Tự động tạo phụ đề cho video YouTube, hỗ trợ dịch đa ngôn ngữ và căn chỉnh dòng thời gian. Nâng cao khả năng tiếp cận và SEO của video."
---

# youtube-auto-captions - YouTube 自动字幕

## 描述
自动为 YouTube 视频生成字幕，支持多语言翻译、时间轴校准。提升视频可访问性和 SEO。

## 定价
- **按次收费**: ¥9/次
- 每视频最长 60 分钟
- 支持 50+ 语言

## 用法
```bash
# 生成字幕
/youtube-auto-captions --video <video_id> --lang zh

# 翻译字幕
/youtube-auto-captions --video <video_id> --translate en,ja,ko

# 批量处理
/youtube-auto-captions --playlist <playlist_id> --lang zh

# 导出字幕
/youtube-auto-captions --video <video_id> --export srt
```

## 技能目录
`~/.openclaw/workspace/skills/youtube-auto-captions/`

## 作者
张 sir

## 版本
1.0.0
