---
name: mini-diary
description: 由人工智能驱动的最小日记，具有智能自动标记和可选的云同步功能。非常适合日常日记、工作日志或项目跟踪。
description_en: "Minimal diary powered by AI with smart auto-tagging and optional cloud sync. Perfect for daily journaling, work logs or project tracking."
description_ar: "الحد الأدنى من المذكرات المدعومة بالذكاء الاصطناعي مع وضع العلامات التلقائي الذكي والمزامنة السحابية الاختيارية. مثالية لليوميات اليومية، وسجلات العمل أو تتبع المشروع."
description_ms: "Diari mini dikuasakan AI dengan penandaan automatik pintar dan penyegerakan awan pilihan. Sesuai untuk diari harian, log kerja atau penjejakan projek."
description_vi: "Nhật ký tối giản do AI hỗ trợ, có gắn thẻ tự động thông minh và đồng bộ đám mây tùy chọn. Rất phù hợp cho nhật ký hằng ngày, nhật ký công việc hoặc theo dõi dự án."
allowed-tools: Bash(mini-diary:*)
---

# 📓 Mini Diary Skill

Your AI-powered mini diary. Small footprint, smart features.

## ✨ Features

- **📝 Simple Daily Logging**: Clean Markdown format with date, weather, notes, and todos
- **🏷️ Smart Auto-Tagging**: AI analyzes content and adds relevant tags automatically
- **🔍 Powerful Search**: Search by tags, date, or content with context
- **📊 Basic Statistics**: Tag frequency and completion rate tracking
- **☁️ Cloud Sync Ready**: Optional NextCloud integration with detailed guide
- **🔓 Open Format**: Plain Markdown files - you own your data

## 🚀 Quick Start

### Installation

```bash
# Install via ClawHub
clawhub install mini-diary
```

### Basic Usage

```bash
# Add a note (auto-tagging happens automatically)
mini-diary add "Met with client about P1S delivery"

# Add a todo item (use [ ] for pending, [x] for completed)
# The todo will be added to the current day's todo section
echo "- [ ] Follow up with supplier" >> ~/diary.md
echo "- [x] Submit monthly report" >> ~/diary.md

# Search by tag
mini-diary search --tag "📦"

# Search by date
mini-diary search --date "2024-02-22"

# Search in content
mini-diary search "client meeting"

# View statistics
mini-diary search --stats

# List all available tags
mini-diary search --list-tags
```

## 📁 Diary Format

Mini Diary uses a simple Markdown format:

```markdown
# 📓 My Diary

## 📅 2024-02-22 Thursday

### 📝 Notes

- Met with client about P1S delivery 📦🎋
- Fixed heating issue on X1C printer 🔧🎋
- Submitted monthly invoice 💰

### ✅ Todos

- [ ] Follow up with supplier
- [x] Update inventory spreadsheet
```

## ✅ Managing Todos

### Adding Todos
Since todos are simple Markdown task lists, you can add them directly:

```bash
# Add a pending todo
echo "- [ ] Call client for follow-up" >> ~/diary.md

# Add a completed todo  
echo "- [x] Submit weekly report" >> ~/diary.md

# Add multiple todos
cat >> ~/diary.md << 'EOF'
- [ ] Order more filament
- [x] Backup server data
- [ ] Schedule team meeting
EOF
```

### Todo Best Practices
1. **Start with date**: Ensure you're adding to the correct day's section
2. **Use clear descriptions**: "Call John re: P1S delivery" not just "Call John"
3. **Update status**: Change `[ ]` to `[x]` when completed
4. **Review daily**: Check todos at start/end of each day

### Finding Todos
```bash
# Search for pending todos
grep "\[ \]" ~/diary.md

# Search for completed todos
grep "\[x\]" ~/diary.md

# Count todos by status
grep -c "\[ \]" ~/diary.md  # Pending count
grep -c "\[x\]" ~/diary.md  # Completed count
```

## 🏷️ Auto-Tagging System

The AI automatically adds tags based on content:

| Tag | Meaning | Example Triggers |
|-----|---------|------------------|
| 🏠 | Family | home, family, household |
| 💰 | Finance | invoice, payment, accounting |
| 📦 | Order | order, purchase, stock |
| 🚚 | Shipping | shipping, delivery, logistics |
| 💻 | Tech | software, system, computer |
| 🔧 | Support | repair, fix, issue, problem |
| 🎋 | Bambu | bambu, 3d print, printer |
| 📋 | Form | form, report, data, spreadsheet |
| 📅 | Daily | (default for routine notes) |

## ☁️ NextCloud Integration (Optional)

### Setup

1. Set environment variable:
```bash
export NEXTCLOUD_SYNC_DIR="/path/to/nextcloud/diary"
```

2. Mini Diary will automatically sync to this directory.

### ⚠️ Important Notes

**File Permissions**: NextCloud requires specific file ownership:
```bash
# After copying files to NextCloud directory:
chown www-data:www-data /path/to/diary.md

# Or using Docker:
docker exec nextcloud_app chown www-data:www-data /var/www/html/data/...
```

**Scan Command Required**: NextCloud won't detect changes automatically:
```bash
docker exec nextcloud_app php occ files:scan [username]
```

## ⚙️ Configuration

### Environment Variables

```bash
# Diary file location
export DIARY_FILE="$HOME/my-diary.md"

# NextCloud sync directory
export NEXTCLOUD_SYNC_DIR="/path/to/nextcloud"

# Custom tag definitions (JSON file)
export TAGS_CONFIG="/path/to/tags.json"
```

### Custom Tags

Create a JSON file to define custom tags:

```json
{
  "custom_tags": {
    "project-x": "🚀",
    "urgent": "⚠️",
    "meeting": "👥"
  },
  "rules": {
    "project-x": ["project x", "px", "feature"],
    "urgent": ["urgent", "asap", "important"],
    "meeting": ["meeting", "call", "discussion"]
  }
}
```

## 📊 Advanced Usage

### Weekly Report

```bash
# Generate weekly summary
mini-diary search --date $(date -d "last week" +%Y-%m-%d) --stats
```

### Tag Analysis

```bash
# See most used tags
mini-diary search --stats | grep -A5 "Tag Statistics"
```

### Export Data

```bash
# Export to CSV for analysis
grep "^- " diary.md | sed 's/^- //' > notes.csv
```

## 🔧 Troubleshooting

### Common Issues

1. **Tags not appearing**: Check content keywords match tag rules
2. **NextCloud files not showing**: Did you run the scan command?
3. **Permission errors**: Check file ownership in NextCloud directory
4. **Search not working**: Ensure diary file exists and has content

### Debug Mode

```bash
# Enable debug output
export MINI_DIARY_DEBUG=1
mini-diary add "test note"
```

## 🤝 Contributing

Found a bug? Have a feature request? Contributions welcome!

1. Fork the [repository](https://github.com/PrintXDreams/mini-diary)
2. Create a feature branch
3. Submit a pull request

## 📄 License

MIT License - see LICENSE file for details.

## 🙏 Acknowledgments

- Built with [OpenClaw](https://openclaw.ai)
- Inspired by real-world need for simple, smart journaling
- Thanks to all contributors and users

---

**Mini Diary** - Because journaling should be simple, smart, and yours.

---

## 中文说明

# 📓 Mini Diary 技能

你的 AI 驱动的迷你日记。占用空间小，功能智能。

## ✨ 功能特性

- **📝 简单的每日记录**：简洁的 Markdown 格式，包含日期、天气、笔记和待办事项
- **🏷️ 智能自动标记**：AI 分析内容并自动添加相关标签
- **🔍 强大的搜索**：按标签、日期或内容搜索，并显示上下文
- **📊 基础统计**：标签频率和完成率跟踪
- **☁️ 云同步就绪**：可选的 NextCloud 集成，附详细指南
- **🔓 开放格式**：纯 Markdown 文件——你拥有自己的数据

## 🚀 快速开始

### 安装

```bash
# Install via ClawHub
clawhub install mini-diary
```

### 基本用法

```bash
# Add a note (auto-tagging happens automatically)
mini-diary add "Met with client about P1S delivery"

# Add a todo item (use [ ] for pending, [x] for completed)
# The todo will be added to the current day's todo section
echo "- [ ] Follow up with supplier" >> ~/diary.md
echo "- [x] Submit monthly report" >> ~/diary.md

# Search by tag
mini-diary search --tag "📦"

# Search by date
mini-diary search --date "2024-02-22"

# Search in content
mini-diary search "client meeting"

# View statistics
mini-diary search --stats

# List all available tags
mini-diary search --list-tags
```

## 📁 日记格式

Mini Diary 使用简单的 Markdown 格式：

```markdown
# 📓 My Diary

## 📅 2024-02-22 Thursday

### 📝 Notes

- Met with client about P1S delivery 📦🎋
- Fixed heating issue on X1C printer 🔧🎋
- Submitted monthly invoice 💰

### ✅ Todos

- [ ] Follow up with supplier
- [x] Update inventory spreadsheet
```

## ✅ 管理待办事项

### 添加待办事项
由于待办事项就是简单的 Markdown 任务列表，你可以直接添加它们：

```bash
# Add a pending todo
echo "- [ ] Call client for follow-up" >> ~/diary.md

# Add a completed todo  
echo "- [x] Submit weekly report" >> ~/diary.md

# Add multiple todos
cat >> ~/diary.md << 'EOF'
- [ ] Order more filament
- [x] Backup server data
- [ ] Schedule team meeting
EOF
```

### 待办事项最佳实践
1. **从日期开始**：确保你添加到了正确日期的章节下
2. **使用清晰的描述**："Call John re: P1S delivery" 而不只是 "Call John"
3. **更新状态**：完成后将 `[ ]` 改为 `[x]`
4. **每日回顾**：在每天的开始/结束时检查待办事项

### 查找待办事项
```bash
# Search for pending todos
grep "\[ \]" ~/diary.md

# Search for completed todos
grep "\[x\]" ~/diary.md

# Count todos by status
grep -c "\[ \]" ~/diary.md  # Pending count
grep -c "\[x\]" ~/diary.md  # Completed count
```

## 🏷️ 自动标记系统

AI 会根据内容自动添加标签：

| 标签 | 含义 | 触发示例 |
|-----|---------|------------------|
| 🏠 | 家庭 | home, family, household |
| 💰 | 财务 | invoice, payment, accounting |
| 📦 | 订单 | order, purchase, stock |
| 🚚 | 运输 | shipping, delivery, logistics |
| 💻 | 技术 | software, system, computer |
| 🔧 | 支持 | repair, fix, issue, problem |
| 🎋 | Bambu | bambu, 3d print, printer |
| 📋 | 表单 | form, report, data, spreadsheet |
| 📅 | 日常 | （日常笔记的默认标签） |

## ☁️ NextCloud 集成（可选）

### 设置

1. 设置环境变量：
```bash
export NEXTCLOUD_SYNC_DIR="/path/to/nextcloud/diary"
```

2. Mini Diary 将自动同步到此目录。

### ⚠️ 重要说明

**文件权限**：NextCloud 需要特定的文件所有权：
```bash
# After copying files to NextCloud directory:
chown www-data:www-data /path/to/diary.md

# Or using Docker:
docker exec nextcloud_app chown www-data:www-data /var/www/html/data/...
```

**需要运行扫描命令**：NextCloud 不会自动检测更改：
```bash
docker exec nextcloud_app php occ files:scan [username]
```

## ⚙️ 配置

### 环境变量

```bash
# Diary file location
export DIARY_FILE="$HOME/my-diary.md"

# NextCloud sync directory
export NEXTCLOUD_SYNC_DIR="/path/to/nextcloud"

# Custom tag definitions (JSON file)
export TAGS_CONFIG="/path/to/tags.json"
```

### 自定义标签

创建一个 JSON 文件来定义自定义标签：

```json
{
  "custom_tags": {
    "project-x": "🚀",
    "urgent": "⚠️",
    "meeting": "👥"
  },
  "rules": {
    "project-x": ["project x", "px", "feature"],
    "urgent": ["urgent", "asap", "important"],
    "meeting": ["meeting", "call", "discussion"]
  }
}
```

## 📊 高级用法

### 周报

```bash
# Generate weekly summary
mini-diary search --date $(date -d "last week" +%Y-%m-%d) --stats
```

### 标签分析

```bash
# See most used tags
mini-diary search --stats | grep -A5 "Tag Statistics"
```

### 导出数据

```bash
# Export to CSV for analysis
grep "^- " diary.md | sed 's/^- //' > notes.csv
```

## 🔧 故障排查

### 常见问题

1. **标签未出现**：检查内容关键词是否匹配标签规则
2. **NextCloud 文件未显示**：你运行扫描命令了吗？
3. **权限错误**：检查 NextCloud 目录中的文件所有权
4. **搜索无效**：确保日记文件存在且有内容

### 调试模式

```bash
# Enable debug output
export MINI_DIARY_DEBUG=1
mini-diary add "test note"
```

## 🤝 贡献

发现了 bug？有功能需求？欢迎贡献！

1. Fork [代码仓库](https://github.com/PrintXDreams/mini-diary)
2. 创建一个功能分支
3. 提交 pull request

## 📄 许可证

MIT 许可证——详见 LICENSE 文件。

## 🙏 致谢

- 基于 [OpenClaw](https://openclaw.ai) 构建
- 灵感来自现实世界对简单、智能日记的需求
- 感谢所有贡献者和用户

---

**Mini Diary** - 因为记录日记应该简单、智能，并且属于你自己。