---
name: ghapp
description: 为您的 AI 代理和自动化提供自己的 GitHub（应用程序）身份。使用 GitHub Apps 进行身份验证，以便每次提交、PR 和操作都归因于机器人，而不是您的个人帐户。
description_en: "Give your AI agents and automations their own GitHub (application) identities. Use GitHub Apps for authentication so that every commit, PR, and action is attributed to the bot and not your personal account."
description_ar: "امنح وكلاء الذكاء الاصطناعي وعمليات التشغيل الآلي الخاصة بك هويات GitHub (التطبيق) الخاصة بهم. استخدم تطبيقات GitHub للمصادقة بحيث يُنسب كل التزام وعلاقات عامة وإجراء إلى الروبوت وليس إلى حسابك الشخصي."
description_ms: "Berikan identiti GitHub (aplikasi) anda sendiri kepada ejen AI dan automasi anda. Gunakan GitHub Apps untuk pengesahan supaya setiap komit, PR dan tindakan dikaitkan dengan bot, bukan akaun peribadi anda."
description_vi: "Cấp danh tính GitHub (ứng dụng) riêng cho AI agent và tự động hóa của bạn. Dùng GitHub Apps để xác thực, để mỗi lần commit, PR và thao tác đều được ghi nhận cho bot thay vì tài khoản cá nhân của bạn."
homepage: https://github.com/operator-kit/ghapp-cli
metadata: {"clawdbot":{"emoji":"🔑","requires":{"bins":["ghapp"]},"install":[{"id":"brew","kind":"brew","formula":"operator-kit/tap/ghapp","bins":["ghapp"],"label":"Install ghapp (brew)"}]}}
---

# ghapp

Use `ghapp` to authenticate as a GitHub App so `git` and `gh` commands use installation tokens. Requires a GitHub App with App ID, Installation ID, and a private key (.pem).

Setup
- `ghapp setup` — interactive wizard: enter App ID, Installation ID, key path, then configure auth
- `ghapp auth configure` — configure git + gh authentication (if skipped during setup)
- `ghapp auth status` — show current auth config and diagnostics

Commands
- `ghapp --help` — list all commands and flags
- `ghapp token` — print an installation token (cached; `--no-cache` for fresh)
- `ghapp auth configure [--gh-auth shell-function|path-shim|none]` — configure how git/gh authenticate
- `ghapp auth status` — check auth health
- `ghapp auth reset [--remove-key]` — undo all auth config
- `ghapp config set`, `ghapp config get [key]`, `ghapp config path` — manage config
- `ghapp update` — self-update to latest release
- `ghapp version` — print version

gh auth modes (passed to `auth configure`)
- `shell-function` — auto-authenticates gh commands via shell integration (recommended)
- `path-shim` — wrapper binary for CI/containers
- `none` — static token in hosts.yml

Notes
- After setup, `git clone/push/pull` and `gh` work without manual tokens.
- Commits are attributed to the app's bot account (e.g., `myapp[bot]`).
- Tokens are cached locally and auto-refreshed.
- Config stored at `~/.config/ghapp/config.yaml`.
