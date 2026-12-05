---
name: clawhub
description: |
  从 ClawHub（公共 OpenClaw 技能注册表）安装、搜索、更新和管理技能。当用户想要通过 slug 安装技能（例如“clawhub install summarise”）、搜索技能、更新已安装的技能或以任何方式管理 ClawHub 技能时使用。
description_en: >-
  Install, search, update, and manage skills from ClawHub (the public OpenClaw skill registry). Use when the user wants to install a skill by slug (e.g. "clawhub install summarise"), search skills, update installed skills, or manage ClawHub skills in any way.
description_ar: >-
  تثبيت، بحث، تحديث وإدارة المهارات من ClawHub (سجل مهارات OpenClaw العام). يُستخدم عندما يريد المستخدم تثبيت مهارة عبر slug (مثل "clawhub install summarise")، البحث عن مهارات، تحديث المهارات المثبتة أو إدارة مهارات ClawHub بأي طريقة.
description_ms: >-
  Pasang, cari, kemas kini dan urus Kemahiran daripada ClawHub (registri Kemahiran OpenClaw awam). Gunakan apabila pengguna ingin memasang Kemahiran melalui slug (contohnya "clawhub install summarise"), mencari Kemahiran, mengemas kini Kemahiran yang dipasang atau mengurus ClawHub Kemahiran dalam apa jua cara.
description_vi: >-
  Cài đặt, tìm kiếm, cập nhật và quản lý Kỹ năng từ ClawHub (OpenClaw Kỹ năng công khai). Sử dụng khi người dùng muốn cài đặt Kỹ năng qua slug (ví dụ "clawhub install summarise"), tìm kiếm Kỹ năng, cập nhật Kỹ năng đã cài đặt hoặc quản lý ClawHub Kỹ năng theo bất kỳ cách nào.

---

# ClawHub Skill Manager

Install and manage skills from [ClawHub](https://clawhub.ai), the public skill registry for OpenClaw.

## Prerequisites

The `clawhub` CLI must be available on PATH. Verify with `which clawhub`. If missing, ask the user to install it manually:

```bash
npm i -g clawhub
```

Do not auto-install without user confirmation.

## Commands

### Install a skill

```bash
cd ~/.openclaw/workspace && clawhub install <slug>
```

- `<slug>` is the skill identifier from ClawHub (e.g. `summarize`, `weather`, `coding-agent`)
- Skills are installed into `./skills/` under the workspace
- A new OpenClaw session is needed to pick up the skill

### Search for skills

```bash
clawhub search "<query>"
```

### Update skills

```bash
# Update a specific skill
clawhub update <slug>

# Update all installed skills
clawhub update --all
```

### Other useful commands

```bash
clawhub info <slug>       # Show skill details
clawhub list              # List installed skills
clawhub --help            # Full CLI reference
```

## Workflow

1. Ensure `clawhub` CLI is installed (check with `which clawhub`, install if missing)
2. `cd` to the workspace directory: `~/.openclaw/workspace`
3. Run the appropriate `clawhub` command
4. Inform the user to start a new session (or restart gateway) for the skill to take effect

## Installing via WhatsApp

Users can install skills by messaging the OpenClaw agent on WhatsApp:

```
clawhub install <slug>
```

Example: `clawhub install summarize`

The agent will handle CLI installation and confirm when the skill is ready.

## Notes

- All ClawHub skills are public and open
- Treat third-party skills as untrusted — review before enabling
- Workspace skills (`<workspace>/skills/`) take highest precedence over managed and bundled skills

---

## 中文说明

# ClawHub Skill Manager

从 OpenClaw 的公共技能注册表 [ClawHub](https://clawhub.ai) 安装和管理技能。

## Prerequisites

`clawhub` CLI 必须在 PATH 中可用。使用 `which clawhub` 验证。如果缺失，请要求用户手动安装：

```bash
npm i -g clawhub
```

未经用户确认，不要自动安装。

## Commands

### Install a skill

```bash
cd ~/.openclaw/workspace && clawhub install <slug>
```

- `<slug>` 是 ClawHub 中的技能标识符（例如 `summarize`、`weather`、`coding-agent`）
- 技能被安装到工作区下的 `./skills/` 中
- 需要新的 OpenClaw 会话才能识别该技能

### Search for skills

```bash
clawhub search "<query>"
```

### Update skills

```bash
# Update a specific skill
clawhub update <slug>

# Update all installed skills
clawhub update --all
```

### Other useful commands

```bash
clawhub info <slug>       # Show skill details
clawhub list              # List installed skills
clawhub --help            # Full CLI reference
```

## Workflow

1. 确保已安装 `clawhub` CLI（用 `which clawhub` 检查，缺失则安装）
2. `cd` 到工作区目录：`~/.openclaw/workspace`
3. 运行相应的 `clawhub` 命令
4. 通知用户启动新会话（或重启 gateway）以使技能生效

## Installing via WhatsApp

用户可以通过在 WhatsApp 上向 OpenClaw 代理发送消息来安装技能：

```
clawhub install <slug>
```

示例：`clawhub install summarize`

代理将处理 CLI 安装并在技能就绪时确认。

## Notes

- 所有 ClawHub 技能都是公开且开放的
- 将第三方技能视为不受信任的 —— 启用前请审查
- 工作区技能（`<workspace>/skills/`）相对于受管理和捆绑的技能拥有最高优先级
