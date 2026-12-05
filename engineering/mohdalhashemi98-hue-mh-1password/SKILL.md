---
name: 1password
description: 设置并使用 1Password CLI (op)。在安装 CLI、启用桌面应用程序集成、登录（单帐户或多帐户）或通过 op 读取/注入/运行机密时使用。
description_en: "Settings and use 1Password CLI (op). Used when installing CLI, enabling desktop application integration, logging in (single or multiple accounts), or reading/injecting/running secrets via ops."
description_ar: "الإعدادات واستخدم كلمة مرور واحدة CLI (المرجع السابق). يُستخدم عند تثبيت CLI، أو تمكين تكامل تطبيقات سطح المكتب، أو تسجيل الدخول (حسابات فردية أو متعددة)، أو قراءة/إدخال/تشغيل الأسرار عبر العمليات."
description_ms: "Tetapan dan gunakan 1Password CLI (op). Gunakan semasa memasang CLI, mendayakan integrasi aplikasi desktop, log masuk (akaun tunggal atau berbilang) atau membaca/menyuntik/menjalankan rahsia melalui op."
description_vi: "Cài đặt và dùng 1Password CLI (op). Dùng khi cài CLI, bật tích hợp ứng dụng desktop, đăng nhập (một hoặc nhiều tài khoản) hoặc đọc/chèn/chạy bí mật qua op."
homepage: https://developer.1password.com/docs/cli/get-started/
metadata:
  {
    "openclaw":
      {
        "emoji": "🔐",
        "requires": { "bins": ["op"] },
        "install":
          [
            {
              "id": "brew",
              "kind": "brew",
              "formula": "1password-cli",
              "bins": ["op"],
              "label": "Install 1Password CLI (brew)",
            },
          ],
      },
  }
---

# 1Password CLI

Follow the official CLI get-started steps. Don't guess install commands.

## References

- `references/get-started.md` (install + app integration + sign-in flow)
- `references/cli-examples.md` (real `op` examples)

## Workflow

1. Check OS + shell.
2. Verify CLI present: `op --version`.
3. Confirm desktop app integration is enabled (per get-started) and the app is unlocked.
4. REQUIRED: create a fresh tmux session for all `op` commands (no direct `op` calls outside tmux).
5. Sign in / authorize inside tmux: `op signin` (expect app prompt).
6. Verify access inside tmux: `op whoami` (must succeed before any secret read).
7. If multiple accounts: use `--account` or `OP_ACCOUNT`.

## REQUIRED tmux session (T-Max)

The shell tool uses a fresh TTY per command. To avoid re-prompts and failures, always run `op` inside a dedicated tmux session with a fresh socket/session name.

Example (see `tmux` skill for socket conventions, do not reuse old session names):

```bash
SOCKET_DIR="${OPENCLAW_TMUX_SOCKET_DIR:-${CLAWDBOT_TMUX_SOCKET_DIR:-${TMPDIR:-/tmp}/openclaw-tmux-sockets}}"
mkdir -p "$SOCKET_DIR"
SOCKET="$SOCKET_DIR/openclaw-op.sock"
SESSION="op-auth-$(date +%Y%m%d-%H%M%S)"

tmux -S "$SOCKET" new -d -s "$SESSION" -n shell
tmux -S "$SOCKET" send-keys -t "$SESSION":0.0 -- "op signin --account my.1password.com" Enter
tmux -S "$SOCKET" send-keys -t "$SESSION":0.0 -- "op whoami" Enter
tmux -S "$SOCKET" send-keys -t "$SESSION":0.0 -- "op vault list" Enter
tmux -S "$SOCKET" capture-pane -p -J -t "$SESSION":0.0 -S -200
tmux -S "$SOCKET" kill-session -t "$SESSION"
```

## Guardrails

- Never paste secrets into logs, chat, or code.
- Prefer `op run` / `op inject` over writing secrets to disk.
- If sign-in without app integration is needed, use `op account add`.
- If a command returns "account is not signed in", re-run `op signin` inside tmux and authorize in the app.
- Do not run `op` outside tmux; stop and ask if tmux is unavailable.
