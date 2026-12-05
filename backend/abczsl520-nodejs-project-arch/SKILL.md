---
name: nodejs-project-arch
description: |
  用于 AI 辅助开发的 Node.js 项目架构标准。强制执行文件拆分（<400 行）、配置外部化、路由模块化和管理仪表板。在创建新的 Node.js 项目、重构大型单文件代码库或 AI 上下文窗口被超大文件占用时使用。涵盖H5游戏（Canvas/Phaser/Matter.js）、数据工具（爬虫/抓取器）、内容平台、监控仪表板、API服务和SDK库。
description_en: "Node.js project architecture standards for AI-assisted development. Enforces file splitting (<400 lines), configuration externalization, route modularization, and admin dashboards. Use when creating a new Node.js project, refactoring a large single-file codebase, or when the AI context window is consumed by oversized files. Covers H5 games (Canvas/Phaser/Matter.js), data tools (crawlers/scrapers), content platforms, monitoring dashboards, API services, and SDK libraries."
description_ar: "معيار هندسة مشروع Node.js للتطوير بمساعدة الذكاء الاصطناعي. يفرض تقسيم الملفات (<400 سطر)، وإخراج الإعدادات خارجيًا، وتقسيم المسارات إلى وحدات، ولوحة تحكم إدارية. يُستخدم عند إنشاء مشروع Node.js جديد، أو إعادة هيكلة قاعدة شيفرة كبيرة أحادية الملف، أو عندما تشغل ملفات ضخمة نافذة سياق الذكاء الاصطناعي. يغطي ألعاب H5 (Canvas/Phaser/Matter.js)، وأدوات البيانات (الزاحفات/المستخرجات)، ومنصات المحتوى، ولوحات المراقبة، وخدمات API، ومكتبات SDK."
description_ms: "Standard seni bina projek Node.js untuk pembangunan berbantukan AI. Kuatkuasakan pemisahan fail (<400 baris), pengeksternalan konfigurasi, pemodulan laluan dan papan pemuka pentadbir. Gunakan apabila mencipta projek Node.js baharu, membina semula pangkalan kod fail tunggal yang besar atau apabila tetingkap konteks AI dipenuhi fail besar. Merangkumi permainan H5 (Canvas/Phaser/Matter.js), alat data (crawler/scraper), platform kandungan, papan pemuka pemantauan, perkhidmatan API dan pustaka SDK."
description_vi: "Tiêu chuẩn kiến trúc dự án Node.js dành cho phát triển hỗ trợ AI. Thực thi tách tệp (<400 dòng), ngoại hóa cấu hình, mô-đun hóa định tuyến và bảng điều khiển quản trị. Sử dụng khi tạo dự án Node.js mới, tái cấu trúc cơ sở mã một tệp lớn hoặc khi cửa sổ ngữ cảnh AI bị chiếm bởi tệp quá lớn. Bao gồm trò chơi H5 (Canvas/Phaser/Matter.js), công cụ dữ liệu (trình thu thập/cào dữ liệu), nền tảng nội dung, bảng điều khiển giám sát, dịch vụ API và thư viện SDK."

---

# Node.js Project Architecture for AI-Friendly Development

Architecture standards that keep files small enough for AI agents to read/edit without blowing the context window.

## Core Rules

- Single file max **400 lines**, `index.html` max **200 lines**, `server.js` entry max **100 lines**
- All tunable values in `config.json`, loaded at runtime, editable via admin dashboard
- Backend: `routes/` by domain, `services/` for shared logic, `db.js` for database
- Frontend: HTML skeleton only, JS/CSS in separate files
- Every project gets `admin.html` + `routes/admin.js` for config hot-reload

## Project Type Selection

Determine project type, then read the corresponding reference:

| Type | Signals | Reference |
|------|---------|-----------|
| **H5 Game** | Canvas, Phaser, Matter.js, game loop, sprites | [references/game.md](references/game.md) |
| **Data Tool** | Crawler, scraper, scheduler, data sync, analytics | [references/tool.md](references/tool.md) |
| **Content/Utility** | Generator, library, publisher, file processing | [references/tool.md](references/tool.md) |
| **Dashboard/Monitor** | Charts, real-time, alerts, metrics | [references/tool.md](references/tool.md) |
| **API Service** | REST endpoints, middleware, microservice | [references/tool.md](references/tool.md) |
| **SDK/Library** | Shared module, build step, multi-consumer | [references/sdk.md](references/sdk.md) |

## Quick Start (All Types)

1. Identify project type from table above
2. Read the corresponding reference file
3. Create directory structure per the reference
4. Extract hardcoded values → `config.json`
5. Split large files by function (each <400 lines)
6. Add `routes/admin.js` + `admin.html`
7. Frontend: `config.js` fetches `/api/config` at startup, code reads `GAME_CONFIG.xxx` or `APP_CONFIG.xxx`
8. Test locally → backup → deploy

## config.json Pattern (Universal)

```javascript
// Server: load and serve config
const config = JSON.parse(fs.readFileSync('./config.json', 'utf8'));
app.get('/api/config', (req, res) => {
  const safe = { ...config };
  delete safe.admin; // strip secrets
  res.json(safe);
});

// Admin: hot-reload
app.post('/admin/config', requireAdmin, (req, res) => {
  fs.writeFileSync('./config.json.bak', fs.readFileSync('./config.json'));
  fs.writeFileSync('./config.json', JSON.stringify(req.body, null, 2));
  Object.assign(config, req.body);
  res.json({ ok: true });
});
```

## Admin Dashboard Pattern (Universal)

`admin.html` auto-generates form from config structure:
- Password login (`x-admin-password` header)
- Visual config editor with save + hot-reload
- Stats overview (users/data/uptime)
- Config backup history + restore

## Why This Matters

Large single files consume massive context tokens when AI reads them:
- 3000-line file → ~40K tokens per read (20% of 200K window)
- 200-line module → ~2.7K tokens per read (1.3% of window)
- **Result: 10-15 productive rounds vs 3-5 before context compression**
