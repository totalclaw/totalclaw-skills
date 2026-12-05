---
name: clawdhub
description: Use the ClawdHub CLI to search, install, update, and publish agent skills from clawdhub.com. Use when you need to fetch new skills on the fly, sync installed skills to latest or a specific version, or publish new/updated skill folders with the npm-installed clawdhub CLI.
description_zh: "使用 ClawdHub CLI 从 clawdhub.com 搜索、安装、更新和发布智能体技能。当你需要即时获取新技能、将已安装技能同步到最新版本或指定版本，或使用通过 npm 安装的 clawdhub CLI 发布新的/更新的技能文件夹时使用。"
description_ar: "استخدم واجهة ClawdHub CLI للبحث عن مهارات الوكلاء وتثبيتها وتحديثها ونشرها من clawdhub.com. استخدمها عندما تحتاج إلى جلب مهارات جديدة فورًا، أو مزامنة المهارات المثبتة إلى أحدث إصدار أو إصدار محدد، أو نشر مجلدات مهارات جديدة أو محدثة باستخدام clawdhub CLI المثبت عبر npm."
description_ms: "Gunakan CLI ClawdHub untuk mencari, memasang, mengemas kini dan menerbitkan kemahiran ejen daripada clawdhub.com. Gunakan apabila anda perlu mengambil kemahiran baharu secara pantas, menyegerakkan kemahiran yang dipasang ke versi terkini atau tertentu, atau menerbitkan folder kemahiran baharu/dikemas kini dengan CLI clawdhub yang dipasang melalui npm."
description_vi: "Dùng CLI ClawdHub để tìm kiếm, cài đặt, cập nhật và xuất bản kỹ năng tác nhân từ clawdhub.com. Dùng khi bạn cần tải kỹ năng mới ngay lập tức, đồng bộ kỹ năng đã cài lên bản mới nhất hoặc một phiên bản cụ thể, hoặc xuất bản thư mục kỹ năng mới/đã cập nhật bằng CLI clawdhub cài qua npm."
metadata: {"clawdbot":{"requires":{"bins":["clawdhub"]},"install":[{"id":"node","kind":"node","package":"clawdhub","bins":["clawdhub"],"label":"Install ClawdHub CLI (npm)"}]}}
---

# ClawdHub CLI

Install
```bash
npm i -g clawdhub
```

Auth (publish)
```bash
clawdhub login
clawdhub whoami
```

Search
```bash
clawdhub search "postgres backups"
```

Install
```bash
clawdhub install my-skill
clawdhub install my-skill --version 1.2.3
```

Update (hash-based match + upgrade)
```bash
clawdhub update my-skill
clawdhub update my-skill --version 1.2.3
clawdhub update --all
clawdhub update my-skill --force
clawdhub update --all --no-input --force
```

List
```bash
clawdhub list
```

Publish
```bash
clawdhub publish ./my-skill --slug my-skill --name "My Skill" --version 1.2.0 --changelog "Fixes + docs"
```

Notes
- Default registry: https://clawdhub.com (override with CLAWDHUB_REGISTRY or --registry)
- Default workdir: cwd; install dir: ./skills (override with --workdir / --dir)
- Update command hashes local files, resolves matching version, and upgrades to latest unless --version is set
