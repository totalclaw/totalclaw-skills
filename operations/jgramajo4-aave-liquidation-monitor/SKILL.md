---
name: aave-liquidation-monitor
description: |
  通过清算警报主动监控 Aave V3 借入头寸。跨链（以太坊、Polygon、Arbitrum 等）查询用户抵押品、债务和健康因素。当健康因素低于可配置阈值（严重为 1.05，警告为 1.2）时，向 Telegram/Discord/Slack 发送紧急警报。当您需要持续监控 Aave 头寸、希望在清算风险发生之前收到警报或需要定期总结借贷状况时使用。
description_en: "Proactively monitor Aave V3 borrow positions through liquidation alerts. Query user collateral, debt, and health factors across chains (Ethereum, Polygon, Arbitrum, etc.). Send urgent alerts to Telegram/Discord/Slack when the health factor drops below configurable thresholds (1.05 for critical, 1.2 for warning). Use when you need continuous monitoring of Aave positions, want alerts before liquidation risk occurs, or need periodic summaries of borrowing status."
description_ar: "راقب مراكز الاقتراض في Aave V3 بشكل استباقي عبر تنبيهات التصفية. استعلم عن ضمانات المستخدم وديونه وعامل صحته عبر السلاسل (Ethereum وPolygon وArbitrum وغيرها). أرسل تنبيهات عاجلة إلى Telegram/Discord/Slack عندما ينخفض عامل الصحة عن عتبة قابلة للضبط (1.05 حرج و1.2 تحذير). استخدمه عندما تحتاج إلى مراقبة مستمرة لمراكز Aave أو تريد تنبيهًا قبل خطر التصفية أو تحتاج إلى ملخص دوري لحالة الاقتراض."
description_ms: "Pantau secara proaktif kedudukan pinjaman Aave V3 melalui amaran pembubaran. Siasat cagaran, hutang dan faktor kesihatan pengguna merentas rantaian (Ethereum, Polygon, Arbitrum, dll.). Apabila faktor kesihatan jatuh di bawah ambang boleh dikonfigurasikan (1.05 untuk kritikal, 1.2 untuk amaran), hantar amaran kecemasan ke Telegram/Discord/Slack. Gunakan apabila anda perlu memantau kedudukan Aave secara berterusan, ingin diberi amaran sebelum risiko pembubaran berlaku atau memerlukan ringkasan berkala status pinjaman."
description_vi: "Chủ động giám sát vị thế vay Aave V3 qua cảnh báo thanh lý. Truy vấn tài sản thế chấp, khoản nợ và hệ số sức khỏe của người dùng trên các chuỗi (Ethereum, Polygon, Arbitrum, v.v.). Gửi cảnh báo khẩn cấp tới Telegram/Discord/Slack khi hệ số sức khỏe dưới ngưỡng có thể cấu hình (1.05 cho nghiêm trọng, 1.2 cho cảnh báo). Dùng khi bạn cần giám sát liên tục vị thế Aave, muốn nhận cảnh báo trước khi rủi ro thanh lý xảy ra hoặc cần tóm tắt định kỳ tình trạng vay."

---

# Aave Liquidation Monitor

## Quick Start

Configure your wallet and thresholds once, then the skill runs automatically every 6 hours (configurable).

### Step 1: Initialize Your Config

Run `/aave-config init` to set up:
- Your Ethereum wallet address (read-only; no private keys required)
- Health factor thresholds (default: critical 1.05, warning 1.2, stable >1.5)
- Check interval in hours (default: 6)
- Notification verbosity (verbose = daily summaries even if stable; quiet = only alerts)
- Preferred notification channel (Telegram default, or specify Discord/Slack)

Example:
```
/aave-config init
→ Wallet: 0x1234...5678
→ Thresholds: 1.05 (critical), 1.2 (warning)
→ Interval: 6 hours
→ Verbosity: quiet (alerts only)
→ Channel: telegram
```

### Step 2: Test the Monitor

Run `/aave-monitor check` to fetch your position immediately and see the alert format:

```
/aave-monitor check
→ Fetching position for 0x1234...5678 on Ethereum...
→ Health Factor: 2.31 (Stable ✓)
→ Total Collateral: $50,342.12
→ Total Debt: $21,804.00
→ Borrowed Assets: USDC (15,000), WETH (0.5), USDT (6,804)
→ Supplied Assets: WETH (10), USDC (20,000), DAI (30,000)
```

### Step 3: Enable Proactive Monitoring

Run `/aave-monitor enable` to start automatic checks every 6 hours. The skill registers a cron job that silently runs in the background and alerts you only when health factor drops below threshold.

For manual override:
```
/aave-monitor enable --interval 4   # Check every 4 hours
/aave-monitor disable               # Stop monitoring
/aave-monitor status                # See current config + last check result
```

## Configuration Reference

See `references/config-guide.md` for detailed config options, chain support, and threshold guidance.

See `references/aave-api.md` for Aave V3 GraphQL schema and query patterns.

**Security & Credentials:** See `SECURITY.md` for how credentials are handled and threat model.

**For auditors:** See `SECURITY.md` for code review checklist and architecture details.

## How It Works

1. **Query Phase**: Calls Aave V3 GraphQL API with your wallet address
2. **Analysis Phase**: Extracts health factor, collateral, debt, borrowed/supplied assets
3. **Alert Logic**:
   - If HF < 1.05 → **CRITICAL** (red alert, send immediately)
   - If HF < 1.2 → **WARNING** (yellow alert, send immediately)
   - If HF > 1.5 → **STABLE** (no alert, unless verbose mode enables daily summary)
4. **Notification Phase**: Posts alert to your configured channel with clear summary
5. **Retry Logic**: If API fails, retries up to 3 times with exponential backoff

## Error Handling

- **Invalid wallet address** → Logs error, skips check, retries next interval
- **API timeout** → Retries up to 3x with exponential backoff (2s, 4s, 8s)
- **Malformed response** → Alerts you to API changes, logs full response for debugging
- **Network errors** → Silently retries; alerts only if all retries fail

## Security & Credentials

**NO private keys are requested or stored** — this is read-only monitoring only.

### How messaging credentials work

The skill uses **OpenClaw's built-in message routing** — it does NOT store Telegram, Discord, or Slack tokens.

1. You configure your messaging channel in OpenClaw (outside this skill)
2. The skill calls OpenClaw's messaging API with just the alert text
3. OpenClaw routes the message using your configured channels

Example:
```
/aave-config set channel telegram
→ OpenClaw sends alerts via your pre-configured Telegram channel
```

**You must have a messaging channel already set up in OpenClaw.** See OpenClaw docs for setting up Telegram/Discord/Slack integrations.

### Data handling

- **Wallet address:** Stored in OpenClaw's encrypted config (never sent to external services except Aave's public API)
- **API responses:** Parsed for health factor only; sensitive position data is NOT logged
- **Credentials:** Managed by OpenClaw, never stored in skill files

### What the skill accesses

✅ **Aave GraphQL API (public)** — reads your position data  
✅ **OpenClaw message routing** — sends formatted alerts to your configured channel  
✅ **Cron scheduler** — runs background checks on your interval

❌ **Does NOT:**
- Request private keys
- Store API tokens
- Execute transactions
- Modify your positions

## Examples

### Alert Examples

**Critical Alert (HF < 1.05):**
```
🚨 AAVE LIQUIDATION RISK – CRITICAL
Health Factor: 1.02 (Liquidation threshold: 1.0)
⏰ Action required immediately!

📊 Position Summary:
Total Collateral: $50,000
Total Debt: $48,000
Debt Ratio: 96%

Borrowed (at risk):
- USDC: 40,000
- WETH: 8 ETH (~$31k)

Suggested Actions:
1. Repay debt (especially WETH)
2. Supply more collateral
3. Enable eMode if available (higher LTV on correlated assets)

Last checked: 2026-02-11 08:15 UTC
```

**Warning Alert (HF < 1.2):**
```
⚠️ AAVE WARNING
Health Factor: 1.15 (Approaching 1.2 threshold)

Position approaching liquidation. Consider:
- Repaying $2,000 USDC or
- Adding $5,000 collateral (WETH or stETH)
```

**Stable Position (HF > 1.5, verbose mode only):**
```
✅ AAVE POSITION HEALTHY
Health Factor: 2.31
Total Collateral: $50,342.12
Total Debt: $21,804.00

All clear. Check again tomorrow.
```

### Command Examples

```bash
# One-time position check
/aave-monitor check

# Start automatic monitoring
/aave-monitor enable

# Change thresholds (e.g., earlier warning at HF 1.3)
/aave-config set thresholds 1.05 1.3

# Check monitoring status
/aave-monitor status

# View last 5 check results with alerts
/aave-monitor history 5

# Disable monitoring temporarily
/aave-monitor disable
```

## Chains Supported

Primary: Ethereum mainnet

Also works (with same config address where applicable):
- Polygon
- Arbitrum
- Optimism
- Base
- Avalanche
- Gnosis

Edit `scripts/monitor.js` to add chains or customize per-chain endpoints.

## Customization

**Change check interval:**
```
/aave-config set interval 4  # Check every 4 hours
```

**Change alert thresholds:**
```
/aave-config set thresholds 1.1 1.25  # Critical at 1.1, warning at 1.25
```

**Enable verbose mode (daily summaries even if stable):**
```
/aave-config set verbosity verbose
```

**Switch notification channel:**
```
/aave-config set channel discord
```

## Implementation Details

See `scripts/monitor.js` for the core monitoring logic (GraphQL queries, health factor calculation, alert formatting).

See `scripts/cron-runner.js` for cron job integration with OpenClaw's cron scheduler.

## Troubleshooting

**"Invalid wallet address"**
→ Check format: must be 0x... format. Try `/aave-config view` to see current config.

**"Health factor not returned by API"**
→ Wallet may not have Aave position. Try `/aave-monitor check` for immediate response.

**"API endpoint unreachable"**
→ Aave API may be down. Skill retries automatically. Check https://status.aave.com.

**"No notifications sent"**
→ Check that your notification channel is active. Run `/aave-monitor check` to test delivery.

## Notes

- Health factor = Total Collateral / Total Debt (net of liquidation threshold ratios)
- Liquidation occurs when HF ≤ 1.0
- Variable debt accrues interest; stable debt is fixed-rate
- eMode allows higher LTV for correlated assets (e.g., stablecoins, ETH-LSTs)
- Supplied assets are collateral; they earn interest but can be seized if you're liquidated

---

**Last Updated:** 2026-02-11 | **Status:** Ready for configuration

---

## 中文说明

# Aave 清算监控

## 快速开始

只需一次性配置好你的钱包和阈值，技能便会每 6 小时（可配置）自动运行。

### 第 1 步：初始化你的配置

运行 `/aave-config init` 进行设置：
- 你的以太坊钱包地址（只读；无需私钥）
- 健康因素阈值（默认：严重 1.05，警告 1.2，稳定 >1.5）
- 检查间隔（小时）（默认：6）
- 通知详细程度（verbose = 即使稳定也发送每日摘要；quiet = 仅发送警报）
- 首选通知渠道（默认 Telegram，或指定 Discord/Slack）

示例：
```
/aave-config init
→ Wallet: 0x1234...5678
→ Thresholds: 1.05 (critical), 1.2 (warning)
→ Interval: 6 hours
→ Verbosity: quiet (alerts only)
→ Channel: telegram
```

### 第 2 步：测试监控

运行 `/aave-monitor check` 立即获取你的头寸并查看警报格式：

```
/aave-monitor check
→ Fetching position for 0x1234...5678 on Ethereum...
→ Health Factor: 2.31 (Stable ✓)
→ Total Collateral: $50,342.12
→ Total Debt: $21,804.00
→ Borrowed Assets: USDC (15,000), WETH (0.5), USDT (6,804)
→ Supplied Assets: WETH (10), USDC (20,000), DAI (30,000)
```

### 第 3 步：启用主动监控

运行 `/aave-monitor enable` 开始每 6 小时自动检查。该技能会注册一个在后台静默运行的 cron 任务，仅当健康因素低于阈值时才向你发出警报。

手动覆盖：
```
/aave-monitor enable --interval 4   # Check every 4 hours
/aave-monitor disable               # Stop monitoring
/aave-monitor status                # See current config + last check result
```

## 配置参考

详细的配置选项、链支持和阈值指南请参见 `references/config-guide.md`。

Aave V3 GraphQL schema 和查询模式请参见 `references/aave-api.md`。

**安全与凭据：** 凭据的处理方式和威胁模型请参见 `SECURITY.md`。

**面向审计人员：** 代码审查清单和架构细节请参见 `SECURITY.md`。

## 工作原理

1. **查询阶段**：使用你的钱包地址调用 Aave V3 GraphQL API
2. **分析阶段**：提取健康因素、抵押品、债务、借入/供给资产
3. **警报逻辑**：
   - 如果 HF < 1.05 → **CRITICAL**（红色警报，立即发送）
   - 如果 HF < 1.2 → **WARNING**（黄色警报，立即发送）
   - 如果 HF > 1.5 → **STABLE**（不发警报，除非 verbose 模式启用每日摘要）
4. **通知阶段**：将带有清晰摘要的警报发布到你配置的渠道
5. **重试逻辑**：如果 API 失败，最多以指数退避重试 3 次

## 错误处理

- **无效钱包地址** → 记录错误，跳过本次检查，在下一间隔重试
- **API 超时** → 以指数退避最多重试 3 次（2s、4s、8s）
- **响应格式错误** → 提醒你 API 已变更，记录完整响应以便调试
- **网络错误** → 静默重试；仅在所有重试均失败时才发出警报

## 安全与凭据

**不会请求或存储任何私钥** —— 这只是只读监控。

### 消息凭据的工作方式

该技能使用 **OpenClaw 内置的消息路由** —— 它不存储 Telegram、Discord 或 Slack 令牌。

1. 你在 OpenClaw 中配置消息渠道（在本技能之外）
2. 该技能仅携带警报文本调用 OpenClaw 的消息 API
3. OpenClaw 使用你配置的渠道路由该消息

示例：
```
/aave-config set channel telegram
→ OpenClaw sends alerts via your pre-configured Telegram channel
```

**你必须已在 OpenClaw 中设置好消息渠道。** 设置 Telegram/Discord/Slack 集成请参见 OpenClaw 文档。

### 数据处理

- **钱包地址：** 存储在 OpenClaw 的加密配置中（除 Aave 公共 API 外，绝不发送给外部服务）
- **API 响应：** 仅解析健康因素；敏感的头寸数据不会被记录
- **凭据：** 由 OpenClaw 管理，绝不存储在技能文件中

### 该技能访问的内容

✅ **Aave GraphQL API（公开）** —— 读取你的头寸数据  
✅ **OpenClaw 消息路由** —— 向你配置的渠道发送格式化警报  
✅ **Cron 调度器** —— 按你的间隔运行后台检查

❌ **不会：**
- 请求私钥
- 存储 API 令牌
- 执行交易
- 修改你的头寸

## 示例

### 警报示例

**严重警报（HF < 1.05）：**
```
🚨 AAVE LIQUIDATION RISK – CRITICAL
Health Factor: 1.02 (Liquidation threshold: 1.0)
⏰ Action required immediately!

📊 Position Summary:
Total Collateral: $50,000
Total Debt: $48,000
Debt Ratio: 96%

Borrowed (at risk):
- USDC: 40,000
- WETH: 8 ETH (~$31k)

Suggested Actions:
1. Repay debt (especially WETH)
2. Supply more collateral
3. Enable eMode if available (higher LTV on correlated assets)

Last checked: 2026-02-11 08:15 UTC
```

**警告警报（HF < 1.2）：**
```
⚠️ AAVE WARNING
Health Factor: 1.15 (Approaching 1.2 threshold)

Position approaching liquidation. Consider:
- Repaying $2,000 USDC or
- Adding $5,000 collateral (WETH or stETH)
```

**稳定头寸（HF > 1.5，仅 verbose 模式）：**
```
✅ AAVE POSITION HEALTHY
Health Factor: 2.31
Total Collateral: $50,342.12
Total Debt: $21,804.00

All clear. Check again tomorrow.
```

### 命令示例

```bash
# One-time position check
/aave-monitor check

# Start automatic monitoring
/aave-monitor enable

# Change thresholds (e.g., earlier warning at HF 1.3)
/aave-config set thresholds 1.05 1.3

# Check monitoring status
/aave-monitor status

# View last 5 check results with alerts
/aave-monitor history 5

# Disable monitoring temporarily
/aave-monitor disable
```

## 支持的链

主要：以太坊主网

同样可用（在适用情况下使用相同的配置地址）：
- Polygon
- Arbitrum
- Optimism
- Base
- Avalanche
- Gnosis

编辑 `scripts/monitor.js` 以添加链或自定义各链的端点。

## 自定义

**更改检查间隔：**
```
/aave-config set interval 4  # Check every 4 hours
```

**更改警报阈值：**
```
/aave-config set thresholds 1.1 1.25  # Critical at 1.1, warning at 1.25
```

**启用 verbose 模式（即使稳定也发送每日摘要）：**
```
/aave-config set verbosity verbose
```

**切换通知渠道：**
```
/aave-config set channel discord
```

## 实现细节

核心监控逻辑（GraphQL 查询、健康因素计算、警报格式化）请参见 `scripts/monitor.js`。

与 OpenClaw cron 调度器的 cron 任务集成请参见 `scripts/cron-runner.js`。

## 故障排查

**"Invalid wallet address"**
→ 检查格式：必须为 0x... 格式。尝试运行 `/aave-config view` 查看当前配置。

**"Health factor not returned by API"**
→ 钱包可能没有 Aave 头寸。尝试运行 `/aave-monitor check` 获取即时响应。

**"API endpoint unreachable"**
→ Aave API 可能已停机。技能会自动重试。请查看 https://status.aave.com。

**"No notifications sent"**
→ 检查你的通知渠道是否处于活动状态。运行 `/aave-monitor check` 测试投递。

## 说明

- 健康因素 = 总抵押品 / 总债务（按清算阈值比率净算）
- 当 HF ≤ 1.0 时发生清算
- 可变债务会累积利息；稳定债务为固定利率
- eMode 允许相关资产享有更高的 LTV（例如稳定币、ETH-LST）
- 供给的资产即抵押品；它们会赚取利息，但如果你被清算，可能会被没收

---

**最后更新：** 2026-02-11 | **状态：** 可供配置
