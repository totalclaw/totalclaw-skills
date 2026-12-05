---
name: kimi-usage-monitor
description: |
  从 Kimi 控制台监控 Kimi K2.5 API 使用情况和配额。当代理需要 (1) 检查剩余使用百分比并重置计时器，(2) 根据可用配额自主决定任务优先级，(3) 在开始密集操作之前监视速率限制状态，(4) 记录一段时间内的使用模式以进行资源规划时使用。对于在配额限制下运作的自我管理代理至关重要。
description_en: "Monitor Kimi K2.5 API usage and quota from the Kimi console. Use when the agent needs to (1) check remaining usage percentage and reset timer, (2) autonomously prioritize tasks based on available quota, (3) monitor rate limit status before starting intensive operations, (4) log usage patterns over time for resource planning. Essential for self-managing agents operating under quota limits."
description_ar: "مراقبة استخدام وحصة Kimi K2.5 API من وحدة تحكم Kimi. يُستخدم عندما يحتاج الوكيل إلى (1) التحقق من نسبة الاستخدام المتبقي ومؤقت إعادة الضبط، (2) تحديد أولويات المهام بشكل مستقل بناءً على الحصة المتاحة، (3) مراقبة حالة حدود المعدل قبل بدء العمليات المكثفة، (4) تسجيل أنماط الاستخدام بمرور الوقت لتخطيط الموارد. ضروري للوكلاء ذاتية الإدارة التي تعمل ضمن حدود الحصة."
description_ms: "Pantau penggunaan dan kuota Kimi K2.5 API daripada konsol Kimi. Gunakan apabila ejen perlu (1) menyemak peratusan penggunaan baki dan pemasa set semula, (2) memutuskan keutamaan tugas secara autonomi berdasarkan kuota tersedia, (3) memantau status had kadar sebelum memulakan operasi intensif, (4) merekod corak penggunaan dari semasa ke semasa untuk perancangan sumber. Penting untuk ejen yang mengurus diri sendiri di bawah had kuota."
description_vi: "Giám sát mức sử dụng và hạn ngạch Kimi K2.5 API từ bảng điều khiển Kimi. Sử dụng khi tác nhân cần (1) kiểm tra phần trăm sử dụng còn lại và thời gian đặt lại, (2) tự quyết định ưu tiên nhiệm vụ dựa trên hạn ngạch khả dụng, (3) theo dõi trạng thái giới hạn tốc độ trước khi bắt đầu thao tác nặng, (4) ghi lại mô hình sử dụng theo thời gian để lập kế hoạch tài nguyên. Rất quan trọng đối với tác nhân tự quản lý hoạt động trong giới hạn hạn ngạch."

---

# Kimi Usage Monitor

Monitor Kimi K2.5 usage quotas from the Kimi console to make informed decisions about task prioritization and resource allocation.

## When to Use This Skill

- **Before intensive operations**: Check quota before starting multi-step research or coding tasks
- **Autonomous planning**: Self-prioritize tasks based on remaining usage percentage
- **Rate limit awareness**: Know when quotas reset to time high-priority work
- **Usage tracking**: Log patterns for long-term capacity planning

## Quick Start

**Prerequisites:** Chrome with OpenClaw extension attached
1. Open Chrome → `https://www.kimi.com/code/console?from=membership`
2. Click OpenClaw extension icon (badge should show ON)
3. Ensure you're logged into Kimi

```bash
# Check current usage (Linux/macOS/WSL)
./check_usage.sh

# Windows native
check_usage.bat           # CMD
.\check_usage.ps1         # PowerShell

# JSON output for automation (all platforms)
python3 scripts/fetch_usage.py --json
```

**Platform Support:** Linux ✅ | macOS ✅ | Windows (WSL) ✅ | Windows (Native) ✅

## Usage Data Available

The Kimi console shows:

| Metric | Description | Decision Threshold |
|--------|-------------|-------------------|
| **Weekly Usage** | Percentage of weekly quota consumed | >75% = prioritize |
| **Weekly Reset** | Hours until quota resets | Plan heavy tasks after reset |
| **Rate Limit** | Additional rate limiting quota | Secondary resource |
| **Rate Reset** | Hours until rate limit resets | Short-term buffer |

## Autonomous Decision Guidelines

When operating autonomously, use these heuristics:

**🟢 High Capacity (>50% remaining)**
- Proceed with full capability
- Accept multi-step research tasks
- Spawn subagents as needed
- Enable verbose reasoning

**🟡 Moderate Capacity (25-50% remaining)**
- Batch similar operations
- Prefer concise outputs
- Use subagents sparingly
- Disable non-essential reasoning

**🔴 Low Capacity (<25% remaining)**
- Essential tasks only
- Single-step operations
- Avoid subagent spawning
- Prioritize user-directed work over proactive tasks

## Pre-Flight Checks for Intensive Operations

Before spawning subagents or starting multi-step tasks, check capacity:

```bash
# Check if operation should proceed
python3 scripts/preflight_check.py [light|standard|intensive]

# Light: single query, simple task (needs 10%)
# Standard: normal subagent, research (needs 25%)
# Intensive: multi-subagent, deep research (needs 50%)
```

Returns exit code 0 if cleared, 1 if blocked. Use in scripts:

```bash
if python3 scripts/preflight_check.py intensive; then
    # Proceed with intensive operation
    sessions_spawn "Complex research task..."
fi
```

## Subagent Guard

Check specifically before spawning subagents:

```bash
python3 scripts/subagent_guard.py
```

Returns JSON with `can_spawn` boolean:
```json
{
  "can_spawn": true,
  "usage_percent": 45,
  "remaining_percent": 55,
  "resets_hours": 36
}
```

## Integration Ideas

**Hourly monitoring cron:**
```bash
# Add to crontab or OpenClaw jobs
0 * * * * cd /path/to/kimi-usage-monitor && python3 scripts/usage_logger.py
```

**Pre-task validation:**
```python
import subprocess
result = subprocess.run(
    ["python3", "scripts/preflight_check.py", "intensive"],
    capture_output=True
)
if result.returncode == 0:
    # Proceed with task
    pass
```

## Script Reference

| Script | Purpose |
|--------|---------|
| `scripts/fetch_usage.py` | Main usage scraper (browser-based) |
| `scripts/usage_logger.py` | Autonomous logging + decision wrapper |
| `scripts/preflight_check.py` | Pre-flight validation for operations |
| `scripts/subagent_guard.py` | Check before spawning subagents |
| `check_usage.sh` | Quick CLI wrapper |

**Note:** Alternative Playwright-based scraper (`fetch_kimi_usage.py`) available for non-OpenClaw environments (requires system dependencies).

## Troubleshooting

**"Browser not available"**
- Ensure Chrome extension is attached (badge shows ON)
- Verify the Kimi console tab is open

**"Could not detect usage"**
- Make sure you're logged into Kimi
- Check that the console page has fully loaded

**Authentication errors**
- Re-authenticate at `https://www.kimi.com/code/console`
- The browser tool uses your existing Chrome session

## Output Format

### Human-Readable (default)
```
📊 Kimi Usage Monitor
========================================

🗓️  Weekly Usage
   Used: 45%
   Remaining: 55%
   Resets in: 36 hours
   Status: 🟡 Moderate — plan accordingly

⚡ Rate Limit
   Used: 2%
   Resets in: 3 hours
```

### JSON (`--json` flag)
```json
{
  "weekly_usage_percent": 45,
  "weekly_resets_hours": 36,
  "rate_limit_percent": 2,
  "rate_limit_resets_hours": 3,
  "timestamp": "2026-02-12 21:15:00"
}
```

## License

MIT License - Feel free to modify and distribute.
