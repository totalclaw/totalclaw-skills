---
name: web3-target-team-research
description: |
  寻找资金超过 1000 万美元并经过验证的 Telegram 联系人的 crypto/web3 团队。在寻找加密货币线索、建立联系人列表、研究资助的初创公司或勘探 web3 公司时使用。产生并行的子代理猎人来搜索 VC 投资组合并验证 TG 手柄。
description_en: "Find crypto/web3 teams with funding over $10M and verified Telegram contacts. Use when looking for crypto leads, building contact lists, researching funded startups, or prospecting web3 companies. Spawns parallel sub-agent hunters to search VC portfolios and verify TG handles."
description_ar: "البحث عن فرق crypto/web3 الممولة بأكثر من 10 ملايين دولار والتي لديها جهات اتصال Telegram موثقة. استخدمها عند البحث عن عملاء محتملين في العملات المشفرة، أو بناء قوائم جهات الاتصال، أو البحث عن شركات ناشئة ممولة، أو استكشاف شركات web3. تُنتج صيادي وكلاء فرعيين متوازيين للبحث في محافظ رأس المال الاستثماري والتحقق من معرّفات TG."
description_ms: "Cari pasukan crypto/web3 dengan pembiayaan melebihi 10 juta USD dan kenalan Telegram yang disahkan. Digunakan semasa mencari petunjuk crypto, membina senarai kenalan, menyelidik permulaan yang dibiayai atau meneroka syarikat web3. Hasilkan pemburu sub-ejen selari untuk mencari portfolio VC dan mengesahkan pemegang TG."
description_vi: "Tìm đội ngũ crypto/web3 có vốn trên 10 triệu USD và liên hệ Telegram đã xác minh. Dùng khi tìm manh mối tiền mã hóa, xây dựng danh sách liên hệ, nghiên cứu startup được tài trợ hoặc thăm dò công ty web3. Tạo các thợ săn tác nhân con song song để tìm kiếm danh mục đầu tư VC và xác minh tay cầm TG."

---

# Web3 Target Team Research

Find well-funded crypto teams ($10M+) with verified Telegram contacts for outreach.

## Quick Start

```
Hunt for crypto teams from [SOURCE]
```

Example sources: Paradigm portfolio, recent funding news, Solana ecosystem, DeFi protocols

## How It Works

1. **Spawn hunters** - Parallel subagents search different VC portfolios/sources
2. **Find teams** - Filter for $10M+ funding, check if already tracked
3. **Verify TG** - Screenshot t.me/{handle}, require pfp OR bio with company affiliation
4. **Add to CSV** - Append verified contacts to master CSV

## Commands

### Start Hunting
```
Start crypto hunters targeting [SOURCES]
```
Spawns 3 hunters with specified focus areas.

### Check Status
```
How many teams do we have?
```
Returns count from crypto-master.csv.

### Stop Hunting
```
Stop the crypto hunters
```
Removes the auto-respawn cron job.

## CSV Format

**Master CSV:** `crypto-master.csv`
```
Name,Chain,Category,Website,X Link,Funding,Contacts
Uniswap,ETH,DEX,https://uniswap.org,https://x.com/Uniswap,$165M,"Hayden Adams (Founder) @haaboris"
```

**No-Contacts CSV:** `crypto-no-contacts.csv` (teams researched but no valid TG found)

**Chain values:** ETH, SOL, BASE, ARB, OP, MATIC, AVAX, BTC, MULTI, N/A

## TG Verification Rules

A TG handle is **valid** if the profile has:
- Profile picture (pfp), OR
- Bio mentioning the company/role

**Invalid:** Empty profiles, wrong person, channels instead of personal accounts

## Hunter Task Template

See [references/hunter-task.md](references/hunter-task.md) for the full subagent task template.

## Auto-Hunting Setup

To run hunters continuously:

1. Create a cron job that checks hunter count every 10 minutes
2. Add to HEARTBEAT.md to auto-respawn if < 3 hunters active

See [references/auto-hunt-setup.md](references/auto-hunt-setup.md) for cron configuration.

## Best Sources (by success rate)

**High yield (~40%+ TG conversion):**
- Consumer/DeFi protocols (Paradigm, Dragonfly, Framework)
- Bridge/interop projects
- Security/auditing firms

**Medium yield (~20-30%):**
- Gaming/NFT (Animoca, Immutable)
- L2s and infrastructure
- Asia-focused VCs (Hashed, OKX Ventures)

**Low yield (<20%):**
- Enterprise/institutional (Point72, Tiger Global)
- Oracles and data providers
- Social/community platforms

## Tips

- Always `grep -i "TeamName"` both CSVs before adding
- Team members often have different X vs TG handles
- Founders have lower TG presence than BD/marketing roles
- Recent funding announcements = fresher, more findable contacts

---

## 中文说明

# Web3 目标团队研究

寻找资金充足（1000 万美元以上）且拥有经过验证的 Telegram 联系人的加密团队以进行外展。

## 快速开始

```
Hunt for crypto teams from [SOURCE]
```

示例来源：Paradigm 投资组合、近期融资新闻、Solana 生态系统、DeFi 协议

## 工作原理

1. **生成猎人** - 并行子代理搜索不同的 VC 投资组合/来源
2. **寻找团队** - 筛选 1000 万美元以上的融资，检查是否已被跟踪
3. **验证 TG** - 截图 t.me/{handle}，要求有头像或有公司归属的简介
4. **添加到 CSV** - 将经过验证的联系人追加到主 CSV

## 命令

### 开始搜寻
```
Start crypto hunters targeting [SOURCES]
```
生成 3 个具有指定关注领域的猎人。

### 检查状态
```
How many teams do we have?
```
返回来自 crypto-master.csv 的数量。

### 停止搜寻
```
Stop the crypto hunters
```
移除自动重生的 cron 任务。

## CSV 格式

**主 CSV：** `crypto-master.csv`
```
Name,Chain,Category,Website,X Link,Funding,Contacts
Uniswap,ETH,DEX,https://uniswap.org,https://x.com/Uniswap,$165M,"Hayden Adams (Founder) @haaboris"
```

**无联系人 CSV：** `crypto-no-contacts.csv`（已研究但未找到有效 TG 的团队）

**Chain 值：** ETH, SOL, BASE, ARB, OP, MATIC, AVAX, BTC, MULTI, N/A

## TG 验证规则

如果个人资料满足以下条件，则 TG 句柄**有效**：
- 有头像（pfp），或
- 简介中提及公司/职位

**无效：** 空资料、错误的人、频道而非个人账户

## 猎人任务模板

完整的子代理任务模板请参见 [references/hunter-task.md](references/hunter-task.md)。

## 自动搜寻设置

要持续运行猎人：

1. 创建一个每 10 分钟检查猎人数量的 cron 任务
2. 添加到 HEARTBEAT.md，以在活跃猎人少于 3 个时自动重生

cron 配置请参见 [references/auto-hunt-setup.md](references/auto-hunt-setup.md)。

## 最佳来源（按成功率排序）

**高产出（约 40%+ TG 转化率）：**
- 消费级/DeFi 协议（Paradigm、Dragonfly、Framework）
- 跨链桥/互操作项目
- 安全/审计公司

**中等产出（约 20-30%）：**
- 游戏/NFT（Animoca、Immutable）
- L2 和基础设施
- 聚焦亚洲的 VC（Hashed、OKX Ventures）

**低产出（<20%）：**
- 企业/机构（Point72、Tiger Global）
- 预言机和数据提供商
- 社交/社区平台

## 提示

- 在添加之前，始终对两个 CSV 执行 `grep -i "TeamName"`
- 团队成员的 X 和 TG 句柄通常不同
- 创始人的 TG 存在感低于 BD/营销职位
- 近期融资公告 = 更新鲜、更易找到的联系人
