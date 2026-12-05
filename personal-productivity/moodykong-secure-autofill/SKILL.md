---
name: secure-autofill
description: 1通过vault_suggest/vault_fill（插件工具）填充密码支持的凭据。
description_en: "1 Fill password supported credentials via vault_suggest/vault_fill (plugin tool)."
description_ar: "1 قم بملء بيانات الاعتماد المدعومة بكلمة المرور عبر vault_suggest/vault_fill (أداة البرنامج المساعد)."
description_ms: "1 Isi kelayakan yang disokong kata laluan melalui vault_suggest/vault_fill (alat pemalam)."
description_vi: "1 Điền thông tin đăng nhập được hỗ trợ mật khẩu qua vault_suggest/vault_fill (công cụ plugin)."
homepage: https://github.com/openclaw/openclaw
metadata:
  openclaw:
    emoji: "🔐"
---

# secure-autofill 🔐

This skill documents how to use the **secure-autofill** plugin tools:

- `vault_suggest` — find likely 1Password items
- `vault_fill` — fill browser DOM fields with secrets (agent never sees credentials)

## Architecture

**Agent orchestrates; plugin handles secrets.** The agent provides element refs from `browser.snapshot`; the plugin types secrets into the page.

## Prerequisites

- Tools available (if tool allowlists are in use): `vault_suggest`, `vault_fill`
- A working non-headless Chrome on WSL (many sites block headless)
- Gateway environment has required env vars

Concrete checks:

```bash
command -v google-chrome || command -v google-chrome-stable
```

## Configuration (portable)

Machine-specific environment should NOT be hardcoded in this document.

- Example (do not edit): `~/.openclaw/skills/secure-autofill/config.env.example`
- Real (machine-specific): `~/.openclaw/skills/secure-autofill/config.env`
- Gateway env file (recommended destination): `~/.config/openclaw/env`

Typical keys:

- `DISPLAY`
- `WAYLAND_DISPLAY`
- `OP_SERVICE_ACCOUNT_TOKEN` (do not commit; do not paste into chat)

## Initialization / installation / onboarding (WSL)

### Preferred (chat-first)

Because the primary interface is chat (Telegram), the preferred onboarding flow is:

1. Ask Boss which values to set (DISPLAY, WAYLAND_DISPLAY, whether to set OP_SERVICE_ACCOUNT_TOKEN).
2. Write/update the real skill-local env file: `config.env`.
3. Optionally update the gateway env file (`~/.config/openclaw/env`) with per-key confirmation.
4. If applicable, detect whether `openclaw-gateway` is managed by `systemctl --user` and offer to restart.

### Optional (terminal)

If you are running in a real terminal, you can use the interactive onboarding script:

```bash
~/.openclaw/skills/secure-autofill/scripts/onboard.sh
```

### 1) Install Google Chrome (.deb)

Ubuntu 22.04 moved Chromium to snap which doesn't work well in WSL. Install Chrome directly:

```bash
# Add Google apt source
wget -qO- https://dl.google.com/linux/linux_signing_key.pub \
  | sudo gpg --dearmor -o /usr/share/keyrings/google-linux-signing-keyring.gpg

echo "deb [arch=amd64 signed-by=/usr/share/keyrings/google-linux-signing-keyring.gpg] http://dl.google.com/linux/chrome/deb/ stable main" \
  | sudo tee /etc/apt/sources.list.d/google-chrome.list

# Install
sudo apt update && sudo apt install -y google-chrome-stable
```

### 2) Configure gateway environment (non-headless + 1Password token)

1. Create/update `~/.config/openclaw/env`.
2. Run onboarding to generate the real env file (skill-local):

```bash
~/.openclaw/skills/secure-autofill/scripts/onboard.sh
```

3. Copy the needed variables from the skill-local `config.env` into the gateway env file (`~/.config/openclaw/env`).
4. Ensure the gateway service loads the env file:

```bash
mkdir -p ~/.config/systemd/user/openclaw-gateway.service.d
cat > ~/.config/systemd/user/openclaw-gateway.service.d/override.conf << 'EOF'
[Service]
EnvironmentFile=%h/.config/openclaw/env
EOF

systemctl --user daemon-reload
systemctl --user restart openclaw-gateway
```

### 3) Tool allowlist (if configured)

In `~/.openclaw/openclaw.json`, add:

```json
"tools": {
  "alsoAllow": ["vault_fill", "vault_suggest"]
}
```

## Tools

- `vault_suggest` — list 1Password items (to find available credentials)
- `vault_fill` — fill DOM fields with secrets (agent provides refs, plugin types secrets)

## `vault_fill` API

```ts
vault_fill({
  item_title: "X",              // 1Password item title
  fields: {
    username: { ref: "e3" },    // field type → DOM ref
    password: { ref: "e5" },
    otp: { ref: "e7" }          // optional
  },
  retry_mode: "simple",         // "simple" | "next_candidate" | "reset"
  targetId: "..."               // from browser snapshot
})

// Returns:
{
  ok: true,
  filled: ["username", "password"],
  item_title: "X",
  has_more_candidates: false
}
```

## Field types

- `username` → 1Password "username" field
- `password` → 1Password "password" field
- `email` → 1Password "email" field (falls back to username)
- `otp` → 1Password TOTP (fresh code)

## Retry modes

- `simple` — same credentials, same refs (use after dismissing a blocker)
- `next_candidate` — try next matching 1Password item (wrong credentials)
- `reset` — clear retry state and start fresh

## Timing note

**Always wait ~1 second after `vault_fill` before clicking submit.**

The plugin uses async CLI calls which take a moment to complete typing.

```text
vault_fill(...)  // returns immediately
wait 1000ms      // let typing complete
click submit
```

## Login workflow (agent-driven)

```text
1. Navigate to login page
2. Loop until logged in or max retries:
   a. snapshot → identify page state
   b. If obstacle (cookie banner, popup, passkey error):
      - Dismiss it
      - Continue loop
   c. If credential field found:
      - Build field mapping from snapshot refs
      - Call vault_fill with mapping
      - Click submit button
      - Continue loop
   d. If logged in:
      - Done!
   e. If error:
      - Decide: retry_mode="simple" or "next_candidate"
      - Continue loop
```

## X.com example

```text
Agent: navigate to x.com/i/flow/login
Agent: snapshot
       → textbox "Phone, email, or username" [ref=e3]
       → button "Next" [ref=e4]
Agent: vault_fill({ item_title: "X", fields: { username: { ref: "e3" } }, targetId })
Agent: click e4 (Next button)
Agent: wait, snapshot
       → button "Next" [ref=e1]  (passkey error dialog)
Agent: click e1 (dismiss)
Agent: wait, snapshot
       → textbox "Password" [ref=e3]
       → button "Log in" [ref=e6]
Agent: vault_fill({ item_title: "X", fields: { password: { ref: "e3" } }, targetId })
Agent: click e6 (Log in)
Agent: wait, snapshot
       → textbox "Enter code" [ref=e4]
       → button "Next" [ref=e7]
Agent: vault_fill({ item_title: "X", fields: { otp: { ref: "e4" } }, targetId })
Agent: click e7 (Next)
Agent: wait, snapshot → home feed visible → Done!
```

## MFA handling

- TOTP: use `vault_fill(otp)`
- SMS/Email: ask user for the code; type it; click Next
- Push: tell user to approve; wait; continue

## Executables / bin placement

This skill is documentation for plugin tools; it does not ship a standalone executable.
Helper scripts (like onboarding) live inside the skill folder under `scripts/`.

---

## 中文说明

# secure-autofill 🔐

此技能记录了如何使用 **secure-autofill** 插件工具：

- `vault_suggest` — 查找可能匹配的 1Password 条目
- `vault_fill` — 用密钥填充浏览器 DOM 字段（代理永远看不到凭据）

## 架构

**代理负责编排；插件负责处理密钥。** 代理提供来自 `browser.snapshot` 的元素引用；插件将密钥输入到页面中。

## 前提条件

- 工具可用（如果启用了工具白名单）：`vault_suggest`、`vault_fill`
- WSL 上有一个可用的非无头 Chrome（许多站点会屏蔽无头模式）
- 网关环境具备所需的环境变量

具体检查：

```bash
command -v google-chrome || command -v google-chrome-stable
```

## 配置（可移植）

特定于机器的环境不应在本文档中硬编码。

- 示例（请勿编辑）：`~/.openclaw/skills/secure-autofill/config.env.example`
- 真实（特定于机器）：`~/.openclaw/skills/secure-autofill/config.env`
- 网关环境文件（推荐的目标位置）：`~/.config/openclaw/env`

典型的键：

- `DISPLAY`
- `WAYLAND_DISPLAY`
- `OP_SERVICE_ACCOUNT_TOKEN`（不要提交；不要粘贴到聊天中）

## 初始化 / 安装 / 引导（WSL）

### 首选（聊天优先）

由于主要界面是聊天（Telegram），首选的引导流程是：

1. 询问 Boss 要设置哪些值（DISPLAY、WAYLAND_DISPLAY，以及是否设置 OP_SERVICE_ACCOUNT_TOKEN）。
2. 写入/更新真实的技能本地环境文件：`config.env`。
3. 可选地，在逐键确认的情况下更新网关环境文件（`~/.config/openclaw/env`）。
4. 如适用，检测 `openclaw-gateway` 是否由 `systemctl --user` 管理，并提供重启选项。

### 可选（终端）

如果你在真实的终端中运行，可以使用交互式引导脚本：

```bash
~/.openclaw/skills/secure-autofill/scripts/onboard.sh
```

### 1) 安装 Google Chrome (.deb)

Ubuntu 22.04 将 Chromium 迁移到了 snap，在 WSL 中表现不佳。请直接安装 Chrome：

```bash
# Add Google apt source
wget -qO- https://dl.google.com/linux/linux_signing_key.pub \
  | sudo gpg --dearmor -o /usr/share/keyrings/google-linux-signing-keyring.gpg

echo "deb [arch=amd64 signed-by=/usr/share/keyrings/google-linux-signing-keyring.gpg] http://dl.google.com/linux/chrome/deb/ stable main" \
  | sudo tee /etc/apt/sources.list.d/google-chrome.list

# Install
sudo apt update && sudo apt install -y google-chrome-stable
```

### 2) 配置网关环境（非无头 + 1Password 令牌）

1. 创建/更新 `~/.config/openclaw/env`。
2. 运行引导以生成真实的环境文件（技能本地）：

```bash
~/.openclaw/skills/secure-autofill/scripts/onboard.sh
```

3. 将技能本地 `config.env` 中所需的变量复制到网关环境文件（`~/.config/openclaw/env`）。
4. 确保网关服务加载该环境文件：

```bash
mkdir -p ~/.config/systemd/user/openclaw-gateway.service.d
cat > ~/.config/systemd/user/openclaw-gateway.service.d/override.conf << 'EOF'
[Service]
EnvironmentFile=%h/.config/openclaw/env
EOF

systemctl --user daemon-reload
systemctl --user restart openclaw-gateway
```

### 3) 工具白名单（如已配置）

在 `~/.openclaw/openclaw.json` 中添加：

```json
"tools": {
  "alsoAllow": ["vault_fill", "vault_suggest"]
}
```

## 工具

- `vault_suggest` — 列出 1Password 条目（用于查找可用凭据）
- `vault_fill` — 用密钥填充 DOM 字段（代理提供引用，插件输入密钥）

## `vault_fill` API

```ts
vault_fill({
  item_title: "X",              // 1Password item title
  fields: {
    username: { ref: "e3" },    // field type → DOM ref
    password: { ref: "e5" },
    otp: { ref: "e7" }          // optional
  },
  retry_mode: "simple",         // "simple" | "next_candidate" | "reset"
  targetId: "..."               // from browser snapshot
})

// Returns:
{
  ok: true,
  filled: ["username", "password"],
  item_title: "X",
  has_more_candidates: false
}
```

## 字段类型

- `username` → 1Password 的 "username" 字段
- `password` → 1Password 的 "password" 字段
- `email` → 1Password 的 "email" 字段（回退到 username）
- `otp` → 1Password TOTP（新生成的验证码）

## 重试模式

- `simple` — 相同凭据、相同引用（在关闭某个阻碍后使用）
- `next_candidate` — 尝试下一个匹配的 1Password 条目（凭据错误）
- `reset` — 清除重试状态并重新开始

## 时序提示

**在 `vault_fill` 之后，务必等待约 1 秒再点击提交。**

该插件使用异步 CLI 调用，输入需要片刻才能完成。

```text
vault_fill(...)  // returns immediately
wait 1000ms      // let typing complete
click submit
```

## 登录工作流（代理驱动）

```text
1. Navigate to login page
2. Loop until logged in or max retries:
   a. snapshot → identify page state
   b. If obstacle (cookie banner, popup, passkey error):
      - Dismiss it
      - Continue loop
   c. If credential field found:
      - Build field mapping from snapshot refs
      - Call vault_fill with mapping
      - Click submit button
      - Continue loop
   d. If logged in:
      - Done!
   e. If error:
      - Decide: retry_mode="simple" or "next_candidate"
      - Continue loop
```

## X.com 示例

```text
Agent: navigate to x.com/i/flow/login
Agent: snapshot
       → textbox "Phone, email, or username" [ref=e3]
       → button "Next" [ref=e4]
Agent: vault_fill({ item_title: "X", fields: { username: { ref: "e3" } }, targetId })
Agent: click e4 (Next button)
Agent: wait, snapshot
       → button "Next" [ref=e1]  (passkey error dialog)
Agent: click e1 (dismiss)
Agent: wait, snapshot
       → textbox "Password" [ref=e3]
       → button "Log in" [ref=e6]
Agent: vault_fill({ item_title: "X", fields: { password: { ref: "e3" } }, targetId })
Agent: click e6 (Log in)
Agent: wait, snapshot
       → textbox "Enter code" [ref=e4]
       → button "Next" [ref=e7]
Agent: vault_fill({ item_title: "X", fields: { otp: { ref: "e4" } }, targetId })
Agent: click e7 (Next)
Agent: wait, snapshot → home feed visible → Done!
```

## MFA 处理

- TOTP：使用 `vault_fill(otp)`
- 短信/邮件：向用户索取验证码；输入它；点击 Next
- 推送：告知用户批准；等待；继续

## 可执行文件 / bin 放置位置

此技能是插件工具的文档；它不附带独立的可执行文件。
辅助脚本（如引导脚本）位于技能文件夹下的 `scripts/` 中。
