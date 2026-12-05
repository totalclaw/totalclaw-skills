---
name: clawdhub
description: 使用 ClawdHub CLI 从clawdhub.com 搜索、安装、更新和发布代理技能。当您需要动态获取新技能、将已安装的技能同步到最新版本或特定版本，或者使用 npm 安装的clawdhub CLI 发布新的/更新的技能文件夹时使用。
description_en: "Use ClawdHub CLI to search, install, update, and publish agent Skill from clawdhub.com. Use when you need to dynamically obtain new Skill, synchronize installed Skill to the latest or specific version, or use npm installed clawdhub CLI to publish new/updated Skill folders."
description_ar: "استخدم ClawdHub CLI للبحث عن مهارات الوكيل وتثبيتها وتحديثها ونشرها من موقع clawdhub.com. استخدمه عندما تحتاج إلى الحصول على مهارات جديدة ديناميكيًا، أو مزامنة المهارات المثبتة مع الإصدار الأحدث أو إصدار محدد، أو استخدام clawdhub CLI المثبت عبر npm لنشر مجلدات المهارات الجديدة/المحدثة."
description_ms: "Gunakan ClawdHub CLI untuk mencari, memasang, mengemas kini dan menerbitkan Kemahiran ejen daripada clawdhub.com. Gunakan apabila anda perlu mendapatkan Kemahiran baharu secara dinamik, menyegerakkan Kemahiran yang dipasang ke versi terkini atau versi tertentu, atau menerbitkan folder Kemahiran baharu/dikemas kini menggunakan CLI clawdhub yang dipasang melalui npm."
description_vi: "Sử dụng ClawdHub CLI để tìm kiếm, cài đặt, cập nhật và xuất bản Kỹ năng tác nhân từ clawdhub.com. Sử dụng khi bạn cần tự động lấy Kỹ năng mới, đồng bộ Kỹ năng đã cài đặt lên phiên bản mới nhất hoặc phiên bản cụ thể, hoặc xuất bản thư mục Kỹ năng mới/đã cập nhật bằng CLI clawdhub được cài qua npm."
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
