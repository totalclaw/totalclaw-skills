---
name: domain-dns-ops
description: |
  Peter 的跨 Cloudflare、DNSimple、Namecheap 的域/DNS 操作。用于将区域加入 Cloudflare、翻转名称服务器、设置重定向（页面规则/规则集/工作人员）、更新重定向工作人员映射以及验证 DNS/HTTP。事实来源：~/Projects/manager。
description_en: "Peter's domain/DNS operations across Cloudflare, DNSimple, and Namecheap. Use to add zones to Cloudflare, flip nameservers, set up redirects (page rules/rulesets/workers), update redirect worker mappings, and verify DNS/HTTP. Source of truth: ~/Projects/manager."
description_ar: "عمليات النطاقات/DNS الخاصة بـ Peter عبر Cloudflare وDNSimple وNamecheap. تُستخدم لإضافة المناطق إلى Cloudflare، وتبديل خوادم الأسماء، وإعداد إعادة التوجيه (قواعد الصفحات/مجموعات القواعد/العمال)، وتحديث تعيينات عمال إعادة التوجيه، والتحقق من DNS/HTTP. مصدر الحقيقة: ~/Projects/manager."
description_ms: "Operasi domain/DNS Peter merentas Cloudflare, DNSimple, Namecheap. Untuk menambah zon ke Cloudflare, menukar nameserver, Tetapan ubah hala (peraturan halaman/set peraturan/pekerja), mengemas kini pemetaan pekerja ubah hala dan mengesahkan DNS/HTTP. Sumber kebenaran: ~/Projects/manager."
description_vi: "Thao tác tên miền/DNS của Peter trên Cloudflare, DNSimple, Namecheap. Dùng để thêm zone vào Cloudflare, chuyển nameserver, Cài đặt chuyển hướng (page rules/rulesets/workers), cập nhật ánh xạ worker chuyển hướng và xác minh DNS/HTTP. Nguồn sự thật: ~/Projects/manager."

---

# Domain/DNS Ops (Peter)

This skill is a thin router: use `~/Projects/manager` as truth, run the repo scripts, follow the checklists.

## Source of truth (read first)

- `~/Projects/manager/DOMAINS.md` (domain -> target map; registrar hints; exclusions)
- `~/Projects/manager/DNS.md` (Cloudflare onboarding + DNS/redirect checklist)
- `~/Projects/manager/redirect-worker.ts` + `~/Projects/manager/redirect-worker-mapping.md` (worker redirects)

## Golden path (new vanity domain -> Cloudflare -> redirect)

1. **Decide routing model**
   - Page Rule redirect (small scale, per-zone).
   - Rulesets / Bulk Redirects (account-level; needs token perms).
   - Worker route (fallback; uses `redirect-worker`).
2. **Cloudflare zone**
   - Create zone (UI), then confirm with `cli4`:
     - `cli4 --get name=example.com /zones`
3. **Nameservers**
   - If registrar = Namecheap: `cd ~/Projects/manager && source profile && bin/namecheap-set-ns example.com emma.ns.cloudflare.com scott.ns.cloudflare.com`
   - If registrar = DNSimple: see `~/Projects/manager/DNS.md` for delegation API notes.
4. **DNS placeholders (so CF can terminate HTTPS)**
   - Proxied apex `A` + wildcard `A` → `192.0.2.1` (see `~/Projects/manager/DNS.md` for exact `cli4` calls).
5. **Redirect**
   - If using Page Rules: use the `cli4 --post ... /pagerules` template from `~/Projects/manager/DNS.md`.
   - If using Worker: update mapping (`~/Projects/manager/redirect-worker-mapping.md`), deploy/bind routes per `~/Projects/manager/DNS.md`.
6. **Verify**
   - DNS: `dig +short example.com @1.1.1.1` (expect CF anycast).
   - HTTPS redirect: `curl -I https://example.com` (expect `301`).

## Common ops

- **Cloudflare token sanity**: `source ~/.profile` (prefer `CLOUDFLARE_API_TOKEN`; `CF_API_TOKEN` fallback).
- **Disable “Block AI bots”**: `cd ~/Projects/manager && source profile && bin/cloudflare-ai-bots status` / `bin/cloudflare-ai-bots disable`.

## After edits (commit/push)

If you changed anything in `~/Projects/manager` (docs, worker, scripts, mappings): commit there too.

1. Review: `cd ~/Projects/manager && git status && git diff`
2. Stage: `git add <paths>`
3. Commit (Conventional Commits): `git commit -m "feat: …"` / `fix:` / `docs:` / `chore:`
4. Push only when explicitly asked: `git push origin main`

## Guardrails

- Don’t touch `.md` lore domains or `steipete.md` unless explicitly asked; check `~/Projects/manager/DOMAINS.md`.
- Confirm registrar before debugging CF “invalid nameservers” (often “wrong registrar”).
- Prefer reversible steps; verify after each change (NS → DNS → redirect).
