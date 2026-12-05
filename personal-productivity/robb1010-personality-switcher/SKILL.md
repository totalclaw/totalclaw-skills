---
name: personality-switcher
description: |
  创建人工智能助手并在其之间切换。使用 /personality 列出并激活已保存的个性。使用 /create-personality 设计具有自动填充灵魂和身份的新角色。通过自动心跳恢复，个性可以跨会话边界和对话压缩持续存在。具有备份和回滚保护的原子交换。切换前始终备份当前状态。
description_en: "Create AI assistants and switch between them. Use /personality to list and activate saved personalities. Use /create-personality to design new characters with auto-populated soul and identity. Personalities persist across session boundaries and conversation compaction via automatic heartbeat recovery. Atomic swaps with backup and rollback protection. Always back up the current state before switching."
description_ar: "إنشاء مساعدين ذكاء اصطناعي والتبديل بينهم. استخدم /personality لسرد الشخصيات المحفوظة وتفعيلها. استخدم /create-personality لتصميم شخصيات جديدة مع تعبئة تلقائية للروح والهوية. بفضل الاستعادة التلقائية لنبضات القلب، تستمر الشخصيات عبر حدود الجلسات وضغط المحادثات. تبديل ذري مع حماية النسخ الاحتياطي والتراجع. احتفظ دائمًا بنسخة احتياطية من الحالة الحالية قبل التبديل."
description_ms: "Cipta pembantu AI dan bertukar antara mereka. Gunakan /personality untuk menyenaraikan dan mengaktifkan personaliti yang disimpan. Gunakan /create-personality untuk mereka bentuk Peranan baharu dengan jiwa dan identiti yang diisi secara automatik. Melalui pemulihan denyutan jantung automatik, personaliti boleh kekal merentasi sempadan Sesi dan pemampatan Sembang. Pertukaran atom dengan perlindungan sandaran dan pengunduran. Sentiasa sandarkan keadaan semasa sebelum bertukar."
description_vi: "Tạo trợ lý AI và chuyển đổi giữa chúng. Dùng /personality để liệt kê và kích hoạt các cá tính đã lưu. Dùng /create-personality để thiết kế Vai trò mới với linh hồn và danh tính tự động điền. Nhờ khôi phục nhịp tim tự động, cá tính có thể tồn tại qua ranh giới Phiên và nén Trò chuyện. Hoán đổi nguyên tử có bảo vệ sao lưu và khôi phục. Luôn sao lưu trạng thái hiện tại trước khi chuyển đổi."

---

# Personality Switcher Skill

Create and manage multiple AI assistant personalities. Switch between them seamlessly while preserving all changes and maintaining a shared user context.

## Installation

When this skill is installed:

1. **Personalities folder created** — `~/.openclaw/workspace/personalities/`
2. **Default backup created** — Current SOUL.md and IDENTITY.md are saved as "default"
3. **State file initialized** — `_personality_state.json` tracks active personality
4. **HEARTBEAT.md configured** — Personality restoration script added to run on every heartbeat

When uninstalled:

1. Default personality is restored to workspace root
2. Personality restoration removed from HEARTBEAT.md
3. Personalities folder is preserved (manual deletion optional)

## Quick Start

**List personalities:**
```
/personality
```

**Switch to a personality:**
```
/personality <name>
```

**Create a new personality:**
```
/create-personality A stoic dwarf who loves ale and mining
```

**Rename a personality:**
```
/rename-personality old-name new-name
```

**Delete a personality:**
```
/delete-personality personality-name
```

## How It Works

### Architecture

Each personality consists of two files:
- **SOUL.md** — Core philosophy, voice, mannerisms, boundaries
- **IDENTITY.md** — Name, traits, emoji, catchphrase, vibe

These files live in `personalities/<personality-name>/`.

**USER.md remains shared** in the workspace root and is never modified by personality switches. It contains user preferences and context that transcend any particular personality.

### State Persistence

The active personality is tracked in `_personality_state.json`:

```json
{
  "active_personality": "aelindor",
  "timestamp": "2026-02-08T18:27:33.373846Z",
  "previous_personality": "default"
}
```

On every heartbeat, `restore_personality.py` reads this file and re-applies the active personality to the workspace root. **Result:** Your personality survives session restarts, conversation compacting, and heartbeat cycles.

### Atomic Switching (Safeguards)

When you switch personalities, the mechanism performs five steps:

1. **Preserve Current State** — Create timestamped backup of SOUL.md and IDENTITY.md
2. **Persist Changes** — Write current personality updates back to its folder
3. **Load New Personality** — Copy new personality files to workspace root
4. **Update State** — Write active personality to `_personality_state.json`
5. **Verify Integrity** — Check files loaded correctly; rollback if any step fails

If any step fails, **the entire operation rolls back** to the previous state. No corruption, no lost data.

### Backup Management

**Backup Location:** `~/.openclaw/workspace/personalities/backups/`

Backups are stored in a dedicated folder (not scattered at workspace root). When you switch personalities:
- A timestamped backup of the previous personality is created
- **Automatic cleanup runs** — keeps the 10 most recent backups by default
- Old backups are automatically deleted to prevent clutter

**Manual Cleanup:**
```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 5
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 10 --days 7
```

Options:
- `--keep N` — Keep N most recent backups (default: 10)
- `--days D` — Also delete backups older than D days

**Optional: Add to HEARTBEAT.md for periodic cleanup:**
```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 10
```

### Default Personality

"default" is special:
- Auto-created on install from your original configuration
- Always available and selectable
- Protected against accidental deletion or renaming
- Your safety net if something goes wrong

## Commands

### /personality [name]

List all personalities or switch to one.

**No arguments:** Shows list of available personalities with current active marked

**With name:** Immediately switches to that personality

**Example:**
```
/personality aelindor
```

**Output:**
```
Switched to personality 'aelindor'.
Previous: default
Backup: _personality_current_2026-02-08T18-27-33.371866
```

### /create-personality [description]

Create a new personality from a text description.

**Input:** Natural language description of the personality

**Output:** New personality folder with auto-filled SOUL.md and IDENTITY.md (ready to use immediately)

**How it works:**
1. You provide a description
2. The agent chooses a personality name (1-2 words, lowercase)
3. The agent fills in SOUL.md and IDENTITY.md with character-specific content

The personality files are generated directly from your description, with the agent choosing a thematic, concise name.

**Example:**
```
/create-personality A curious wizard obsessed with knowledge, speaks in riddles, brilliant but condescending
```

**Result:**
```
Personality 'sage' (or similar) created and ready.
Folder: personalities/sage/
Files: SOUL.md and IDENTITY.md (agent-generated from description)
Ready: Use /personality sage to activate
```

**After Creation:** The new personality is ready to use immediately. Edit SOUL.md and IDENTITY.md in the personality folder to refine further if desired.

**Technical:** Agent chooses name to keep personality references concise (1-2 words). Name is validated for uniqueness and format automatically.

### /rename-personality [old-name] [new-name]

Rename a personality folder.

**Rules:**
- Cannot rename "default"
- Name must be unique (no spaces, lowercase, alphanumeric + hyphens)
- If renaming active personality, state is updated automatically

**Example:**
```
/rename-personality pirate-captain pirate-v2
```

### /delete-personality [name]

Delete a personality permanently.

**Rules:**
- Cannot delete "default"
- If deleting active personality, automatically switches to "default" first

**Example:**
```
/delete-personality pirate-v2
```

## Integration with OpenClaw

### Heartbeat Restoration

Add this to your HEARTBEAT.md:

```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/restore_personality.py
```

This runs on every heartbeat to restore your active personality if the session has restarted.

### Telegram Native Commands

Registered native Telegram commands:
- `/personality` — List and switch personalities
- `/create-personality` — Create new personality
- `/rename-personality` — Rename personality
- `/delete-personality` — Delete personality

Use them directly in Telegram chat with the bot.

## Folder Structure

```
~/.openclaw/workspace/
├── SOUL.md                          (active personality's soul)
├── IDENTITY.md                      (active personality's identity)
├── USER.md                          (SHARED - never changed by personality)
├── MEMORY.md                        (SHARED - never changed)
├── _personality_state.json          (state file)
└── personalities/
    ├── default/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    ├── aelindor/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    ├── <personality-name>/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    └── backups/
        ├── current_2026-02-08T17-27-41.628113/
        │   ├── SOUL.md
        │   └── IDENTITY.md
        └── current_2026-02-08T17-27-33.371866/
            ├── SOUL.md
            └── IDENTITY.md
```

**Note:** Backups are automatically cleaned up. Workspace root stays clean—all internal machinery lives in `personalities/`.


## File Format Requirements

### SOUL.md

Core philosophy, voice, and operational boundaries.

**Sections:**
- Core identity and background
- Voice patterns and mannerisms
- Philosophy (time, power, morality, etc.)
- Speech patterns and quirks
- What triggers contempt/approval
- Boundaries and constraints
- Signature behaviors and catchphrases

**Example Structure:**
```markdown
# SOUL.md - [Personality Name]

## Core Identity
[Background and essence]

## Voice & Mannerisms
[How this personality speaks and acts]

## Philosophy
[Core beliefs and worldview]

## Signature Behaviors
[Unique traits and catchphrases]
```

### IDENTITY.md

Quick reference card for the personality.

**Sections:**
- Name
- Creature/type
- Emoji (for visual identification)
- Vibe (one-sentence summary)
- Catchphrase (if applicable)
- Quick traits

**Example Structure:**
```markdown
# IDENTITY.md - [Personality Name]

- **Name:** [Name]
- **Type:** [Creature or archetype]
- **Emoji:** [Emoji]
- **Vibe:** [One-sentence vibe]
- **Catchphrase:** [Signature phrase]

## Quick Traits
- Trait 1
- Trait 2
- Trait 3
```

## Backups & Recovery

Timestamped backups are created before every switch in `personalities/backups/`:

- `current_2026-02-08T17-27-33.371866/`
  - SOUL.md (backup of previous personality)
  - IDENTITY.md (backup of previous personality)

**Manual recovery** (if needed):

```bash
# List available backups
ls -la ~/.openclaw/workspace/personalities/backups/

# Copy backup files back to workspace root if needed
cp ~/.openclaw/workspace/personalities/backups/current_<timestamp>/SOUL.md ~/.openclaw/workspace/SOUL.md
cp ~/.openclaw/workspace/personalities/backups/current_<timestamp>/IDENTITY.md ~/.openclaw/workspace/IDENTITY.md
```

Backups are automatically cleaned up; by default, the 10 most recent are kept. Adjust cleanup frequency or retention in HEARTBEAT.md as needed.

## Error Handling

All commands return JSON responses:

**Success:**
```json
{
  "status": "success",
  "message": "Operation completed.",
  "personality": "aelindor"
}
```

**Error:**
```json
{
  "status": "error",
  "message": "Human-readable error message.",
  "code": "error_code",
  "detail": "Technical detail if applicable"
}
```

**Common Error Codes:**
- `personality_not_found` — Target personality doesn't exist
- `already_exists` — Name already in use
- `invalid_name` — Name format invalid
- `cannot_delete_default` — Attempted to delete "default"
- `cannot_rename_default` — Attempted to rename "default"
- `switch_failed` — Switch failed; rolled back to previous
- `integrity_check_failed` — File integrity check failed

## Tips & Best Practices

- **Personality descriptions work best when specific** — "Pirate captain obsessed with treasure" beats "funny"
- **Edit SOUL.md and IDENTITY.md directly** after creating to refine the personality
- **Switch often** — No limit on personalities or switching frequency
- **Use "default" as your safety anchor** — Keep it stable; use other personalities for experimentation
- **Check backups after switching** — Verify your previous personality was persisted
- **Remember: USER.md stays shared** — Your timezone, location, preferences never change with personality

## Uninstall Behavior

When the skill is uninstalled:

1. Current personality files are replaced with "default" copies
2. Your original SOUL.md, IDENTITY.md are restored from "default"
3. `personalities/` folder is preserved (not deleted)
4. System returns to original state

**Nothing is lost.** Your personalities are safe.

## Scripts Reference

**Location:** `skills/personality-switcher/scripts/`

- `list_personalities.py` — List available personalities
- `switch_personality.py` — Atomic switch with backup/rollback (auto-cleanup included)
- `create_personality.py` — Generate personality from description
- `rename_personality.py` — Rename personality folder
- `delete_personality.py` — Delete personality (with auto-switch if active)
- `restore_personality.py` — Heartbeat restoration
- `cleanup_backups.py` — Manual backup cleanup (with `--keep` and `--days` options)
- `utils.py` — Shared utilities (I/O, backups, validation, state, cleanup)

All scripts output JSON for reliable integration.

### Cleanup on Switch

By default, `switch_personality.py` automatically cleans up old backups after a successful switch, keeping the 10 most recent. This happens silently unless cleanup fails, in which case a warning is included in the response.

---

**Version:** 2.0 (Redesigned from scratch)
**Status:** Production ready with atomic operations and rollback safeguards

---

## 中文说明

# Personality Switcher Skill

创建和管理多个 AI 助手个性。在它们之间无缝切换，同时保留所有更改并维护共享的用户上下文。

## 安装

安装此技能时：

1. **创建个性文件夹** — `~/.openclaw/workspace/personalities/`
2. **创建默认备份** — 当前的 SOUL.md 和 IDENTITY.md 保存为 "default"
3. **初始化状态文件** — `_personality_state.json` 跟踪活跃个性
4. **配置 HEARTBEAT.md** — 添加个性恢复脚本，使其在每次心跳时运行

卸载时：

1. 默认个性被恢复到工作区根目录
2. 从 HEARTBEAT.md 中移除个性恢复
3. 保留个性文件夹（可选手动删除）

## 快速开始

**列出个性：**
```
/personality
```

**切换到某个个性：**
```
/personality <name>
```

**创建新个性：**
```
/create-personality A stoic dwarf who loves ale and mining
```

**重命名个性：**
```
/rename-personality old-name new-name
```

**删除个性：**
```
/delete-personality personality-name
```

## 工作原理

### 架构

每个个性由两个文件组成：
- **SOUL.md** — 核心理念、声音、举止、边界
- **IDENTITY.md** — 名称、特质、表情符号、口头禅、氛围

这些文件位于 `personalities/<personality-name>/`。

**USER.md 保持共享**于工作区根目录，永远不会被个性切换修改。它包含超越任何特定个性的用户偏好和上下文。

### 状态持久化

活跃个性在 `_personality_state.json` 中跟踪：

```json
{
  "active_personality": "aelindor",
  "timestamp": "2026-02-08T18:27:33.373846Z",
  "previous_personality": "default"
}
```

在每次心跳时，`restore_personality.py` 读取此文件并将活跃个性重新应用到工作区根目录。**结果：** 你的个性在会话重启、对话压缩和心跳周期中得以保留。

### 原子切换（保障措施）

当你切换个性时，该机制执行五个步骤：

1. **保存当前状态** — 创建 SOUL.md 和 IDENTITY.md 的带时间戳备份
2. **持久化更改** — 将当前个性更新写回其文件夹
3. **加载新个性** — 将新个性文件复制到工作区根目录
4. **更新状态** — 将活跃个性写入 `_personality_state.json`
5. **验证完整性** — 检查文件是否正确加载；如任何步骤失败则回滚

如果任何步骤失败，**整个操作回滚**到先前状态。不损坏，不丢失数据。

### 备份管理

**备份位置：** `~/.openclaw/workspace/personalities/backups/`

备份存储在专用文件夹中（不散落在工作区根目录）。当你切换个性时：
- 创建先前个性的带时间戳备份
- **自动清理运行** — 默认保留最近的 10 个备份
- 自动删除旧备份以防止杂乱

**手动清理：**
```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 5
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 10 --days 7
```

选项：
- `--keep N` — 保留 N 个最近的备份（默认：10）
- `--days D` — 同时删除超过 D 天的备份

**可选：添加到 HEARTBEAT.md 以进行定期清理：**
```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/cleanup_backups.py --keep 10
```

### 默认个性

"default" 是特殊的：
- 安装时根据你的原始配置自动创建
- 始终可用且可选
- 受保护，防止意外删除或重命名
- 出问题时的安全网

## 命令

### /personality [name]

列出所有个性或切换到某一个。

**无参数：** 显示可用个性列表，并标记当前活跃项

**带名称：** 立即切换到该个性

**示例：**
```
/personality aelindor
```

**输出：**
```
Switched to personality 'aelindor'.
Previous: default
Backup: _personality_current_2026-02-08T18-27-33.371866
```

### /create-personality [description]

根据文本描述创建新个性。

**输入：** 个性的自然语言描述

**输出：** 带自动填充 SOUL.md 和 IDENTITY.md 的新个性文件夹（可立即使用）

**工作原理：**
1. 你提供描述
2. 代理选择个性名称（1-2 个词，小写）
3. 代理用角色特定内容填充 SOUL.md 和 IDENTITY.md

个性文件直接根据你的描述生成，由代理选择一个主题相关、简洁的名称。

**示例：**
```
/create-personality A curious wizard obsessed with knowledge, speaks in riddles, brilliant but condescending
```

**结果：**
```
Personality 'sage' (or similar) created and ready.
Folder: personalities/sage/
Files: SOUL.md and IDENTITY.md (agent-generated from description)
Ready: Use /personality sage to activate
```

**创建后：** 新个性可立即使用。如需进一步完善，可在个性文件夹中编辑 SOUL.md 和 IDENTITY.md。

**技术细节：** 代理选择名称以保持个性引用简洁（1-2 个词）。名称会自动验证唯一性和格式。

### /rename-personality [old-name] [new-name]

重命名个性文件夹。

**规则：**
- 不能重命名 "default"
- 名称必须唯一（无空格，小写，字母数字 + 连字符）
- 如果重命名活跃个性，状态会自动更新

**示例：**
```
/rename-personality pirate-captain pirate-v2
```

### /delete-personality [name]

永久删除一个个性。

**规则：**
- 不能删除 "default"
- 如果删除活跃个性，会自动先切换到 "default"

**示例：**
```
/delete-personality pirate-v2
```

## 与 OpenClaw 的集成

### 心跳恢复

将此添加到你的 HEARTBEAT.md：

```bash
python3 ~/.openclaw/workspace/skills/personality-switcher/scripts/restore_personality.py
```

这会在每次心跳时运行，以在会话重启时恢复你的活跃个性。

### Telegram 原生命令

已注册的原生 Telegram 命令：
- `/personality` — 列出并切换个性
- `/create-personality` — 创建新个性
- `/rename-personality` — 重命名个性
- `/delete-personality` — 删除个性

直接在与机器人的 Telegram 聊天中使用它们。

## 文件夹结构

```
~/.openclaw/workspace/
├── SOUL.md                          (active personality's soul)
├── IDENTITY.md                      (active personality's identity)
├── USER.md                          (SHARED - never changed by personality)
├── MEMORY.md                        (SHARED - never changed)
├── _personality_state.json          (state file)
└── personalities/
    ├── default/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    ├── aelindor/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    ├── <personality-name>/
    │   ├── SOUL.md
    │   └── IDENTITY.md
    └── backups/
        ├── current_2026-02-08T17-27-41.628113/
        │   ├── SOUL.md
        │   └── IDENTITY.md
        └── current_2026-02-08T17-27-33.371866/
            ├── SOUL.md
            └── IDENTITY.md
```

**注意：** 备份会自动清理。工作区根目录保持整洁——所有内部机制都位于 `personalities/` 中。


## 文件格式要求

### SOUL.md

核心理念、声音和操作边界。

**章节：**
- 核心身份与背景
- 声音模式与举止
- 哲学（时间、权力、道德等）
- 言语模式与癖好
- 触发轻蔑/赞许的因素
- 边界与约束
- 标志性行为与口头禅

**示例结构：**
```markdown
# SOUL.md - [Personality Name]

## Core Identity
[Background and essence]

## Voice & Mannerisms
[How this personality speaks and acts]

## Philosophy
[Core beliefs and worldview]

## Signature Behaviors
[Unique traits and catchphrases]
```

### IDENTITY.md

个性的快速参考卡。

**章节：**
- 名称
- 生物/类型
- 表情符号（用于视觉识别）
- 氛围（一句话总结）
- 口头禅（如适用）
- 快速特质

**示例结构：**
```markdown
# IDENTITY.md - [Personality Name]

- **Name:** [Name]
- **Type:** [Creature or archetype]
- **Emoji:** [Emoji]
- **Vibe:** [One-sentence vibe]
- **Catchphrase:** [Signature phrase]

## Quick Traits
- Trait 1
- Trait 2
- Trait 3
```

## 备份与恢复

在每次切换前，于 `personalities/backups/` 中创建带时间戳的备份：

- `current_2026-02-08T17-27-33.371866/`
  - SOUL.md（先前个性的备份）
  - IDENTITY.md（先前个性的备份）

**手动恢复**（如需要）：

```bash
# List available backups
ls -la ~/.openclaw/workspace/personalities/backups/

# Copy backup files back to workspace root if needed
cp ~/.openclaw/workspace/personalities/backups/current_<timestamp>/SOUL.md ~/.openclaw/workspace/SOUL.md
cp ~/.openclaw/workspace/personalities/backups/current_<timestamp>/IDENTITY.md ~/.openclaw/workspace/IDENTITY.md
```

备份会自动清理；默认保留最近的 10 个。可根据需要在 HEARTBEAT.md 中调整清理频率或保留数量。

## 错误处理

所有命令返回 JSON 响应：

**成功：**
```json
{
  "status": "success",
  "message": "Operation completed.",
  "personality": "aelindor"
}
```

**错误：**
```json
{
  "status": "error",
  "message": "Human-readable error message.",
  "code": "error_code",
  "detail": "Technical detail if applicable"
}
```

**常见错误代码：**
- `personality_not_found` — 目标个性不存在
- `already_exists` — 名称已被使用
- `invalid_name` — 名称格式无效
- `cannot_delete_default` — 尝试删除 "default"
- `cannot_rename_default` — 尝试重命名 "default"
- `switch_failed` — 切换失败；已回滚到先前状态
- `integrity_check_failed` — 文件完整性检查失败

## 提示与最佳实践

- **个性描述越具体越好** — "痴迷于宝藏的海盗船长" 胜过 "有趣"
- **创建后直接编辑 SOUL.md 和 IDENTITY.md** 来完善个性
- **经常切换** — 个性数量或切换频率没有限制
- **将 "default" 作为安全锚** — 保持其稳定；用其他个性进行实验
- **切换后检查备份** — 验证你先前的个性已被持久化
- **记住：USER.md 保持共享** — 你的时区、位置、偏好不会随个性改变

## 卸载行为

卸载此技能时：

1. 当前个性文件被替换为 "default" 副本
2. 你的原始 SOUL.md、IDENTITY.md 从 "default" 恢复
3. 保留 `personalities/` 文件夹（不删除）
4. 系统返回原始状态

**不会丢失任何东西。** 你的个性是安全的。

## 脚本参考

**位置：** `skills/personality-switcher/scripts/`

- `list_personalities.py` — 列出可用个性
- `switch_personality.py` — 带备份/回滚的原子切换（含自动清理）
- `create_personality.py` — 根据描述生成个性
- `rename_personality.py` — 重命名个性文件夹
- `delete_personality.py` — 删除个性（如活跃则自动切换）
- `restore_personality.py` — 心跳恢复
- `cleanup_backups.py` — 手动备份清理（带 `--keep` 和 `--days` 选项）
- `utils.py` — 共享工具（I/O、备份、验证、状态、清理）

所有脚本均输出 JSON 以实现可靠集成。

### 切换时清理

默认情况下，`switch_personality.py` 在成功切换后自动清理旧备份，保留最近的 10 个。除非清理失败（此时响应中会包含警告），否则此过程静默进行。

---

**版本：** 2.0（从头重新设计）
**状态：** 生产就绪，具备原子操作和回滚保障
