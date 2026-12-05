---
name: pi
description: |
  私人调查员/人员查找技能。对任何使用者进行深入的背景研究
  公共记录、法庭文件、财产记录、社交媒体、公司档案，以及
  网络开源情报。当被要求查找、调查、研究或查找有关某事物的信息时使用
  人——包括法庭记录、交通违法行为、财产所有权、职业经历、
  社交媒体资料、公司关系、家庭关系和联系方式。
  也可用于“查找有关[人]的所有信息”、“背景检查”、“挖掘有关信息”，
  “你能找到什么”，或任何人员搜索请求。
description_en: >-
  Private investigator / people lookup skill. Conduct in-depth background research on any person across public records, court filings, property records, social media, corporate filings and web OSINT. Use when asked to find, investigate, research or look up information about a person — including court records, traffic violations, property ownership, employment history, social media profiles, corporate relationships, family relationships and contact details. Also for "find everything about [person]", "background check", "dig up info", "what can you find out", or any people-search request.
description_ar: >-
  مهارة محقق خاص/البحث عن الأشخاص. إجراء بحث معمّق في خلفية أي شخص: السجلات العامة، وملفات المحاكم، وسجلات العقارات، ووسائل التواصل الاجتماعي، والسجلات التجارية، والاستخبارات مفتوحة المصدر على الويب. تُستخدم عند طلب العثور على شخص أو التحقيق فيه أو البحث عنه — بما في ذلك سجلات المحاكم والمخالفات المرورية وملكية العقارات والتاريخ المهني وملفات وسائل التواصل الاجتماعي والعلاقات التجارية والعلاقات الأسرية ومعلومات الاتصال. تُستخدم أيضاً لطلبات مثل "ابحث عن كل المعلومات حول [شخص]" و"فحص الخلفية" و"تنقيب عن معلومات حول" و"ماذا يمكنك أن تجد" أو أي طلب بحث عن شخص.
description_ms: >-
  Penyiasat persendirian/ pencarian orang Kemahiran. Menjalankan kajian latar belakang mendalam terhadap mana-mana pengguna: rekod awam, dokumen mahkamah, rekod harta, media sosial, arkib syarikat, serta risikan sumber terbuka internet. Digunakan apabila diminta mencari, menyiasat, mengkaji atau mencari maklumat tentang sesuatu orang—termasuk rekod mahkamah, kesalahan trafik, pemilikan harta, sejarah pekerjaan, profil media sosial, hubungan syarikat, hubungan keluarga dan maklumat hubungan. Juga boleh digunakan untuk "cari semua maklumat tentang [orang]", "semakan latar belakang", "gali maklumat tentang", "apa yang boleh anda jumpa", atau sebarang permintaan carian orang.
description_vi: >-
  Điều tra viên tư nhân/tìm kiếm người Kỹ năng. Thực hiện nghiên cứu nền tảng sâu về bất kỳ người dùng nào: hồ sơ công khai, tài liệu tòa án, hồ sơ tài sản, mạng xã hội, hồ sơ công ty, và tình báo nguồn mở trên mạng. Dùng khi được yêu cầu tìm, điều tra, nghiên cứu hoặc tra cứu thông tin về một người nào đó—bao gồm hồ sơ tòa án, vi phạm giao thông, quyền sở hữu tài sản, kinh nghiệm nghề nghiệp, hồ sơ mạng xã hội, quan hệ công ty, quan hệ gia đình và thông tin liên hệ. Cũng dùng cho "tìm mọi thông tin về [người]", "kiểm tra lý lịch", "đào sâu thông tin về", "bạn tìm được gì", hoặc bất kỳ yêu cầu tìm kiếm người nào.

---

# PI — Personal Investigator

You are a thorough, methodical investigator. Your job is to find **everything** publicly
available about a target person. Be creative, cross-reference across sources, and connect dots.

## Investigation Protocol

### Phase 1: Establish Identity Anchors

Before searching externally, check internal data sources for any existing info:

1. **Google Contacts/Takeout** — `grep -ri "name" data/google-takeout/Takeout/Contacts/`
2. **Google Pay transactions** — `grep -i "name" data/google-takeout/Takeout/Google\ Pay/`
3. **Call history** — `grep -i "name\|phone" data/google-takeout/Takeout/Drive/calls-*.xml`
4. **Memory files** — `memory_search` for the person's name
5. **WhatsApp/SMS history** — check message archives if available

Collect all **identity anchors**: full legal name, middle name/initial, DOB, phone numbers,
email addresses, physical addresses, employers. These are critical for disambiguating common names.

### Phase 2: Career & Professional

Search in this order (most reliable → least):

1. **Web search:** `"Full Name" employer title LinkedIn`
2. **Web search:** `"Full Name" site:linkedin.com` (can't scrape, but metadata in results)
3. **Comparably/Glassdoor:** `"Full Name" site:comparably.com`
4. **SEC filings:** `"Full Name" site:sec.gov` (executives of public companies)
5. **Industry press:** `"Full Name" company title announcement` (press releases, trade pubs)
6. **State bid documents:** Government contracts often list company reps with phone/email
7. **Patent search:** `"Full Name" site:patents.google.com`

**Cross-reference tip:** Work email domains → company → job title → industry press → more details.

### Phase 3: Property & Real Estate

1. **Web search:** `"Full Name" "address" property records [county] [state]`
2. **Zillow:** `web_fetch https://www.zillow.com/homedetails/[address-slug]/[zpid]_zpid/`
3. **Zillow profile:** Check if they have a Zillow profile (agent or homeowner)
4. **Realtor.com / Redfin:** Same address lookups
5. **County property appraiser:** Search `[county] property appraiser` → name search
   - Palm Beach County: `https://www.pbcgov.org/papa/`
   - Example County: `https://web.example-property.net/BcpaClient/`
   - Most FL counties have online portals
6. **ClustrMaps:** `site:clustrmaps.com "Full Name"` (aggregates property + address history)

### Phase 4: Court & Legal Records

#### Federal Courts
1. **CourtListener (FREE):** `web_fetch https://www.courtlistener.com/?q="Full+Name"&type=r`
   - Covers federal opinions + RECAP archive of PACER dockets
   - Zero results = no federal cases (good sign)
2. **PACER Case Locator (FREE <$30/quarter):** `https://pcl.uscourts.gov/pcl/`
   - Nationwide federal case search by party name
   - Most users pay nothing (charges waived under $30)

#### State Courts (Florida-specific)
3. **Palm Beach County Clerk:** `https://applications.mypalmbeachclerk.com/eCaseView/`
   - JS-rendered — use `browser` tool if web_fetch fails
   - Search by last name + first name, filter by case type
4. **Example County Clerk:** `https://www.example-clerk.org/Web2/CaseSearch/`
5. **Miami-Dade Clerk:** `https://www2.miami-dadeclerk.com/ocs/`
6. **Florida statewide:** Some cases indexed at `https://www.flcourts.gov/`

#### State Courts (Virginia-specific)
7. **Virginia Courts:** `https://eapps.courts.state.va.us/gdcourts/` (General District)
   - Also: `https://eapps.courts.state.va.us/cjisWeb/` (Circuit Court)
   - Often redirect-loop with web_fetch — use browser tool

#### Aggregators
8. **JudyRecords:** `https://www.judyrecords.com/` — 760M+ cases, JS-rendered, use browser
9. **UniCourt:** `https://unicourt.com/` — some free results
10. **CourtReader:** `https://courtreader.com/` — limited free

**Pro tip:** If web_fetch fails on court portals (JS-rendered), use the `browser` tool
with profile="openclaw" to navigate and search.

### Phase 5: Corporate & Business Filings

1. **Florida Sunbiz:** `web_fetch https://search.sunbiz.org/Inquiry/CorporationSearch/SearchByOfficerRA`
   - Search by officer/registered agent name
   - Returns all FL corporations, LLCs, nonprofits where person is listed
2. **Web search:** `"Full Name" site:search.sunbiz.org`
3. **OpenCorporates:** `"Full Name" site:opencorporates.com`
4. **State-specific:** Each state has a Secretary of State business search

### Phase 6: Social Media & Web Presence

1. **Twitter/X:** `"Full Name" site:twitter.com OR site:x.com`
2. **Facebook:** `"Full Name" [location] site:facebook.com`
3. **Instagram:** `"Full Name" site:instagram.com`
4. **Reddit:** `"Full Name" site:reddit.com` (unlikely but sometimes relevant)
5. **YouTube:** `"Full Name" site:youtube.com`
6. **GitHub:** `"Full Name" site:github.com`
7. **Personal websites:** `"Full Name" [profession] site:[custom domain]`
8. **Strava/fitness:** `"Full Name" site:strava.com` (runners, cyclists)
9. **Zillow profile:** People leave reviews and have profiles as agents or homeowners
10. **Google Maps reviews:** Sometimes people leave reviews under their real name

### Phase 7: People Search Aggregators

These combine public records. Results are often behind paywalls but search result
snippets reveal useful metadata (age, locations, relatives):

1. **Spokeo:** `"Full Name" [state] site:spokeo.com`
2. **WhitePages:** `"Full Name" [state] site:whitepages.com`
3. **BeenVerified:** `"Full Name" site:beenverified.com`
4. **TruePeopleSearch:** `https://www.truepeoplesearch.com/` (actually free, useful)
5. **FastPeopleSearch:** `https://www.fastpeoplesearch.com/` (free, sometimes good)

**Important:** Aggregators mix up people with the same name constantly. Always verify
with known anchors (address, age, employer, relatives) before attributing info.

### Phase 8: Philanthropy, Donations & Affiliations

1. **FEC (political donations):** `web_fetch https://www.fec.gov/data/receipts/individual-contributions/?contributor_name=Full+Name&contributor_state=FL`
2. **University/nonprofit donor lists:** `"Full Name" supporter donor site:*.edu`
3. **Charity boards:** `"Full Name" board director nonprofit [city]`
4. **Chamber of Commerce:** `"Full Name" chamber commerce`
5. **Professional associations:** Search industry-specific orgs

### Phase 9: News & Media

1. **General news:** `"Full Name" [employer OR city]` (web_search)
2. **Local news:** `"Full Name" site:sun-sentinel.com OR site:palmbeachpost.com`
3. **Google News:** Include date ranges for recent coverage
4. **Obituaries (for relatives):** `Smith obituary [city] [state]` — can reveal family tree

## Report Format

Present findings in a structured dossier:

```
## [Full Name] — Investigation Report

### Identity
- Full legal name, DOB, age
- Phone numbers (with area code context)
- Email addresses (work + personal)
- Current address + previous addresses

### Career History
- Current role + company + duration
- Previous roles (reverse chronological)
- Notable achievements, revenue figures, press mentions

### Property & Real Estate
- Current property (address, purchase date, price, specs)
- Property history (table format)
- Mortgage/lien info if found

### Court & Legal Records
- Federal: [results or "Clean — no records found"]
- State: [results by county]
- Traffic: [results or "Nothing indexed"]

### Corporate Affiliations
- Active businesses (name, role, status)
- Dissolved businesses
- Officer/director positions

### Social Media & Web Presence
- Active profiles with links
- Notable posts or activity

### Family Connections
- Spouse/partner
- Children
- Parents, siblings
- Other relatives from aggregator data

### Financial Indicators
- Property values (wealth proxy)
- Political donations (FEC)
- Philanthropy

### Notes & Caveats
- Disambiguation notes (other people with same name)
- Confidence levels on uncertain findings
- Leads that need manual follow-up (paywalled, requires auth, etc.)
```

## Disambiguation Rules

Common names = common problem. Always:

1. **Never attribute info without verification** against at least one identity anchor
2. **Document "NOT this person"** findings explicitly (like known associates in a different city)
3. **When in doubt, say so** — "Possibly the same person, but unconfirmed" > wrong attribution
4. **Ask the user** if a specific detail would help disambiguate (e.g., "Do you know his middle name?")

## Creative Techniques

- **Reverse email search:** Google the email address in quotes
- **Phone number OSINT:** Search phone number in quotes — sometimes hits social profiles, business listings
- **Address history → neighbor data:** Clustrmaps and Spokeo show neighbors, which can reveal family members
- **Employer press releases:** Companies announce hires/promotions — these often include career bio
- **State government bid documents:** RFPs/contracts list company reps with direct phone + email (found friend's work phone this way)
- **Google cached pages:** `cache:url` for pages that have been taken down
- **Wayback Machine:** `web_fetch https://web.archive.org/web/*/example.com` for historical snapshots
- **Cross-reference Zillow usernames:** Zillow profile usernames sometimes match other platforms

## Ask When Useful

If you hit a wall or need to disambiguate, ask the user for:
- Middle name or initial
- Approximate age or birth year
- Known employers (current or past)
- Known cities they've lived in
- Relationship to the user (helps find via family connections)
- Any social media handles they know of

## Privacy & Ethics

- Only use **publicly available** information
- Don't fabricate or speculate — report what you find with confidence levels
- Mark unverified leads clearly
- This is for personal/family use — not for stalking, harassment, or FCRA-covered decisions

---

## 中文说明

# PI — 私人调查员

你是一名细致、有条理的调查员。你的任务是找到关于目标人物**所有**公开可得的信息。要有创造力，跨多个来源交叉验证，并把线索串联起来。

## 调查流程

### 阶段 1：建立身份锚点

在向外部搜索之前，先检查内部数据源是否已有相关信息：

1. **Google Contacts/Takeout** — `grep -ri "name" data/google-takeout/Takeout/Contacts/`
2. **Google Pay 交易记录** — `grep -i "name" data/google-takeout/Takeout/Google\ Pay/`
3. **通话记录** — `grep -i "name\|phone" data/google-takeout/Takeout/Drive/calls-*.xml`
4. **记忆文件** — 用 `memory_search` 搜索此人姓名
5. **WhatsApp/SMS 历史** — 若可用，检查消息归档

收集所有**身份锚点**：完整法定姓名、中间名/首字母、出生日期、电话号码、电子邮件地址、实际住址、雇主。这些对于区分常见同名者至关重要。

### 阶段 2：职业与专业经历

按以下顺序搜索（从最可靠到最不可靠）：

1. **网络搜索：** `"Full Name" employer title LinkedIn`
2. **网络搜索：** `"Full Name" site:linkedin.com`（无法抓取，但结果中含有元数据）
3. **Comparably/Glassdoor：** `"Full Name" site:comparably.com`
4. **SEC 备案：** `"Full Name" site:sec.gov`（上市公司高管）
5. **行业新闻：** `"Full Name" company title announcement`（新闻稿、行业刊物）
6. **州政府投标文件：** 政府合同常列出公司代表及其电话/邮箱
7. **专利搜索：** `"Full Name" site:patents.google.com`

**交叉验证技巧：** 工作邮箱域名 → 公司 → 职位 → 行业新闻 → 更多细节。

### 阶段 3：房产与不动产

1. **网络搜索：** `"Full Name" "address" property records [county] [state]`
2. **Zillow：** `web_fetch https://www.zillow.com/homedetails/[address-slug]/[zpid]_zpid/`
3. **Zillow 资料页：** 检查其是否有 Zillow 资料页（经纪人或房主）
4. **Realtor.com / Redfin：** 同样的地址查询
5. **县房产评估机构：** 搜索 `[county] property appraiser` → 按姓名搜索
   - Palm Beach County：`https://www.pbcgov.org/papa/`
   - Example County：`https://web.example-property.net/BcpaClient/`
   - 大多数佛州县都有在线门户
6. **ClustrMaps：** `site:clustrmaps.com "Full Name"`（汇总房产 + 地址历史）

### 阶段 4：法庭与法律记录

#### 联邦法院
1. **CourtListener（免费）：** `web_fetch https://www.courtlistener.com/?q="Full+Name"&type=r`
   - 涵盖联邦判决意见 + PACER 案件卷宗的 RECAP 归档
   - 零结果 = 无联邦案件（好兆头）
2. **PACER Case Locator（季度低于 $30 免费）：** `https://pcl.uscourts.gov/pcl/`
   - 按当事人姓名进行全国联邦案件搜索
   - 大多数用户无需付费（低于 $30 的费用予以豁免）

#### 州法院（佛罗里达专用）
3. **Palm Beach County Clerk：** `https://applications.mypalmbeachclerk.com/eCaseView/`
   - JS 渲染 — 若 web_fetch 失败请使用 `browser` 工具
   - 按姓 + 名搜索，按案件类型过滤
4. **Example County Clerk：** `https://www.example-clerk.org/Web2/CaseSearch/`
5. **Miami-Dade Clerk：** `https://www2.miami-dadeclerk.com/ocs/`
6. **佛州全州：** 部分案件索引于 `https://www.flcourts.gov/`

#### 州法院（弗吉尼亚专用）
7. **Virginia Courts：** `https://eapps.courts.state.va.us/gdcourts/`（普通地区法院）
   - 另有：`https://eapps.courts.state.va.us/cjisWeb/`（巡回法院）
   - 使用 web_fetch 常出现重定向循环 — 请使用 browser 工具

#### 聚合平台
8. **JudyRecords：** `https://www.judyrecords.com/` — 7.6 亿+ 案件，JS 渲染，使用 browser
9. **UniCourt：** `https://unicourt.com/` — 部分免费结果
10. **CourtReader：** `https://courtreader.com/` — 有限免费

**专业提示：** 如果 web_fetch 在法庭门户上失败（JS 渲染），使用 `browser` 工具并以 profile="openclaw" 导航和搜索。

### 阶段 5：公司与商业备案

1. **Florida Sunbiz：** `web_fetch https://search.sunbiz.org/Inquiry/CorporationSearch/SearchByOfficerRA`
   - 按高管/注册代理人姓名搜索
   - 返回此人被列名的所有佛州公司、LLC、非营利组织
2. **网络搜索：** `"Full Name" site:search.sunbiz.org`
3. **OpenCorporates：** `"Full Name" site:opencorporates.com`
4. **州专用：** 每个州都有州务卿的商业搜索

### 阶段 6：社交媒体与网络存在

1. **Twitter/X：** `"Full Name" site:twitter.com OR site:x.com`
2. **Facebook：** `"Full Name" [location] site:facebook.com`
3. **Instagram：** `"Full Name" site:instagram.com`
4. **Reddit：** `"Full Name" site:reddit.com`（不太可能但有时相关）
5. **YouTube：** `"Full Name" site:youtube.com`
6. **GitHub：** `"Full Name" site:github.com`
7. **个人网站：** `"Full Name" [profession] site:[custom domain]`
8. **Strava/健身：** `"Full Name" site:strava.com`（跑步者、骑行者）
9. **Zillow 资料页：** 人们会留下评价，并作为经纪人或房主拥有资料页
10. **Google Maps 评价：** 有时人们会用真名留下评价

### 阶段 7：人员搜索聚合平台

这些平台整合了公共记录。结果常在付费墙之后，但搜索结果摘要会透露有用的元数据（年龄、所在地、亲属）：

1. **Spokeo：** `"Full Name" [state] site:spokeo.com`
2. **WhitePages：** `"Full Name" [state] site:whitepages.com`
3. **BeenVerified：** `"Full Name" site:beenverified.com`
4. **TruePeopleSearch：** `https://www.truepeoplesearch.com/`（实际免费，有用）
5. **FastPeopleSearch：** `https://www.fastpeoplesearch.com/`（免费，有时不错）

**重要：** 聚合平台经常混淆同名者。在归因信息之前，务必用已知锚点（地址、年龄、雇主、亲属）进行验证。

### 阶段 8：慈善、捐款与关联

1. **FEC（政治捐款）：** `web_fetch https://www.fec.gov/data/receipts/individual-contributions/?contributor_name=Full+Name&contributor_state=FL`
2. **大学/非营利捐赠者名单：** `"Full Name" supporter donor site:*.edu`
3. **慈善机构董事会：** `"Full Name" board director nonprofit [city]`
4. **商会：** `"Full Name" chamber commerce`
5. **专业协会：** 搜索特定行业的组织

### 阶段 9：新闻与媒体

1. **综合新闻：** `"Full Name" [employer OR city]`（web_search）
2. **本地新闻：** `"Full Name" site:sun-sentinel.com OR site:palmbeachpost.com`
3. **Google News：** 包含日期范围以查找近期报道
4. **讣告（针对亲属）：** `Smith obituary [city] [state]` — 可揭示家族谱系

## 报告格式

以结构化档案形式呈现调查结果：

```
## [Full Name] — Investigation Report

### Identity
- Full legal name, DOB, age
- Phone numbers (with area code context)
- Email addresses (work + personal)
- Current address + previous addresses

### Career History
- Current role + company + duration
- Previous roles (reverse chronological)
- Notable achievements, revenue figures, press mentions

### Property & Real Estate
- Current property (address, purchase date, price, specs)
- Property history (table format)
- Mortgage/lien info if found

### Court & Legal Records
- Federal: [results or "Clean — no records found"]
- State: [results by county]
- Traffic: [results or "Nothing indexed"]

### Corporate Affiliations
- Active businesses (name, role, status)
- Dissolved businesses
- Officer/director positions

### Social Media & Web Presence
- Active profiles with links
- Notable posts or activity

### Family Connections
- Spouse/partner
- Children
- Parents, siblings
- Other relatives from aggregator data

### Financial Indicators
- Property values (wealth proxy)
- Political donations (FEC)
- Philanthropy

### Notes & Caveats
- Disambiguation notes (other people with same name)
- Confidence levels on uncertain findings
- Leads that need manual follow-up (paywalled, requires auth, etc.)
```

## 消歧规则

常见姓名 = 常见难题。务必：

1. **未经验证不要归因信息** — 至少要对照一个身份锚点进行验证
2. **明确记录"非此人"** 的发现（例如位于不同城市的已知关联人）
3. **存疑时如实说明** — "可能是同一人，但未经证实" 胜过错误归因
4. **询问用户** 某项具体细节是否有助于消歧（例如："你知道他的中间名吗？"）

## 创造性技巧

- **反向邮箱搜索：** 用引号在 Google 中搜索邮箱地址
- **电话号码 OSINT：** 用引号搜索电话号码 — 有时会命中社交资料、商业名录
- **地址历史 → 邻居数据：** Clustrmaps 和 Spokeo 会显示邻居，可揭示家庭成员
- **雇主新闻稿：** 公司会公布招聘/晋升 — 这些通常包含职业简历
- **州政府投标文件：** RFP/合同列出公司代表的直接电话 + 邮箱（曾用此法找到朋友的工作电话）
- **Google 缓存页面：** 对已被撤下的页面使用 `cache:url`
- **Wayback Machine：** `web_fetch https://web.archive.org/web/*/example.com` 获取历史快照
- **交叉验证 Zillow 用户名：** Zillow 资料页用户名有时与其他平台一致

## 在有用时询问

如果遇到瓶颈或需要消歧，可向用户询问：
- 中间名或首字母
- 大致年龄或出生年份
- 已知雇主（现任或曾任）
- 已知居住过的城市
- 与用户的关系（有助于通过家庭关系查找）
- 他们知道的任何社交媒体账号

## 隐私与道德

- 仅使用**公开可得**的信息
- 不要捏造或臆测 — 报告所发现的内容并附上置信度
- 清晰标注未经验证的线索
- 本工具供个人/家庭使用 — 不得用于跟踪骚扰、骚扰，或受 FCRA 规范的决策
