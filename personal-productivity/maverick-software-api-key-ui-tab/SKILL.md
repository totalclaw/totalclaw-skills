---
name: apikeys-ui
description: OpenClaw 的 Vault 支持的 API 密钥管理。通过从纯文本配置一键迁移、动态密钥发现、技能保管库密钥选择器、手动秘密创建和插件注册设置选项卡，确保基于文件的秘密存储的安全。
description_en: "API key management supported by Vault of OpenClaw. Secure file-based secret storage with one-click migration from plain text configuration, dynamic key discovery, Skill vault key selector, manual secret creation, and plugin registration Settings tab."
description_ar: "إدارة مفاتيح API المدعومة بواسطة Vault الخاص بـ OpenClaw. تخزين سري آمن قائم على الملفات من خلال الترحيل بنقرة واحدة من تكوين النص العادي، واكتشاف المفاتيح الديناميكية، ومحدد مفاتيح خزنة المهارات، وإنشاء السر يدويًا، وعلامة تبويب إعدادات تسجيل المكونات الإضافية."
description_ms: "OpenClaw Pengurusan rahsia API disokong Vault. Memastikan penyimpanan rahsia berasaskan fail selamat melalui migrasi satu klik daripada konfigurasi teks biasa, penemuan rahsia dinamik, pemilih rahsia peti Kemahiran, penciptaan rahsia manual dan tab Tetapan pendaftaran pemalam."
description_vi: "OpenClaw Quản lý khóa API dựa trên Vault. Đảm bảo an toàn cho lưu trữ bí mật dựa trên tệp thông qua di chuyển một cú nhấp từ cấu hình văn bản thuần, phát hiện khóa động, bộ chọn khóa Kỹ năng vault, tạo bí mật thủ công và tab Cài đặt đăng ký plugin."
version: 3.0.0
author: OpenClaw Community
metadata: {"openclaw":{"emoji":"🔐","requires":{"openclaw":">=2026.1.0"},"category":"settings"}}
---

# Vault Enhancements w/ UI v3.0.0

Vault-backed API key management for the OpenClaw Control dashboard. Keys are stored in a secure file (`~/.openclaw/secrets.json`, mode 0600) and referenced via OpenClaw's built-in Secrets System. The AI agent never sees your keys.

## Status: ✅ Active

| Component | Status |
|-----------|--------|
| Vault File Storage | ✅ Working |
| Secret References (SecretRef) | ✅ Working |
| Dynamic Key Discovery | ✅ Working |
| One-Click Migration | ✅ Working |
| Plugin-Registered Tab | ✅ Working |
| Vault Status Banner | ✅ Working |
| Key Status Badges | ✅ Working |
| Vault-Only Keys Section | ✅ Working |
| Manual "+ Add Secret" Form | ✅ Working |
| Restart Notification Banner | ✅ Working |
| Skills Vault Key Selector | ✅ Working |
| Skills Inline Key Creation | ✅ Working |
| Auth Profiles Display | ✅ Working |

## Features

### 1. Vault-Backed Storage

Keys are stored in `~/.openclaw/secrets.json` (file permissions `0600`). When you save a key, the UI:

1. Writes the value to the vault file
2. Configures the file secret provider in `openclaw.json` (if not already present)
3. Replaces the plaintext config value with a `SecretRef` object
4. Shows a restart notification — user must restart gateway for changes to take effect

**Config before migration:**
```json
{
  "env": {
    "OPENAI_API_KEY": "sk-proj-abc123..."
  }
}
```

**Config after migration:**
```json
{
  "env": {
    "OPENAI_API_KEY": { "source": "file", "provider": "default", "id": "/OPENAI_API_KEY" }
  },
  "secrets": {
    "providers": {
      "default": { "source": "file", "path": "~/.openclaw/secrets.json", "mode": "json" }
    },
    "defaults": { "file": "default" }
  }
}
```

**Vault file (`~/.openclaw/secrets.json`):**
```json
{
  "OPENAI_API_KEY": "sk-proj-abc123..."
}
```

### 2. One-Click Migration

The "🔒 Migrate to Vault" button appears when plaintext keys are detected. It:

- Scans `openclaw.json` for all plaintext API key values
- Moves each to the vault file
- Replaces with `SecretRef` objects in config
- Auto-configures the file provider if needed
- Reports what was migrated

### 3. Dynamic Key Discovery

The UI automatically scans the entire config for API keys — no hardcoded list.

**Detection patterns:** `apiKey`, `api_key`, `token`, `secret`, `*_KEY`, `*_TOKEN`, `*_SECRET`

**Where it looks:**
- `env.*` — Environment variables
- `skills.entries.*.apiKey` — Skill-specific keys
- `messages.tts.*.apiKey` — TTS provider keys
- Any nested config path

**Known providers** get friendly names, descriptions, and "Get key ↗" links:

| Provider | Env Key |
|----------|---------|
| Anthropic | `ANTHROPIC_API_KEY` |
| OpenAI | `OPENAI_API_KEY` |
| Google / Gemini | `GOOGLE_API_KEY` / `GEMINI_API_KEY` |
| Brave Search | `BRAVE_API_KEY` |
| ElevenLabs | `ELEVENLABS_API_KEY` |
| Deepgram | `DEEPGRAM_API_KEY` |
| OpenRouter | `OPENROUTER_API_KEY` |
| Groq | `GROQ_API_KEY` |
| Fireworks | `FIREWORKS_API_KEY` |
| Mistral | `MISTRAL_API_KEY` |
| xAI (Grok) | `XAI_API_KEY` |
| Perplexity | `PERPLEXITY_API_KEY` |
| GitHub | `GITHUB_TOKEN` |
| Hume AI | `HUME_API_KEY` / `HUME_SECRET_KEY` |

### 4. Vault Status Banner

Top of the page shows:
- **🔒 Vault Active** (green) — All keys in vault, provider configured
- **⚠️ X Plaintext Keys Detected** (yellow) — Migration recommended

### 5. Key Status Badges

Each key row shows:
- **VAULT** (green) — Stored in secure vault file
- **PLAINTEXT** (yellow) — Still in config as raw string
- **NOT SET** (grey) — Not configured

### 6. Vault-Only Keys Section

Keys stored in the vault that aren't referenced by any config path are displayed in a dedicated "Vault-Only Keys" card. These are keys created manually or by skills that don't have a corresponding env/config entry. Each shows:
- 🔒 icon with the key name (monospace)
- Masked value preview
- Delete button

### 7. Manual "+ Add Secret" Form

The Vault tab header includes a "+ Add Secret" button that expands an inline form:
- **KEY_NAME** input (monospace, UPPER_SNAKE_CASE recommended)
- **Secret value** input (password field)
- **Save** / **Cancel** buttons
- Writes to vault with `envEntry: false` — no config entry created, no restart triggered
- Key appears immediately in the "Vault-Only Keys" section

### 8. Restart Notification Banner

When a vault write triggers a config change, a yellow warning banner appears:
> ⚠ New secrets require a gateway restart to take effect.
> [Restart Now]

The banner persists until the user clicks "Restart Now" or refreshes. This replaces the previous auto-reload behavior that caused unexpected gateway restarts.

### 9. Skills Vault Key Selector

On the Skills tab, skills that declare a `primaryEnv` get a vault key selector instead of a raw password input:

**When unlinked:**
- Dropdown shows all vault keys with 🔒 icons
- "Select vault key for ENV_NAME…" placeholder
- Selecting a key writes a `SecretRef` to `skills.entries.<key>.apiKey` in config
- "＋ Add new vault key…" option opens inline creation form

**When linked:**
- Shows `🔒 KEY_NAME` with an "Unlink" button
- Unlink removes the SecretRef from config

**Inline key creation:**
- KEY_NAME + Secret value fields
- "Save & Link" creates the vault key and links it to the skill in one step
- Key also appears in the Vault tab's vault-only keys section

### 10. Skills Expanded by Default

All skill groups (workspace, built-in, managed) render expanded (`<details open>`) for better discoverability. Previously workspace and built-in were collapsed by default.

### 11. Auth Profiles Display

Auth profile keys (from `auth-profiles.json`) that are stored in the vault are listed with their status. Backend RPCs support listing, error reset, and deletion.

## Architecture

### Security Model

```
┌──────────────────────────────────────────────────────────┐
│  Browser                                                  │
│  ┌──────────────────────────────────────────────────┐    │
│  │  Vault Tab                                        │    │
│  │  ┌──────────────────────────────────────────┐    │    │
│  │  │ OpenAI: [••••••••••] [Save] [✕]  🟢VAULT │    │    │
│  │  │ Anthropic: [        ] [Save]     ⚪NOT SET│    │    │
│  │  │ + Add Secret  [KEY_NAME] [value] [Save]   │    │    │
│  │  └──────────────────────────────────────────┘    │    │
│  │                                                   │    │
│  │  Skills Tab                                       │    │
│  │  ┌──────────────────────────────────────────┐    │    │
│  │  │ whisper-api: 🔒 OPENAI_API_KEY  [Unlink] │    │    │
│  │  │ sag:         [Select vault key ▾]         │    │    │
│  │  └──────────────────────────────────────────┘    │    │
│  └──────────────────────────────────────────────────┘    │
│                           │                               │
│                           ▼ (direct RPC, not via agent)   │
└───────────────────────────┼───────────────────────────────┘
                            │
                    ┌───────▼───────┐
                    │   Gateway     │
                    │ secrets.write │
                    │ skills.update │
                    └──┬─────────┬──┘
                       │         │
              ┌────────▼──┐  ┌──▼────────────┐
              │ secrets.   │  │ openclaw.json  │
              │ json       │  │ (SecretRef     │
              │ (0600)     │  │  objects only) │
              └────────────┘  └────────────────┘
```

### Backend RPCs

| Method | Description |
|--------|-------------|
| `secrets.status` | Vault file status, key count, plaintext count |
| `secrets.list` | List secret IDs with masked values |
| `secrets.write` | Store key in vault + optionally update config with SecretRef. `envEntry` param (default `true`) controls whether an env block entry is created. Returns `restartNeeded` flag instead of auto-reloading. |
| `secrets.delete` | Remove from vault + config |
| `secrets.migrate` | Batch-migrate all plaintext keys to vault |
| `secrets.authProfiles.list` | List auth profile keys with vault status |
| `secrets.authProfiles.resetErrors` | Reset auth profile error state |
| `secrets.authProfiles.delete` | Delete an auth profile |
| `skills.update` | Updated with `vaultKeyId` param — writes a SecretRef to `skills.entries.<key>.apiKey` or unlinks (empty string) |

### Skills-Status Integration

`SkillStatusEntry` includes a `vaultKeyId` field that reads the **raw** config JSON (not the runtime-resolved config where SecretRefs are replaced with resolved strings). This is done via `extractVaultKeyIdFromConfig()` which reads and caches `openclaw.json` directly, checking for SecretRef objects in `skills.entries.<key>.apiKey`.

### Restart Behavior

**No auto-restart on vault save.** Previously, `secrets.write` called `reloadSecrets()` which could trigger a gateway restart. Now:
- Vault-only saves (`envEntry: false`) don't touch config — no restart needed
- Config-touching saves return `restartNeeded: true` — UI shows a restart banner
- Skills vault linking writes to config via `writeConfigFile()` — triggers the config file watcher which causes a gateway restart (inherent to the config watcher system)

### OpenClaw Secrets System Integration

This skill uses OpenClaw's built-in Secrets System (`src/secrets/`):

- **File provider:** `{ source: "file", path: "~/.openclaw/secrets.json", mode: "json" }`
- **SecretRef format:** `{ source: "file", provider: "default", id: "/<KEY_NAME>" }`
- **Runtime resolution:** `prepareSecretsRuntimeSnapshot()` resolves all refs at gateway startup
- **Security:** File permissions checked (0600), ownership verified, path guards

The secrets system also supports `env` and `exec` providers for advanced setups (e.g., environment variables, external vault commands). The file provider is the default for this UI.

### Files Modified (Source Locations in OpenClaw Repo)

| File | Purpose |
|------|---------|
| `src/gateway/server-methods/secrets.ts` | Vault RPCs (status, list, write, delete, migrate, authProfiles) |
| `src/gateway/server-methods/skills.ts` | Skills update with `vaultKeyId` param |
| `src/gateway/server-methods/plugins-ui.ts` | Plugin view registration |
| `src/gateway/protocol/schema/agents-models-skills.ts` | `vaultKeyId` in SkillsUpdateParamsSchema |
| `src/agents/skills-status.ts` | `vaultKeyId` field on SkillStatusEntry, raw config reader |
| `ui/src/ui/controllers/apikeys.ts` | Vault-aware state, addVaultSecret, loadVaultOnlyKeys |
| `ui/src/ui/controllers/skills.ts` | VaultKeyEntry type, loadVaultKeys, linkSkillToVaultKey, addVaultKeyAndLink |
| `ui/src/ui/views/apikeys.ts` | Vault UI (banners, badges, migration, add form, vault-only keys, restart banner) |
| `ui/src/ui/views/skills.ts` | Vault key selector dropdown, inline creation, expanded groups |
| `ui/src/ui/app.ts` | State properties (vault, restart, skill key management) |
| `ui/src/ui/app-render.ts` | Prop wiring for vault and skills |
| `ui/src/ui/app-settings.ts` | Tab load triggers for vault keys |
| `ui/src/ui/types.ts` | `vaultKeyId` on SkillStatusEntry |
| `ui/src/ui/navigation.ts` | Vault tab (lock icon), removed 1password/discord standalone tabs |

### Reference Files

```
apikeys-ui/
├── SKILL.md                              # This file
├── INSTALL_INSTRUCTIONS.md               # Step-by-step installation (legacy)
└── reference/
    ├── apikeys-controller.ts             # UI controller (vault tab)
    ├── apikeys-views.ts                  # UI view (vault tab)
    ├── secrets-rpc.ts                    # Backend vault RPCs
    ├── skills-controller.ts              # UI controller (skills vault integration)
    ├── skills-views.ts                   # UI view (vault key selector)
    ├── skills-status.ts                  # Backend skill status with vaultKeyId
    └── skills-rpc.ts                     # Backend skills update RPC
```

## Key Design Decisions

1. **No auto-restart on save** — `secrets.write` no longer calls `reloadSecrets()`. A restart banner with "Restart Now" button lets the user decide when to restart.

2. **Vault-only keys** — Keys created with `envEntry: false` don't appear in config. A separate `secrets.list` call finds all vault entries and shows orphan keys in a dedicated section.

3. **Raw config reading for vaultKeyId** — The runtime resolves SecretRefs to strings, so `loadConfig()` returns resolved values. `extractVaultKeyIdFromConfig()` reads the raw JSON file directly (with mtime caching) to detect SecretRef objects.

4. **Skills expanded by default** — All `<details>` groups render open for better UX. Collapsed-by-default hid skills that needed configuration.

5. **Skills use vault references, not plaintext** — Skills with `primaryEnv` get a vault key selector dropdown instead of a password input. Linking writes a SecretRef to `skills.entries.<key>.apiKey` in config.

6. **Inline key creation from skills** — "＋ Add new vault key…" in the skills dropdown creates a vault entry and links it in one step, reducing friction.

## Changelog

### v3.0.0
- **Manual "+ Add Secret" form** in Vault tab header — create vault keys without config entries
- **Vault-Only Keys section** — shows keys in vault not referenced by config
- **Restart notification banner** — yellow warning with "Restart Now" button replaces auto-reload
- **Skills vault key selector** — dropdown replaces raw password input for skills with `primaryEnv`
- **Skills inline key creation** — "＋ Add new vault key…" creates and links in one step
- **Skills expanded by default** — all groups open, no more collapsed-by-default
- **vaultKeyId on SkillStatusEntry** — reads raw config JSON to detect SecretRef objects
- **`envEntry` param on secrets.write** — controls whether an env block entry is created
- **`vaultKeyId` param on skills.update** — writes SecretRef or unlinks skill from vault key

### v2.0.0
- **Vault-backed storage:** Keys stored in `~/.openclaw/secrets.json` (mode 0600) instead of plaintext config
- **SecretRef integration:** Config values replaced with OpenClaw SecretRef objects pointing to vault
- **One-click migration:** "Migrate to Vault" batch-migrates all plaintext keys
- **Vault status banner:** Green (all secure) or yellow warning (plaintext detected)
- **Key badges:** VAULT / PLAINTEXT / NOT SET per key
- **New RPCs:** `secrets.status`, `secrets.list`, `secrets.write`, `secrets.delete`, `secrets.migrate`
- **Plugin UI registration:** Moved from old nav to plugin architecture (settings group, position 1)
- **Auto-provider config:** Saving a key auto-configures the file secret provider if not present

### v1.1.0
- Dynamic key discovery — scans entire config instead of hardcoded list
- Auto-grouping by category (Environment / Skills / Other)
- Common env keys shown even if not configured

### v1.0.0
- Initial release with hardcoded provider slots
- Save/Clear functionality via `config.patch`

---

## 中文说明

# Vault Enhancements w/ UI v3.0.0

为 OpenClaw Control 仪表盘提供 Vault 支持的 API 密钥管理。密钥存储在一个安全文件中（`~/.openclaw/secrets.json`，权限 0600），并通过 OpenClaw 内置的密钥系统引用。AI 代理永远看不到您的密钥。

## 状态：✅ 活跃

| 组件 | 状态 |
|-----------|--------|
| Vault 文件存储 | ✅ 正常 |
| 密钥引用 (SecretRef) | ✅ 正常 |
| 动态密钥发现 | ✅ 正常 |
| 一键迁移 | ✅ 正常 |
| 插件注册的选项卡 | ✅ 正常 |
| Vault 状态横幅 | ✅ 正常 |
| 密钥状态徽章 | ✅ 正常 |
| 仅 Vault 密钥区块 | ✅ 正常 |
| 手动 "+ Add Secret" 表单 | ✅ 正常 |
| 重启通知横幅 | ✅ 正常 |
| 技能 Vault 密钥选择器 | ✅ 正常 |
| 技能内联密钥创建 | ✅ 正常 |
| 认证配置文件显示 | ✅ 正常 |

## 功能

### 1. Vault 支持的存储

密钥存储在 `~/.openclaw/secrets.json`（文件权限 `0600`）中。当您保存密钥时，UI 会：

1. 将值写入 Vault 文件
2. 在 `openclaw.json` 中配置文件密钥提供者（如果尚未存在）
3. 用 `SecretRef` 对象替换明文配置值
4. 显示重启通知——用户必须重启网关才能使更改生效

**迁移前的配置：**
```json
{
  "env": {
    "OPENAI_API_KEY": "sk-proj-abc123..."
  }
}
```

**迁移后的配置：**
```json
{
  "env": {
    "OPENAI_API_KEY": { "source": "file", "provider": "default", "id": "/OPENAI_API_KEY" }
  },
  "secrets": {
    "providers": {
      "default": { "source": "file", "path": "~/.openclaw/secrets.json", "mode": "json" }
    },
    "defaults": { "file": "default" }
  }
}
```

**Vault 文件 (`~/.openclaw/secrets.json`)：**
```json
{
  "OPENAI_API_KEY": "sk-proj-abc123..."
}
```

### 2. 一键迁移

检测到明文密钥时会出现 "🔒 Migrate to Vault" 按钮。它会：

- 扫描 `openclaw.json` 中所有的明文 API 密钥值
- 将每一个移至 Vault 文件
- 在配置中替换为 `SecretRef` 对象
- 如有需要自动配置文件提供者
- 报告迁移了哪些内容

### 3. 动态密钥发现

UI 会自动扫描整个配置以查找 API 密钥——没有硬编码列表。

**检测模式：** `apiKey`、`api_key`、`token`、`secret`、`*_KEY`、`*_TOKEN`、`*_SECRET`

**查找位置：**
- `env.*` — 环境变量
- `skills.entries.*.apiKey` — 技能专用密钥
- `messages.tts.*.apiKey` — TTS 提供者密钥
- 任何嵌套配置路径

**已知提供者**会获得友好名称、描述和 "Get key ↗" 链接：

| 提供者 | 环境密钥 |
|----------|---------|
| Anthropic | `ANTHROPIC_API_KEY` |
| OpenAI | `OPENAI_API_KEY` |
| Google / Gemini | `GOOGLE_API_KEY` / `GEMINI_API_KEY` |
| Brave Search | `BRAVE_API_KEY` |
| ElevenLabs | `ELEVENLABS_API_KEY` |
| Deepgram | `DEEPGRAM_API_KEY` |
| OpenRouter | `OPENROUTER_API_KEY` |
| Groq | `GROQ_API_KEY` |
| Fireworks | `FIREWORKS_API_KEY` |
| Mistral | `MISTRAL_API_KEY` |
| xAI (Grok) | `XAI_API_KEY` |
| Perplexity | `PERPLEXITY_API_KEY` |
| GitHub | `GITHUB_TOKEN` |
| Hume AI | `HUME_API_KEY` / `HUME_SECRET_KEY` |

### 4. Vault 状态横幅

页面顶部显示：
- **🔒 Vault Active**（绿色）— 所有密钥都在 Vault 中，提供者已配置
- **⚠️ X Plaintext Keys Detected**（黄色）— 建议迁移

### 5. 密钥状态徽章

每个密钥行显示：
- **VAULT**（绿色）— 存储在安全 Vault 文件中
- **PLAINTEXT**（黄色）— 仍以原始字符串形式存在于配置中
- **NOT SET**（灰色）— 未配置

### 6. 仅 Vault 密钥区块

存储在 Vault 中但未被任何配置路径引用的密钥，会显示在专门的 "Vault-Only Keys" 卡片中。这些是手动创建的、或由没有对应 env/config 条目的技能创建的密钥。每个都显示：
- 带密钥名称的 🔒 图标（等宽字体）
- 掩码后的值预览
- 删除按钮

### 7. 手动 "+ Add Secret" 表单

Vault 选项卡标题包含一个 "+ Add Secret" 按钮，可展开一个内联表单：
- **KEY_NAME** 输入框（等宽字体，建议使用 UPPER_SNAKE_CASE）
- **Secret value** 输入框（密码字段）
- **Save** / **Cancel** 按钮
- 以 `envEntry: false` 写入 Vault——不创建配置条目，不触发重启
- 密钥立即出现在 "Vault-Only Keys" 区块中

### 8. 重启通知横幅

当 Vault 写入触发配置更改时，会出现一个黄色警告横幅：
> ⚠ New secrets require a gateway restart to take effect.
> [Restart Now]

横幅会一直保留，直到用户点击 "Restart Now" 或刷新页面。这取代了之前会导致网关意外重启的自动重载行为。

### 9. 技能 Vault 密钥选择器

在 Skills 选项卡上，声明了 `primaryEnv` 的技能会获得一个 Vault 密钥选择器，而不是原始密码输入框：

**未关联时：**
- 下拉菜单显示所有带 🔒 图标的 Vault 密钥
- "Select vault key for ENV_NAME…" 占位符
- 选择一个密钥会将 `SecretRef` 写入配置中的 `skills.entries.<key>.apiKey`
- "＋ Add new vault key…" 选项会打开内联创建表单

**已关联时：**
- 显示 `🔒 KEY_NAME` 和一个 "Unlink" 按钮
- Unlink 会从配置中移除 SecretRef

**内联密钥创建：**
- KEY_NAME + Secret value 字段
- "Save & Link" 一步创建 Vault 密钥并将其关联到技能
- 该密钥也会出现在 Vault 选项卡的仅 Vault 密钥区块中

### 10. 技能默认展开

所有技能分组（workspace、built-in、managed）都以展开状态渲染（`<details open>`），以提高可发现性。此前 workspace 和 built-in 默认是折叠的。

### 11. 认证配置文件显示

存储在 Vault 中的认证配置文件密钥（来自 `auth-profiles.json`）会列出其状态。后端 RPC 支持列出、重置错误和删除。

## 架构

### 安全模型

```
┌──────────────────────────────────────────────────────────┐
│  Browser                                                  │
│  ┌──────────────────────────────────────────────────┐    │
│  │  Vault Tab                                        │    │
│  │  ┌──────────────────────────────────────────┐    │    │
│  │  │ OpenAI: [••••••••••] [Save] [✕]  🟢VAULT │    │    │
│  │  │ Anthropic: [        ] [Save]     ⚪NOT SET│    │    │
│  │  │ + Add Secret  [KEY_NAME] [value] [Save]   │    │    │
│  │  └──────────────────────────────────────────┘    │    │
│  │                                                   │    │
│  │  Skills Tab                                       │    │
│  │  ┌──────────────────────────────────────────┐    │    │
│  │  │ whisper-api: 🔒 OPENAI_API_KEY  [Unlink] │    │    │
│  │  │ sag:         [Select vault key ▾]         │    │    │
│  │  └──────────────────────────────────────────┘    │    │
│  └──────────────────────────────────────────────────┘    │
│                           │                               │
│                           ▼ (direct RPC, not via agent)   │
└───────────────────────────┼───────────────────────────────┘
                            │
                    ┌───────▼───────┐
                    │   Gateway     │
                    │ secrets.write │
                    │ skills.update │
                    └──┬─────────┬──┘
                       │         │
              ┌────────▼──┐  ┌──▼────────────┐
              │ secrets.   │  │ openclaw.json  │
              │ json       │  │ (SecretRef     │
              │ (0600)     │  │  objects only) │
              └────────────┘  └────────────────┘
```

### 后端 RPC

| 方法 | 描述 |
|--------|-------------|
| `secrets.status` | Vault 文件状态、密钥数量、明文数量 |
| `secrets.list` | 列出带掩码值的密钥 ID |
| `secrets.write` | 在 Vault 中存储密钥 + 可选地用 SecretRef 更新配置。`envEntry` 参数（默认 `true`）控制是否创建 env 块条目。返回 `restartNeeded` 标志，而非自动重载。 |
| `secrets.delete` | 从 Vault + 配置中移除 |
| `secrets.migrate` | 批量将所有明文密钥迁移到 Vault |
| `secrets.authProfiles.list` | 列出带 Vault 状态的认证配置文件密钥 |
| `secrets.authProfiles.resetErrors` | 重置认证配置文件错误状态 |
| `secrets.authProfiles.delete` | 删除一个认证配置文件 |
| `skills.update` | 已更新，加入 `vaultKeyId` 参数——向 `skills.entries.<key>.apiKey` 写入 SecretRef 或取消关联（空字符串） |

### 技能状态集成

`SkillStatusEntry` 包含一个 `vaultKeyId` 字段，它读取**原始**配置 JSON（而非运行时解析后的配置，后者会将 SecretRef 替换为已解析的字符串）。这是通过 `extractVaultKeyIdFromConfig()` 实现的，它直接读取并缓存 `openclaw.json`，检查 `skills.entries.<key>.apiKey` 中的 SecretRef 对象。

### 重启行为

**Vault 保存时不自动重启。** 此前，`secrets.write` 会调用 `reloadSecrets()`，这可能触发网关重启。现在：
- 仅 Vault 保存（`envEntry: false`）不触及配置——无需重启
- 触及配置的保存返回 `restartNeeded: true`——UI 显示重启横幅
- 技能 Vault 关联通过 `writeConfigFile()` 写入配置——触发配置文件监视器，从而导致网关重启（这是配置监视器系统固有的）

### OpenClaw 密钥系统集成

此技能使用 OpenClaw 内置的密钥系统（`src/secrets/`）：

- **文件提供者：** `{ source: "file", path: "~/.openclaw/secrets.json", mode: "json" }`
- **SecretRef 格式：** `{ source: "file", provider: "default", id: "/<KEY_NAME>" }`
- **运行时解析：** `prepareSecretsRuntimeSnapshot()` 在网关启动时解析所有引用
- **安全性：** 检查文件权限（0600）、验证所有权、路径守卫

密钥系统还支持用于高级设置的 `env` 和 `exec` 提供者（例如环境变量、外部 Vault 命令）。文件提供者是此 UI 的默认选项。

### 修改的文件（OpenClaw 仓库中的源代码位置）

| 文件 | 用途 |
|------|---------|
| `src/gateway/server-methods/secrets.ts` | Vault RPC（status、list、write、delete、migrate、authProfiles） |
| `src/gateway/server-methods/skills.ts` | 带 `vaultKeyId` 参数的技能更新 |
| `src/gateway/server-methods/plugins-ui.ts` | 插件视图注册 |
| `src/gateway/protocol/schema/agents-models-skills.ts` | SkillsUpdateParamsSchema 中的 `vaultKeyId` |
| `src/agents/skills-status.ts` | SkillStatusEntry 上的 `vaultKeyId` 字段、原始配置读取器 |
| `ui/src/ui/controllers/apikeys.ts` | Vault 感知状态、addVaultSecret、loadVaultOnlyKeys |
| `ui/src/ui/controllers/skills.ts` | VaultKeyEntry 类型、loadVaultKeys、linkSkillToVaultKey、addVaultKeyAndLink |
| `ui/src/ui/views/apikeys.ts` | Vault UI（横幅、徽章、迁移、添加表单、仅 Vault 密钥、重启横幅） |
| `ui/src/ui/views/skills.ts` | Vault 密钥选择器下拉菜单、内联创建、展开分组 |
| `ui/src/ui/app.ts` | 状态属性（vault、restart、技能密钥管理） |
| `ui/src/ui/app-render.ts` | vault 和 skills 的属性接线 |
| `ui/src/ui/app-settings.ts` | Vault 密钥的选项卡加载触发器 |
| `ui/src/ui/types.ts` | SkillStatusEntry 上的 `vaultKeyId` |
| `ui/src/ui/navigation.ts` | Vault 选项卡（锁图标），移除了 1password/discord 独立选项卡 |

### 参考文件

```
apikeys-ui/
├── SKILL.md                              # This file
├── INSTALL_INSTRUCTIONS.md               # Step-by-step installation (legacy)
└── reference/
    ├── apikeys-controller.ts             # UI controller (vault tab)
    ├── apikeys-views.ts                  # UI view (vault tab)
    ├── secrets-rpc.ts                    # Backend vault RPCs
    ├── skills-controller.ts             # UI controller (skills vault integration)
    ├── skills-views.ts                   # UI view (vault key selector)
    ├── skills-status.ts                  # Backend skill status with vaultKeyId
    └── skills-rpc.ts                     # Backend skills update RPC
```

## 关键设计决策

1. **保存时不自动重启** — `secrets.write` 不再调用 `reloadSecrets()`。带 "Restart Now" 按钮的重启横幅让用户决定何时重启。

2. **仅 Vault 密钥** — 以 `envEntry: false` 创建的密钥不出现在配置中。单独的 `secrets.list` 调用会找到所有 Vault 条目，并在专门的区块中显示孤立密钥。

3. **为 vaultKeyId 读取原始配置** — 运行时会将 SecretRef 解析为字符串，因此 `loadConfig()` 返回的是已解析的值。`extractVaultKeyIdFromConfig()` 直接读取原始 JSON 文件（带 mtime 缓存）以检测 SecretRef 对象。

4. **技能默认展开** — 所有 `<details>` 分组都以展开状态渲染，以获得更好的用户体验。默认折叠会隐藏需要配置的技能。

5. **技能使用 Vault 引用，而非明文** — 带 `primaryEnv` 的技能会获得 Vault 密钥选择器下拉菜单，而非密码输入框。关联会将 SecretRef 写入配置中的 `skills.entries.<key>.apiKey`。

6. **从技能内联创建密钥** — 技能下拉菜单中的 "＋ Add new vault key…" 一步创建 Vault 条目并关联，减少摩擦。

## 更新日志

### v3.0.0
- Vault 选项卡标题中的 **手动 "+ Add Secret" 表单** — 创建不带配置条目的 Vault 密钥
- **仅 Vault 密钥区块** — 显示 Vault 中未被配置引用的密钥
- **重启通知横幅** — 带 "Restart Now" 按钮的黄色警告取代自动重载
- **技能 Vault 密钥选择器** — 下拉菜单取代带 `primaryEnv` 技能的原始密码输入框
- **技能内联密钥创建** — "＋ Add new vault key…" 一步创建并关联
- **技能默认展开** — 所有分组打开，不再默认折叠
- **SkillStatusEntry 上的 vaultKeyId** — 读取原始配置 JSON 以检测 SecretRef 对象
- **secrets.write 上的 `envEntry` 参数** — 控制是否创建 env 块条目
- **skills.update 上的 `vaultKeyId` 参数** — 写入 SecretRef 或将技能与 Vault 密钥取消关联

### v2.0.0
- **Vault 支持的存储：** 密钥存储在 `~/.openclaw/secrets.json`（权限 0600）而非明文配置中
- **SecretRef 集成：** 配置值被替换为指向 Vault 的 OpenClaw SecretRef 对象
- **一键迁移：** "Migrate to Vault" 批量迁移所有明文密钥
- **Vault 状态横幅：** 绿色（全部安全）或黄色警告（检测到明文）
- **密钥徽章：** 每个密钥的 VAULT / PLAINTEXT / NOT SET
- **新 RPC：** `secrets.status`、`secrets.list`、`secrets.write`、`secrets.delete`、`secrets.migrate`
- **插件 UI 注册：** 从旧导航迁移到插件架构（settings 分组，位置 1）
- **自动提供者配置：** 保存密钥时若文件密钥提供者不存在则自动配置

### v1.1.0
- 动态密钥发现 — 扫描整个配置而非硬编码列表
- 按类别自动分组（Environment / Skills / Other）
- 即使未配置也显示常见的 env 密钥

### v1.0.0
- 带硬编码提供者插槽的初始版本
- 通过 `config.patch` 实现保存/清除功能
