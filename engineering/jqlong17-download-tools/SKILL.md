---
name: download-tools
description: YouTube 和微信的 CLI 下载工具
description_en: "CLI download tool for YouTube and WeChat"
description_ar: "أداة تنزيل CLI لموقع YouTube وWeChat"
description_ms: "Alat muat turun CLI YouTube dan WeChat"
description_vi: "Công cụ tải xuống CLI của YouTube và WeChat"
metadata:
  {
    "openclaw": {
      "requires": { "bins": ["curl", "yt-dlp"] },
      "install": [
        { "id": "yt-dlp", "kind": "brew", "package": "yt-dlp" },
        { "id": "ffmpeg", "kind": "brew", "package": "ffmpeg" }
      ]
    }
  }
---

# Download Tools

A collection of CLI download tools for YouTube and WeChat articles.

## Tools

### wechat-dl.sh
Download WeChat articles as TXT.

```bash
./wechat-dl.sh "https://mp.weixin.qq.com/s/xxx" [output_name]
```

### yt-audio.sh
Download YouTube audio as MP3.

```bash
./yt-audio.sh "https://youtube.com/watch?v=xxx" [output_name]
```

## Install

```bash
brew install yt-dlp ffmpeg
```
