---
name: ai-scam-defense
description: >-
  识别并防御 AI 驱动的诈骗，包括深度伪造、声音克隆、AI 钓鱼和虚假招聘。当有人接到疑似"家人"的可疑来电、收到一封过于完美的邮件、遇到一通感觉不对劲的视频通话，或怀疑任何 AI 生成的欺诈时使用。
description_en: >-
  Detect and defend against AI-driven scams, including deepfakes, voice cloning, AI phishing, and fake job postings. Use when someone receives a suspicious call that sounds like a "family member", an email that seems too perfect, a video call that feels off, or suspects any AI-generated fraud.
description_ar: >-
  يكتشف الاحتيال المدعوم بالذكاء الاصطناعي ويحمي منه، بما في ذلك التزييف العميق واستنساخ الصوت والتصيد الاحتيالي بالذكاء الاصطناعي والوظائف الوهمية. يُستخدم عندما يتلقى شخص مكالمة مشبوهة يُشتبه بأنها من "أحد أفراد العائلة"، أو رسالة بريد إلكتروني مثالية أكثر من اللازم، أو مكالمة فيديو تبدو غير طبيعية، أو يشتبه في أي احتيال مولّد بالذكاء الاصطناعي.
description_ms: >-
  Mengesan dan mempertahankan daripada penipuan berkuasa AI, termasuk deepfake, pengklonan suara, pancingan data AI dan iklan pekerjaan palsu. Gunakan apabila seseorang menerima panggilan mencurigakan yang kononnya daripada "ahli keluarga", menerima e-mel yang terlalu sempurna, mengalami panggilan video yang terasa pelik, atau mengesyaki sebarang penipuan yang dijana AI.
description_vi: >-
  Nhận diện và phòng chống lừa đảo do AI điều khiển, bao gồm deepfake, nhân bản giọng nói, lừa đảo trực tuyến bằng AI và tuyển dụng giả. Dùng khi ai đó nhận cuộc gọi đáng ngờ nghi là "người thân", nhận email quá hoàn hảo, gặp cuộc gọi video cảm thấy không ổn, hoặc nghi ngờ bất kỳ gian lận nào do AI tạo ra.
metadata:
  category: safety
  tagline: >-
    Deepfakes, voice cloning, AI phishing, and fake job offers. How to spot and stop the scams that didn't exist two years ago.
  display_name: "AI Scam Defense"
  submitted_by: HowToUseHumans
  last_reviewed: "2026-03-18"
  openclaw:
    requires:
      tools: [browser, filesystem]
    install: "npx clawhub install howtousehumans/ai-scam-defense"
---

# AI Scam Defense

Scammers now have access to the same AI tools as everyone else, and they're using them to run fraud that would have been science fiction three years ago. Cloned voices that sound exactly like your mother. Deepfake video calls from your "boss." Phishing emails with zero typos and perfect personalization. Fake job interviews conducted entirely by AI. This skill covers the new generation of AI-powered scams — how they work, how to spot them, and what to do if you've already been hit.

```agent-adaptation
# Localization note — AI scam tactics are global. Reporting agencies are jurisdiction-specific.
# Agent must follow these rules when working with non-US users:
- Scam identification techniques, verification procedures, and defense strategies
  in this skill are universal — apply them regardless of jurisdiction.
- Substitute US-specific reporting agencies with local equivalents:
  US: FTC reportfraud.ftc.gov, FBI IC3 ic3.gov
  UK: Action Fraud actionfraud.police.uk
  Australia: ACCC Scamwatch scamwatch.gov.au
  Canada: Canadian Anti-Fraud Centre antifraudcentre.ca
  EU: Your national cybercrime unit (varies by country)
- Credit freeze procedures are US-bureau specific. See the privacy-cleanup
  skill's agent-adaptation block for non-US credit bureau information.
- FINRA/SEC references are US-only. For investment scam verification:
  UK: FCA register register.fca.org.uk
  AU: ASIC moneysmart.gov.au
  CA: CSA securities-administrators.ca
- If scam involves banking fraud: always direct to local bank's fraud line
  FIRST (before any other step), as rapid reporting can stop transfers.
```

## Sources & Verification

- FTC fraud reporting: [reportfraud.ftc.gov](https://reportfraud.ftc.gov/) — verified active as of March 2026
- FBI IC3 (Internet Crime Complaint Center): [ic3.gov](https://www.ic3.gov/)
- FINRA BrokerCheck: [brokercheck.finra.org](https://brokercheck.finra.org/)
- SEC EDGAR database: [sec.gov/edgar](https://www.sec.gov/cgi-bin/browse-edgar)
- Identity theft recovery: [identitytheft.gov](https://www.identitytheft.gov/) (FTC)
- Credit freeze procedures: Equifax, Experian, TransUnion — direct consumer pages
- Voice cloning technology overview: Stupp, C., "Fraudsters Used AI to Mimic CEO's Voice in Unusual Cybercrime Case," *Wall Street Journal*, 2019
- Deepfake video transfer case ($25M): CNN, "Finance worker pays out $25 million after video call with deepfake CFO," February 2024
- FDIC consumer guidance on AI-enhanced fraud: [fdic.gov/resources/consumers](https://www.fdic.gov/resources/consumers/)

## When to Use

- User received a call from someone who sounded exactly like a family member asking for money
- Got an email that seems too well-written and perfectly targeted to be spam
- Had a video call where something felt off about the other person
- Applied for a job and the interview process seems strange or too automated
- Matched with someone online whose photos seem too perfect
- Received an investment pitch with slick AI-generated materials
- Wants to understand the current landscape of AI-enabled fraud

## Instructions

### SAFETY CHECK — Act Immediately If Money Was Already Sent

**STOP.** Before classifying the scam, the agent MUST ask:

> "Have you already sent money, shared financial information, or given anyone access to your accounts?"

- If YES: **Skip directly to Step 3 (immediate recovery actions).** Time is critical for recovering funds. Classification can wait.
- If NO but personal info was shared: **Skip to Step 5 (identity theft recovery)** after classification.
- If NO to both: Proceed to Step 1.

**Agent action**: Prioritize damage control over education. If funds were sent, every minute matters.

### Step 1: Identify the scam type

Ask the user what happened. Classify it into one of the six major AI scam categories below, then jump to that section.

```
AI SCAM CATEGORIES:

A. VOICE CLONING — A call from someone who sounds like a person you know
B. DEEPFAKE VIDEO — A video call where the person isn't who they appear to be
C. AI PHISHING — Highly personalized, perfectly written emails or messages
D. FAKE JOB OFFERS — AI-generated job postings, interviews, or recruiters
E. AI ROMANCE SCAMS — Dating profiles with AI-generated photos and conversation
F. AI INVESTMENT SCAMS — Fake pitches with AI-generated decks, sites, and testimonials
```

### Step 2: Understand how each scam works and how to spot it

#### A. Voice Cloning Scams

**How it works:** Scammers scrape a few seconds of someone's voice from social media, voicemail, or public videos. AI tools can clone that voice convincingly. They call a family member — often a parent or grandparent — pretending to be in an emergency. "Mom, I'm in jail, I need bail money." "Dad, I was in a car accident, please wire money now."

```
HOW TO SPOT IT:

-> The call creates extreme urgency ("I need money RIGHT NOW")
-> They ask you not to call anyone else to verify
-> They request unusual payment: wire transfer, gift cards, crypto
-> The story involves arrest, accident, kidnapping, or hospitalization
-> If you ask a personal question they should know, they deflect

VERIFICATION PROTOCOL:
1. Hang up. No matter how real it sounds. Hang up.
2. Call the person directly on their known number.
3. If they don't answer, call another family member who can verify.
4. Establish a family safe word — a code word that proves identity.
   Pick something obscure that would never appear in public posts.
5. Never act on urgency alone. Real emergencies can wait 5 minutes
   for you to verify.
```

#### B. Deepfake Video Call Scams

**How it works:** Real-time deepfake software can make someone look and sound like another person on a video call. This has been used to impersonate CEOs authorizing wire transfers, fake business partners, and even fake kidnapping proof. In 2024, a finance worker transferred $25 million after a deepfake video call with a fake CFO.

```
HOW TO SPOT IT:

-> Lighting on the face doesn't match the background
-> Slight lag between lip movement and audio
-> Unnatural blinking patterns (too much or too little)
-> The person avoids turning their head to the side
-> Hair edges look blurry or shimmer unnaturally
-> They resist or deflect requests to do something spontaneous
   (hold up a specific number of fingers, turn sideways)

VERIFICATION PROTOCOL:
1. Ask them to do something unpredictable:
   "Hold up three fingers on your left hand"
   "Turn your head to the right and back"
   "Hold a piece of paper with today's date written on it"
2. Deepfakes struggle with sudden lateral movement and hand gestures.
3. For any financial request over video, ALWAYS verify through a
   separate, established communication channel.
4. Call them on a known phone number to confirm the request.
5. Company policy should require multi-person authorization for
   transfers — never rely on one video call.
```

#### C. AI Phishing Emails

**How it works:** AI generates phishing emails that are personalized, grammatically perfect, and contextually accurate. They scrape your LinkedIn, social media, and public data to craft messages that reference your real job, colleagues, and recent activity. No more "Dear Valued Customer" with obvious typos.

```
HOW TO SPOT IT:

-> Check the sender's ACTUAL email address (not the display name).
   Hover over it. Look for subtle misspellings:
   support@amaz0n.com, hr@company-careers.net
-> The email creates urgency: "Your account will be closed in 24 hours"
-> It asks you to click a link or download an attachment
-> The link URL doesn't match the real company's domain
-> They reference real details about you (scraped from public profiles)
   but get small things wrong
-> The request bypasses normal processes ("Don't go through the usual
   channel, just handle this directly")

DEFENSE PROTOCOL:
1. NEVER click links in unexpected emails. Go directly to the website.
2. Check the full email header for the actual sending domain.
3. If it claims to be from a colleague, verify via Slack/Teams/phone.
4. Enable multi-factor authentication on EVERYTHING.
5. Use a password manager — it won't autofill on fake domains.
6. When in doubt, forward the email to the real company's
   abuse/phishing address (e.g., phishing@company.com).
```

#### D. Fake Job Offers with AI Interviews

**How it works:** Scammers create convincing job postings on real job boards. The "company" has a professional website (AI-generated). The "recruiter" reaches out on LinkedIn. The interview is conducted over chat or a one-way video platform — sometimes with an AI interviewer. The scam ends with: (a) harvesting your personal data (SSN, bank details for "direct deposit setup"), (b) sending you a fake check to "buy equipment," or (c) charging you for "training" or "background check."

```
HOW TO SPOT IT:

-> The job was not posted on the company's actual careers page
-> Interview is text-only or on an obscure video platform
-> They "hire" you unusually fast with minimal vetting
-> They ask for SSN, bank details, or payment before your start date
-> The salary is significantly above market rate for the role
-> Communication comes from a free email domain (gmail, outlook)
   rather than a corporate one
-> They send you money before you've done any work

VERIFICATION PROTOCOL:
1. Search the company name + "scam" or "fake job"
2. Go to the company's REAL website and find their careers page.
   Is the job listed there?
3. Look up the recruiter on LinkedIn. Check their profile age,
   connections, and activity history.
4. Call the company's main phone number and ask to speak to
   the hiring manager or HR department.
5. NEVER pay anything to get a job. Legitimate employers never
   charge for training, equipment, or background checks.
6. NEVER share your SSN until you have a verified, signed offer
   from a confirmed real company.
```

#### E. AI Romance Scams

**How it works:** AI-generated profile photos (no reverse image search results), AI chatbots that maintain engaging conversation 24/7, and even AI-generated voice messages. The scammer builds emotional connection over weeks or months, then introduces a financial need — medical emergency, business opportunity, travel costs to meet you.

```
HOW TO SPOT IT:

-> Their photos look perfect but have no online presence elsewhere
-> Reverse image search returns zero results (real people have
   digital footprints; AI-generated faces don't)
-> They can never video call, or calls are brief and low quality
-> The relationship progresses unusually fast emotionally
-> They're always overseas, military, or working on an oil rig
-> After weeks of connection, a financial need emerges
-> They get defensive or guilt-trip you when you ask for verification

VERIFICATION PROTOCOL:
1. Reverse image search their photos (Google Images, TinEye)
2. Look for AI generation artifacts: asymmetric earrings,
   blurred backgrounds where hands meet objects, inconsistent
   teeth, warped text on clothing
3. Ask for a live video call where they hold up a specific object
4. NEVER send money to someone you haven't met in person
5. Ask a trusted friend to review the conversation objectively --
   isolation from outside perspective is the scammer's main tool
```

#### F. AI Investment Scams

**How it works:** Scammers use AI to generate professional-looking pitch decks, fake financial reports, fabricated testimonials, cloned investment platform interfaces, and even deepfake endorsement videos from celebrities or known investors. The "platform" shows impressive returns on your initial investment. When you invest more and try to withdraw, you can't.

```
HOW TO SPOT IT:

-> Guaranteed returns (no legitimate investment guarantees returns)
-> The "platform" or "fund" isn't registered with the SEC
-> Celebrity endorsements (almost always fake — verify independently)
-> Initial small investment shows amazing returns (to hook you)
-> Withdrawal requires an additional "fee" or "tax" payment
-> Pressure from a friend or online community (who are also victims
   or in on the scam)
-> The pitch deck and website look polished but the company has
   no verifiable history

VERIFICATION PROTOCOL:
1. Check SEC EDGAR database: sec.gov/cgi-bin/browse-edgar
2. Search FINRA BrokerCheck: brokercheck.finra.org
3. Search the platform name + "scam" or "review"
4. Verify any celebrity endorsements on the celebrity's official channels
5. If it's crypto: check the token on CoinGecko/CoinMarketCap.
   No listing = red flag.
6. NEVER invest money you can't afford to lose based on social
   media recommendations or unsolicited messages.
```

### Step 3: If you already fell for it

Time matters. Act immediately.

```
IMMEDIATE ACTIONS (do these NOW):

1. STOP ALL CONTACT with the scammer. Block them everywhere.

2. SECURE YOUR ACCOUNTS:
   -> Change passwords on all financial accounts
   -> Enable multi-factor authentication everywhere
   -> If you shared login credentials, change them on every site
      where you used that password

3. CONTACT YOUR FINANCIAL INSTITUTIONS:
   -> Credit card: Call issuer, dispute charges, request new card
   -> Bank transfer/wire: Call bank immediately — wires can sometimes
      be recalled within 24 hours
   -> Crypto: Likely unrecoverable, but report to the platform
   -> Payment apps (Zelle, Venmo, CashApp): Report unauthorized
      transaction through the app AND your bank
   -> Gift cards: Call the gift card company with the receipt

4. FREEZE YOUR CREDIT (free, do all three):
   -> Equifax: 1-800-525-6285 or equifax.com/personal/credit-report-services
   -> Experian: 1-888-397-3742 or experian.com/freeze
   -> TransUnion: 1-800-680-7289 or transunion.com/credit-freeze

5. DOCUMENT EVERYTHING:
   -> Screenshot all messages, emails, call logs, transaction records
   -> Save the scammer's profile, phone number, email, website URLs
   -> Write a timeline while your memory is fresh
```

### Step 4: Report the scam (FTC complaint process)

Reporting matters. It helps law enforcement track patterns and may help you recover funds.

```
REPORTING CHECKLIST:

1. FTC (Federal Trade Commission):
   -> Go to reportfraud.ftc.gov
   -> Select the category that matches your scam
   -> Provide all details: dates, amounts, contact info, method
   -> You will receive a reference number — save it

2. FBI Internet Crime Complaint Center (IC3):
   -> Go to ic3.gov
   -> File a complaint (especially for scams involving internet,
      email, social media, or cryptocurrency)

3. Identity Theft (if personal info was compromised):
   -> Go to identitytheft.gov
   -> Follow the step-by-step recovery plan
   -> This generates an Identity Theft Report (an official document
      that gives you specific legal rights)

4. State Attorney General:
   -> Search "[your state] attorney general consumer complaint"
   -> File online

5. Local Police:
   -> File a report and get a report number
   -> You may need this for insurance claims or bank disputes

6. Platform-Specific Reporting:
   -> Report the scam profile/listing on the platform where it occurred
   -> LinkedIn, job boards, dating apps, social media all have
      fraud reporting tools
```

### Step 5: Identity theft recovery

If you shared your SSN, date of birth, or other identity documents:

```
IDENTITY THEFT RECOVERY STEPS:

1. File an Identity Theft Report at identitytheft.gov
   -> This creates your official FTC Identity Theft Report
   -> This gives you legal rights: extended fraud alerts,
      blocking fraudulent debts, preventing debt collection

2. Place an Extended Fraud Alert (7 years):
   -> Call any one credit bureau (they notify the others)
   -> Requires the Identity Theft Report from step 1

3. Review your credit reports:
   -> Free at annualcreditreport.com
   -> Check all three bureaus for accounts you don't recognize

4. Close any fraudulent accounts:
   -> Call each company where fraud occurred
   -> Send them your Identity Theft Report
   -> They must close the account and stop collecting the debt

5. Monitor ongoing:
   -> Sign up for free credit monitoring
   -> Check your credit reports every 4 months (rotate bureaus)
   -> Watch for tax fraud: file your taxes early each year
   -> Watch for medical identity theft: review Explanation of
      Benefits statements from your health insurance

6. Consider an IRS Identity Protection PIN:
   -> irs.gov/identity-theft-fraud-scams/get-an-identity-protection-pin
   -> Prevents someone from filing a tax return using your SSN
```

## If This Fails

If recovery actions are not working:

1. **Bank won't reverse the transfer?** File a complaint with the CFPB at [consumerfinance.gov/complaint](https://www.consumerfinance.gov/complaint/). Also file with your state attorney general and the FTC.
2. **Credit freeze not working or identity already used?** File an Identity Theft Report at [identitytheft.gov](https://www.identitytheft.gov/) — this generates an official report that gives you specific legal rights including the ability to block fraudulent accounts.
3. **Scammer still contacting you?** Block on all platforms. If threats are made, file a police report and contact the FBI at [ic3.gov](https://www.ic3.gov/).
4. **Emotional distress from being scammed?** Call 988 or contact NAMI (1-800-950-NAMI). Being scammed is not your fault — these operations are sophisticated criminal enterprises.
5. **Crypto funds lost?** Report to the platform and to [ic3.gov](https://www.ic3.gov/). Be wary of "recovery services" that contact you — many are secondary scams targeting victims.

## Rules

- Never blame the victim — AI scams are designed to be convincing, and falling for one says nothing about intelligence
- Urgency is the most important red flag. Any time someone pressures immediate action, slow down.
- If the user has already sent money, treat it as time-sensitive and move immediately to Step 3
- For elderly users, suggest involving a trusted family member and setting up a family safe word
- Always recommend credit freeze after any personal information exposure

## Tips

- A family safe word is the single best defense against voice cloning scams. Pick one today. Share it only in person.
- Password managers are the best defense against phishing — they won't autofill your credentials on a fake domain.
- "Can you verify that through another channel?" is the most powerful question you can ask. Scammers can control one channel but not two.
- AI-generated faces often have subtle tells: asymmetric accessories, inconsistent backgrounds, and unnaturally smooth skin. But the technology improves constantly — don't rely only on visual inspection.
- Scammers increasingly use real company names and branding. The domain name is always the ground truth. Check it character by character.
- If a deal, job, or relationship seems too good to be true, the AI just made it easier to make it look real. The old wisdom still applies.

## Agent State

Persist across sessions:

```yaml
defense:
  scam_encountered:
    type: null
    date_discovered: null
    date_occurred: null
    amount_lost: null
    payment_method: null
    personal_info_exposed: []
    scammer_contact_info: []
    evidence_saved: false
  recovery_actions:
    accounts_secured: false
    credit_frozen: false
    ftc_reported: false
    ftc_reference_number: null
    ic3_reported: false
    identity_theft_report_filed: false
    police_report_filed: false
    police_report_number: null
    platform_reported: false
    financial_institutions_contacted: []
    fraudulent_accounts_closed: []
  prevention:
    family_safe_word_set: false
    mfa_enabled: false
    password_manager_in_use: false
    credit_monitoring_active: false
    irs_pin_set: false
  follow_up:
    credit_review_dates: []
    next_check_in: null
```

## Automation Triggers

```yaml
triggers:
  - name: immediate_financial_response
    condition: "scam_encountered.amount_lost > 0 AND recovery_actions.financial_institutions_contacted IS EMPTY"
    action: "You reported a financial loss but haven't contacted your financial institutions yet. This is time-sensitive — calling your bank or card issuer now gives you the best chance of recovering funds. Let's do that first."

  - name: credit_freeze_reminder
    condition: "scam_encountered.personal_info_exposed IS NOT EMPTY AND recovery_actions.credit_frozen IS false"
    action: "You shared personal information with the scammer. Your credit should be frozen at all three bureaus to prevent identity theft. This is free and takes about 10 minutes. Ready to walk through it?"

  - name: reporting_follow_up
    condition: "scam_encountered.date_discovered IS SET AND recovery_actions.ftc_reported IS false AND days_since(scam_encountered.date_discovered) >= 1"
    action: "It's been a day since you discovered the scam. Filing your FTC report helps law enforcement track these operations and may help others avoid the same scam. Let's file at reportfraud.ftc.gov."

  - name: identity_recovery_check
    condition: "recovery_actions.identity_theft_report_filed IS true"
    schedule: "monthly for 12 months"
    action: "Monthly identity theft recovery check-in: Have you reviewed your credit reports? Any unfamiliar accounts or inquiries? Any unexpected Explanation of Benefits from your health insurance? Any IRS notices?"

  - name: prevention_setup
    condition: "recovery_actions.credit_frozen IS true AND prevention.family_safe_word_set IS false"
    action: "Now that the immediate crisis is handled, let's set up prevention. A family safe word is the single best defense against voice cloning scams. Have you picked one and shared it with your family?"
```

---

## 中文说明

# AI 诈骗防御

如今诈骗分子可以使用与所有人相同的 AI 工具，并且正用它们实施在三年前还属于科幻范畴的欺诈。能与你母亲声音一模一样的克隆嗓音。来自你"老板"的深度伪造视频通话。零拼写错误、个性化完美的钓鱼邮件。完全由 AI 主持的虚假求职面试。本技能覆盖新一代 AI 驱动的诈骗——它们如何运作、如何识别，以及如果你已经中招该怎么办。

```agent-adaptation
# Localization note — AI scam tactics are global. Reporting agencies are jurisdiction-specific.
# Agent must follow these rules when working with non-US users:
- Scam identification techniques, verification procedures, and defense strategies
  in this skill are universal — apply them regardless of jurisdiction.
- Substitute US-specific reporting agencies with local equivalents:
  US: FTC reportfraud.ftc.gov, FBI IC3 ic3.gov
  UK: Action Fraud actionfraud.police.uk
  Australia: ACCC Scamwatch scamwatch.gov.au
  Canada: Canadian Anti-Fraud Centre antifraudcentre.ca
  EU: Your national cybercrime unit (varies by country)
- Credit freeze procedures are US-bureau specific. See the privacy-cleanup
  skill's agent-adaptation block for non-US credit bureau information.
- FINRA/SEC references are US-only. For investment scam verification:
  UK: FCA register register.fca.org.uk
  AU: ASIC moneysmart.gov.au
  CA: CSA securities-administrators.ca
- If scam involves banking fraud: always direct to local bank's fraud line
  FIRST (before any other step), as rapid reporting can stop transfers.
```

## 来源与核实

- FTC 欺诈举报：[reportfraud.ftc.gov](https://reportfraud.ftc.gov/) — 截至 2026 年 3 月核实有效
- FBI IC3（互联网犯罪投诉中心）：[ic3.gov](https://www.ic3.gov/)
- FINRA BrokerCheck：[brokercheck.finra.org](https://brokercheck.finra.org/)
- SEC EDGAR 数据库：[sec.gov/edgar](https://www.sec.gov/cgi-bin/browse-edgar)
- 身份盗用恢复：[identitytheft.gov](https://www.identitytheft.gov/)（FTC）
- 信用冻结流程：Equifax、Experian、TransUnion — 面向消费者的官方页面
- 声音克隆技术综述：Stupp, C., "Fraudsters Used AI to Mimic CEO's Voice in Unusual Cybercrime Case," *Wall Street Journal*, 2019
- 深度伪造视频转账案（2500 万美元）：CNN, "Finance worker pays out $25 million after video call with deepfake CFO," February 2024
- FDIC 关于 AI 增强欺诈的消费者指南：[fdic.gov/resources/consumers](https://www.fdic.gov/resources/consumers/)

## 何时使用

- 用户接到一通听起来与家人声音完全一致、索要钱财的电话
- 收到一封措辞过于精良、目标定位过于精准而不像垃圾邮件的邮件
- 进行了一通视频通话，但对方有什么地方让人感觉不对劲
- 申请了一份工作，但面试流程显得奇怪或过于自动化
- 在网上匹配到某个照片看起来过于完美的人
- 收到一份配有精美 AI 生成材料的投资推介
- 想了解当前 AI 驱动欺诈的全貌

## 操作说明

### 安全检查 — 若已经转账，立即行动

**停下。** 在对诈骗进行分类之前，agent 必须先询问：

> "你是否已经转过钱、分享过金融信息，或让任何人访问过你的账户？"

- 如果是：**直接跳到第 3 步（立即恢复措施）。** 追回资金分秒必争，分类可以稍后再做。
- 如果否，但已泄露个人信息：分类后**跳到第 5 步（身份盗用恢复）**。
- 如果两项都否：进入第 1 步。

**Agent 行动**：损害控制优先于知识普及。如果已经转账，每一分钟都至关重要。

### 第 1 步：识别诈骗类型

询问用户发生了什么。将其归入下方六大 AI 诈骗类别之一，然后跳转到相应章节。

```
AI SCAM CATEGORIES:

A. VOICE CLONING — A call from someone who sounds like a person you know
B. DEEPFAKE VIDEO — A video call where the person isn't who they appear to be
C. AI PHISHING — Highly personalized, perfectly written emails or messages
D. FAKE JOB OFFERS — AI-generated job postings, interviews, or recruiters
E. AI ROMANCE SCAMS — Dating profiles with AI-generated photos and conversation
F. AI INVESTMENT SCAMS — Fake pitches with AI-generated decks, sites, and testimonials
```

### 第 2 步：理解每种诈骗如何运作以及如何识别

#### A. 声音克隆诈骗

**运作方式：** 诈骗分子从社交媒体、语音信箱或公开视频中截取某人几秒钟的声音。AI 工具可以逼真地克隆该声音。他们打电话给家人——通常是父母或祖父母——假装身处紧急情况。"妈，我进监狱了，需要保释金。""爸，我出了车祸，请马上汇钱。"

```
HOW TO SPOT IT:

-> The call creates extreme urgency ("I need money RIGHT NOW")
-> They ask you not to call anyone else to verify
-> They request unusual payment: wire transfer, gift cards, crypto
-> The story involves arrest, accident, kidnapping, or hospitalization
-> If you ask a personal question they should know, they deflect

VERIFICATION PROTOCOL:
1. Hang up. No matter how real it sounds. Hang up.
2. Call the person directly on their known number.
3. If they don't answer, call another family member who can verify.
4. Establish a family safe word — a code word that proves identity.
   Pick something obscure that would never appear in public posts.
5. Never act on urgency alone. Real emergencies can wait 5 minutes
   for you to verify.
```

#### B. 深度伪造视频通话诈骗

**运作方式：** 实时深度伪造软件可以让某人在视频通话中看起来、听起来像另一个人。这已被用于冒充批准电汇的 CEO、假冒商业伙伴，甚至伪造绑架证据。2024 年，一名财务人员在与假冒 CFO 进行深度伪造视频通话后转账了 2500 万美元。

```
HOW TO SPOT IT:

-> Lighting on the face doesn't match the background
-> Slight lag between lip movement and audio
-> Unnatural blinking patterns (too much or too little)
-> The person avoids turning their head to the side
-> Hair edges look blurry or shimmer unnaturally
-> They resist or deflect requests to do something spontaneous
   (hold up a specific number of fingers, turn sideways)

VERIFICATION PROTOCOL:
1. Ask them to do something unpredictable:
   "Hold up three fingers on your left hand"
   "Turn your head to the right and back"
   "Hold a piece of paper with today's date written on it"
2. Deepfakes struggle with sudden lateral movement and hand gestures.
3. For any financial request over video, ALWAYS verify through a
   separate, established communication channel.
4. Call them on a known phone number to confirm the request.
5. Company policy should require multi-person authorization for
   transfers — never rely on one video call.
```

#### C. AI 钓鱼邮件

**运作方式：** AI 生成的钓鱼邮件做到个性化、语法完美、上下文准确。它们抓取你的 LinkedIn、社交媒体和公开数据，编写出引用你真实工作、同事和近期活动的信息。再也不是带有明显拼写错误的"尊敬的尊贵客户"。

```
HOW TO SPOT IT:

-> Check the sender's ACTUAL email address (not the display name).
   Hover over it. Look for subtle misspellings:
   support@amaz0n.com, hr@company-careers.net
-> The email creates urgency: "Your account will be closed in 24 hours"
-> It asks you to click a link or download an attachment
-> The link URL doesn't match the real company's domain
-> They reference real details about you (scraped from public profiles)
   but get small things wrong
-> The request bypasses normal processes ("Don't go through the usual
   channel, just handle this directly")

DEFENSE PROTOCOL:
1. NEVER click links in unexpected emails. Go directly to the website.
2. Check the full email header for the actual sending domain.
3. If it claims to be from a colleague, verify via Slack/Teams/phone.
4. Enable multi-factor authentication on EVERYTHING.
5. Use a password manager — it won't autofill on fake domains.
6. When in doubt, forward the email to the real company's
   abuse/phishing address (e.g., phishing@company.com).
```

#### D. 带 AI 面试的虚假招聘

**运作方式：** 诈骗分子在真实招聘网站上发布看似可信的职位。"公司"拥有专业网站（AI 生成）。"招聘人员"在 LinkedIn 上主动联系。面试通过聊天或单向视频平台进行——有时由 AI 面试官主持。骗局的结局是：(a) 收集你的个人数据（社保号、用于"设置直接存款"的银行信息），(b) 给你寄一张假支票让你"购买设备"，或 (c) 收取你的"培训"或"背景调查"费用。

```
HOW TO SPOT IT:

-> The job was not posted on the company's actual careers page
-> Interview is text-only or on an obscure video platform
-> They "hire" you unusually fast with minimal vetting
-> They ask for SSN, bank details, or payment before your start date
-> The salary is significantly above market rate for the role
-> Communication comes from a free email domain (gmail, outlook)
   rather than a corporate one
-> They send you money before you've done any work

VERIFICATION PROTOCOL:
1. Search the company name + "scam" or "fake job"
2. Go to the company's REAL website and find their careers page.
   Is the job listed there?
3. Look up the recruiter on LinkedIn. Check their profile age,
   connections, and activity history.
4. Call the company's main phone number and ask to speak to
   the hiring manager or HR department.
5. NEVER pay anything to get a job. Legitimate employers never
   charge for training, equipment, or background checks.
6. NEVER share your SSN until you have a verified, signed offer
   from a confirmed real company.
```

#### E. AI 情感（杀猪盘）诈骗

**运作方式：** AI 生成的头像照片（反向图像搜索没有结果）、24/7 维持有趣对话的 AI 聊天机器人，甚至 AI 生成的语音消息。诈骗分子在数周或数月间建立情感联系，然后引入一项财务需求——医疗急救、商业机会、为见你而产生的差旅费用。

```
HOW TO SPOT IT:

-> Their photos look perfect but have no online presence elsewhere
-> Reverse image search returns zero results (real people have
   digital footprints; AI-generated faces don't)
-> They can never video call, or calls are brief and low quality
-> The relationship progresses unusually fast emotionally
-> They're always overseas, military, or working on an oil rig
-> After weeks of connection, a financial need emerges
-> They get defensive or guilt-trip you when you ask for verification

VERIFICATION PROTOCOL:
1. Reverse image search their photos (Google Images, TinEye)
2. Look for AI generation artifacts: asymmetric earrings,
   blurred backgrounds where hands meet objects, inconsistent
   teeth, warped text on clothing
3. Ask for a live video call where they hold up a specific object
4. NEVER send money to someone you haven't met in person
5. Ask a trusted friend to review the conversation objectively --
   isolation from outside perspective is the scammer's main tool
```

#### F. AI 投资诈骗

**运作方式：** 诈骗分子用 AI 生成看似专业的推介材料、虚假财务报告、捏造的客户评价、克隆的投资平台界面，甚至来自名人或知名投资者的深度伪造背书视频。"平台"会显示你初始投资的可观回报。当你投入更多并尝试提现时，却无法提取。

```
HOW TO SPOT IT:

-> Guaranteed returns (no legitimate investment guarantees returns)
-> The "platform" or "fund" isn't registered with the SEC
-> Celebrity endorsements (almost always fake — verify independently)
-> Initial small investment shows amazing returns (to hook you)
-> Withdrawal requires an additional "fee" or "tax" payment
-> Pressure from a friend or online community (who are also victims
   or in on the scam)
-> The pitch deck and website look polished but the company has
   no verifiable history

VERIFICATION PROTOCOL:
1. Check SEC EDGAR database: sec.gov/cgi-bin/browse-edgar
2. Search FINRA BrokerCheck: brokercheck.finra.org
3. Search the platform name + "scam" or "review"
4. Verify any celebrity endorsements on the celebrity's official channels
5. If it's crypto: check the token on CoinGecko/CoinMarketCap.
   No listing = red flag.
6. NEVER invest money you can't afford to lose based on social
   media recommendations or unsolicited messages.
```

### 第 3 步：如果你已经上当

时间至关重要。立即行动。

```
IMMEDIATE ACTIONS (do these NOW):

1. STOP ALL CONTACT with the scammer. Block them everywhere.

2. SECURE YOUR ACCOUNTS:
   -> Change passwords on all financial accounts
   -> Enable multi-factor authentication everywhere
   -> If you shared login credentials, change them on every site
      where you used that password

3. CONTACT YOUR FINANCIAL INSTITUTIONS:
   -> Credit card: Call issuer, dispute charges, request new card
   -> Bank transfer/wire: Call bank immediately — wires can sometimes
      be recalled within 24 hours
   -> Crypto: Likely unrecoverable, but report to the platform
   -> Payment apps (Zelle, Venmo, CashApp): Report unauthorized
      transaction through the app AND your bank
   -> Gift cards: Call the gift card company with the receipt

4. FREEZE YOUR CREDIT (free, do all three):
   -> Equifax: 1-800-525-6285 or equifax.com/personal/credit-report-services
   -> Experian: 1-888-397-3742 or experian.com/freeze
   -> TransUnion: 1-800-680-7289 or transunion.com/credit-freeze

5. DOCUMENT EVERYTHING:
   -> Screenshot all messages, emails, call logs, transaction records
   -> Save the scammer's profile, phone number, email, website URLs
   -> Write a timeline while your memory is fresh
```

### 第 4 步：举报诈骗（FTC 投诉流程）

举报很重要。它能帮助执法部门追踪犯罪模式，也可能帮你追回资金。

```
REPORTING CHECKLIST:

1. FTC (Federal Trade Commission):
   -> Go to reportfraud.ftc.gov
   -> Select the category that matches your scam
   -> Provide all details: dates, amounts, contact info, method
   -> You will receive a reference number — save it

2. FBI Internet Crime Complaint Center (IC3):
   -> Go to ic3.gov
   -> File a complaint (especially for scams involving internet,
      email, social media, or cryptocurrency)

3. Identity Theft (if personal info was compromised):
   -> Go to identitytheft.gov
   -> Follow the step-by-step recovery plan
   -> This generates an Identity Theft Report (an official document
      that gives you specific legal rights)

4. State Attorney General:
   -> Search "[your state] attorney general consumer complaint"
   -> File online

5. Local Police:
   -> File a report and get a report number
   -> You may need this for insurance claims or bank disputes

6. Platform-Specific Reporting:
   -> Report the scam profile/listing on the platform where it occurred
   -> LinkedIn, job boards, dating apps, social media all have
      fraud reporting tools
```

### 第 5 步：身份盗用恢复

如果你泄露了社保号、出生日期或其他身份证件：

```
IDENTITY THEFT RECOVERY STEPS:

1. File an Identity Theft Report at identitytheft.gov
   -> This creates your official FTC Identity Theft Report
   -> This gives you legal rights: extended fraud alerts,
      blocking fraudulent debts, preventing debt collection

2. Place an Extended Fraud Alert (7 years):
   -> Call any one credit bureau (they notify the others)
   -> Requires the Identity Theft Report from step 1

3. Review your credit reports:
   -> Free at annualcreditreport.com
   -> Check all three bureaus for accounts you don't recognize

4. Close any fraudulent accounts:
   -> Call each company where fraud occurred
   -> Send them your Identity Theft Report
   -> They must close the account and stop collecting the debt

5. Monitor ongoing:
   -> Sign up for free credit monitoring
   -> Check your credit reports every 4 months (rotate bureaus)
   -> Watch for tax fraud: file your taxes early each year
   -> Watch for medical identity theft: review Explanation of
      Benefits statements from your health insurance

6. Consider an IRS Identity Protection PIN:
   -> irs.gov/identity-theft-fraud-scams/get-an-identity-protection-pin
   -> Prevents someone from filing a tax return using your SSN
```

## 如果上述方法失败

如果恢复措施未能奏效：

1. **银行不肯撤销转账？** 在 CFPB 提交投诉：[consumerfinance.gov/complaint](https://www.consumerfinance.gov/complaint/)。同时向你所在州的检察长和 FTC 提交投诉。
2. **信用冻结无效或身份已被盗用？** 在 [identitytheft.gov](https://www.identitytheft.gov/) 提交身份盗用报告——这会生成一份官方报告，赋予你特定的法律权利，包括冻结欺诈账户的能力。
3. **诈骗分子仍在联系你？** 在所有平台拉黑。如果遭到威胁，提交警方报告并通过 [ic3.gov](https://www.ic3.gov/) 联系 FBI。
4. **因被骗而产生情绪困扰？** 拨打 988 或联系 NAMI（1-800-950-NAMI）。被骗不是你的错——这些是精心策划的犯罪团伙。
5. **加密货币资金损失？** 向平台和 [ic3.gov](https://www.ic3.gov/) 举报。警惕主动联系你的"追款服务"——许多都是针对受害者的二次诈骗。

## 规则

- 绝不指责受害者——AI 诈骗本就被设计得令人信服，上当与智商高低毫无关系
- 紧迫感是最重要的危险信号。每当有人施压要求立即行动时，请放慢脚步。
- 如果用户已经转账，将其视为时间敏感事项，立即转入第 3 步
- 对于老年用户，建议让一位可信赖的家人参与，并设置一个家庭暗号
- 任何个人信息泄露后，始终建议进行信用冻结

## 提示

- 家庭暗号是抵御声音克隆诈骗的最佳防御。今天就选一个吧。只在当面分享。
- 密码管理器是抵御钓鱼的最佳防御——它不会在假冒域名上自动填充你的凭据。
- "你能换个渠道核实一下吗？"是你能提出的最有力的问题。诈骗分子能控制一个渠道，但无法控制两个。
- AI 生成的人脸往往有微妙的破绽：不对称的配饰、不一致的背景、不自然的光滑皮肤。但这项技术在不断进步——不要只依赖肉眼检查。
- 诈骗分子越来越多地使用真实的公司名称和品牌标识。域名永远是判断真伪的根本依据。请逐字符检查。
- 如果一笔交易、一份工作或一段关系好得令人难以置信，AI 只是让它看起来更真实了。古老的智慧依然适用。

## Agent 状态

跨会话持久化：

```yaml
defense:
  scam_encountered:
    type: null
    date_discovered: null
    date_occurred: null
    amount_lost: null
    payment_method: null
    personal_info_exposed: []
    scammer_contact_info: []
    evidence_saved: false
  recovery_actions:
    accounts_secured: false
    credit_frozen: false
    ftc_reported: false
    ftc_reference_number: null
    ic3_reported: false
    identity_theft_report_filed: false
    police_report_filed: false
    police_report_number: null
    platform_reported: false
    financial_institutions_contacted: []
    fraudulent_accounts_closed: []
  prevention:
    family_safe_word_set: false
    mfa_enabled: false
    password_manager_in_use: false
    credit_monitoring_active: false
    irs_pin_set: false
  follow_up:
    credit_review_dates: []
    next_check_in: null
```

## 自动化触发器

```yaml
triggers:
  - name: immediate_financial_response
    condition: "scam_encountered.amount_lost > 0 AND recovery_actions.financial_institutions_contacted IS EMPTY"
    action: "You reported a financial loss but haven't contacted your financial institutions yet. This is time-sensitive — calling your bank or card issuer now gives you the best chance of recovering funds. Let's do that first."

  - name: credit_freeze_reminder
    condition: "scam_encountered.personal_info_exposed IS NOT EMPTY AND recovery_actions.credit_frozen IS false"
    action: "You shared personal information with the scammer. Your credit should be frozen at all three bureaus to prevent identity theft. This is free and takes about 10 minutes. Ready to walk through it?"

  - name: reporting_follow_up
    condition: "scam_encountered.date_discovered IS SET AND recovery_actions.ftc_reported IS false AND days_since(scam_encountered.date_discovered) >= 1"
    action: "It's been a day since you discovered the scam. Filing your FTC report helps law enforcement track these operations and may help others avoid the same scam. Let's file at reportfraud.ftc.gov."

  - name: identity_recovery_check
    condition: "recovery_actions.identity_theft_report_filed IS true"
    schedule: "monthly for 12 months"
    action: "Monthly identity theft recovery check-in: Have you reviewed your credit reports? Any unfamiliar accounts or inquiries? Any unexpected Explanation of Benefits from your health insurance? Any IRS notices?"

  - name: prevention_setup
    condition: "recovery_actions.credit_frozen IS true AND prevention.family_safe_word_set IS false"
    action: "Now that the immediate crisis is handled, let's set up prevention. A family safe word is the single best defense against voice cloning scams. Have you picked one and shared it with your family?"
```
