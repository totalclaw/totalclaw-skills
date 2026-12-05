---
name: token-optimizer
description: "将 OpenClaw AI 成本降低 97%。 Haiku 模型路由、免费 Ollama 心跳、提示缓存和预算控制。 5 分钟内从 1,500 美元/月增至 50 美元/月。"
description_en: "Reduce OpenClaw AI cost by 97%. Haiku model routing, free Ollama heartbeat, hint caching and budget control. Go from $1,500/month to $50/month in 5 minutes."
description_ar: "تقليل تكلفة الذكاء الاصطناعي OpenClaw بنسبة 97%. توجيه نموذج Haiku، ونبضات قلب Ollama مجانية، وتخزين مؤقت للتلميحات، والتحكم في الميزانية. انتقل من 1500 دولار شهريًا إلى 50 دولارًا شهريًا في 5 دقائق."
description_ms: "Kurangkan kos AI OpenClaw sebanyak 97%. Penghalaan model Haiku, denyutan Ollama percuma, cache gesaan dan kawalan belanjawan. Daripada $1,500/bulan kepada $50/bulan dalam masa 5 minit."
description_vi: "Giảm 97% chi phí OpenClaw AI. Định tuyến mô hình Haiku, nhịp tim Ollama miễn phí, bộ nhớ đệm nhắc nhở và kiểm soát ngân sách. Từ 1.500 USD/tháng xuống 50 USD/tháng trong 5 phút."
homepage: https://github.com/smartpeopleconnected/openclaw-token-optimizer
triggers:
  - too expensive
  - costs too much
  - burning tokens
  - high token usage
  - reduce costs
  - save money
  - optimize tokens
  - budget exceeded
  - token optimization
  - cut api costs
  - lower ai spend
  - cheaper model
  - cost savings
  - api bill
  - spending too much
  - waste tokens
  - token budget
  - reduce token usage
---

# Token Optimizer for OpenClaw

Slash your AI costs from $1,500+/month to under $50/month.

## The Problem

OpenClaw defaults prioritize capability over cost. You're burning expensive Sonnet/Opus tokens on tasks Haiku handles perfectly, paying for API heartbeats that could run free locally, and loading 50KB of context when 8KB suffices.

## The Solution

Four core optimizations plus powerful tooling:

### Model Routing (92% savings)
Haiku by default, Sonnet/Opus only when needed

### Multi-Provider Heartbeats (100% savings)
Route heartbeats to Ollama, LM Studio, Groq, or disable entirely. Not locked to one provider.

### Session Management (80% savings)
Load 8KB instead of 50KB context

### Caching (90% savings)
Reuse prompts at 10% cost

### New in v1.0.8
- **Rollback** - List and restore config backups instantly
- **Health Check** - Quick system status in one command
- **Diff Preview** - See exactly what changes before applying
- **--no-color** - CI/pipeline friendly output

## Cost Comparison

| Period | Before | After |
|--------|--------|-------|
| Daily | $2-3 | $0.10 |
| Monthly | $70-90 | $3-5 |
| Yearly | $800+ | $40-60 |

## What's Included

- One-command optimizer with diff preview
- Multi-provider heartbeat (Ollama, LM Studio, Groq)
- Config rollback and health check commands
- Ready-to-use config templates
- SOUL.md & USER.md templates
- Optimization rules for agent prompts
- Verification and savings reports

## What This Tool Modifies

All changes are written under `~/.openclaw/`. A backup is created before any modification.

| Path | Purpose |
|------|---------|
| `~/.openclaw/openclaw.json` | Main OpenClaw config (model routing, heartbeat, budgets) |
| `~/.openclaw/backups/` | Timestamped config backups (created automatically) |
| `~/.openclaw/workspace/` | Template files (SOUL.md, USER.md, IDENTITY.md) |
| `~/.openclaw/prompts/` | Agent prompt optimization rules |
| `~/.openclaw/token-optimizer-stats.json` | Usage stats for savings reports |

**Safe by default** - All commands run in dry-run (preview) mode. Pass `--apply` to write changes.

## Quick Start

```bash
# Install
clawhub install token-optimizer

# Analyze current setup
python cli.py analyze

# Preview changes (dry-run by default)
python cli.py optimize

# Apply all optimizations
python cli.py optimize --apply

# Verify setup
python cli.py verify

# Quick health check
python cli.py health

# Configure heartbeat provider (preview)
python cli.py setup-heartbeat --provider ollama

# Configure heartbeat provider (apply)
python cli.py setup-heartbeat --provider ollama --apply

# List and restore backups
python cli.py rollback --list
python cli.py rollback --to <backup-file>
```

## Configuration Generated

```json
{
  "agents": {
    "defaults": {
      "model": { "primary": "anthropic/claude-haiku-4-5" },
      "cache": { "enabled": true, "ttl": "5m" }
    }
  },
  "heartbeat": {
    "provider": "ollama",
    "model": "ollama/llama3.2:3b"
  },
  "budgets": {
    "daily": 5.00,
    "monthly": 200.00
  }
}
```

## Links

- **GitHub**: https://github.com/smartpeopleconnected/openclaw-token-optimizer
- **Issues**: https://github.com/smartpeopleconnected/openclaw-token-optimizer/issues

## Author

**Smart People Connected**
- GitHub: [@smartpeopleconnected](https://github.com/smartpeopleconnected)
- Email: smartpeopleconnected@gmail.com

## License

MIT License - Free to use, modify, and distribute.

---

*5 minutes to setup. 97% cost reduction. Stop burning tokens. Start building.*

---

## 中文说明

# OpenClaw 的 Token 优化器

将您的 AI 成本从每月 1,500 美元以上削减到每月 50 美元以下。

## 问题所在

OpenClaw 的默认设置优先考虑能力而非成本。您正在为 Haiku 就能完美处理的任务消耗昂贵的 Sonnet/Opus token，为本可以在本地免费运行的 API 心跳付费，并在 8KB 就足够的情况下加载 50KB 的上下文。

## 解决方案

四项核心优化加上强大的工具：

### 模型路由（节省 92%）
默认使用 Haiku，仅在需要时使用 Sonnet/Opus

### 多提供商心跳（节省 100%）
将心跳路由到 Ollama、LM Studio、Groq，或完全禁用。不锁定单一提供商。

### 会话管理（节省 80%）
加载 8KB 而非 50KB 上下文

### 缓存（节省 90%）
以 10% 的成本重用提示

### v1.0.8 新增功能
- **回滚** - 即时列出并恢复配置备份
- **健康检查** - 一条命令快速查看系统状态
- **差异预览** - 在应用前准确查看将要更改的内容
- **--no-color** - 适合 CI/流水线的输出

## 成本对比

| 周期 | 之前 | 之后 |
|--------|--------|-------|
| 每日 | $2-3 | $0.10 |
| 每月 | $70-90 | $3-5 |
| 每年 | $800+ | $40-60 |

## 包含内容

- 带差异预览的一键式优化器
- 多提供商心跳（Ollama、LM Studio、Groq）
- 配置回滚和健康检查命令
- 开箱即用的配置模板
- SOUL.md 和 USER.md 模板
- 代理提示的优化规则
- 验证和节省报告

## 此工具会修改什么

所有更改都写入 `~/.openclaw/` 下。在任何修改之前都会创建备份。

| 路径 | 用途 |
|------|---------|
| `~/.openclaw/openclaw.json` | OpenClaw 主配置（模型路由、心跳、预算） |
| `~/.openclaw/backups/` | 带时间戳的配置备份（自动创建） |
| `~/.openclaw/workspace/` | 模板文件（SOUL.md、USER.md、IDENTITY.md） |
| `~/.openclaw/prompts/` | 代理提示优化规则 |
| `~/.openclaw/token-optimizer-stats.json` | 用于节省报告的使用统计数据 |

**默认安全** - 所有命令均以试运行（预览）模式运行。传入 `--apply` 以写入更改。

## 快速开始

```bash
# Install
clawhub install token-optimizer

# Analyze current setup
python cli.py analyze

# Preview changes (dry-run by default)
python cli.py optimize

# Apply all optimizations
python cli.py optimize --apply

# Verify setup
python cli.py verify

# Quick health check
python cli.py health

# Configure heartbeat provider (preview)
python cli.py setup-heartbeat --provider ollama

# Configure heartbeat provider (apply)
python cli.py setup-heartbeat --provider ollama --apply

# List and restore backups
python cli.py rollback --list
python cli.py rollback --to <backup-file>
```

## 生成的配置

```json
{
  "agents": {
    "defaults": {
      "model": { "primary": "anthropic/claude-haiku-4-5" },
      "cache": { "enabled": true, "ttl": "5m" }
    }
  },
  "heartbeat": {
    "provider": "ollama",
    "model": "ollama/llama3.2:3b"
  },
  "budgets": {
    "daily": 5.00,
    "monthly": 200.00
  }
}
```

## 链接

- **GitHub**: https://github.com/smartpeopleconnected/openclaw-token-optimizer
- **Issues**: https://github.com/smartpeopleconnected/openclaw-token-optimizer/issues

## 作者

**Smart People Connected**
- GitHub: [@smartpeopleconnected](https://github.com/smartpeopleconnected)
- Email: smartpeopleconnected@gmail.com

## 许可证

MIT 许可证 - 可免费使用、修改和分发。

---

*5 分钟完成设置。降低 97% 成本。停止消耗 token。开始构建。*
