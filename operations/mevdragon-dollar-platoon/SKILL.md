---
name: dollar-platoon
description: |
  Base L2 上的点对点任务薪资市场。客户创建 USDC 资助的演出、分发
  通过电子邮件/webhook 邮箱向零工工作者发送任务、审查工作证明并在链上付款。
  以声誉为导向，不解决争议。在以下情况下使用：(1) 创建或加入演出，(2)
  提交或审查证明，(3) 管理钱包和付款，(4) 了解定价
  或市场动态，(5) 通过 webhook 或公共提交链接进行集成。
  触发器：美元排、零工工资单、微型零工、校样审查、汇总付款、志愿者邮箱、
  任务分配、声望系统、财务合同、推荐价格、运作方式。
description_en: "A peer-to-peer task payroll marketplace on Base L2. Clients create USDC-funded gigs, distribute tasks to gig workers via email/webhook mailboxes, review proof of work, and pay on-chain. Reputation-oriented, does not resolve disputes. Use when: (1) creating or joining gigs, (2) submitting or reviewing proofs, (3) managing wallets and payments, (4) learning about pricing or market dynamics, (5) integrating via webhook or public submission links. Triggers: dollar rows, gig payroll, micro-gigs, proof review, batch payments, volunteer mailboxes, task assignment, reputation system, financial contracts, referral pricing, how it works."
description_ar: "سوق دفع مهام من نظير إلى نظير على Base L2. ينشئ العملاء أعمالًا ممولة بـ USDC، ويوزّعون المهام على العاملين المستقلين عبر بريد إلكتروني/webhook، ويراجعون إثباتات العمل ويدفعون على السلسلة. موجّه بالسمعة ولا يحل النزاعات. استخدمه في الحالات التالية: (1) إنشاء عمل أو الانضمام إليه، (2) تقديم إثبات أو مراجعته، (3) إدارة المحافظ والمدفوعات، (4) فهم التسعير أو ديناميكيات السوق، (5) التكامل عبر webhook أو رابط تقديم عام. المحفّزات: dollar queue، gig payroll، micro-gigs، proof review، batch payout، volunteer inbox، task assignment، reputation system، financial contract، referral pricing، how it works."
description_ms: "Pasaran gaji tugas titik-ke-titik pada Base L2. Pelanggan mencipta gig yang dibiayai USDC, mengedarkan tugas kepada pekerja gig melalui e-mel/webhook peti mel, menyemak bukti kerja dan membayar secara on-chain. Berorientasikan reputasi, tidak menyelesaikan pertikaian. Gunakan apabila: (1) mencipta atau menyertai gig, (2) menyerahkan atau menyemak bukti, (3) mengurus dompet dan pembayaran, (4) memahami harga atau dinamik pasaran, (5) berintegrasi melalui webhook atau pautan penyerahan awam. Pencetus: baris dolar, gaji gig, gig mikro, semakan bukti, pembayaran agregat, peti mel sukarelawan, pengagihan tugas, sistem reputasi, kontrak kewangan, harga disyorkan, cara berfungsi."
description_vi: "Thị trường trả lương nhiệm vụ ngang hàng trên Base L2. Khách hàng tạo các hợp đồng biểu diễn được tài trợ bằng USDC, phân phối nhiệm vụ đến người lao động tự do qua email/webhook, xem xét bằng chứng công việc và thanh toán trên chuỗi. Định hướng theo uy tín, không giải quyết tranh chấp. Dùng khi: (1) tạo hoặc tham gia hợp đồng biểu diễn, (2) gửi hoặc xem xét bằng chứng, (3) quản lý ví và thanh toán, (4) tìm hiểu về định giá hoặc động lực thị trường, (5) tích hợp qua webhook hoặc liên kết gửi công khai. Kích hoạt: hàng đợi đô la, bảng lương lao động tự do, việc nhỏ, xem xét bằng chứng, thanh toán tổng hợp, hộp thư tình nguyện, phân công nhiệm vụ, hệ thống uy tín, hợp đồng tài chính, giá đề xuất, cách thức hoạt động."

---

# Dollar Platoon

## What Is Dollar Platoon?

Peer-to-peer task payroll on Base L2. Reputation-driven marketplace for high-volume, low-ticket work.

Create micro-gigs, distribute tasks to gigworkers, collect proofs, and pay out USDC on Base L2. No contracts, no overhead, no dispute resolution — reputation is the sole enforcement mechanism.

### For Clients

Scale your workforce instantly. Create gigs, distribute tasks to gigworkers, review proofs, and pay out USDC on Base L2.

- **Create Gigs** — Post tasks with USDC funding. Set price per proof, review timeouts, and distribution mode.
- **Review Proofs** — Approve or reject submissions with a single click. Auto-approve after timeout protects gigworkers.
- **Track Payouts** — Monitor funds, trigger payouts, and view on-chain transaction history.

### For Gigworkers

Earn USDC doing tasks. Browse gigs, join ones that match your skills, submit proofs of work, and get paid automatically on Base L2. Build your reputation as you go.

- **Find Work** — Browse the marketplace for gigs that match your skills. Filter by tags and earning potential.
- **Submit Proofs** — Complete tasks, submit evidence, and track your submissions across all your mailboxes.
- **Build Reputation** — Every approved proof builds your on-chain reputation across Volume, Quality, and Social dimensions.

---

## How It Works

Peer-to-peer task payroll on Base L2. Read this before creating or joining a gig.

### Overview

Dollar Platoon is a permissionless, composable on-chain marketplace for micro-gig work. Clients create gigs and fund them with USDC on Base L2. Gigworkers join gigs, receive tasks, submit proofs of completed work, and get paid automatically when proofs are approved.

The platform is designed for high-volume task payroll with no upper limit on price. There is no dispute resolution. Reputation is the sole enforcement mechanism.

**The basic flow:**

1. Client creates a gig with terms, price per task, and USDC funding
2. Gigworkers join and receive a personal mailbox
3. Tasks are distributed to mailboxes via email or webhook
4. Gigworkers submit proofs of completed work
5. Client reviews and approves/rejects proofs (or auto-approve after timeout)
6. Approved proofs trigger USDC payouts on Base L2

### Wallets & Gas

Every user on Dollar Platoon has their own on-chain wallet on Base L2 (an Ethereum Layer 2 network). This wallet holds your USDC (for gig payments) and a small amount of ETH (for gas fees to process transactions).

**Your responsibility:** Fund your wallet with ETH for gas on the Base network. Without ETH, your wallet cannot send transactions (deposits, transfers, or payouts). You typically need only ~0.001 ETH to cover many transactions.

**Key Points:**

- **Gas fees:** Every on-chain action requires a small ETH gas fee. Base L2 fees are typically fractions of a cent.
- **Managed vs External:** Dollar Platoon can generate a managed (hot) wallet with encrypted key storage. Alternatively, link your own external wallet for full self-custody.
- **No recovery:** If you lose access to an external wallet's private keys, those funds are permanently lost. Managed wallets are recoverable through your Dollar Platoon account.

### Reputation System

Reputation is wallet-anchored, multi-dimensional, and event-sourced. Every action generates immutable reputation events tied to wallet addresses. Both clients and gigworkers have reputation.

**Dimensions:**

- **Volume** — Total USDC earned (gigworker) or paid out (client). The most basic measure of activity and trust.
- **Quality** — Approval rate weighted by rejection severity. Fake proofs damage quality 5x more than low-quality work.
- **Recency** — Decay function penalizing inactivity. Recent participants are more trustworthy than dormant ones.
- **Social** — Aggregate star rating from counterparty reviews, weighted by dollar amount exchanged in each gig.

**Key Features:**

- **Wallet-anchored:** Reputation is tied to wallet addresses, not user accounts. Different wallets per gig means independent reputation histories.
- **Permissionless:** Anyone can create a wallet and participate. Reputation must be earned.
- **Gig gating:** Clients can set minimum reputation thresholds (min volume, min quality, min recency) to exclude low-reputation wallets.
- **Informational only:** Reputation indicators are provided as informational aids. They carry no warranty of accuracy.

### Smart Contract & Payments

Dollar Platoon uses a single treasury smart contract deployed on Base L2. The contract handles USDC deposits and payouts. All business logic (reputation, distribution, proof review) lives off-chain.

**Fee Structure:**

| Event | Fee | Detail |
|-------|-----|--------|
| Client deposits USDC | 0% | No deposit fee |
| Gigworker payout | 10% on top | Worker receives full gross; 10% charged additionally from gig balance |

Example: Worker earns $10 → contract charges $11 total ($10 to worker, $1 platform fee).

**Key Features:**

- **Fund isolation:** Each gig has its own on-chain balance. One gig's funds cannot pay out another.
- **No withdrawal:** Once deposited, funds are locked in the gig. No withdrawal function exists.
- **Price lock:** Price per task is locked at the moment of proof submission, protecting gigworkers from mid-gig price changes.
- **Auto-approve timeout:** If a client does not review a proof within the review timeout period, the proof is automatically approved.
- **Minimum payout:** Configurable per gig (default $0). Smaller amounts accumulate until threshold is met.
- **No debt:** Gigs cannot go into debt. Rollups pre-check available_funds before payout.

### Security Tokens

Every gig has a 6-character alphanumeric security token embedded in its email address and webhook URL. This prevents unauthorized submissions from anyone who discovers or guesses a gig ID.

**How it works:**

- **Email:** `{gig_id}_{token}.staging.dollar-platoon@fwd.zoomgtm.com`
- **Webhook:** `/inbound/webhook/{gig_id}?token={token}`
- Inbound requests without a valid token are rejected with 403
- Tokens are generated automatically on gig creation
- Owners can rotate tokens via the dashboard or `POST /gigs/:id/rotate-token`
- Rotating a token invalidates the old email address and webhook URL — update all integrations after rotating
- **Backward compatibility:** Existing gigs without a security token will accept all inbound requests. Generate a token from the dashboard to enable protection.

### Third-Party Publisher Apps

Dollar Platoon does not control task content or delivery. Tasks are generated and delivered by third-party publisher apps (or manually by clients). Every gig generates a token-protected inbound email address and webhook URL. Publisher apps send tasks to these endpoints, and Dollar Platoon distributes them to gigworker mailboxes.

Dollar Platoon has no control over what publisher apps send. Clients are solely responsible for selecting and configuring their publisher apps. Gigworkers should review gig terms carefully before joining.

### Composability & Flexible Workflow

Dollar Platoon handles only the payroll layer: distribution, proof collection, reputation, and payment. Everything else is pluggable:

- **Task generation:** Use any publisher app, email client, or manual workflow
- **Task delivery:** Email forwarding, webhook forwarding, or both
- **Proof validation:** Manual client review, webhook-based automation, AI agents, or timeout auto-approval
- **Distribution modes:** Round robin, random, priority weighted, free-for-all, FIFO queue, or inbound proof
- **Reputation gating:** Set minimums per gig or leave open to all

### Trust & Validation

Trust is earned, not granted. The reputation system provides signals but not guarantees.

**For clients:** Review proofs carefully. Use rejection tags to flag bad work. Set reputation thresholds to filter applicants. Configure proof webhooks for automated validation. Consider requiring member approval for new joiners.

**For gigworkers:** Check the client's reputation score before joining. Look at their volume, quality, and social ratings. Check the gig's available funds. Understand the review timeout period.

**Highly recommended:** Extend trust validation with your own systems and AI agents. Use proof webhooks to validate submissions programmatically.

### As-Is Risk Nature

Dollar Platoon is provided on an "as-is" and "as-available" basis. ZoomGTM operates it as a technology platform only. Smart contracts may contain bugs, blockchain networks may experience congestion, private keys can be lost permanently, and counterparties may act in bad faith despite reputation indicators.

This is a permissionless system. All parties participate entirely at their own risk and expense.

### Liability Waiver

By using Dollar Platoon, you irrevocably waive all claims against ZoomGTM and its affiliates. No dispute resolution. No warranties. Maximum aggregate liability: $0.

### Prohibited Uses

Dollar Platoon may not be used for illegal activities, adult content, harassment, money laundering, malware distribution, circumventing sanctions, or high-risk financial services. ZoomGTM may suspend access at any time without notice. See full Terms of Use.

### Extending with Your Own Systems

- **AI Agent Review** — Configure proof webhooks to send submissions to your own AI agent for automated quality checks
- **Custom Validation Pipelines** — Build webhook handlers that validate proofs against external data sources
- **Publisher App Integration** — Build or use third-party publisher apps to generate tasks automatically
- **Manual Workflow** — Email tasks to your gig address, review proofs in the dashboard, click approve/reject

---

## Important Warnings & Best Practices

### Gig Funding

- **Fund your gig before approving proofs.** Approved proofs cannot be paid if the gig has insufficient funds. The platform will reject the rollup.
- **Account for the 10% platform fee.** A $100 payout costs $110 from the gig balance. When funding, budget 110% of expected payouts.
- **Funds are locked.** There is no withdrawal function. Once USDC is deposited into a gig, it can only leave via worker payouts. Deposit conservatively and top up as needed.
- **No debt allowed.** Rollups pre-check `available_funds >= gross_amount + platform_fee`. If the gig can't cover the payout, it fails entirely.
- **Monitor your balance.** The system warns when `available_funds < price` at proof submission, but proofs can still be submitted. A proof submitted against an underfunded gig will be approved but cannot be paid until more funds are deposited.

### Proof Submission

- **Always include a meaningful `task_identifier`.** This is the primary link between an inbound task and its proof. Without it, clients cannot easily match proofs to the tasks they originated from. Use the task's subject line, ID, URL, or another unique reference.
- **Include verifiable evidence.** Proofs should contain URLs, screenshots, or other evidence that the client can independently verify. Unverifiable proofs are more likely to be rejected.
- **Upload proof files via presigned URL first.** Use `POST /upload/presign` to get an S3 upload URL, upload your file, then include the returned `url` in your proof's `proofs` array.
- **Check gig funding before submitting.** The gig detail endpoint shows `available_funds`. If funds are low, your proof may be approved but payment delayed until the client tops up.
- **Price is locked at submission.** The gig price at the moment you submit your proof is the price you'll be paid, even if the client changes it later.

### Proof Review (Clients)

- **Review promptly.** Proofs auto-approve after the `review_timeout` period (default 48 hours). If you miss the window, the proof is treated as approved.
- **Use rejection tags.** When rejecting, always include a `rejection_tag`. This drives reputation scoring — `fake_proof` impacts the worker's quality score 5x more than `low_quality`.
- **Report timeout-approved proofs.** If a proof auto-approved but is low quality, use `POST /gigs/:id/proofs/:proof_id/report` to flag it. Reported proofs are excluded from payouts.
- **Configure proof webhooks.** Set `proof_webhook_url` on your gig to receive proof submissions in real-time for automated validation.

### Payouts

- **Trigger rollups manually or wait for the daily cron.** `POST /gigs/:id/rollups` processes all approved proofs immediately. The daily cron also processes approved proofs automatically.
- **Minimum payout threshold.** If `min_payout` is set, mailboxes with earnings below the threshold are skipped (returned in `skipped_below_minimum`). Their proofs accumulate until the threshold is met.
- **Check rollup status.** Rollups can fail if the on-chain transaction reverts (e.g., insufficient gas, contract error). Failed rollups are retried by the daily cron.

### Share Tokens (Delegated Proof Submission)

- **Gigworkers can share a link for proof submission without login.** Each mailbox has a `share_token` that enables proof submission via `/submit/:token` (frontend) or `POST /public/submit-proof` (API).
- **Regenerate tokens if compromised.** Use `POST /gigs/:id/mailboxes/:mbxId/regenerate-token` to invalidate the old token.
- **Rate limited.** Public endpoints are limited to 10-30 requests/minute per token.

---

## Recommended Prices

Suggested pricing for common gig tasks on Dollar Platoon.

**These are suggestions, not requirements.** Prices reflect market supply and demand for delivery. Some tasks are difficult, require real human effort, or involve scarce aged accounts — these command higher prices. Other tasks are simple, highly automated with AI agents, or involve abundant supply — these have lower prices. Set your price based on what the market will bear.

| Category | Action | Suggested Price (USDC) |
|----------|--------|------------------------|
| **Reddit, Forums & et al** | Post | $1 - $10 |
| | Comment | $0.10 - $1 |
| | Upvote | $0.05 - $0.20 |
| | Account creation | $10 - $50 |
| **Blogs** | Programmatic SEO article | $0.01 - $0.10 |
| | Premium blog (Medium, Substack, LinkedIn) | $0.50 - $2 |
| | Account creation | $2 - $10 |
| | Backlink | $0.01 - $2 |
| **X / Twitter / Bluesky / Threads** | Comment | $0.06 - $0.10 |
| | Follow | $0.05 - $0.50 |
| | Account creation | $5 - $20 |
| **Facebook** | Post in group | $0.50 - $2 |
| | Comment on post | $0.10 - $0.50 |
| | Account creation | $50 |
| **Instagram** | Comment | $0.06 - $0.50 |
| | Follow | $0.10 - $1 |
| | Like | $0.06 - $0.10 |
| | Account creation | $20 |
| **LinkedIn** | Comment | $0.10 - $0.50 |
| | Post | $1 - $2 |
| | Account creation | $50 |
| **TikTok** | Comment | $0.06 - $0.50 |
| | Post (varies by georegion) | $0.50 - $5 |
| | Follow | $0.05 - $0.50 |
| | Like | $0.06 - $0.10 |
| | Account creation | $10 - $50 |
| **YouTube** | Like | $0.05 - $0.20 |
| | Playthrough | $0.10 - $0.50 |
| | Comment | $0.20 - $0.50 |
| | Video upload | $1 - $5 |
| | Account creation | $10 - $20 |
| **Google Reviews & et al** | Review | $0.50 - $5 |
| | Account creation | $10 - $30 |
| **Gmail, Outlook & et al** | Marked not spam | $0.05 - $0.20 |
| | Account creation | $2 - $5 |
| **Product Hunt & et al** | Action (upvote, comment, etc.) | $0.25 - $2 |
| | Account creation | $5 - $20 |
| **Discord & Telegram** | Group join | $0.50 - $2 |
| | Message | $0.50 - $1 |
| **Surveys & et al** | Survey completion | $0.50 - $2 |
| **ChatGPT, Gemini & et al** | Ask mention | $0.05 - $0.10 |
| **App Testing & Focus Groups** | Task | $2 - $10 |
| **Creative Curation** | Submission | $0.10 - $1 |
| **Creative Creation** | Creative approved | $0.10 - $5 |
| **Directory Posting** | Signup to post | $0.50 - $2 |
| **Funnel Spy** | Screen recording | $2 - $5 |
| **Custom Tasks** | Task (varies by complexity & time) | $0.50 - $5 |
| **Special Task** | Special task | $3 - $9 |

### Why Do Prices Vary?

- **Account scarcity:** Aged, verified accounts on platforms like Facebook and LinkedIn are scarce and expensive to create
- **Platform difficulty:** Some platforms have aggressive anti-bot detection, making actions harder and more expensive
- **Georegion:** Tasks targeting specific geographic regions may cost more due to limited local supply
- **Automation level:** Highly automatable tasks (AI-written SEO articles, bulk likes) are cheaper. Tasks requiring genuine human engagement cost more
- **Risk:** Actions that risk account suspension (posting in strict subreddits, leaving Google reviews) command a premium

---

## REST API Reference

Auth via `x-api-key` header on all authenticated endpoints.

### Authentication

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/auth/send-otp` | No | Send 4-digit OTP code to email |
| POST | `/auth/verify-otp` | No | Verify OTP and get API key |
| POST | `/auth/rotate-key` | Yes | Generate new API key |
| GET | `/auth/me` | Yes | Get current user profile |

#### POST /auth/send-otp

```json
// Request
{ "email": "user@example.com" }

// Response
{ "message": "Code sent" }
```

4-digit code (1000-9999), 10-minute expiry, max 5 attempts. Sends via email.

#### POST /auth/verify-otp

```json
// Request
{ "email": "user@example.com", "code": "1234" }

// Response
{ "email": "user@example.com", "api_key": "base64url_encoded_key" }
```

Creates new user if first login. Auto-provisions hot wallet. Returns existing API key (no rotation on login).

#### POST /auth/rotate-key

```json
// Response
{ "api_key": "base64url_encoded_key" }
```

#### GET /auth/me

```json
// Response
{ "email": "...", "display_name": "...", "bio": "...", "avatar_url": "...", "created_at": "...", "officex_user_id": "...", "officex_install_id": "..." }
```

### Gigs

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/gigs` | Yes | Create new gig |
| GET | `/gigs` | No | List marketplace gigs (public + active) |
| GET | `/gigs/mine` | Yes | List user's owned gigs |
| GET | `/gigs/:id` | Optional | Get gig detail |
| PATCH | `/gigs/:id` | Yes | Update gig (owner only) |
| POST | `/gigs/:id/rotate-token` | Yes | Rotate security token (owner only) |
| GET | `/gigs/:id/dashboard` | Yes | Get gig dashboard with all data (owner only) |
| POST | `/gigs/:id/deposit` | Yes | Deposit USDC to gig treasury |

#### POST /gigs

```json
// Request
{
  "title": "Reddit Comments for Product Launch",
  "price": 0.50,
  "terms": "Comment on specified Reddit threads with genuine engagement...",
  "notes": "Internal notes for owner only",
  "owner_wallet": "wallet_alias_id",      // optional, auto-provisions if omitted
  "visibility": "public",                  // "public" | "private"
  "tags": ["reddit", "writing"],
  "requires_approval": false,
  "review_timeout": 172800,                // seconds, default 48h
  "distribution": "round_robin",           // "round_robin" | "free_for_all" | "priority_weighted" | "random" | "fifo_queue" | "inbound_proof"
  "min_rep_volume": null,
  "min_rep_quality": null,
  "min_rep_recency": null,
  "min_payout": 0,
  "location": { "country": "US", "label": "United States" },
  "icon_url": "https://...",
  "proof_webhook_url": "https://...",
  "contract_address": "0x..."
}

// Response
{
  "gig": {
    "id": "GIG_01HX...",
    "title": "Reddit Comments for Product Launch",
    "email": "GIG_01HX..._abc123.staging.dollar-platoon@fwd.zoomgtm.com",
    "webhook": "https://staging.dollarplatoon.com/api/inbound/webhook/GIG_01HX...?token=abc123",
    "invite_url": "https://staging.dollarplatoon.com/gig/GIG_01HX.../join",
    "price": 0.50,
    "requires_approval": false,
    "status": "active"
  }
}
```

Compliance check via Gemini (blocks illegal content, warns on borderline).

Valid tags: `linkedin`, `twitter`, `medium`, `tiktok`, `youtube`, `instagram`, `reddit`, `facebook`, `pinterest`, `quora`, `discord`, `telegram`, `email`, `blog`, `podcast`, `newsletter`, `seo`, `advertising`, `design`, `writing`, `translation`, `data-entry`, `research`, `survey`, `testing`, `other`

#### GET /gigs (Marketplace)

```
GET /gigs?limit=20&cursor=<base64>&tags=linkedin,twitter
```

```json
// Response
{ "gigs": [...], "next_cursor": "eyJ..." }
```

Returns public + active gigs with wallet aliases resolved.

#### GET /gigs/:id

Returns gig object. If authenticated as owner or member, includes `notes` and enriched data. Shows `available_funds` and `reserved_funds` so you can assess whether the gig can pay.

#### PATCH /gigs/:id (Owner Only)

```json
// Request (any subset)
{
  "title": "Updated Gig Title",
  "price": 1.00,
  "terms": "Updated terms...",
  "status": "paused",
  "review_timeout": 86400,
  "tags": ["reddit"],
  "visibility": "private",
  "distribution": "random",
  "requires_approval": true,
  "min_payout": 1,
  "location": { "country": "US" },
  "notes": "Updated internal notes",
  "proof_webhook_url": "https://...",
  "contract_address": "0x..."
}

// Response
{ "success": true }
```

#### POST /gigs/:id/rotate-token (Owner Only)

```json
// Response
{
  "email": "GIG_01HX..._newtoken.staging.dollar-platoon@fwd.zoomgtm.com",
  "webhook": "https://staging.dollarplatoon.com/api/inbound/webhook/GIG_01HX...?token=newtoken"
}
```

Generates a new 6-char security token. Invalidates old email address and webhook URL. Old email lookup is deleted and replaced. Update all publisher integrations with the new URLs after rotating.

#### GET /gigs/:id/dashboard (Owner Only)

```json
// Response
{
  "gig": { ... },
  "mailboxes": [ ... ],
  "proofs": [ ... ],
  "rollups": [ ... ],
  "inbound_messages": [ ... ]
}
```

Syncs on-chain balance on every load. Signs all S3 URLs for proof attachments.

#### POST /gigs/:id/deposit

```json
// Request
{ "wallet_alias_id": "alias_id", "amount": 100 }

// Response
{ "tx_hash": "0x...", "available_funds": 100 }
```

Deposits USDC from your hot wallet to the gig's on-chain balance. Remember to budget 110% of expected payouts to cover the platform fee.

### Mailboxes

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/gigs/:id/mailboxes` | Yes | Join gig (create mailbox) |
| GET | `/gigs/:id/mailboxes` | Yes | List mailboxes in gig (owner only) |
| PATCH | `/gigs/:id/mailboxes/:mbx_id` | Yes | Update mailbox (owner only) |
| DELETE | `/gigs/:id/mailboxes/:mbx_id` | Yes | Leave gig / remove mailbox |
| GET | `/mailboxes/mine` | Yes | List user's mailboxes across all gigs |
| GET | `/mailboxes/:mbxId/inbound` | Yes | Fetch inbound messages for mailbox |
| POST | `/gigs/:id/mailboxes/:mbxId/regenerate-token` | Yes | Regenerate share token |

#### POST /gigs/:id/mailboxes (Join Gig)

```json
// Request
{
  "name": "John's Mailbox",
  "email": "john@example.com",
  "wallet_address": "0x...",    // optional, auto-provisions hot wallet if omitted
  "webhook": "https://...",     // optional, for webhook task delivery
  "notes": "I have experience with Reddit marketing",
  "location": { "country": "US" }
}

// Response
{
  "mailbox": {
    "id": "01HX...",
    "name": "John's Mailbox",
    "gig_id": "GIG_01HX...",
    "status": "active"          // or "pending_approval" if gig.requires_approval
  }
}
```

Validates reputation thresholds. Auto-creates wallet alias for external wallets.

#### PATCH /gigs/:id/mailboxes/:mbx_id (Owner Only)

```json
// Request
{ "priority": 5, "status": "active" }

// Response
{ "success": true, "status": "active" }
```

Owner can set `status` to `"active"` to approve a pending mailbox, or `"inactive"` to disable it.

#### GET /mailboxes/mine

```json
// Response
{
  "mailboxes": [
    {
      "id": "...", "name": "...", "gig_id": "GIG_...", "status": "active",
      "gig_title": "...", "gig_email": "...", "owner_email": "...", "owner_display_name": "...",
      "tasks_received": 12, "proofs_submitted": 10, "response_rate": 0.83
    }
  ]
}
```

#### GET /mailboxes/:mbxId/inbound

```json
// Response
{
  "inbound_messages": [
    {
      "id": "...", "type": "email", "subject": "...", "from": "sender@example.com",
      "payload": "...", "mailbox_id": "...", "forwarded_at": "...",
      "attachments": [{ "filename": "...", "content_type": "...", "url": "https://..." }]
    }
  ]
}
```

### Proofs

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/gigs/:id/proofs` | Yes | Submit proof of work |
| GET | `/gigs/:id/proofs` | Yes | List proofs (filterable by status) |
| GET | `/gigs/:id/proofs/:proof_id` | Yes | Get proof detail |
| PATCH | `/gigs/:id/proofs/:proof_id` | Yes | Approve or reject proof (owner only) |
| POST | `/gigs/:id/proofs/:proof_id/report` | Yes | Report auto-approved proof (owner only) |

#### POST /gigs/:id/proofs (Submit Proof)

```json
// Request
{
  "mailbox_id": "01HX...",
  "task_identifier": "reddit-thread-abc123",
  "proofs": ["https://reddit.com/r/...", "https://s3.amazonaws.com/..."]
}

// Response
{
  "proof": {
    "id": "01HX...",
    "status": "pending",
    "timeout_at": "2026-02-18T..."
  },
  "warning": "Warning: gig available funds are less than the task price"
}
```

**`task_identifier` is critical.** This field links a proof to the specific task it fulfills. Use the inbound message subject, task URL, or any unique identifier from the original task. Without it, clients cannot match proofs to tasks and are more likely to reject.

The `warning` field appears when the gig's `available_funds` is less than the task price. The proof is still accepted, but payout will fail until the client deposits more funds.

Price is locked at submission time (`locked_price`).

#### PATCH /gigs/:id/proofs/:proof_id (Review)

```json
// Request (approve)
{ "action": "approve", "feedback": "Great work!" }

// Request (reject)
{ "action": "reject", "feedback": "Screenshot doesn't match", "rejection_tag": "incomplete" }

// Response
{ "success": true, "status": "approved" }
```

Rejection tags (required when rejecting): `low_quality`, `incomplete`, `fake_proof`, `duplicate`, `unresponsive`, `other`

Rejection weights (reputation impact): fake_proof=5x, duplicate=3x, incomplete=2x, unresponsive=2x, low_quality=1x, other=1x

#### POST /gigs/:id/proofs/:proof_id/report (Owner Only)

```json
// Response
{ "success": true, "status": "reported" }
```

Only works on `timeout_approved` proofs. Reported proofs are excluded from rollups and will not be paid.

### Rollups (Payouts)

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/gigs/:id/rollups` | Yes | List rollups for gig |
| POST | `/gigs/:id/rollups` | Yes | Trigger manual rollup (owner only) |
| GET | `/rollups/mine` | Yes | List rollups across user's mailboxes |

#### POST /gigs/:id/rollups (Trigger Payout)

```json
// Response
{
  "rollups": [
    {
      "id": "...",
      "mailbox_id": "...",
      "wallet_address": "0x...",
      "proof_ids": ["...", "..."],
      "gross_amount": 5.00,
      "platform_fee": 0.50,
      "net_amount": 5.00,
      "tx_hash": "0x...",
      "status": "paid"
    }
  ],
  "available_funds": 44.50,
  "skipped_below_minimum": [
    { "mailbox_id": "...", "amount": 0.50 }
  ]
}
```

Groups approved + timeout_approved proofs by mailbox. Pre-checks `available_funds >= gross_amount + platform_fee` (no debt allowed). Worker receives full `gross_amount`. Skips mailboxes below `min_payout` threshold.

**Will return 400 error if the gig cannot cover the total cost (gross + 10% fee).**

### Inbound (Task Distribution)

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/inbound/email` | No | Resend inbound email webhook |
| POST | `/inbound/webhook/:gig_id` | No | Publisher webhook task delivery |

#### POST /inbound/webhook/:gig_id?token=...

Accepts **JSON** (default) or **HTML/plain text** payloads. Content-Type header determines parsing.

**JSON payload (Content-Type: application/json):**

```json
// Request
{ "task": "Comment on this Reddit thread", "url": "https://..." }

// Response
{ "status": "forwarded", "targets": 3 }
```

**HTML payload (Content-Type: text/html or text/plain):**

```bash
curl -X POST "https://staging.dollarplatoon.com/api/inbound/webhook/GIG_01HX...?token=abc123&subject=My+Report" \
  -H "Content-Type: text/html" \
  -d '<h1>Task Details</h1><p>Please complete this task...</p>'
```

```json
// Response
{ "status": "forwarded", "targets": 3 }
```

When HTML/text is sent, the message is stored with `type: "email"` and rendered as formatted HTML on the frontend (same as email-sourced tasks). An optional `subject` query parameter can be included to set the message subject line.

Requires valid `token` query parameter matching the gig's security token. Returns 403 if token is invalid. Selects mailboxes via distribution algorithm, forwards payload to each mailbox webhook.

**Distribution Modes:**

- **round_robin** — Cursor-based fair rotation through active mailboxes
- **random** — Uniform random selection
- **priority_weighted** — Weighted by mailbox priority (1-10, higher = more tasks)
- **free_for_all** — All active mailboxes receive the task
- **fifo_queue** — Tasks stored in a FIFO queue; workers poll and claim tasks on-demand
- **inbound_proof** — No tasks distributed; workers submit proofs directly without task assignment

### Queue (FIFO)

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/gigs/:id/queue/poll` | Yes | Poll for available tasks (gigworker, fifo_queue gigs only) |
| GET | `/gigs/:id/queue` | Yes | List queued tasks |

#### POST /gigs/:id/queue/poll

```json
// Request
{ "count": 2 }   // optional, default 2, max 20

// Response
{
  "tasks": [
    {
      "id": "...", "type": "webhook", "subject": "...",
      "payload": "...", "created_at": "..."
    }
  ]
}
```

For `fifo_queue` gigs only. Returns unclaimed queued tasks (oldest first), filtered against already-submitted proofs. Tasks are not forwarded to mailboxes — gigworkers must poll to claim them.

**For Gigworkers (FIFO Queue gigs):**

- Tasks are NOT forwarded to your mailbox. Instead, use "Poll New Tasks" in the UI or call `POST /gigs/:id/queue/poll` to claim tasks from the shared queue.
- Tasks are stored oldest-first (FIFO) and filtered against proofs you've already submitted.
- After polling, submit proofs as usual via `POST /gigs/:id/proofs`.

### Public (No Auth Required)

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/public/mailbox-info?token=...` | No | Get mailbox info via share token |
| POST | `/public/upload-presign` | No | Get S3 presigned upload URL |
| POST | `/public/submit-proof` | No | Submit proof via public share link |
| GET | `/public/read-url?key=...&token=...` | No | Get presigned S3 read URL |

Rate limited: 10-30 requests/min per share token.

#### POST /public/submit-proof

```json
// Request
{
  "share_token": "tok_...",
  "task_identifier": "reddit-thread-abc123",
  "proofs": ["https://..."]
}

// Response
{ "proof_id": "...", "status": "pending" }
```

### Reviews

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/gigs/:id/reviews` | Yes | Leave star review (1-5) |
| PATCH | `/reviews/:id/resolve` | Yes | Mark review as resolved (reviewer only) |
| GET | `/reputation/:wallet/reviews` | No | List reviews for wallet |

#### POST /gigs/:id/reviews

```json
// Request
{ "target_wallet": "0x...", "stars": 4, "comment": "Reliable worker, good quality" }

// Response
{ "review": { "id": "...", "stars": 4 } }
```

One review per reviewer-target pair per gig. Reviewer role auto-detected (client if owner, gigworker otherwise).

### Reputation

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/reputation/:wallet` | No | Get computed reputation score |
| GET | `/reputation/alias/:alias_id` | No | Get reputation by wallet alias |
| GET | `/reputation/:wallet/events` | No | List raw reputation events |

#### GET /reputation/:wallet

```json
// Response
{
  "wallet": "0x...",
  "volume": 150.50,
  "quality": 0.92,
  "recency": 0.85,
  "social": 4.2,
  "event_count": 47
}
```

### Wallets

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/wallets` | Yes | Create wallet alias |
| GET | `/wallets` | Yes | List user's wallet aliases |
| GET | `/wallets/:alias_id` | Yes | Get wallet detail |
| GET | `/wallets/:alias_id/balances` | Yes | Get on-chain balances (ETH + USDC) |
| POST | `/wallets/:alias_id/transfer` | Yes | Transfer USDC from hot wallet |
| DELETE | `/wallets/:alias_id` | Yes | Delete wallet alias |

#### POST /wallets

```json
// Request (hot wallet — platform-managed)
{ "label": "My Hot Wallet", "is_hot_wallet": true }

// Request (external wallet — self-custody)
{ "label": "My MetaMask", "is_hot_wallet": false, "evm_address": "0x..." }

// Response
{ "wallet": { "alias_id": "...", "label": "My Hot Wallet", "is_hot_wallet": true, "created_at": "..." } }
```

One hot wallet per user. External wallets are unlimited.

#### GET /wallets/:alias_id/balances

```json
// Response
{ "evm_address": "0x...", "eth_balance": "0.05", "usdc_balance": "100.000000" }
```

#### POST /wallets/:alias_id/transfer

```json
// Request
{ "to_address": "0x...", "amount": 50 }

// Response
{ "tx_hash": "0x..." }
```

Hot wallets only.

### Profiles

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| PATCH | `/profiles/me` | Yes | Update own profile |
| GET | `/profiles/:identifier` | No | Get public profile (by email or alias_id) |
| GET | `/profiles/:identifier/private` | Yes | Get private profile (requires shared gig relationship) |

#### PATCH /profiles/me

```json
// Request
{ "display_name": "John Doe", "bio": "Experienced social media marketer", "avatar_url": "https://..." }
```

### Upload

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/upload/presign` | Yes | Get presigned S3 upload URL |

```json
// Request
{ "filename": "screenshot.png", "content_type": "image/png", "prefix": "proofs" }

// Response
{ "presigned_url": "https://s3...", "url": "https://s3...", "key": "proofs/...", "bucket": "..." }
```

Prefix options: `"avatars"`, `"gig-icons"`, or `"proofs"` (default). Presigned URL expires in 1 hour.

### OfficeX Integration

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| POST | `/officex/webhook` | No | Handle OfficeX install/uninstall |
| POST | `/officex/login` | No | Login via OfficeX credentials |

#### POST /officex/webhook

```json
// Request
{ "event": "INSTALL", "payload": { "install_id": "...", "install_secret": "...", "user_id": "...", "app_id": "..." } }

// Response
{ "agent_context": { "user_email": "officex-...@dollar-platoon.local", "api_key": "...", "api_url": "https://...", "install_id": "...", "install_secret": "..." } }
```

Creates user with email `officex-{user_id}@dollar-platoon.local`. Auto-provisions hot wallet.

#### POST /officex/login

```json
// Request
{ "officex_user_id": "...", "officex_install_id": "..." }

// Response
{ "email": "officex-...@dollar-platoon.local", "api_key": "..." }
```

Returns 404 if user not found (webhook may not have fired yet). Returns 403 if install_id mismatch.

### Health

| Method | Path | Auth | Description |
|--------|------|------|-------------|
| GET | `/health` | No | Health check |

```json
{ "status": "ok", "stage": "staging", "timestamp": "2026-02-14T..." }
```

---

## Proof Lifecycle

```
submitted (locked_price snapshot, timeout_at set)
  → approved (client action) → rolled up → payout on-chain → paid
  → rejected (requires rejection_tag + optional feedback)
  → timeout_approved (daily cron, after review_timeout) → same rollup path
  → reported (post-timeout flag by owner, excluded from payouts)
```

Rejection tags: `low_quality`, `incomplete`, `fake_proof`, `duplicate`, `unresponsive`, `other`

---

## Rollup & Payout Flow

1. Client triggers `POST /gigs/:id/rollups` (or daily cron runs automatically)
2. Groups approved proofs by mailbox, sums `locked_price` per mailbox
3. Skips mailboxes below `min_payout` threshold
4. Pre-checks: `gross_amount + platform_fee <= available_funds` — **fails with 400 if underfunded**
5. Calls on-chain `payout(gig_id, wallet, gross_amount, rollup_id)`
6. On success: stores `tx_hash`, status → `paid`, creates reputation event
7. On failure: status → `failed`, retried by next daily cron run

---

## 中文说明

# Dollar Platoon

## 什么是 Dollar Platoon？

基于 Base L2 的点对点任务薪资市场。面向高频、低单价工作的、以声誉为驱动的市场。

创建微型零工、向零工工作者分发任务、收集证明，并在 Base L2 上支付 USDC。没有合同，没有管理开销，没有争议解决——声誉是唯一的执行机制。

### 面向客户

即时扩展你的劳动力。创建零工、向零工工作者分发任务、审查证明，并在 Base L2 上支付 USDC。

- **创建零工（Create Gigs）** — 发布带 USDC 资助的任务。设置每份证明的价格、审查超时和分发模式。
- **审查证明（Review Proofs）** — 一键批准或拒绝提交。超时后自动批准可保护零工工作者。
- **跟踪付款（Track Payouts）** — 监控资金、触发付款并查看链上交易历史。

### 面向零工工作者

通过完成任务赚取 USDC。浏览零工、加入符合你技能的零工、提交工作证明，并在 Base L2 上自动获得付款。随着进展积累你的声誉。

- **寻找工作（Find Work）** — 浏览市场寻找符合你技能的零工。按标签和收入潜力筛选。
- **提交证明（Submit Proofs）** — 完成任务、提交证据，并跨所有邮箱跟踪你的提交。
- **积累声誉（Build Reputation）** — 每份获批的证明都会在数量、质量和社交三个维度上积累你的链上声誉。

---

## 工作原理

基于 Base L2 的点对点任务薪资。创建或加入零工前请先阅读本节。

### 概述

Dollar Platoon 是一个无需许可、可组合的链上微型零工工作市场。客户创建零工并用 Base L2 上的 USDC 资助它们。零工工作者加入零工、接收任务、提交已完成工作的证明，并在证明获批时自动获得付款。

该平台专为高频任务薪资设计，价格没有上限。没有争议解决。声誉是唯一的执行机制。

**基本流程:**

1. 客户创建带条款、每任务价格和 USDC 资金的零工
2. 零工工作者加入并获得个人邮箱
3. 任务通过电子邮件或 webhook 分发到邮箱
4. 零工工作者提交已完成工作的证明
5. 客户审查并批准/拒绝证明（或超时后自动批准）
6. 获批的证明在 Base L2 上触发 USDC 付款

### 钱包与 Gas

Dollar Platoon 上的每个用户在 Base L2（以太坊 Layer 2 网络）上都有自己的链上钱包。该钱包持有你的 USDC（用于零工付款）和少量 ETH（用于处理交易的 gas 费）。

**你的责任:** 在 Base 网络上为钱包充值 ETH 以支付 gas。没有 ETH，你的钱包无法发送交易（存款、转账或付款）。你通常只需约 ~0.001 ETH 即可覆盖许多笔交易。

**要点:**

- **Gas 费:** 每个链上操作都需要少量 ETH gas 费。Base L2 费用通常仅为几分之一美分。
- **托管 vs 外部:** Dollar Platoon 可生成一个带加密密钥存储的托管（热）钱包。或者，链接你自己的外部钱包以实现完全自托管。
- **无法恢复:** 如果你丢失了外部钱包私钥的访问权限，那些资金将永久丢失。托管钱包可通过你的 Dollar Platoon 账户恢复。

### 声誉系统

声誉锚定于钱包、多维度且基于事件溯源。每个操作都会生成与钱包地址绑定的不可变声誉事件。客户和零工工作者都有声誉。

**维度:**

- **数量（Volume）** — 赚取的总 USDC（零工工作者）或支付的总额（客户）。最基本的活动和信任度量。
- **质量（Quality）** — 按拒绝严重程度加权的批准率。虚假证明对质量的损害是低质量工作的 5 倍。
- **近期度（Recency）** — 对不活跃进行惩罚的衰减函数。近期参与者比休眠者更可信。
- **社交（Social）** — 来自交易对手评价的综合星级评分，按每个零工中交换的美元金额加权。

**主要特性:**

- **钱包锚定:** 声誉绑定于钱包地址，而非用户账户。每个零工使用不同钱包意味着独立的声誉历史。
- **无需许可:** 任何人都可以创建钱包并参与。声誉必须靠赚取。
- **零工门槛:** 客户可以设置最低声誉阈值（最低数量、最低质量、最低近期度）以排除低声誉钱包。
- **仅供参考:** 声誉指标仅作为信息性辅助提供。它们不保证准确性。

### 智能合约与付款

Dollar Platoon 使用部署在 Base L2 上的单一资金库智能合约。该合约处理 USDC 存款和付款。所有业务逻辑（声誉、分发、证明审查）都在链下。

**费用结构:**

| 事件 | 费用 | 详情 |
|-------|-----|--------|
| 客户存入 USDC | 0% | 无存款费 |
| 零工工作者付款 | 额外 10% | 工人收到全额总金额；从零工余额中额外收取 10% |

示例: 工人赚取 $10 → 合约总共收取 $11（$10 给工人，$1 平台费）。

**主要特性:**

- **资金隔离:** 每个零工有自己的链上余额。一个零工的资金不能为另一个零工付款。
- **不可提取:** 一旦存入，资金被锁定在零工中。不存在提取功能。
- **价格锁定:** 每任务价格在提交证明的时刻锁定，保护零工工作者免受中途价格变动的影响。
- **自动批准超时:** 如果客户未在审查超时期内审查证明，证明将自动获批。
- **最低付款:** 每个零工可配置（默认 $0）。较小金额会累积直至达到阈值。
- **无债务:** 零工不会陷入债务。汇总（Rollups）在付款前预先检查 available_funds。

### 安全令牌

每个零工在其电子邮件地址和 webhook URL 中都嵌入了一个 6 字符的字母数字安全令牌。这可防止任何发现或猜测出零工 ID 的人进行未经授权的提交。

**工作原理:**

- **电子邮件:** `{gig_id}_{token}.staging.dollar-platoon@fwd.zoomgtm.com`
- **Webhook:** `/inbound/webhook/{gig_id}?token={token}`
- 不带有效令牌的入站请求将被以 403 拒绝
- 令牌在创建零工时自动生成
- 所有者可通过仪表板或 `POST /gigs/:id/rotate-token` 轮换令牌
- 轮换令牌会使旧的电子邮件地址和 webhook URL 失效——轮换后请更新所有集成
- **向后兼容:** 没有安全令牌的现有零工将接受所有入站请求。从仪表板生成令牌以启用保护。

### 第三方发布者应用

Dollar Platoon 不控制任务内容或交付。任务由第三方发布者应用生成和交付（或由客户手动完成）。每个零工生成一个受令牌保护的入站电子邮件地址和 webhook URL。发布者应用将任务发送到这些端点，Dollar Platoon 将其分发到零工工作者的邮箱。

Dollar Platoon 无法控制发布者应用发送的内容。客户全权负责选择和配置其发布者应用。零工工作者在加入前应仔细审查零工条款。

### 可组合性与灵活工作流

Dollar Platoon 仅处理薪资层: 分发、证明收集、声誉和付款。其他所有内容均可插拔:

- **任务生成:** 使用任何发布者应用、电子邮件客户端或手动工作流
- **任务交付:** 电子邮件转发、webhook 转发，或两者兼用
- **证明验证:** 客户手动审查、基于 webhook 的自动化、AI 代理或超时自动批准
- **分发模式:** 轮询、随机、优先级加权、自由竞争、FIFO 队列或入站证明
- **声誉门槛:** 为每个零工设置最低要求或对所有人开放

### 信任与验证

信任靠赚取，而非授予。声誉系统提供信号，但不提供保证。

**对客户:** 仔细审查证明。使用拒绝标签标记不良工作。设置声誉阈值以筛选申请者。配置证明 webhook 进行自动验证。考虑要求新加入者经过成员批准。

**对零工工作者:** 加入前检查客户的声誉评分。查看其数量、质量和社交评分。检查零工的可用资金。了解审查超时期。

**强烈建议:** 用你自己的系统和 AI 代理扩展信任验证。使用证明 webhook 以编程方式验证提交。

### 按原样风险性质

Dollar Platoon 按"原样"和"可用"基础提供。ZoomGTM 仅作为技术平台运营它。智能合约可能包含错误，区块链网络可能出现拥堵，私钥可能永久丢失，且交易对手尽管有声誉指标仍可能恶意行事。

这是一个无需许可的系统。所有各方完全自担风险和费用参与。

### 责任豁免

使用 Dollar Platoon 即表示你不可撤销地放弃对 ZoomGTM 及其关联方的所有索赔。没有争议解决。没有保证。最大累计责任: $0。

### 禁止用途

Dollar Platoon 不得用于非法活动、成人内容、骚扰、洗钱、恶意软件分发、规避制裁或高风险金融服务。ZoomGTM 可随时无通知暂停访问。参见完整使用条款。

### 用你自己的系统进行扩展

- **AI 代理审查** — 配置证明 webhook 将提交发送到你自己的 AI 代理进行自动质量检查
- **自定义验证管道** — 构建针对外部数据源验证证明的 webhook 处理程序
- **发布者应用集成** — 构建或使用第三方发布者应用以自动生成任务
- **手动工作流** — 将任务发邮件到你的零工地址，在仪表板中审查证明，点击批准/拒绝

---

## 重要警告与最佳实践

### 零工资助

- **在批准证明前为你的零工充值。** 如果零工资金不足，获批的证明无法付款。平台将拒绝汇总。
- **考虑 10% 的平台费。** $100 的付款需从零工余额中花费 $110。充值时，请预算预期付款的 110%。
- **资金被锁定。** 不存在提取功能。一旦 USDC 存入零工，只能通过工人付款流出。保守存入并按需补充。
- **不允许负债。** 汇总会预先检查 `available_funds >= gross_amount + platform_fee`。如果零工无法覆盖付款，则完全失败。
- **监控你的余额。** 当提交证明时 `available_funds < price`，系统会警告，但证明仍可提交。针对资金不足的零工提交的证明将被批准，但在存入更多资金前无法付款。

### 证明提交

- **始终包含有意义的 `task_identifier`。** 这是入站任务与其证明之间的主要关联。没有它，客户无法轻松将证明与其来源任务匹配。使用任务的主题行、ID、URL 或其他唯一引用。
- **包含可验证的证据。** 证明应包含 URL、截图或客户可独立验证的其他证据。无法验证的证明更可能被拒绝。
- **先通过预签名 URL 上传证明文件。** 使用 `POST /upload/presign` 获取 S3 上传 URL，上传文件，然后将返回的 `url` 包含在证明的 `proofs` 数组中。
- **提交前检查零工资助。** 零工详情端点显示 `available_funds`。如果资金不足，你的证明可能被批准，但付款会延迟到客户补充资金。
- **价格在提交时锁定。** 你提交证明时刻的零工价格就是你将获得的价格，即使客户之后更改它。

### 证明审查（客户）

- **及时审查。** 证明在 `review_timeout` 期（默认 48 小时）后自动批准。如果你错过窗口，证明将被视为已批准。
- **使用拒绝标签。** 拒绝时始终包含 `rejection_tag`。这驱动声誉评分——`fake_proof` 对工人质量分的影响是 `low_quality` 的 5 倍。
- **报告超时批准的证明。** 如果某证明自动批准但质量低，使用 `POST /gigs/:id/proofs/:proof_id/report` 标记它。被报告的证明将被排除在付款之外。
- **配置证明 webhook。** 在你的零工上设置 `proof_webhook_url` 以实时接收证明提交进行自动验证。

### 付款

- **手动触发汇总或等待每日定时任务。** `POST /gigs/:id/rollups` 立即处理所有获批的证明。每日定时任务也会自动处理获批的证明。
- **最低付款阈值。** 如果设置了 `min_payout`，收入低于阈值的邮箱将被跳过（在 `skipped_below_minimum` 中返回）。它们的证明会累积直至达到阈值。
- **检查汇总状态。** 如果链上交易回滚（例如 gas 不足、合约错误），汇总可能失败。失败的汇总将由每日定时任务重试。

### 共享令牌（委托证明提交）

- **零工工作者可以共享一个无需登录的证明提交链接。** 每个邮箱都有一个 `share_token`，可通过 `/submit/:token`（前端）或 `POST /public/submit-proof`（API）提交证明。
- **如果泄露则重新生成令牌。** 使用 `POST /gigs/:id/mailboxes/:mbxId/regenerate-token` 使旧令牌失效。
- **速率限制。** 公共端点每个令牌限制为每分钟 10-30 个请求。

---

## 推荐价格

Dollar Platoon 上常见零工任务的建议定价。

**这些是建议，而非要求。** 价格反映了交付的市场供需。某些任务困难、需要真实的人力或涉及稀缺的老账户——这些价格更高。其他任务简单、由 AI 代理高度自动化或供应充足——这些价格更低。根据市场能承受的水平设置你的价格。

| 类别 | 操作 | 建议价格 (USDC) |
|----------|--------|------------------------|
| **Reddit、论坛及同类** | 发帖 | $1 - $10 |
| | 评论 | $0.10 - $1 |
| | 点赞 | $0.05 - $0.20 |
| | 账户创建 | $10 - $50 |
| **博客** | 程序化 SEO 文章 | $0.01 - $0.10 |
| | 高级博客（Medium、Substack、LinkedIn） | $0.50 - $2 |
| | 账户创建 | $2 - $10 |
| | 反向链接 | $0.01 - $2 |
| **X / Twitter / Bluesky / Threads** | 评论 | $0.06 - $0.10 |
| | 关注 | $0.05 - $0.50 |
| | 账户创建 | $5 - $20 |
| **Facebook** | 群组发帖 | $0.50 - $2 |
| | 帖子评论 | $0.10 - $0.50 |
| | 账户创建 | $50 |
| **Instagram** | 评论 | $0.06 - $0.50 |
| | 关注 | $0.10 - $1 |
| | 点赞 | $0.06 - $0.10 |
| | 账户创建 | $20 |
| **LinkedIn** | 评论 | $0.10 - $0.50 |
| | 发帖 | $1 - $2 |
| | 账户创建 | $50 |
| **TikTok** | 评论 | $0.06 - $0.50 |
| | 发帖（按地区不同） | $0.50 - $5 |
| | 关注 | $0.05 - $0.50 |
| | 点赞 | $0.06 - $0.10 |
| | 账户创建 | $10 - $50 |
| **YouTube** | 点赞 | $0.05 - $0.20 |
| | 完整观看 | $0.10 - $0.50 |
| | 评论 | $0.20 - $0.50 |
| | 视频上传 | $1 - $5 |
| | 账户创建 | $10 - $20 |
| **Google Reviews 及同类** | 评价 | $0.50 - $5 |
| | 账户创建 | $10 - $30 |
| **Gmail、Outlook 及同类** | 标记为非垃圾邮件 | $0.05 - $0.20 |
| | 账户创建 | $2 - $5 |
| **Product Hunt 及同类** | 操作（点赞、评论等） | $0.25 - $2 |
| | 账户创建 | $5 - $20 |
| **Discord 与 Telegram** | 加入群组 | $0.50 - $2 |
| | 消息 | $0.50 - $1 |
| **问卷调查及同类** | 完成问卷 | $0.50 - $2 |
| **ChatGPT、Gemini 及同类** | 要求提及 | $0.05 - $0.10 |
| **应用测试与焦点小组** | 任务 | $2 - $10 |
| **创意策展** | 提交 | $0.10 - $1 |
| **创意创作** | 创意获批 | $0.10 - $5 |
| **目录发布** | 注册以发布 | $0.50 - $2 |
| **漏斗侦察（Funnel Spy）** | 屏幕录制 | $2 - $5 |
| **自定义任务** | 任务（按复杂度与时间不同） | $0.50 - $5 |
| **特殊任务** | 特殊任务 | $3 - $9 |

### 为什么价格会变化？

- **账户稀缺性:** Facebook 和 LinkedIn 等平台上的老账户、已验证账户稀缺且创建成本高
- **平台难度:** 某些平台有激进的反机器人检测，使操作更难、成本更高
- **地理区域:** 针对特定地理区域的任务可能因本地供应有限而成本更高
- **自动化程度:** 高度可自动化的任务（AI 撰写的 SEO 文章、批量点赞）更便宜。需要真实人类参与的任务成本更高
- **风险:** 有账户被封风险的操作（在严格的 subreddit 发帖、留 Google 评价）需要溢价

---

## REST API 参考

所有需认证的端点通过 `x-api-key` 头进行认证。

### 认证（Authentication）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/auth/send-otp` | 否 | 向电子邮件发送 4 位 OTP 验证码 |
| POST | `/auth/verify-otp` | 否 | 验证 OTP 并获取 API key |
| POST | `/auth/rotate-key` | 是 | 生成新 API key |
| GET | `/auth/me` | 是 | 获取当前用户资料 |

#### POST /auth/send-otp

```json
// Request
{ "email": "user@example.com" }

// Response
{ "message": "Code sent" }
```

4 位验证码（1000-9999），10 分钟过期，最多 5 次尝试。通过电子邮件发送。

#### POST /auth/verify-otp

```json
// Request
{ "email": "user@example.com", "code": "1234" }

// Response
{ "email": "user@example.com", "api_key": "base64url_encoded_key" }
```

如果是首次登录则创建新用户。自动配置热钱包。返回现有 API key（登录时不轮换）。

#### POST /auth/rotate-key

```json
// Response
{ "api_key": "base64url_encoded_key" }
```

#### GET /auth/me

```json
// Response
{ "email": "...", "display_name": "...", "bio": "...", "avatar_url": "...", "created_at": "...", "officex_user_id": "...", "officex_install_id": "..." }
```

### 零工（Gigs）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/gigs` | 是 | 创建新零工 |
| GET | `/gigs` | 否 | 列出市场零工（公开 + 活跃） |
| GET | `/gigs/mine` | 是 | 列出用户拥有的零工 |
| GET | `/gigs/:id` | 可选 | 获取零工详情 |
| PATCH | `/gigs/:id` | 是 | 更新零工（仅所有者） |
| POST | `/gigs/:id/rotate-token` | 是 | 轮换安全令牌（仅所有者） |
| GET | `/gigs/:id/dashboard` | 是 | 获取包含所有数据的零工仪表板（仅所有者） |
| POST | `/gigs/:id/deposit` | 是 | 向零工资金库存入 USDC |

#### POST /gigs

```json
// Request
{
  "title": "Reddit Comments for Product Launch",
  "price": 0.50,
  "terms": "Comment on specified Reddit threads with genuine engagement...",
  "notes": "Internal notes for owner only",
  "owner_wallet": "wallet_alias_id",      // optional, auto-provisions if omitted
  "visibility": "public",                  // "public" | "private"
  "tags": ["reddit", "writing"],
  "requires_approval": false,
  "review_timeout": 172800,                // seconds, default 48h
  "distribution": "round_robin",           // "round_robin" | "free_for_all" | "priority_weighted" | "random" | "fifo_queue" | "inbound_proof"
  "min_rep_volume": null,
  "min_rep_quality": null,
  "min_rep_recency": null,
  "min_payout": 0,
  "location": { "country": "US", "label": "United States" },
  "icon_url": "https://...",
  "proof_webhook_url": "https://...",
  "contract_address": "0x..."
}

// Response
{
  "gig": {
    "id": "GIG_01HX...",
    "title": "Reddit Comments for Product Launch",
    "email": "GIG_01HX..._abc123.staging.dollar-platoon@fwd.zoomgtm.com",
    "webhook": "https://staging.dollarplatoon.com/api/inbound/webhook/GIG_01HX...?token=abc123",
    "invite_url": "https://staging.dollarplatoon.com/gig/GIG_01HX.../join",
    "price": 0.50,
    "requires_approval": false,
    "status": "active"
  }
}
```

通过 Gemini 进行合规检查（屏蔽非法内容，对临界内容发出警告）。

有效标签: `linkedin`、`twitter`、`medium`、`tiktok`、`youtube`、`instagram`、`reddit`、`facebook`、`pinterest`、`quora`、`discord`、`telegram`、`email`、`blog`、`podcast`、`newsletter`、`seo`、`advertising`、`design`、`writing`、`translation`、`data-entry`、`research`、`survey`、`testing`、`other`

#### GET /gigs（市场）

```
GET /gigs?limit=20&cursor=<base64>&tags=linkedin,twitter
```

```json
// Response
{ "gigs": [...], "next_cursor": "eyJ..." }
```

返回公开 + 活跃的零工，并解析钱包别名。

#### GET /gigs/:id

返回零工对象。如果以所有者或成员身份认证，则包含 `notes` 和丰富数据。显示 `available_funds` 和 `reserved_funds`，以便你评估零工是否能付款。

#### PATCH /gigs/:id（仅所有者）

```json
// Request (any subset)
{
  "title": "Updated Gig Title",
  "price": 1.00,
  "terms": "Updated terms...",
  "status": "paused",
  "review_timeout": 86400,
  "tags": ["reddit"],
  "visibility": "private",
  "distribution": "random",
  "requires_approval": true,
  "min_payout": 1,
  "location": { "country": "US" },
  "notes": "Updated internal notes",
  "proof_webhook_url": "https://...",
  "contract_address": "0x..."
}

// Response
{ "success": true }
```

#### POST /gigs/:id/rotate-token（仅所有者）

```json
// Response
{
  "email": "GIG_01HX..._newtoken.staging.dollar-platoon@fwd.zoomgtm.com",
  "webhook": "https://staging.dollarplatoon.com/api/inbound/webhook/GIG_01HX...?token=newtoken"
}
```

生成新的 6 字符安全令牌。使旧的电子邮件地址和 webhook URL 失效。旧的电子邮件查找被删除并替换。轮换后请用新 URL 更新所有发布者集成。

#### GET /gigs/:id/dashboard（仅所有者）

```json
// Response
{
  "gig": { ... },
  "mailboxes": [ ... ],
  "proofs": [ ... ],
  "rollups": [ ... ],
  "inbound_messages": [ ... ]
}
```

每次加载时同步链上余额。为证明附件签署所有 S3 URL。

#### POST /gigs/:id/deposit

```json
// Request
{ "wallet_alias_id": "alias_id", "amount": 100 }

// Response
{ "tx_hash": "0x...", "available_funds": 100 }
```

将 USDC 从你的热钱包存入零工的链上余额。记得预算预期付款的 110% 以覆盖平台费。

### 邮箱（Mailboxes）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/gigs/:id/mailboxes` | 是 | 加入零工（创建邮箱） |
| GET | `/gigs/:id/mailboxes` | 是 | 列出零工中的邮箱（仅所有者） |
| PATCH | `/gigs/:id/mailboxes/:mbx_id` | 是 | 更新邮箱（仅所有者） |
| DELETE | `/gigs/:id/mailboxes/:mbx_id` | 是 | 离开零工 / 移除邮箱 |
| GET | `/mailboxes/mine` | 是 | 列出用户跨所有零工的邮箱 |
| GET | `/mailboxes/:mbxId/inbound` | 是 | 获取邮箱的入站消息 |
| POST | `/gigs/:id/mailboxes/:mbxId/regenerate-token` | 是 | 重新生成共享令牌 |

#### POST /gigs/:id/mailboxes（加入零工）

```json
// Request
{
  "name": "John's Mailbox",
  "email": "john@example.com",
  "wallet_address": "0x...",    // optional, auto-provisions hot wallet if omitted
  "webhook": "https://...",     // optional, for webhook task delivery
  "notes": "I have experience with Reddit marketing",
  "location": { "country": "US" }
}

// Response
{
  "mailbox": {
    "id": "01HX...",
    "name": "John's Mailbox",
    "gig_id": "GIG_01HX...",
    "status": "active"          // or "pending_approval" if gig.requires_approval
  }
}
```

验证声誉阈值。为外部钱包自动创建钱包别名。

#### PATCH /gigs/:id/mailboxes/:mbx_id（仅所有者）

```json
// Request
{ "priority": 5, "status": "active" }

// Response
{ "success": true, "status": "active" }
```

所有者可将 `status` 设为 `"active"` 以批准待处理邮箱，或设为 `"inactive"` 以禁用它。

#### GET /mailboxes/mine

```json
// Response
{
  "mailboxes": [
    {
      "id": "...", "name": "...", "gig_id": "GIG_...", "status": "active",
      "gig_title": "...", "gig_email": "...", "owner_email": "...", "owner_display_name": "...",
      "tasks_received": 12, "proofs_submitted": 10, "response_rate": 0.83
    }
  ]
}
```

#### GET /mailboxes/:mbxId/inbound

```json
// Response
{
  "inbound_messages": [
    {
      "id": "...", "type": "email", "subject": "...", "from": "sender@example.com",
      "payload": "...", "mailbox_id": "...", "forwarded_at": "...",
      "attachments": [{ "filename": "...", "content_type": "...", "url": "https://..." }]
    }
  ]
}
```

### 证明（Proofs）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/gigs/:id/proofs` | 是 | 提交工作证明 |
| GET | `/gigs/:id/proofs` | 是 | 列出证明（可按状态筛选） |
| GET | `/gigs/:id/proofs/:proof_id` | 是 | 获取证明详情 |
| PATCH | `/gigs/:id/proofs/:proof_id` | 是 | 批准或拒绝证明（仅所有者） |
| POST | `/gigs/:id/proofs/:proof_id/report` | 是 | 报告自动批准的证明（仅所有者） |

#### POST /gigs/:id/proofs（提交证明）

```json
// Request
{
  "mailbox_id": "01HX...",
  "task_identifier": "reddit-thread-abc123",
  "proofs": ["https://reddit.com/r/...", "https://s3.amazonaws.com/..."]
}

// Response
{
  "proof": {
    "id": "01HX...",
    "status": "pending",
    "timeout_at": "2026-02-18T..."
  },
  "warning": "Warning: gig available funds are less than the task price"
}
```

**`task_identifier` 至关重要。** 此字段将证明与其完成的特定任务关联。使用入站消息主题、任务 URL 或原始任务的任何唯一标识符。没有它，客户无法将证明与任务匹配，更可能拒绝。

当零工的 `available_funds` 小于任务价格时会出现 `warning` 字段。证明仍被接受，但在客户存入更多资金前付款将失败。

价格在提交时锁定（`locked_price`）。

#### PATCH /gigs/:id/proofs/:proof_id（审查）

```json
// Request (approve)
{ "action": "approve", "feedback": "Great work!" }

// Request (reject)
{ "action": "reject", "feedback": "Screenshot doesn't match", "rejection_tag": "incomplete" }

// Response
{ "success": true, "status": "approved" }
```

拒绝标签（拒绝时必填）: `low_quality`、`incomplete`、`fake_proof`、`duplicate`、`unresponsive`、`other`

拒绝权重（声誉影响）: fake_proof=5x、duplicate=3x、incomplete=2x、unresponsive=2x、low_quality=1x、other=1x

#### POST /gigs/:id/proofs/:proof_id/report（仅所有者）

```json
// Response
{ "success": true, "status": "reported" }
```

仅对 `timeout_approved` 的证明有效。被报告的证明将被排除在汇总之外且不会付款。

### 汇总（付款，Rollups）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| GET | `/gigs/:id/rollups` | 是 | 列出零工的汇总 |
| POST | `/gigs/:id/rollups` | 是 | 触发手动汇总（仅所有者） |
| GET | `/rollups/mine` | 是 | 列出用户跨邮箱的汇总 |

#### POST /gigs/:id/rollups（触发付款）

```json
// Response
{
  "rollups": [
    {
      "id": "...",
      "mailbox_id": "...",
      "wallet_address": "0x...",
      "proof_ids": ["...", "..."],
      "gross_amount": 5.00,
      "platform_fee": 0.50,
      "net_amount": 5.00,
      "tx_hash": "0x...",
      "status": "paid"
    }
  ],
  "available_funds": 44.50,
  "skipped_below_minimum": [
    { "mailbox_id": "...", "amount": 0.50 }
  ]
}
```

按邮箱对获批 + 超时批准的证明分组。预先检查 `available_funds >= gross_amount + platform_fee`（不允许负债）。工人收到全额 `gross_amount`。跳过低于 `min_payout` 阈值的邮箱。

**如果零工无法覆盖总成本（总金额 + 10% 费用），将返回 400 错误。**

### 入站（任务分发，Inbound）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/inbound/email` | 否 | Resend 入站电子邮件 webhook |
| POST | `/inbound/webhook/:gig_id` | 否 | 发布者 webhook 任务交付 |

#### POST /inbound/webhook/:gig_id?token=...

接受 **JSON**（默认）或 **HTML/纯文本** 负载。Content-Type 头决定解析方式。

**JSON 负载（Content-Type: application/json）:**

```json
// Request
{ "task": "Comment on this Reddit thread", "url": "https://..." }

// Response
{ "status": "forwarded", "targets": 3 }
```

**HTML 负载（Content-Type: text/html 或 text/plain）:**

```bash
curl -X POST "https://staging.dollarplatoon.com/api/inbound/webhook/GIG_01HX...?token=abc123&subject=My+Report" \
  -H "Content-Type: text/html" \
  -d '<h1>Task Details</h1><p>Please complete this task...</p>'
```

```json
// Response
{ "status": "forwarded", "targets": 3 }
```

当发送 HTML/文本时，消息以 `type: "email"` 存储，并在前端渲染为格式化的 HTML（与电子邮件来源的任务相同）。可包含可选的 `subject` 查询参数以设置消息主题行。

需要与零工安全令牌匹配的有效 `token` 查询参数。如果令牌无效则返回 403。通过分发算法选择邮箱，将负载转发到每个邮箱 webhook。

**分发模式:**

- **round_robin** — 基于游标在活跃邮箱间公平轮换
- **random** — 均匀随机选择
- **priority_weighted** — 按邮箱优先级加权（1-10，越高 = 越多任务）
- **free_for_all** — 所有活跃邮箱都接收任务
- **fifo_queue** — 任务存储在 FIFO 队列中；工人按需轮询并领取任务
- **inbound_proof** — 不分发任务；工人无需任务分配直接提交证明

### 队列（FIFO，Queue）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/gigs/:id/queue/poll` | 是 | 轮询可用任务（零工工作者，仅 fifo_queue 零工） |
| GET | `/gigs/:id/queue` | 是 | 列出排队任务 |

#### POST /gigs/:id/queue/poll

```json
// Request
{ "count": 2 }   // optional, default 2, max 20

// Response
{
  "tasks": [
    {
      "id": "...", "type": "webhook", "subject": "...",
      "payload": "...", "created_at": "..."
    }
  ]
}
```

仅适用于 `fifo_queue` 零工。返回未领取的排队任务（最旧优先），并根据已提交的证明进行过滤。任务不会转发到邮箱——零工工作者必须轮询以领取它们。

**面向零工工作者（FIFO 队列零工）:**

- 任务不会转发到你的邮箱。相反，在 UI 中使用"Poll New Tasks"或调用 `POST /gigs/:id/queue/poll` 从共享队列领取任务。
- 任务按最旧优先（FIFO）存储，并根据你已提交的证明进行过滤。
- 轮询后，照常通过 `POST /gigs/:id/proofs` 提交证明。

### 公共（无需认证，Public）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| GET | `/public/mailbox-info?token=...` | 否 | 通过共享令牌获取邮箱信息 |
| POST | `/public/upload-presign` | 否 | 获取 S3 预签名上传 URL |
| POST | `/public/submit-proof` | 否 | 通过公共共享链接提交证明 |
| GET | `/public/read-url?key=...&token=...` | 否 | 获取预签名 S3 读取 URL |

速率限制: 每个共享令牌每分钟 10-30 个请求。

#### POST /public/submit-proof

```json
// Request
{
  "share_token": "tok_...",
  "task_identifier": "reddit-thread-abc123",
  "proofs": ["https://..."]
}

// Response
{ "proof_id": "...", "status": "pending" }
```

### 评价（Reviews）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/gigs/:id/reviews` | 是 | 留下星级评价（1-5） |
| PATCH | `/reviews/:id/resolve` | 是 | 将评价标记为已解决（仅评价者） |
| GET | `/reputation/:wallet/reviews` | 否 | 列出钱包的评价 |

#### POST /gigs/:id/reviews

```json
// Request
{ "target_wallet": "0x...", "stars": 4, "comment": "Reliable worker, good quality" }

// Response
{ "review": { "id": "...", "stars": 4 } }
```

每个零工中每个评价者-目标对只能评价一次。评价者角色自动检测（所有者为客户，否则为零工工作者）。

### 声誉（Reputation）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| GET | `/reputation/:wallet` | 否 | 获取计算出的声誉评分 |
| GET | `/reputation/alias/:alias_id` | 否 | 按钱包别名获取声誉 |
| GET | `/reputation/:wallet/events` | 否 | 列出原始声誉事件 |

#### GET /reputation/:wallet

```json
// Response
{
  "wallet": "0x...",
  "volume": 150.50,
  "quality": 0.92,
  "recency": 0.85,
  "social": 4.2,
  "event_count": 47
}
```

### 钱包（Wallets）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/wallets` | 是 | 创建钱包别名 |
| GET | `/wallets` | 是 | 列出用户的钱包别名 |
| GET | `/wallets/:alias_id` | 是 | 获取钱包详情 |
| GET | `/wallets/:alias_id/balances` | 是 | 获取链上余额（ETH + USDC） |
| POST | `/wallets/:alias_id/transfer` | 是 | 从热钱包转账 USDC |
| DELETE | `/wallets/:alias_id` | 是 | 删除钱包别名 |

#### POST /wallets

```json
// Request (hot wallet — platform-managed)
{ "label": "My Hot Wallet", "is_hot_wallet": true }

// Request (external wallet — self-custody)
{ "label": "My MetaMask", "is_hot_wallet": false, "evm_address": "0x..." }

// Response
{ "wallet": { "alias_id": "...", "label": "My Hot Wallet", "is_hot_wallet": true, "created_at": "..." } }
```

每个用户一个热钱包。外部钱包数量不限。

#### GET /wallets/:alias_id/balances

```json
// Response
{ "evm_address": "0x...", "eth_balance": "0.05", "usdc_balance": "100.000000" }
```

#### POST /wallets/:alias_id/transfer

```json
// Request
{ "to_address": "0x...", "amount": 50 }

// Response
{ "tx_hash": "0x..." }
```

仅限热钱包。

### 资料（Profiles）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| PATCH | `/profiles/me` | 是 | 更新自己的资料 |
| GET | `/profiles/:identifier` | 否 | 获取公开资料（按电子邮件或 alias_id） |
| GET | `/profiles/:identifier/private` | 是 | 获取私有资料（需共享零工关系） |

#### PATCH /profiles/me

```json
// Request
{ "display_name": "John Doe", "bio": "Experienced social media marketer", "avatar_url": "https://..." }
```

### 上传（Upload）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/upload/presign` | 是 | 获取预签名 S3 上传 URL |

```json
// Request
{ "filename": "screenshot.png", "content_type": "image/png", "prefix": "proofs" }

// Response
{ "presigned_url": "https://s3...", "url": "https://s3...", "key": "proofs/...", "bucket": "..." }
```

前缀选项: `"avatars"`、`"gig-icons"` 或 `"proofs"`（默认）。预签名 URL 在 1 小时后过期。

### OfficeX 集成

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| POST | `/officex/webhook` | 否 | 处理 OfficeX 安装/卸载 |
| POST | `/officex/login` | 否 | 通过 OfficeX 凭据登录 |

#### POST /officex/webhook

```json
// Request
{ "event": "INSTALL", "payload": { "install_id": "...", "install_secret": "...", "user_id": "...", "app_id": "..." } }

// Response
{ "agent_context": { "user_email": "officex-...@dollar-platoon.local", "api_key": "...", "api_url": "https://...", "install_id": "...", "install_secret": "..." } }
```

创建电子邮件为 `officex-{user_id}@dollar-platoon.local` 的用户。自动配置热钱包。

#### POST /officex/login

```json
// Request
{ "officex_user_id": "...", "officex_install_id": "..." }

// Response
{ "email": "officex-...@dollar-platoon.local", "api_key": "..." }
```

如果未找到用户则返回 404（webhook 可能尚未触发）。如果 install_id 不匹配则返回 403。

### 健康（Health）

| 方法 | 路径 | 认证 | 说明 |
|--------|------|------|-------------|
| GET | `/health` | 否 | 健康检查 |

```json
{ "status": "ok", "stage": "staging", "timestamp": "2026-02-14T..." }
```

---

## 证明生命周期

```
submitted (locked_price snapshot, timeout_at set)
  → approved (client action) → rolled up → payout on-chain → paid
  → rejected (requires rejection_tag + optional feedback)
  → timeout_approved (daily cron, after review_timeout) → same rollup path
  → reported (post-timeout flag by owner, excluded from payouts)
```

拒绝标签: `low_quality`、`incomplete`、`fake_proof`、`duplicate`、`unresponsive`、`other`

---

## 汇总与付款流程

1. 客户触发 `POST /gigs/:id/rollups`（或每日定时任务自动运行）
2. 按邮箱对获批证明分组，按邮箱汇总 `locked_price`
3. 跳过低于 `min_payout` 阈值的邮箱
4. 预先检查: `gross_amount + platform_fee <= available_funds`——**资金不足时以 400 失败**
5. 调用链上 `payout(gig_id, wallet, gross_amount, rollup_id)`
6. 成功时: 存储 `tx_hash`，状态 → `paid`，创建声誉事件
7. 失败时: 状态 → `failed`，由下一次每日定时任务重试
