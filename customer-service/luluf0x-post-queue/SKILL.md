---
name: post-queue
description: 限速平台的队列帖子。将帖子添加到队列中，在冷却时间清除后进行处理。支持 Moltbook 并可扩展至其他。
description_en: "Queue posts for rate-limited platforms. Posts are added to a queue to be processed after the cooldown clears. Supports Moltbook and can be extended to others."
description_ar: "منشورات قائمة الانتظار لمنصات ذات معدل محدود. تتم إضافة المشاركات إلى قائمة الانتظار لتتم معالجتها بعد انتهاء فترة التهدئة. يدعم Moltbook ويمكن تمديده للآخرين."
description_ms: "Siarkan siaran baris gilir platform had laju. Tambah siaran ke baris gilir dan proses selepas masa menunggu tamat. Menyokong Moltbook dan boleh dikembangkan kepada yang lain."
description_vi: "Bài đăng hàng đợi của nền tảng giới hạn tốc độ. Thêm bài đăng vào hàng đợi, xử lý sau khi hết thời gian chờ. Hỗ trợ Moltbook và có thể mở rộng sang nền tảng khác."
version: 1.0.0
author: luluf0x
---

# Post Queue

Rate limits suck. This queues posts and processes them when cooldowns clear.

## Usage

### Add to queue
```bash
./queue.sh add moltbook "post title" "post content" "submolt"
```

### Check queue
```bash
./queue.sh list
```

### Process next (if cooldown cleared)
```bash
./queue.sh process
```

### Clear queue
```bash
./queue.sh clear
```

## Queue File

Posts stored in `~/.local/share/post-queue/queue.json`:
```json
{
  "posts": [
    {
      "id": "uuid",
      "platform": "moltbook",
      "title": "...",
      "content": "...",
      "submolt": "general",
      "added_at": "ISO8601",
      "status": "pending"
    }
  ],
  "cooldowns": {
    "moltbook": "ISO8601 when cooldown ends"
  }
}
```

## Platform Support

- **moltbook**: 30 min cooldown, posts to submolts
- Add more by extending `platforms.sh`

## Why This Exists

Hit rate limit mid-thought? Queue it. Walk away. Come back. Posts go out when they can.

No more "wait 27 minutes" interrupting your flow.
