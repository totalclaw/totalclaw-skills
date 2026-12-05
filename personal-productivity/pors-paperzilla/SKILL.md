---
name: paperzilla
description: |
  使用 Paperzilla CLI (pz) 搜索、过滤和浏览高信号学术论文。当用户想要检查研究提要、列出项目、检查必读论文、导出 JSON 结果或从 Paperzilla 生成 Atom 提要链接时触发。需要 Paperzilla 帐户和 pz 登录。
description_en: "Search, filter, and browse high-signal academic papers with Paperzilla CLI (pz). Trigger when users want to check their research feed, list projects, check must-read papers, export JSON results, or generate an Atom feed link from Paperzilla. Requires a Paperzilla account and pz login."
description_ar: "ابحث عن أوراق أكاديمية عالية الإشارة وصفّها وتصفحها باستخدام Paperzilla CLI (pz). يُفعّل عندما يريد المستخدم التحقق من موجز البحث أو سرد المشاريع أو فحص الأوراق الإلزامية أو تصدير نتائج JSON أو إنشاء رابط موجز Atom من Paperzilla. يتطلب حساب Paperzilla وتسجيل الدخول إلى pz."
description_ms: "Cari, tapis dan layari kertas akademik isyarat tinggi menggunakan Paperzilla CLI (pz). Dicetuskan apabila pengguna ingin menyemak suapan penyelidikan, menyenaraikan projek, menyemak kertas wajib baca, mengeksport hasil JSON atau menjana pautan suapan Atom daripada Paperzilla. Memerlukan akaun Paperzilla dan log masuk pz."
description_vi: "Tìm kiếm, lọc và duyệt các bài báo học thuật tín hiệu cao bằng Paperzilla CLI (pz). Kích hoạt khi người dùng muốn kiểm tra nguồn cấp nghiên cứu, liệt kê dự án, kiểm tra bài báo bắt buộc đọc, xuất kết quả JSON hoặc tạo liên kết nguồn cấp Atom từ Paperzilla. Cần tài khoản Paperzilla và đăng nhập pz."

---

# Paperzilla CLI (pz) 🦖

A command-line tool for [Paperzilla](https://paperzilla.ai), an AI-powered scientific paper discovery platform.

## Install

macOS:
```bash
brew install paperzilla-ai/tap/pz
```

Windows (Scoop):
```bash
scoop bucket add paperzilla-ai https://github.com/paperzilla-ai/scoop-bucket
scoop install pz
```

Linux:
```bash
curl -sL https://github.com/paperzilla-ai/pz/releases/latest/download/pz_linux_amd64.tar.gz | tar xz
sudo mv pz /usr/local/bin/
```

## Authentication

Log in with your Paperzilla account before doing anything else:
```bash
pz login
```

## Core Commands

### List Projects
Lists your available projects and their IDs.
```bash
pz project list
```

### Browse Feed
Fetches the papers for a given project ID.
```bash
pz feed <project-id>
```

**Filter & Export Flags:**
- `--must-read` : Filter only for must-read papers.
- `--limit 5` : Limit the number of returned results.
- `--since YYYY-MM-DD` : Filter papers published after a specific date.
- `--json` : Output in JSON format (excellent for parsing with other tools or piping into Claude/Gemini).

Example:
```bash
pz feed 12345 --must-read --limit 5 --json
```

### Feed Reader Integration (RSS/Atom)
Get an Atom feed URL you can add to any feed reader (Vienna RSS, NetNewsWire, Feedly, etc.):
```bash
pz feed <project-id> --atom
```
This prints a URL with an embedded feed token. Running `--atom` again after revoking will generate a new token.

## API Configuration
By default, it connects to `https://paperzilla.ai`. To override, set `PZ_API_URL`.
```bash
export PZ_API_URL="https://custom.paperzilla.ai"
```
