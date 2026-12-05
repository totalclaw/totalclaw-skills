---
name: instagram-poster
description: |
  Post images to Instagram automatically via Telegram.使用 WaveSpeed 生成图像或使用
  你自己的。使用住宅代理绕过 Instagram 机器人检测。使用时间：用户想要
  发布到 Instagram、自动发布图像、在 Instagram 上分享照片、Instagram 自动海报、时间表
  Instagram 发布、发布到 Instagram、发布卷轴图像。需要 IG_USERNAME + IG_PASSWORD 环境变量
  或已保存的会话。需要住宅代理的人类浏览器技能。
description_en: "Post images to Instagram automatically via Telegram. Generate images with WaveSpeed or use your own. Bypass Instagram bot detection using residential proxies. Use when: the user wants to post to Instagram, auto-post images, share photos on Instagram, Instagram auto-poster, schedule Instagram posts, publish to Instagram, or post reel images. Requires IG_USERNAME + IG_PASSWORD environment variables or a saved session. Requires the human browser skill with residential proxies."
description_ar: "نشر الصور على Instagram تلقائيًا عبر Telegram. استخدم WaveSpeed لتوليد الصور أو استخدم صورك الخاصة. استخدم وكلاء سكنيين لتجاوز كشف روبوتات Instagram. وقت الاستخدام: عندما يريد المستخدم النشر على Instagram، أو النشر التلقائي للصور، أو مشاركة الصور على Instagram، أو النشر التلقائي على Instagram، أو جدولة منشورات Instagram، أو النشر على Instagram، أو نشر صور الريلز. يتطلب متغيري البيئة IG_USERNAME + IG_PASSWORD أو جلسة محفوظة. يتطلب مهارة متصفح بشري مع وكيل سكني."
description_ms: "Siarkan imej ke Instagram secara automatik melalui Telegram. Jana imej menggunakan WaveSpeed atau gunakan imej anda sendiri. Gunakan proksi kediaman untuk memintas pengesanan bot Instagram. Masa penggunaan: pengguna ingin menyiarkan ke Instagram, menyiarkan imej secara automatik, berkongsi foto di Instagram, poster automatik Instagram, jadual penyiaran Instagram, siarkan ke Instagram, siarkan imej reel. Memerlukan pemboleh ubah persekitaran IG_USERNAME + IG_PASSWORD atau Sesi yang disimpan. Memerlukan Kemahiran pelayar manusia dengan proksi kediaman."
description_vi: "Tự động đăng hình ảnh lên Instagram qua Telegram. Tạo hình ảnh bằng WaveSpeed hoặc dùng hình của bạn. Dùng proxy dân cư để vượt qua phát hiện bot của Instagram. Thời điểm dùng: người dùng muốn đăng lên Instagram, tự động đăng hình ảnh, chia sẻ ảnh trên Instagram, tự động đăng Instagram, lên lịch đăng Instagram, đăng lên Instagram, đăng hình reel. Cần biến môi trường IG_USERNAME + IG_PASSWORD hoặc Phiên đã lưu. Cần Kỹ năng trình duyệt người thật với proxy dân cư."
metadata:
  openclaw:
    emoji: 📸
    os: [linux, darwin, win32]
    requires:
      skills: [human-browser]
      env: [IG_USERNAME, IG_PASSWORD]
---

# instagram-poster

Post images to Instagram directly from your AI agent — bypasses bot detection with a real residential IP.

## Quick start

```bash
node {baseDir}/scripts/post.js \
  --image ./photo.jpg \
  --caption "Good morning 🌅 #photography" \
  --user YOUR_USERNAME \
  --pass YOUR_PASSWORD
```

Post a WaveSpeed-generated image:

```bash
# 1. Generate image
node /workspace/.agents/skills/wavespeed/scripts/wavespeed.js generate \
  --model flux-schnell --prompt "sunset over mountains" --output /tmp/post.png

# 2. Post to Instagram
node {baseDir}/scripts/post.js \
  --image /tmp/post.png \
  --caption "Golden hour 🏔️ #nature #photography"
```

## Options

| Flag | Env | Description |
|------|-----|-------------|
| `--image` | `IG_IMAGE` | Local file path or HTTPS URL |
| `--caption` | `IG_CAPTION` | Post caption (optional) |
| `--user` | `IG_USERNAME` | Instagram username |
| `--pass` | `IG_PASSWORD` | Instagram password |
| `--session` | `IG_SESSION_PATH` | Cookie session file (default: `~/.openclaw/ig-session.json`) |

## Session caching

On first run, logs in and saves cookies to `~/.openclaw/ig-session.json`.
Subsequent runs reuse the session — no re-login needed.

## Config in openclaw.json

```json5
{
  skills: {
    entries: {
      "instagram-poster": {
        env: {
          IG_USERNAME: "your_username",
          IG_PASSWORD: "your_password"
        }
      }
    }
  }
}
```

## How it works

1. Launches a stealth browser with a **Romanian residential IP** (via human-browser)
2. Logs into Instagram as a real iPhone user — passes all bot checks
3. Uploads your image and submits the caption
4. Saves session cookies so you stay logged in

## Requirements

- [human-browser](https://clawhub.ai/skills/human-browser) skill installed
- Human Browser subscription (residential proxy) → [humanbrowser.dev](https://humanbrowser.dev)
- Instagram account credentials

## Agent usage example

```
User: Post this sunset photo to Instagram with caption "Golden hour 🌅"
Agent: node {baseDir}/scripts/post.js --image /tmp/sunset.jpg --caption "Golden hour 🌅"
```
