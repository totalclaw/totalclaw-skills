---
name: safe-update
description: 从源代码更新 OpenClaw。支持自定义项目路径和分支。包括拉取最新分支、变基、构建和安装、重新启动服务。当用户要求更新 OpenClaw、同步源、变基分支或重建时触发。
description_en: "Updated OpenClaw from source. Supports custom project paths and branches. This includes pulling the latest branch, rebasing, building and installing, and restarting the service. Triggered when a user requests an update to OpenClaw, a sync source, a rebase branch, or a rebuild."
description_ar: "تم التحديث OpenClaw من المصدر. يدعم مسارات وفروع المشروع المخصصة. يتضمن ذلك سحب أحدث فرع وإعادة الخدمة وإنشائها وتثبيتها وإعادة تشغيلها. يتم تشغيله عندما يطلب المستخدم تحديثًا لـ OpenClaw، أو مصدر مزامنة، أو فرع إعادة الأساس، أو إعادة البناء."
description_ms: "Kemas kini OpenClaw daripada kod sumber. Menyokong laluan projek dan cawangan tersuai. Termasuk tarik cawangan terkini, rebase, bina dan pasang, mulakan semula perkhidmatan. Dicetuskan apabila pengguna meminta kemas kini OpenClaw, selaras sumber, rebase cawangan atau bina semula."
description_vi: "Cập nhật OpenClaw từ mã nguồn. Hỗ trợ đường dẫn dự án và nhánh tùy chỉnh. Bao gồm kéo nhánh mới nhất, rebase, build và cài đặt, khởi động lại dịch vụ. Kích hoạt khi người dùng yêu cầu cập nhật OpenClaw, đồng bộ nguồn, rebase nhánh hoặc build lại."

---

# Safe Update

Update OpenClaw from source to the latest version while preserving local changes.

## ⚠️ Important Warnings

- This script performs **git rebase** and **git push --force** - may lose local changes if not properly committed
- Uses **npm i -g .** for global installation - may require sudo
- Uses **systemctl --user restart** - will restart the OpenClaw service
- **Backup your config before running!** (see below)

## Requirements

Required binaries (must be installed):
- `git`
- `npm` / `node`
- `systemctl` (for restarting gateway)

## Configuration

### Environment Variables (optional)

```bash
# Set custom project path
export OPENCLAW_PROJECT_DIR="/path/to/openclaw"

# Set custom branch (default: main)
export OPENCLAW_BRANCH="your-feature-branch"

# Enable dry-run mode (no actual changes)
export DRY_RUN="true"
```

### Or Pass as Arguments

```bash
./update.sh --dir /path/to/openclaw --branch your-branch
```

## Workflow

### Step 1: Analyze Current State (Must Run First)

Before executing any update, check:
1. Whether the current branch has uncommitted changes
2. Whether the current branch has local modifications
3. Whether upstream has new commits
4. Recommend the most appropriate update strategy based on the situation

**Recommended Strategy:**

| Scenario | Recommended Method | Rationale |
|----------|-------------------|----------|
| Uncommitted local changes | Commit/stash first, then **merge** | Safe, no lost changes |
| Only clean local commits | **merge** or **rebase** | merge is safer, rebase keeps history clean |
| Preparing a PR | **rebase** recommended | Keeps history tidy |
| Routine dev update | **merge** recommended | Simple, less error-prone |

### Step 2: Ask User for Confirmation

After presenting the recommended options, **you must wait for user confirmation** before executing.

### Step 3: Execute Update

```bash
# 1. Enter project directory
cd "${OPENCLAW_PROJECT_DIR:-$HOME/projects/openclaw}"

# 2. Backup config files (good practice before update!)
echo "=== Backing up config files ==="
mkdir -p ~/.openclaw/backups
BACKUP_SUFFIX=$(date +%Y%m%d-%H%M%S)

# Backup main config
cp ~/.openclaw/openclaw.json ~/.openclaw/backups/openclaw.json.bak.$BACKUP_SUFFIX
echo "✅ Backed up: openclaw.json"

# Backup auth profiles (if exists)
if [ -f ~/.openclaw/agents/main/agent/auth-profiles.json ]; then
  cp ~/.openclaw/agents/main/agent/auth-profiles.json \
     ~/.openclaw/backups/auth-profiles.json.bak.$BACKUP_SUFFIX
  echo "✅ Backed up: auth-profiles.json"
fi

echo "💡 Backups saved to: ~/.openclaw/backups/"
echo ""

# 3. Add upstream repository (if not added)
git remote add upstream https://github.com/openclaw/openclaw.git 2>/dev/null || true

# 4. Fetch upstream changes
git fetch upstream

# 5. Update target branch (use merge or rebase based on user's choice)
git checkout $BRANCH
# merge: git merge upstream/$BRANCH
# rebase: git rebase upstream/$BRANCH

# 6. View changelog
echo "=== Full Changelog ==="
CURRENT_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "v$(node -e 'console.log(require("./package.json").version)')")
echo "Current version: $CURRENT_TAG"
echo ""

# 7. Build and install
npm run build
npm i -g .

# 8. Reinstall systemd service (to update version number)
echo "=== Reinstalling Gateway service ==="
openclaw daemon install --force

# 9. Check version
NEW_VERSION=$(openclaw --version)
echo "✅ Update complete! New version: $NEW_VERSION"
echo ""

# 10. Ask user whether to restart
echo "=== Gateway needs restart to apply updates ==="
echo "Confirm restart? (y/N)"
```

## Quick Script

Run `scripts/update.sh` to automatically complete all steps above.

### Command Line Options

```bash
./update.sh [OPTIONS]

Options:
  --dir PATH       OpenClaw project directory (default: $HOME/projects/openclaw)
  --branch NAME    Git branch to update (default: main)
  --mode MODE      Update mode: merge or rebase (if not specified, will analyze and recommend)
  --dry-run       Show what would be done without executing
  --help          Show this help message
```

### Examples

```bash
# Update with defaults (will analyze and recommend)
./update.sh

# Update specific branch
./update.sh --branch feat/my-branch

# Force merge mode
./update.sh --mode merge

# Force rebase mode
./update.sh --mode rebase

# Dry run (preview only)
./update.sh --dry-run

# Custom project path
./update.sh --dir /opt/openclaw --branch main
```

## Notes

- **Rebase may cause conflicts** - if conflicts occur, resolve manually and continue
- **Force push** - after rebase, if pushing to fork, use `git push --force`
- **Service reinstall** - will update version in systemd unit file
- **User confirms restart** - Gateway will not restart until you confirm
- **Backup first** - always backup before updating!

## Troubleshooting

### Git Conflicts During Rebase

```bash
# Resolve conflicts manually, then:
git add .
git rebase --continue
# Continue with build steps
```

### Build Fails

```bash
# Clean and retry:
rm -rf node_modules dist
npm install
npm run build
```

### Gateway Won't Start

```bash
# Check status:
systemctl --user status openclaw-gateway

# View logs:
journalctl --user -u openclaw-gateway -n 50
```

---

## 中文说明

# 安全更新（Safe Update）

从源代码将 OpenClaw 更新到最新版本，同时保留本地更改。

## ⚠️ 重要警告

- 此脚本执行 **git rebase** 和 **git push --force** —— 如果未正确提交，可能丢失本地更改
- 使用 **npm i -g .** 进行全局安装 —— 可能需要 sudo
- 使用 **systemctl --user restart** —— 将重启 OpenClaw 服务
- **运行前请备份你的配置！**（见下文）

## 要求

必需的二进制文件（必须已安装）：
- `git`
- `npm` / `node`
- `systemctl`（用于重启网关）

## 配置

### 环境变量（可选）

```bash
# Set custom project path
export OPENCLAW_PROJECT_DIR="/path/to/openclaw"

# Set custom branch (default: main)
export OPENCLAW_BRANCH="your-feature-branch"

# Enable dry-run mode (no actual changes)
export DRY_RUN="true"
```

### 或作为参数传递

```bash
./update.sh --dir /path/to/openclaw --branch your-branch
```

## 工作流

### 步骤 1：分析当前状态（必须先运行）

在执行任何更新之前，检查：
1. 当前分支是否有未提交的更改
2. 当前分支是否有本地修改
3. 上游是否有新提交
4. 根据情况推荐最合适的更新策略

**推荐策略：**

| 场景 | 推荐方法 | 理由 |
|----------|-------------------|----------|
| 有未提交的本地更改 | 先提交/暂存，然后 **merge** | 安全，不丢失更改 |
| 仅有干净的本地提交 | **merge** 或 **rebase** | merge 更安全，rebase 保持历史整洁 |
| 准备 PR | 推荐 **rebase** | 保持历史整洁 |
| 例行开发更新 | 推荐 **merge** | 简单，不易出错 |

### 步骤 2：请求用户确认

在呈现推荐选项后，**你必须等待用户确认**才能执行。

### 步骤 3：执行更新

```bash
# 1. Enter project directory
cd "${OPENCLAW_PROJECT_DIR:-$HOME/projects/openclaw}"

# 2. Backup config files (good practice before update!)
echo "=== Backing up config files ==="
mkdir -p ~/.openclaw/backups
BACKUP_SUFFIX=$(date +%Y%m%d-%H%M%S)

# Backup main config
cp ~/.openclaw/openclaw.json ~/.openclaw/backups/openclaw.json.bak.$BACKUP_SUFFIX
echo "✅ Backed up: openclaw.json"

# Backup auth profiles (if exists)
if [ -f ~/.openclaw/agents/main/agent/auth-profiles.json ]; then
  cp ~/.openclaw/agents/main/agent/auth-profiles.json \
     ~/.openclaw/backups/auth-profiles.json.bak.$BACKUP_SUFFIX
  echo "✅ Backed up: auth-profiles.json"
fi

echo "💡 Backups saved to: ~/.openclaw/backups/"
echo ""

# 3. Add upstream repository (if not added)
git remote add upstream https://github.com/openclaw/openclaw.git 2>/dev/null || true

# 4. Fetch upstream changes
git fetch upstream

# 5. Update target branch (use merge or rebase based on user's choice)
git checkout $BRANCH
# merge: git merge upstream/$BRANCH
# rebase: git rebase upstream/$BRANCH

# 6. View changelog
echo "=== Full Changelog ==="
CURRENT_TAG=$(git describe --tags --abbrev=0 2>/dev/null || echo "v$(node -e 'console.log(require("./package.json").version)')")
echo "Current version: $CURRENT_TAG"
echo ""

# 7. Build and install
npm run build
npm i -g .

# 8. Reinstall systemd service (to update version number)
echo "=== Reinstalling Gateway service ==="
openclaw daemon install --force

# 9. Check version
NEW_VERSION=$(openclaw --version)
echo "✅ Update complete! New version: $NEW_VERSION"
echo ""

# 10. Ask user whether to restart
echo "=== Gateway needs restart to apply updates ==="
echo "Confirm restart? (y/N)"
```

## 快速脚本

运行 `scripts/update.sh` 可自动完成上述所有步骤。

### 命令行选项

```bash
./update.sh [OPTIONS]

Options:
  --dir PATH       OpenClaw project directory (default: $HOME/projects/openclaw)
  --branch NAME    Git branch to update (default: main)
  --mode MODE      Update mode: merge or rebase (if not specified, will analyze and recommend)
  --dry-run       Show what would be done without executing
  --help          Show this help message
```

### 示例

```bash
# Update with defaults (will analyze and recommend)
./update.sh

# Update specific branch
./update.sh --branch feat/my-branch

# Force merge mode
./update.sh --mode merge

# Force rebase mode
./update.sh --mode rebase

# Dry run (preview only)
./update.sh --dry-run

# Custom project path
./update.sh --dir /opt/openclaw --branch main
```

## 注意事项

- **Rebase 可能导致冲突** —— 如发生冲突，请手动解决并继续
- **强制推送** —— rebase 后，如果推送到 fork，使用 `git push --force`
- **服务重装** —— 将更新 systemd 单元文件中的版本号
- **用户确认重启** —— 网关在你确认前不会重启
- **先备份** —— 更新前务必备份！

## 故障排查

### Rebase 期间的 Git 冲突

```bash
# Resolve conflicts manually, then:
git add .
git rebase --continue
# Continue with build steps
```

### 构建失败

```bash
# Clean and retry:
rm -rf node_modules dist
npm install
npm run build
```

### 网关无法启动

```bash
# Check status:
systemctl --user status openclaw-gateway

# View logs:
journalctl --user -u openclaw-gateway -n 50
```
