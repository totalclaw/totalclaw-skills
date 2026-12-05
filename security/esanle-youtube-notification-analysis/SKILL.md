---
name: youtube-notification-analysis
description: |
  分析 YouTube 通知以获取投资和交易见解。当用户需要 YouTube 的投资建议、分析股票加密或金融内容、执行 /ytb_trade 命令或通过 yt-dlp 和 Whisper-cpp 获取视频字幕时使用。工作流程已打开 YouTube 单击通知铃提取视频 ID 获取字幕或下载加上耳语 cpp 分析然后执行交易。
description_en: "Analyze YouTube notifications for investment and trading insights. Use when the user needs YouTube investment advice, analysis of stock crypto or financial content, executes the /ytb_trade command, or fetches video subtitles via yt-dlp and Whisper-cpp. Workflow: open YouTube, click the notification bell, extract the video ID, get subtitles or download plus whisper cpp analysis, then execute trades."
description_ar: "تحليل إشعارات YouTube للحصول على رؤى الاستثمار والتداول. يُستخدم عندما يحتاج المستخدم إلى نصائح استثمارية من YouTube أو تحليل محتوى الأسهم والعملات المشفرة أو المالي أو تنفيذ أمر /ytb_trade أو جلب ترجمات الفيديو عبر yt-dlp وWhisper-cpp. سير العمل: فتح إشعار نقرة YouTube، استخراج معرف الفيديو، جلب الترجمة أو التنزيل مع تحليل whisper cpp، ثم تنفيذ التداول."
description_ms: "Analisis pemberitahuan YouTube untuk mendapatkan pandangan pelaburan dan dagangan. Gunakan apabila pengguna memerlukan cadangan pelaburan YouTube, analisis saham kripto atau kandungan kewangan, melaksanakan arahan /ytb_trade atau mendapatkan sari kata video melalui yt-dlp dan Whisper-cpp. Aliran Kerja telah membuka YouTube, klik loceng pemberitahuan untuk mengekstrak ID video, dapatkan sari kata atau muat turun, tambah analisis whisper cpp, kemudian laksanakan dagangan."
description_vi: "Phân tích thông báo YouTube để có thông tin chi tiết về đầu tư và giao dịch. Sử dụng khi người dùng cần lời khuyên đầu tư từ YouTube, phân tích nội dung cổ phiếu tiền mã hóa hoặc tài chính, thực thi lệnh /ytb_trade hoặc lấy phụ đề video qua yt-dlp và Whisper-cpp. Quy trình trình đã mở YouTube, nhấp vào chuông thông báo, trích xuất ID video, lấy phụ đề hoặc tải xuống, cộng với phân tích whisper cpp, sau đó thực thi giao dịch."

---

# YouTube Notification Analysis

Analyze YouTube notifications for investment insights.

## Workflow

1. **Open YouTube**: `browser action=open profile=openclaw targetUrl=https://www.youtube.com`
2. **Click notification bell**: Find ref="e8" button
3. **Extract video IDs**: From snapshot, find investment-related videos
4. **Get subtitles**:
   - First try: `yt-dlp --write-subs --skip-download --sub-lang zh-Hans,en <video_url>`
   - If no subtitles: Download video + whisper-cpp analysis
5. **Analyze**: Summarize investment recommendations
6. **Execute trades**: Use tiger-trade skill

## Subtitle Extraction

```bash
# Try yt-dlp first
yt-dlp --write-subs --skip-download --sub-lang zh-Hans,en "https://www.youtube.com/watch?v=VIDEO_ID" -o /tmp/sub

# If no subtitles, download + whisper
yt-dlp -f best "https://www.youtube.com/watch?v=VIDEO_ID" -o /tmp/video.mp4
whisper-cpp/bin/main -m whisper-cpp/models/ggml-base.bin -f /tmp/video.mp4 --language ZH
```

## Investment Analysis

Focus on investment and trading related videos from YouTube notifications. Analyze content for stock, crypto, macro finance, and market trends.

## Logging

All logs saved to `/tmp/youtube_investment_*.log`
