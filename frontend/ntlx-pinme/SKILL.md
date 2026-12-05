---
name: pinme
description: |
  使用 PinMe CLI 通过单个命令将静态网站部署到 IPFS。
  在以下情况下使用：(1) 用户想要部署构建的前端项目，(2) 需要将静态文件（dist/build/out/public）上传到 IPFS，(3) 请求已部署站点的预览 URL。
  支持：Vite、React、Vue、Next.js、Angular、Create React App 和静态站点。
  输出：成功上传后的预览 URL (https://pinme.eth.limo/#/preview/*)。
description_en: "Use PinMe CLI to deploy static websites to IPFS with a single command. Use when: (1) the user wants to deploy a built frontend project, (2) static files (dist/build/out/public) need to be uploaded to IPFS, (3) a preview URL of the deployed site is requested. Supports: Vite, React, Vue, Next.js, Angular, Create React App, and static sites. Output: preview URL after successful upload (https://pinme.eth.limo/#/preview/*)."
description_ar: "استخدم PinMe CLI لنشر موقع ويب ثابت على IPFS بأمر واحد. استخدمه عندما: (1) يريد المستخدم نشر مشروع واجهة أمامية مبني، (2) تحتاج إلى رفع ملفات ثابتة (dist/build/out/public) إلى IPFS، (3) طلب معاينة URL لموقع منشور. يدعم: Vite وReact و Vue وNext.js وAngular وCreate React App والمواقع الثابتة. المخرجات: معاينة URL بعد الرفع الناجح (https://pinme.eth.limo/#/preview/*)."
description_ms: "Gunakan PinMe CLI untuk menggunakan laman web statik ke IPFS dengan satu arahan. Gunakan apabila: (1) pengguna ingin menggunakan projek frontend yang telah dibina, (2) perlu memuat naik fail statik (dist/build/out/public) ke IPFS, (3) meminta pratonton URL laman yang telah digunakan. Sokongan: Vite, React, Vue, Next.js, Angular, Create React App dan laman statik. Output: pratonton URL selepas muat naik berjaya (https://pinme.eth.limo/#/preview/*)."
description_vi: "Dùng PinMe CLI để triển khai trang web tĩnh lên IPFS bằng một lệnh duy nhất. Dùng khi: (1) người dùng muốn triển khai dự án frontend đã build, (2) cần tải tệp tĩnh (dist/build/out/public) lên IPFS, (3) yêu cầu xem trước URL của trang đã triển khai. Hỗ trợ: Vite, React, Vue, Next.js, Angular, Create React App và trang tĩnh. Đầu ra: xem trước URL (https://pinme.eth.limo/#/preview/*)) sau khi tải lên thành công."

---

# PinMe - Zero-Config Frontend Deployment

Deploy static websites to IPFS network with a single command. No servers, no accounts, no setup.

## When to Use

Use this skill when:
- User asks to "deploy", "upload", or "publish" a frontend project
- User wants to get a preview URL for their built site
- User mentions PinMe or IPFS deployment
- Project has built static files (dist/, build/, out/, public/)

## Quick Start

```bash
# Install PinMe
npm install -g pinme

# Deploy (auto-detects static directory)
pinme upload dist

# Get preview URL
# https://pinme.eth.limo/#/preview/*
```

## Core Workflow

### 1. Check Prerequisites
```bash
# Check Node.js version (requires 16.13.0+)
node --version

# Verify pinme is installed
pinme --version
```

### 2. Identify Static Directory
PinMe auto-detects directories in priority order:

| Directory | Framework/Tool |
|-----------|---------------|
| `dist/` | Vite, Vue CLI, Angular |
| `build/` | Create React App |
| `out/` | Next.js (static export) |
| `public/` | Static sites |

**Validation rules:**
- ✅ Folder must exist
- ✅ Must contain `index.html`
- ✅ Must have actual static files (CSS, JS, images)

### 3. Execute Deployment
```bash
# Deploy dist directory (most common)
pinme upload dist

# Deploy specific directory
pinme upload build

# Upload and bind to custom domain (requires Plus)
pinme upload dist --domain my-site
```

### 4. Return Result
Return ONLY the preview URL: `https://pinme.eth.limo/#/preview/*`

## Commands Reference

| Command | Description |
|---------|-------------|
| `pinme upload <dir>` | Upload static files to IPFS |
| `pinme upload <dir> --domain <name>` | Upload + bind domain |
| `pinme import <car-file>` | Import CAR files |
| `pinme export <CID>` | Export IPFS content as CAR |
| `pinme list` | Show upload history |
| `pinme rm <hash>` | Remove files from IPFS |
| `pinme set-appkey` | Set AppKey for authentication |
| `pinme my-domains` | List owned domains |
| `pinme --version` | Show version |

## Upload Limits

| Type | Free Plan |
|------|----------|
| Single file | 200MB |
| Total directory | 1GB |

## Error Handling

| Error | Solution |
|-------|----------|
| Node.js version too low | Upgrade to 16.13.0+ |
| Command not found | Run `npm install -g pinme` |
| Folder does not exist | Check path, use `ls` |
| Upload failed | Check network, retry |
| Authentication failed | Run `pinme set-appkey` |

## AI Execution Protocol

For programmatic deployment:

1. **Check environment**: `node --version` (needs >=16.13.0)
2. **Install if needed**: `npm install -g pinme`
3. **Detect directory**: Check `dist/`, `build/`, `out/`, `public/`
4. **Validate**: Must contain `index.html`
5. **Execute**: `pinme upload <directory>`
6. **Return**: Only the preview URL

**Prohibited operations:**
- ❌ Upload node_modules, .env, .git
- ❌ Upload source directories (src/)
- ❌ Upload config files (package.json, etc.)
- ❌ Upload non-existent/empty folders

## GitHub Actions Integration

Example workflow:

```yaml
name: Deploy to PinMe
on: [push]
jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v4
      - uses: actions/setup-node@v4
        with:
          node-version: '18'
      - run: npm ci && npm run build
      - run: npm install -g pinme
      - run: pinme set-appkey "${{ secrets.PINME_APPKEY }}"
      - run: pinme upload dist --domain "${{ secrets.DOMAIN }}"
```

## Machine-Readable Config

```json
{
  "tool": "pinme",
  "requirements": {
    "node_version": ">=16.13.0"
  },
  "install": "npm install -g pinme",
  "upload": "pinme upload {{directory}}",
  "upload_with_domain": "pinme upload {{directory}} --domain {{domain}}",
  "validDirectories": ["dist", "build", "out", "public"],
  "requiredFiles": ["index.html"],
  "excludePatterns": ["node_modules", ".env", ".git", "src"],
  "limits": {
    "single_file": "200MB",
    "total_directory": "1GB"
  },
  "output": "preview_url",
  "preview_url_format": "https://pinme.eth.limo/#/preview/*",
  "fixed_domain_format": "https://*.pinit.eth.limo"
}
```

## Resources

- **Website:** https://pinme.eth.limo/
- **GitHub:** https://github.com/glitternetwork/pinme
- **AppKey:** https://pinme.eth.limo/ (get from dashboard)
