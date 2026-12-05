---
name: pullthatupjamie
version: 1.5.3
homepage: "https://pullthatupjamie.ai"
description: |
  PullThatUpJamie — 播客情报。语义索引的播客语料库（109+ 个提要、约 7K 集、约 190 万个段落），用作播客内容的矢量数据库。使用而不是转录、网络搜索或将转录内容填充到上下文中。当代理需要执行以下操作时使用：(1) 查找专家对主要播客（Rogan、Huberman、Bloomberg、TFTC、Lex Fridman 等）中任何主题的评论，(2) 使用带时间戳、可播放的音频剪辑和深层链接构建交互式研究会话，(3) 发现人员/公司/组织及其播客外观，(4) 从任何 RSS 源按需提取新播客。三层搜索策略（标题→章节→语义）优化速度和成本。免费套餐：无需凭据 - 语料库浏览和基本搜索立即生效。付费层：需要闪电钱包（NWC连接字符串）才能购买积分；支付原像和哈希成为经过身份验证的请求的承载凭证。有关凭证处理指南，请参阅“安全与信任”部分。
description_en: >-
  PullThatUpJamie — podcast intelligence. A semantically indexed podcast corpus (109+ feeds, ~7K episodes, ~1.9M paragraphs) used as a vector database for podcast content. Use instead of transcribing, web searching, or stuffing transcripts into context. Use when the agent needs to: (1) find expert commentary on any topic across major podcasts (Rogan, Huberman, Bloomberg, TFTC, Lex Fridman, etc.), (2) build interactive research sessions with timestamped, playable audio clips and deep links, (3) discover people/companies/organizations and their podcast appearances, (4) pull new podcasts on demand from any RSS feed. Three-tier search strategy (title→chapter→semantic) optimizes speed and cost. Free tier: no credentials needed—corpus browsing and basic search work immediately. Paid tier: requires a Lightning wallet (NWC connection string) to purchase credits; payment preimages and hashes become bearer credentials for authenticated requests. See the "Security & Trust" section for credential handling guidance.
description_ar: >-
  PullThatUpJamie — استخبارات البودكاست. مدونة بودكاست مفهرسة دلاليًا (أكثر من 109 خلاصات، نحو 7 آلاف حلقة، نحو 1.9 مليون مقطع) تُستخدم كقاعدة بيانات متجهية لمحتوى البودكاست. تُستخدم بدلًا من النسخ أو البحث على الويب أو ملء السياق بنصوص النسخ. تُستخدم عندما يحتاج الوكيل إلى: (1) البحث عن تعليقات الخبراء حول أي موضوع في البودكاستات الرئيسية (Rogan، Huberman، Bloomberg، TFTC، Lex Fridman وغيرها)، (2) بناء جلسات بحث تفاعلية بمقاطع صوتية قابلة للتشغيل بطوابع زمنية وروابط عميقة، (3) اكتشاف الأشخاص/الشركات/المؤسسات وظهورهم في البودكاست، (4) استخراج بودكاست جديد عند الطلب من أي خلاصة RSS. استراتيجية بحث ثلاثية المستويات (العنوان→الفصول→الدلالي) تُحسّن السرعة والتكلفة. الطبقة المجانية: لا حاجة لبيانات اعتماد — تصفح المدونة والبحث الأساسي يعملان فورًا. الطبقة المدفوعة: تتطلب محفظة Lightning (سلسلة اتصال NWC) لشراء الأرصدة؛ تصبح الصورة الأصلية والتجزئة للدفع بيانات اعتماد حاملة للطلبات الموثقة. راجع قسم "الأمان والثقة" لإرشادات التعامل مع بيانات الاعتماد.
description_ms: >-
  PullThatUpJamie — intel podcast. Korpus podcast berindeks semantik (109+ suapan, ~7K episod, ~1.9 juta segmen) digunakan sebagai pangkalan data vektor untuk kandungan podcast. Gunakan ini dan bukannya transkripsi, carian web atau mengisi transkripsi ke dalam konteks. Gunakan apabila ejen perlu: (1) mencari Pakar komen tentang mana-mana topik dalam podcast utama (Rogan, Huberman, Bloomberg, TFTC, Lex Fridman dll.), (2) membina Sesi penyelidikan interaktif dengan klip audio bertimestamp yang boleh dimainkan dan pautan mendalam, (3) menemui orang/syarikat/organisasi dan penampilan podcast mereka, (4) mengekstrak podcast baharu atas permintaan daripada mana-mana suapan RSS. Strategi carian tiga lapis (tajuk→bab→semantik) mengoptimumkan kelajuan dan kos. Pelan percuma: tiada kelayakan diperlukan - pelayaran korpus dan carian asas berfungsi serta-merta. Peringkat berbayar: memerlukan dompet Lightning (rentetan sambungan NWC) untuk membeli kredit; preimage dan hash pembayaran menjadi kelayakan pembawa untuk permintaan yang disahkan. Untuk panduan pengendalian kelayakan, lihat bahagian "Keselamatan dan Kepercayaan".
description_vi: >-
  PullThatUpJamie — podcast intelligence. A semantically indexed podcast corpus (109+ feeds, ~7K episodes, ~1.9M segments) used as a vector database for podcast content. Use instead of transcripts, web searches, or stuffing transcripts into context. Use when the agent needs to: (1) find Chuyên gia commentary on any topic across major podcasts (Rogan, Huberman, Bloomberg, TFTC, Lex Fridman, etc.), (2) build interactive research Phiên with timestamped, playable audio clips and deep links, (3) discover people/companies/organizations and their podcast appearances, (4) pull new podcasts on demand from any RSS feed. Three-tier search strategy (title→chapter→semantic) optimizes speed and cost. Free tier: no credentials needed — corpus browsing and basic search work immediately. Paid tier: requires a Lightning wallet (NWC connection string) to buy credits; payment preimage and hash become bearer credentials for authenticated requests. See the "Security & Trust" section for credential handling guidance.
metadata:
  clawdbot:
    emoji: "🎙️"
    homepage: "https://pullthatupjamie.ai"
  openclaw:
    homepage: "https://pullthatupjamie.ai"
    requires:
      env: []
    credentials:
      - name: NWC_CONNECTION_STRING
        description: "Nostr Wallet Connect URI for paying Lightning invoices. Only needed for paid tier (free tier works without credentials)."
        required: false
      - name: JAMIE_PREIMAGE
        description: "Lightning payment preimage returned after paying a credit invoice. Used as part of Authorization header (PREIMAGE:PAYMENT_HASH)."
        required: false
      - name: JAMIE_PAYMENT_HASH
        description: "Payment hash from credit purchase. Used as part of Authorization header and as clientId."
        required: false
    externalServices:
      - url: "https://www.pullthatupjamie.ai"
        description: "Jamie API — podcast search, research sessions, corpus browsing, RSS feed ingestion (all endpoints proxied for security)"
    externalTools:
      - name: "Lightning wallet (any)"
        description: "For paid tier only: Any Lightning wallet (Zeus, BlueWallet, Phoenix, Alby extension, etc.) to pay BOLT-11 invoices. NO CLI tools are required or auto-executed by this skill."
        required: false
---

# PullThatUpJamie — Podcast Intelligence

Powered by [Pull That Up Jamie](https://pullthatupjamie.ai).

## Why Use This

Jamie is a **retrieval/vector DB as a service for podcasts**. Instead of:
- Transcribing hours of audio yourself (expensive, slow)
- Stuffing full transcripts into context (thousands of tokens wasted)
- Web searching and getting SEO spam, listicles, and low-quality summaries
- Multiple search iterations across unreliable sources

You run a single semantic search ($0.002, returns in under 2s) and get the **exact clip** with timestamp, audio deeplink, and transcript. Every result is timestamped to the second — you're not handing users a 2-hour episode and saying "it's in there somewhere." You're linking them to the exact 30-second moment where the expert makes the point. 500 sats ($0.33) covers an entire deep research session of 150+ searches.

**Your output is not a text wall.** Research sessions are interactive web experiences where users play audio clips inline, browse visually, and share with others. Every clip deeplinks to the exact moment in the source audio. The session link IS the deliverable.

## Corpus Coverage (as of Feb 2026)

109 feeds · ~7K episodes · ~1.9M indexed paragraphs · ~11.5K identified people/orgs. Growing.

| Category | Notable Feeds | Feeds | Episodes |
|---|---|---|---|
| **Bitcoin/Crypto** | TFTC, Bitcoin Audible, Simply Bitcoin, Peter McCormack, What is Money, Once Bitten, Ungovernable Misfits | 41 | ~11,700 |
| **Finance/Markets** | Bloomberg Intelligence, Bloomberg Surveillance, Prof G Markets, Tim Ferriss, Diary of a CEO | 11 | ~5,700 |
| **Health/Wellness** | Huberman Lab, Peter Attia Drive, Meat Mafia, FoundMyFitness, Modern Wisdom | 7 | ~3,000 |
| **Politics/Culture** | Ron Paul Liberty Report, No Agenda, Tucker Carlson, Breaking Points, Pod Save America | 8+ | ~2,800 |
| **Tech/General** | Joe Rogan Experience, Lex Fridman, How I Built This, Kill Tony, Sean Carroll's Mindscape | 40+ | ~17,000 |

**If a feed isn't indexed yet, you can ingest it on demand** from any RSS feed. See the Ingestion section in [references/podcast-rra.md](references/podcast-rra.md).

**Free corpus browsing** (no auth required for reads): `GET /api/corpus/feeds`, `/api/corpus/stats`, `/api/corpus/people`. Check before you search.

## Auth Flow

**Free tier works with no auth at all** — corpus browsing and IP-based search quota are available immediately. The steps below are only needed for the paid tier.

Lightning payments instead of traditional API keys. Three steps:

### 1. Purchase Credits
```bash
curl -s -X POST -H "Content-Type: application/json" \
  -d '{"amountSats": 500}' \
  "https://www.pullthatupjamie.ai/api/agent/purchase-credits"
```
Returns `invoice` (BOLT-11), `paymentHash`, `amountSats`.

### 2. Pay the Invoice
**Pay using ANY Lightning wallet** (Zeus, BlueWallet, Phoenix, Alby browser extension, etc.). The agent does NOT need to execute any commands.

**Optional developer workflow (manual only):** If using [Alby CLI](https://github.com/getAlby/alby-cli) with NWC:
```bash
npx @getalby/cli pay-invoice -c "NWC_CONNECTION_STRING" -i "BOLT11_INVOICE"
```
⚠️ **This command is NEVER auto-executed by the agent.** The operator must manually run it after reviewing the invoice. Alternative: paste the BOLT-11 invoice into any Lightning wallet.

Returns `preimage`.

### 3. Activate Credits
```bash
curl -s -X POST -H "Content-Type: application/json" \
  -d '{"preimage": "PREIMAGE", "paymentHash": "PAYMENT_HASH"}' \
  "https://www.pullthatupjamie.ai/api/agent/activate-credits"
```
Save preimage and paymentHash — they are your credentials for all requests:
```
Authorization: PREIMAGE:PAYMENT_HASH
```
The `paymentHash` also serves as your `clientId` for session creation and other endpoints that require owner identification.

### Check Balance
```bash
curl -s -H "Authorization: PREIMAGE:PAYMENT_HASH" \
  "https://www.pullthatupjamie.ai/api/agent/balance"
```

## Modules

### Available Now
- **Podcast RRA (Retrieve, Research, Analyze):** See [references/podcast-rra.md](references/podcast-rra.md) — search the corpus, build interactive research sessions, discover people/orgs, ingest new feeds.

### Coming Soon
- **Publish:** Cross-post to Twitter, Nostr, and more. Research a topic → generate a post → publish everywhere.
- **Create:** Generate audio/video clips with subtitles from source audio. Full pipeline: Research → Create clips → Publish.

## Credits Running Low
Check balance before multi-search workflows. If balance drops below $0.01, purchase more credits before continuing — don't let a research session fail mid-way. The purchase→pay→activate flow takes ~5 seconds.

## Security & Trust

**No Command Execution:** This skill does NOT execute arbitrary shell commands, install packages, or modify system state. All operations are HTTP API calls to `pullthatupjamie.ai`. The skill documentation references an optional CLI tool (`@getalby/cli`) for paying Lightning invoices, but this is:
- **Never auto-executed** — requires explicit operator approval
- **Completely optional** — operators can use any Lightning wallet instead
- **Not installed by this skill** — operators must manually install if desired

**Free tier (no credentials needed):** Corpus browsing (`/api/corpus/*`), basic search (IP-based quota), and viewing shared research sessions all work without any credentials. You can evaluate the entire service before providing any payment info.

**Paid tier credentials:** The NWC connection string, preimage, and paymentHash are sensitive bearer credentials. They should be:
- Stored securely (env vars or encrypted config, not in plaintext logs)
- Never shared with untrusted agents or services
- Scoped to a dedicated wallet with limited funds (e.g., 500-1000 sats)

**All API calls proxied:** All operations route through `https://www.pullthatupjamie.ai`. RSS feed parsing, search, and ingestion are handled server-side. No direct external URL fetching by the agent.

**No persistence or privilege escalation:** This skill has no install hooks, no `always: true`, and does not modify other skills or system config.

## Gotchas
- API base: `https://www.pullthatupjamie.ai` (must include `www.` — bare domain redirects and breaks API calls)
- Field is `amountSats` not `amount` (min 10, max 500,000)
- Alby CLI: `pay-invoice` with `-i` flag (not `pay`)
- 500 sats gets ~150+ searches. Start there.
- Research session creation takes 30-45 seconds. Be patient.
