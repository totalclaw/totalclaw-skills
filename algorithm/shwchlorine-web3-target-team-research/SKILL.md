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
