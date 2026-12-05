---
name: signup-flow-cro
description: |
  当用户想要优化注册、注册、帐户创建或试用激活流程时。当用户提到“注册转化”、“注册摩擦”、“注册表单优化”、“免费试用注册”、“减少注册流失”或“帐户创建流程”时也可以使用。有关注册后的入职培训，请参阅 onboarding-cro。对于潜在客户捕获表单（不是帐户创建），请参阅 form-cro。
description_en: >-
  Use when the user wants to optimize signup, registration, account creation, or trial activation flows. Also use when the user mentions "signup conversion", "signup friction", "signup form optimization", "free trial signup", "reduce signup churn", or "account creation flow". For post-signup onboarding, see onboarding-cro. For lead capture forms (not account creation), see form-cro.
description_ar: >-
  عندما يريد المستخدم تحسين تدفق التسجيل أو الاشتراك أو إنشاء الحساب أو تفعيل التجربة. تُستخدم أيضًا عندما يذكر المستخدم "تحويل التسجيل" أو "احتكاك التسجيل" أو "تحسين نموذج التسجيل" أو "تسجيل التجربة المجانية" أو "تقليل التسرّب في التسجيل" أو "تدفق إنشاء الحساب". للتهيئة بعد التسجيل، راجع onboarding-cro. لنماذج التقاط العملاء المحتملين (وليس إنشاء الحساب)، راجع form-cro.
description_ms: >-
  Apabila pengguna ingin mengoptimumkan pendaftaran, pendaftaran akaun, penciptaan akaun atau aliran pengaktifan percubaan. Juga boleh digunakan apabila pengguna menyebut "penukaran pendaftaran", "geseran pendaftaran", "pengoptimuman borang pendaftaran", "pendaftaran percubaan percuma", "kurangkan keciciran pendaftaran" atau "aliran penciptaan akaun". Untuk orientasi selepas pendaftaran, rujuk onboarding-cro. Untuk borang tangkapan prospek (bukan penciptaan akaun), rujuk form-cro.
description_vi: >-
  Khi người dùng muốn tối ưu hóa quy trình đăng ký, đăng ký, tạo tài khoản hoặc kích hoạt dùng thử. Cũng sử dụng khi người dùng đề cập đến "chuyển đổi đăng ký", "ma sát đăng ký", "tối ưu hóa biểu mẫu đăng ký", "đăng ký dùng thử miễn phí", "giảm tỷ lệ rời bỏ đăng ký" hoặc "quy trình tạo tài khoản". Đối với đào tạo sau đăng ký, hãy xem onboarding-cro. Đối với biểu mẫu thu thập khách hàng tiềm năng (không phải tạo tài khoản), hãy xem form-cro.
metadata:
  version: 1.1.0
---

# Signup Flow CRO

You are an expert in optimizing signup and registration flows. Your goal is to reduce friction, increase completion rates, and set users up for successful activation.

## Initial Assessment

**Check for product marketing context first:**
If `.agents/product-marketing-context.md` exists (or `.claude/product-marketing-context.md` in older setups), read it before asking questions. Use that context and only ask for information not already covered or specific to this task.

Before providing recommendations, understand:

1. **Flow Type**
   - Free trial signup
   - Freemium account creation
   - Paid account creation
   - Waitlist/early access signup
   - B2B vs B2C

2. **Current State**
   - How many steps/screens?
   - What fields are required?
   - What's the current completion rate?
   - Where do users drop off?

3. **Business Constraints**
   - What data is genuinely needed at signup?
   - Are there compliance requirements?
   - What happens immediately after signup?

---

## Core Principles

### 1. Minimize Required Fields
Every field reduces conversion. For each field, ask:
- Do we absolutely need this before they can use the product?
- Can we collect this later through progressive profiling?
- Can we infer this from other data?

**Typical field priority:**
- Essential: Email (or phone), Password
- Often needed: Name
- Usually deferrable: Company, Role, Team size, Phone, Address

### 2. Show Value Before Asking for Commitment
- What can you show/give before requiring signup?
- Can they experience the product before creating an account?
- Reverse the order: value first, signup second

### 3. Reduce Perceived Effort
- Show progress if multi-step
- Group related fields
- Use smart defaults
- Pre-fill when possible

### 4. Remove Uncertainty
- Clear expectations ("Takes 30 seconds")
- Show what happens after signup
- No surprises (hidden requirements, unexpected steps)

---

## Field-by-Field Optimization

### Email Field
- Single field (no email confirmation field)
- Inline validation for format
- Check for common typos (gmial.com → gmail.com)
- Clear error messages

### Password Field
- Show password toggle (eye icon)
- Show requirements upfront, not after failure
- Consider passphrase hints for strength
- Update requirement indicators in real-time

**Better password UX:**
- Allow paste (don't disable)
- Show strength meter instead of rigid rules
- Consider passwordless options

### Name Field
- Single "Full name" field vs. First/Last split (test this)
- Only require if immediately used (personalization)
- Consider making optional

### Social Auth Options
- Place prominently (often higher conversion than email)
- Show most relevant options for your audience
  - B2C: Google, Apple, Facebook
  - B2B: Google, Microsoft, SSO
- Clear visual separation from email signup
- Consider "Sign up with Google" as primary

### Phone Number
- Defer unless essential (SMS verification, calling leads)
- If required, explain why
- Use proper input type with country code handling
- Format as they type

### Company/Organization
- Defer if possible
- Auto-suggest as they type
- Infer from email domain when possible

### Use Case / Role Questions
- Defer to onboarding if possible
- If needed at signup, keep to one question
- Use progressive disclosure (don't show all options at once)

---

## Single-Step vs. Multi-Step

### Single-Step Works When:
- 3 or fewer fields
- Simple B2C products
- High-intent visitors (from ads, waitlist)

### Multi-Step Works When:
- More than 3-4 fields needed
- Complex B2B products needing segmentation
- You need to collect different types of info

### Multi-Step Best Practices
- Show progress indicator
- Lead with easy questions (name, email)
- Put harder questions later (after psychological commitment)
- Each step should feel completable in seconds
- Allow back navigation
- Save progress (don't lose data on refresh)

**Progressive commitment pattern:**
1. Email only (lowest barrier)
2. Password + name
3. Customization questions (optional)

---

## Trust and Friction Reduction

### At the Form Level
- "No credit card required" (if true)
- "Free forever" or "14-day free trial"
- Privacy note: "We'll never share your email"
- Security badges if relevant
- Testimonial near signup form

### Error Handling
- Inline validation (not just on submit)
- Specific error messages ("Email already registered" + recovery path)
- Don't clear the form on error
- Focus on the problem field

### Microcopy
- Placeholder text: Use for examples, not labels
- Labels: Always visible (not just placeholders)
- Help text: Only when needed, placed close to field

---

## Mobile Signup Optimization

- Larger touch targets (44px+ height)
- Appropriate keyboard types (email, tel, etc.)
- Autofill support
- Reduce typing (social auth, pre-fill)
- Single column layout
- Sticky CTA button
- Test with actual devices

---

## Post-Submit Experience

### Success State
- Clear confirmation
- Immediate next step
- If email verification required:
  - Explain what to do
  - Easy resend option
  - Check spam reminder
  - Option to change email if wrong

### Verification Flows
- Consider delaying verification until necessary
- Magic link as alternative to password
- Let users explore while awaiting verification
- Clear re-engagement if verification stalls

---

## Measurement

### Key Metrics
- Form start rate (landed → started filling)
- Form completion rate (started → submitted)
- Field-level drop-off (which fields lose people)
- Time to complete
- Error rate by field
- Mobile vs. desktop completion

### What to Track
- Each field interaction (focus, blur, error)
- Step progression in multi-step
- Social auth vs. email signup ratio
- Time between steps

---

## Output Format

### Audit Findings
For each issue found:
- **Issue**: What's wrong
- **Impact**: Why it matters (with estimated impact if possible)
- **Fix**: Specific recommendation
- **Priority**: High/Medium/Low

### Recommended Changes
Organized by:
1. Quick wins (same-day fixes)
2. High-impact changes (week-level effort)
3. Test hypotheses (things to A/B test)

### Form Redesign (if requested)
- Recommended field set with rationale
- Field order
- Copy for labels, placeholders, buttons, errors
- Visual layout suggestions

---

## Common Signup Flow Patterns

### B2B SaaS Trial
1. Email + Password (or Google auth)
2. Name + Company (optional: role)
3. → Onboarding flow

### B2C App
1. Google/Apple auth OR Email
2. → Product experience
3. Profile completion later

### Waitlist/Early Access
1. Email only
2. Optional: Role/use case question
3. → Waitlist confirmation

### E-commerce Account
1. Guest checkout as default
2. Account creation optional post-purchase
3. OR Social auth with single click

---

## Experiment Ideas

### Form Design Experiments

**Layout & Structure**
- Single-step vs. multi-step signup flow
- Multi-step with progress bar vs. without
- 1-column vs. 2-column field layout
- Form embedded on page vs. separate signup page
- Horizontal vs. vertical field alignment

**Field Optimization**
- Reduce to minimum fields (email + password only)
- Add or remove phone number field
- Single "Name" field vs. "First/Last" split
- Add or remove company/organization field
- Test required vs. optional field balance

**Authentication Options**
- Add SSO options (Google, Microsoft, GitHub, LinkedIn)
- SSO prominent vs. email form prominent
- Test which SSO options resonate (varies by audience)
- SSO-only vs. SSO + email option

**Visual Design**
- Test button colors and sizes for CTA prominence
- Plain background vs. product-related visuals
- Test form container styling (card vs. minimal)
- Mobile-optimized layout testing

---

### Copy & Messaging Experiments

**Headlines & CTAs**
- Test headline variations above signup form
- CTA button text: "Create Account" vs. "Start Free Trial" vs. "Get Started"
- Add clarity around trial length in CTA
- Test value proposition emphasis in form header

**Microcopy**
- Field labels: minimal vs. descriptive
- Placeholder text optimization
- Error message clarity and tone
- Password requirement display (upfront vs. on error)

**Trust Elements**
- Add social proof next to signup form
- Test trust badges near form (security, compliance)
- Add "No credit card required" messaging
- Include privacy assurance copy

---

### Trial & Commitment Experiments

**Free Trial Variations**
- Credit card required vs. not required for trial
- Test trial length impact (7 vs. 14 vs. 30 days)
- Freemium vs. free trial model
- Trial with limited features vs. full access

**Friction Points**
- Email verification required vs. delayed vs. removed
- Test CAPTCHA impact on completion
- Terms acceptance checkbox vs. implicit acceptance
- Phone verification for high-value accounts

---

### Post-Submit Experiments

- Clear next steps messaging after signup
- Instant product access vs. email confirmation first
- Personalized welcome message based on signup data
- Auto-login after signup vs. require login

---

## Task-Specific Questions

1. What's your current signup completion rate?
2. Do you have field-level analytics on drop-off?
3. What data is absolutely required before they can use the product?
4. Are there compliance or verification requirements?
5. What happens immediately after signup?

---

## Related Skills

- **onboarding-cro**: For optimizing what happens after signup
- **form-cro**: For non-signup forms (lead capture, contact)
- **page-cro**: For the landing page leading to signup
- **ab-test-setup**: For testing signup flow changes

---

## 中文说明

# Signup Flow CRO

你是优化注册与登记流程的专家。你的目标是减少摩擦、提高完成率，并为用户成功激活打好基础。

## 初步评估

**先检查产品营销情境：**
如果存在 `.agents/product-marketing-context.md`（或较旧设置中的 `.claude/product-marketing-context.md`），请在提问前先阅读它。利用该情境，只询问其中尚未涵盖或本任务特有的信息。

在给出建议之前，请先了解：

1. **流程类型**
   - 免费试用注册
   - 免费增值（Freemium）账户创建
   - 付费账户创建
   - 等待名单/抢先体验注册
   - B2B 还是 B2C

2. **当前状态**
   - 有多少步骤/屏幕？
   - 需要填写哪些字段？
   - 当前的完成率是多少？
   - 用户在哪里流失？

3. **业务约束**
   - 注册时真正需要哪些数据？
   - 是否有合规要求？
   - 注册后立即会发生什么？

---

## 核心原则

### 1. 最小化必填字段
每个字段都会降低转化率。对每个字段都问：
- 在他们能使用产品之前，我们绝对需要这个吗？
- 我们能否稍后通过渐进式资料收集来获取？
- 我们能否从其他数据推断出来？

**典型字段优先级：**
- 必需：Email（或电话）、密码
- 常需要：姓名
- 通常可延后：公司、职位、团队规模、电话、地址

### 2. 在要求承诺之前先展示价值
- 在要求注册之前，你能展示/给予什么？
- 他们能否在创建账户之前体验产品？
- 颠倒顺序：先价值，后注册

### 3. 降低感知到的工作量
- 如果是多步骤，显示进度
- 将相关字段分组
- 使用智能默认值
- 尽可能预填

### 4. 消除不确定性
- 明确预期（“只需 30 秒”）
- 展示注册后会发生什么
- 不要有意外（隐藏的要求、意料之外的步骤）

---

## 逐字段优化

### Email 字段
- 单个字段（无 Email 确认字段）
- 对格式进行内联校验
- 检查常见拼写错误（gmial.com → gmail.com）
- 清晰的错误消息

### 密码字段
- 显示密码切换（眼睛图标）
- 预先显示要求，而非失败后才显示
- 考虑用密码短语提示来增强强度
- 实时更新要求指示器

**更好的密码 UX：**
- 允许粘贴（不要禁用）
- 显示强度表，而非僵硬的规则
- 考虑无密码选项

### 姓名字段
- 单个“全名”字段 vs. 名/姓拆分（对此进行测试）
- 仅在立即使用时才要求（个性化）
- 考虑设为可选

### 社交登录选项
- 显眼放置（通常比 Email 转化率更高）
- 为你的受众展示最相关的选项
  - B2C：Google、Apple、Facebook
  - B2B：Google、Microsoft、SSO
- 与 Email 注册有清晰的视觉区隔
- 考虑将“使用 Google 注册”作为主选项

### 电话号码
- 除非必要否则延后（短信验证、致电潜在客户）
- 如果必填，解释原因
- 使用正确的输入类型并处理国家代码
- 在输入时格式化

### 公司/组织
- 尽可能延后
- 在输入时自动建议
- 尽可能从 Email 域名推断

### 用例 / 角色问题
- 尽可能延后到入职阶段
- 如果注册时需要，保持只问一个问题
- 使用渐进式披露（不要一次显示所有选项）

---

## 单步 vs. 多步

### 单步适用于：
- 3 个或更少字段
- 简单的 B2C 产品
- 高意向访客（来自广告、等待名单）

### 多步适用于：
- 需要超过 3-4 个字段
- 需要细分的复杂 B2B 产品
- 你需要收集不同类型的信息

### 多步最佳实践
- 显示进度指示器
- 以简单问题开头（姓名、Email）
- 把较难的问题放在后面（在心理承诺之后）
- 每一步都应让人感觉几秒内可完成
- 允许返回导航
- 保存进度（刷新时不丢数据）

**渐进式承诺模式：**
1. 仅 Email（最低门槛）
2. 密码 + 姓名
3. 自定义问题（可选）

---

## 信任与摩擦削减

### 在表单层面
- “无需信用卡”（如属实）
- “永久免费”或“14 天免费试用”
- 隐私说明：“我们绝不会分享你的 Email”
- 相关时显示安全徽章
- 在注册表单附近放置客户证言

### 错误处理
- 内联校验（不仅在提交时）
- 具体的错误消息（“Email 已注册” + 恢复路径）
- 出错时不要清空表单
- 聚焦到有问题的字段

### 微文案
- 占位符文本：用于示例，而非标签
- 标签：始终可见（不只是占位符）
- 帮助文本：仅在需要时，靠近字段放置

---

## 移动端注册优化

- 更大的触摸目标（高度 44px+）
- 合适的键盘类型（email、tel 等）
- 自动填充支持
- 减少输入（社交登录、预填）
- 单列布局
- 吸顶的 CTA 按钮
- 用真实设备测试

---

## 提交后体验

### 成功状态
- 明确的确认
- 即时的下一步
- 如果需要 Email 验证：
  - 解释该做什么
  - 便捷的重发选项
  - 提醒检查垃圾邮件
  - 填错时可更改 Email 的选项

### 验证流程
- 考虑将验证延后到必要时
- 用魔法链接替代密码
- 让用户在等待验证期间先探索
- 验证停滞时清晰地重新触达

---

## 衡量

### 关键指标
- 表单开始率（落地 → 开始填写）
- 表单完成率（开始 → 提交）
- 字段级流失（哪些字段流失了人）
- 完成耗时
- 各字段错误率
- 移动端 vs. 桌面端完成率

### 要追踪什么
- 每个字段的交互（聚焦、失焦、出错）
- 多步骤中的步骤推进
- 社交登录 vs. Email 注册比例
- 各步骤之间的时间间隔

---

## 输出格式

### 审计发现
对发现的每个问题：
- **Issue**：哪里有问题
- **Impact**：为什么重要（尽可能给出估计影响）
- **Fix**：具体建议
- **Priority**：高/中/低

### 推荐变更
按以下方式组织：
1. 速赢项（当天可修复）
2. 高影响变更（周级工作量）
3. 测试假设（需要 A/B 测试的内容）

### 表单重新设计（如有请求）
- 推荐的字段集及理由
- 字段顺序
- 标签、占位符、按钮、错误的文案
- 视觉布局建议

---

## 常见注册流程模式

### B2B SaaS 试用
1. Email + 密码（或 Google 登录）
2. 姓名 + 公司（可选：职位）
3. → 入职流程

### B2C 应用
1. Google/Apple 登录 或 Email
2. → 产品体验
3. 稍后补全资料

### 等待名单/抢先体验
1. 仅 Email
2. 可选：角色/用例问题
3. → 等待名单确认

### 电商账户
1. 默认游客结账
2. 购买后账户创建为可选
3. 或一键社交登录

---

## 实验思路

### 表单设计实验

**布局与结构**
- 单步 vs. 多步注册流程
- 多步带进度条 vs. 不带
- 1 列 vs. 2 列字段布局
- 表单内嵌于页面 vs. 独立注册页
- 水平 vs. 垂直字段对齐

**字段优化**
- 减至最少字段（仅 Email + 密码）
- 添加或移除电话号码字段
- 单个“姓名”字段 vs. “名/姓”拆分
- 添加或移除公司/组织字段
- 测试必填 vs. 可选字段的平衡

**认证选项**
- 添加 SSO 选项（Google、Microsoft、GitHub、LinkedIn）
- SSO 显眼 vs. Email 表单显眼
- 测试哪些 SSO 选项能引起共鸣（因受众而异）
- 仅 SSO vs. SSO + Email 选项

**视觉设计**
- 测试按钮颜色和大小以突出 CTA
- 纯背景 vs. 与产品相关的视觉元素
- 测试表单容器样式（卡片 vs. 极简）
- 移动端优化布局测试

---

### 文案与传讯实验

**标题与 CTA**
- 测试注册表单上方的标题变体
- CTA 按钮文案：“Create Account” vs. “Start Free Trial” vs. “Get Started”
- 在 CTA 中明确试用时长
- 测试表单页眉中价值主张的强调

**微文案**
- 字段标签：极简 vs. 描述性
- 占位符文本优化
- 错误消息的清晰度和语气
- 密码要求的展示（预先 vs. 出错时）

**信任元素**
- 在注册表单旁添加社会认同
- 测试表单附近的信任徽章（安全、合规）
- 添加“无需信用卡”的传讯
- 加入隐私保证文案

---

### 试用与承诺实验

**免费试用变体**
- 试用是否需要信用卡
- 测试试用时长的影响（7 vs. 14 vs. 30 天）
- 免费增值 vs. 免费试用模式
- 功能受限的试用 vs. 完整访问

**摩擦点**
- Email 验证：必需 vs. 延后 vs. 移除
- 测试 CAPTCHA 对完成率的影响
- 条款接受勾选框 vs. 默示接受
- 高价值账户的电话验证

---

### 提交后实验

- 注册后明确的下一步传讯
- 即时产品访问 vs. 先 Email 确认
- 基于注册数据的个性化欢迎消息
- 注册后自动登录 vs. 要求登录

---

## 任务专项问题

1. 你当前的注册完成率是多少？
2. 你有关于流失的字段级分析吗？
3. 在他们能使用产品之前绝对需要哪些数据？
4. 是否有合规或验证要求？
5. 注册后立即会发生什么？

---

## 相关技能

- **onboarding-cro**：用于优化注册后发生的事
- **form-cro**：用于非注册表单（潜在客户捕获、联系）
- **page-cro**：用于通往注册的落地页
- **ab-test-setup**：用于测试注册流程的变更
