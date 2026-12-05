---
name: horse-sticker-maker
description: |
  创建并部署喜庆的中国新年（2026 年马年）动画 GIF 贴纸制作 Web 应用程序。当用户想要生成自定义的以马为主题的祝福贴纸时使用，部署贴纸生成器H5页面，或创建与微信兼容的红底金马动画GIF动画贴纸。支持自定义文本输入、6帧金马奔腾动画、基于Canvas的gif.js客户端GIF渲染、Vercel部署。
description_en: "Create and deploy a festive Chinese New Year (2026 Year of the Horse) animated GIF sticker maker web app. Use when the user wants to generate custom horse-themed blessing stickers, deploy a sticker generator H5 page, or create WeChat-compatible red-background golden horse animated GIF stickers. Supports custom text input, 6-frame galloping golden horse animation, Canvas-based gif.js client-side GIF rendering, and Vercel deployment."
description_ar: "إنشاء ونشر تطبيق ويب لصنع ملصقات GIF متحركة احتفالية بالعام الصيني الجديد (عام الحصان 2026). يُستخدم عندما يريد المستخدم توليد ملصقات تهنئة مخصصة بطابع الحصان، أو نشر صفحة H5 لمولّد الملصقات، أو إنشاء ملصقات GIF متحركة لحصان ذهبي على خلفية حمراء متوافقة مع WeChat. يدعم إدخال نص مخصص، ورسوم متحركة للحصان الذهبي من 6 إطارات، وعرض GIF من جانب العميل عبر gif.js على Canvas، والنشر على Vercel."
description_ms: "Cipta dan gunakan aplikasi web pembuat pelekat GIF animasi Tahun Baru Cina yang meriah (Tahun Kuda 2026). Gunakan apabila pengguna ingin menjana pelekat ucapan bertema kuda tersuai, menggunakan halaman H5 penjana pelekat, atau mencipta pelekat GIF animasi kuda emas atas latar merah yang serasi dengan WeChat. Menyokong input teks tersuai, animasi kuda emas berlari 6 bingkai, pemaparan GIF pihak klien gif.js berasaskan Canvas, penggunaan Vercel."
description_vi: "Tạo và triển khai ứng dụng web tạo nhãn dán GIF động mừng Tết Nguyên đán Trung Quốc (năm Bính Ngọ 2026). Dùng khi người dùng muốn tạo nhãn dán chúc mừng chủ đề ngựa tùy chỉnh, triển khai trang H5 tạo nhãn dán, hoặc tạo nhãn dán GIF động ngựa vàng nền đỏ tương thích WeChat. Hỗ trợ nhập văn bản tùy chỉnh, hoạt ảnh ngựa vàng phi nước đại 6 khung hình, kết xuất GIF phía máy khách bằng gif.js dựa trên Canvas, triển khai Vercel."

---

# Horse Sticker Maker

Generate a web app that creates custom animated GIF stickers for Chinese New Year (Year of the Horse 2026).

## What It Does

- Users input custom blessing text (1-8 chars)
- Client-side Canvas renders a 240px animated GIF with:
  - Red gradient background with gold sparkle particles
  - 6-frame gold horse galloping animation (transparent PNG)
  - User's custom text in gold calligraphy at top
  - "立马加薪" bottom text with color-cycling effect
- Output is WeChat sticker compatible (≤500KB, 240px)

## Quick Start

1. Copy the template project:
   ```bash
   cp -r <skill_dir>/assets/horse-blessing-template ./horse-blessing
   cd horse-blessing
   npm install
   ```

2. Run locally:
   ```bash
   npm run dev
   # Open http://localhost:3000/sticker
   ```

3. Deploy to Vercel:
   ```bash
   vercel --prod --yes
   ```

## Project Structure

```
horse-blessing/
├── app/
│   ├── page.tsx          # Main page (AI-generated blessing with poem)
│   ├── sticker/page.tsx  # Sticker maker (Canvas GIF generator)
│   ├── api/generate/     # AI poem + image generation API
│   ├── api/sticker/      # Sticker API
│   └── layout.tsx        # Root layout (red theme)
├── public/
│   ├── horse-frame-[1-6].png  # 6-frame transparent gold horse
│   ├── horse-transparent.png  # Static horse fallback
│   └── gif.worker.js          # gif.js web worker
├── package.json
└── tailwind.config.ts
```

## Key Technical Details

### GIF Generation (Client-Side)
- Uses `gif.js` loaded via CDN (`Script` from next/script)
- 18 frames (6 horse frames × 3 cycles), 85ms delay per frame
- Canvas size: 240×240px for WeChat sticker compatibility
- Horse frames loaded as `Image` elements, drawn via `drawImage`

### Horse Frame Assets
- 6 transparent PNG frames in `public/horse-frame-[1-6].png`
- Generated via AI image model, backgrounds removed with `sharp`
- Removal technique: pixels with R>210, G>210, B>210 → alpha=0

### Customization Points
- **Bottom text**: Edit `'立马加薪'` in `sticker/page.tsx`
- **GIF size**: Change `const size = 240` (keep ≤240 for WeChat)
- **Frame count**: Change `const frames = 18`
- **Horse images**: Replace `public/horse-frame-*.png`
- **Background**: Modify the radial gradient colors
- **Sparkle count**: Adjust sparkle array size (default 30)

### WeChat Sticker Compatibility
- Max 500KB file size
- Max 240px recommended dimension
- GIF format required
- Save → WeChat chat → emoji panel → "+" → select from gallery

## Dependencies

```json
{
  "next": "^14.0.0",
  "react": "^18.2.0",
  "react-dom": "^18.2.0",
  "sharp": "latest",
  "gif-encoder-2": "^1.0.5",
  "html2canvas-pro": "^1.6.7"
}
```

External CDN: `gif.js@0.2.0` (loaded at runtime for client-side GIF encoding)
