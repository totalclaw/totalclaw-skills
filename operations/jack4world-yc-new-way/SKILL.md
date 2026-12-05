---
name: yc-new-way
description: |
  应用 Y Combinator 的“构建初创公司的新方法”手册来快速交付、通过真实分布进行验证并使用数据进行迭代。当用户要求遵循“新方式”、设计 7 天的启动冲刺、选择窄楔子、构建轻量级 MVP/SEO 网站/新闻通讯、设置实验或将模糊的想法转变为包含指标、启动清单和每周迭代循环的可测试计划时使用。
description_en: >-
  Apply Y Combinator's "new way to build startups" playbook to ship fast, validate through real distribution, and iterate with data. Use when the user asks to follow the "new way", design a 7-day launch sprint, choose a narrow wedge, build a lightweight MVP/SEO site/newsletter, set up experiments, or turn a vague idea into a testable plan with metrics, launch checklists, and weekly iteration loops.
description_ar: >-
  تطبيق دليل Y Combinator "الطريقة الجديدة لبناء الشركات الناشئة" للتسليم السريع والتحقق عبر التوزيع الحقيقي والتحسين بالبيانات. يُستخدم عندما يطلب المستخدم اتباع "الطريقة الجديدة"، أو تصميم سبرنت إطلاق من 7 أيام، أو اختيار إسفين ضيق، أو بناء MVP خفيف/موقع SEO/نشرة بريدية، أو إعداد تجارب، أو تحويل فكرة غامضة إلى خطة قابلة للاختبار تتضمن مؤشرات وقوائم إطلاق وحلقة تحسين أسبوعية.
description_ms: >-
  Gunakan buku panduan Y Combinator "Cara Baharu Membina Syarikat Permulaan" untuk menyampaikan dengan pantas, mengesahkan melalui pengedaran sebenar dan mengulang dengan data. Gunakan apabila pengguna meminta untuk mengikut "cara baharu", mereka bentuk sprint pelancaran 7 hari, memilih baji sempit, membina MVP ringan/laman SEO/buletin, eksperimen Tetapan atau mengubah idea kabur menjadi pelan boleh uji dengan metrik, senarai semak pelancaran dan gelung lelaran mingguan.
description_vi: >-
  Áp dụng cẩm nang "Cách mới để xây dựng startup" của Y Combinator để giao hàng nhanh, xác thực qua phân phối thực tế và lặp lại bằng dữ liệu. Dùng khi người dùng yêu cầu tuân theo "cách mới", thiết kế sprint khởi động 7 ngày, chọn nêm hẹp, xây dựng MVP/website SEO/bản tin nhẹ, thử nghiệm Cài đặt hoặc biến ý tưởng mơ hồ thành kế hoạch có thể kiểm thử với chỉ số, danh sách khởi động và vòng lặp lặp lại hàng tuần.

---

# YC “New Way” (ship → distribute → learn)

## Goal
Turn an idea into **a running distribution loop** fast (days, not weeks), using the smallest product that can **measure real demand**.

## Workflow (default)
### 0) Clarify the bet (2 minutes)
Fill this sentence:
- **For [who]** with **[pain]**, we offer **[promise]** via **[channel]**, and we’ll know it works when **[metric]** hits **[threshold]**.

If missing, use `references/experiment-brief.md`.

### 1) Pick a narrow wedge
Prefer wedges that are:
- High intent (people already searching/buying)
- Clear objects (SKUs, listings, templates)
- Easy to prove with evidence (links, screenshots, timestamps)

Output:
- 1 primary wedge + 1 backup wedge
- 3 user stories

### 2) Choose one distribution channel first
Pick exactly one:
- **SEO** (content library + internal links)
- **Newsletter** (weekly digest)
- **Community** (Reddit/Discord/forums) where posting is allowed

Do **not** build more channels until one shows signal.

### 3) Ship the smallest MVP that measures
Default MVPs:
- SEO site: 10 pages (2 money pages + 8 support pages)
- Newsletter: 1 issue + signup + archive
- Tool page: 1 calculator/checklist with email capture

Include:
- Clear CTA
- Analytics
- Evidence links (avoid “AI says”)

Use `references/landing-page-checklist.md` and `references/seo-10-page-plan.md`.

### 4) Instrumentation & decision rules
Track only the fewest metrics:
- **Traffic → CTA CTR → Outbound clicks → (optional) purchases**
- Time to publish / pages per week (throughput)

Define stop/iterate rules:
- If CTR is low → fix promise/copy
- If CTR is high but no conversions → fix offer/price/trust
- If no traffic after 7 days → distribution problem (not product)

Use `references/weekly-loop.md`.

### 5) Weekly iteration loop
Every week:
1) Double down on 1 thing that worked
2) Kill 1 thing that didn’t
3) Add 1 new experiment

Keep a changelog; avoid rebuilding.

## Output templates (use these verbatim)
- Experiment brief: `references/experiment-brief.md`
- Landing page checklist: `references/landing-page-checklist.md`
- SEO 10-page plan: `references/seo-10-page-plan.md`
- Weekly loop: `references/weekly-loop.md`

## Guardrails
- **Distribution before system**: don’t over-automate until there’s signal.
- **Evidence-first**: recommendations must cite sources.
- **Narrow first**: one wedge, one channel, one metric.
- **Legal/ToS**: prefer public sources / allowed APIs; avoid bypassing logins or CAPTCHAs.

---

## 中文说明

# YC “新方式”（交付 → 分发 → 学习）

## 目标
快速（以天而非周计）将一个想法变成**一个正在运行的分发循环**，使用能够**衡量真实需求**的最小产品。

## 工作流（默认）
### 0) 明确赌注（2 分钟）
填写这句话：
- **为了具有 [痛点] 的 [谁]**，我们通过 **[渠道]** 提供 **[承诺]**，而当 **[指标]** 达到 **[阈值]** 时，我们就知道它奏效了。

如果缺失，使用 `references/experiment-brief.md`。

### 1) 选择一个窄楔子
优先选择具有以下特征的楔子：
- 高意图（人们已经在搜索/购买）
- 清晰的对象（SKU、列表、模板）
- 易于用证据证明（链接、截图、时间戳）

输出：
- 1 个主楔子 + 1 个备用楔子
- 3 个用户故事

### 2) 先选择一个分发渠道
只挑选一个：
- **SEO**（内容库 + 内部链接）
- **新闻通讯**（每周摘要）
- **社区**（允许发帖的 Reddit/Discord/论坛）

在某一个渠道显示出信号之前，**不要**构建更多渠道。

### 3) 交付能够衡量的最小 MVP
默认 MVP：
- SEO 网站：10 个页面（2 个变现页面 + 8 个支撑页面）
- 新闻通讯：1 期 + 注册 + 归档
- 工具页面：1 个带邮箱采集的计算器/清单

包含：
- 清晰的 CTA
- 分析
- 证据链接（避免“AI 说”）

使用 `references/landing-page-checklist.md` 和 `references/seo-10-page-plan.md`。

### 4) 埋点与决策规则
只跟踪最少的指标：
- **流量 → CTA 点击率 → 外链点击 →（可选）购买**
- 发布所需时间 / 每周页面数（吞吐量）

定义停止/迭代规则：
- 如果点击率低 → 修复承诺/文案
- 如果点击率高但无转化 → 修复报价/定价/信任
- 如果 7 天后仍无流量 → 是分发问题（而非产品问题）

使用 `references/weekly-loop.md`。

### 5) 每周迭代循环
每周：
1) 加倍投入 1 件奏效的事
2) 砍掉 1 件没奏效的事
3) 增加 1 个新实验

保留变更日志；避免重建。

## 输出模板（逐字使用这些）
- 实验简报：`references/experiment-brief.md`
- 落地页清单：`references/landing-page-checklist.md`
- SEO 10 页计划：`references/seo-10-page-plan.md`
- 每周循环：`references/weekly-loop.md`

## 护栏
- **先分发再系统**：在有信号之前不要过度自动化。
- **证据优先**：建议必须引用来源。
- **先窄后宽**：一个楔子、一个渠道、一个指标。
- **法律/服务条款**：优先使用公开来源 / 允许的 API；避免绕过登录或 CAPTCHA。
