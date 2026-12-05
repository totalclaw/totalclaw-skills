---
name: ds160-autofill
description: |
  使用用于元素定位的 CDP、用于用户信息的 CSV 数据源、用于复杂案例（验证码、缺失元素）的 LLM 协助以及用于恢复功能的会话持久性，自动填写美国非移民签证 DS-160 表格。当用户需要执行以下操作时使用：(1) 自动填写 DS-160 签证申请表，(2) 恢复填写中断的 DS-160 申请表，(3) 在法学硕士的协助下处理验证码和复杂的表单元素。支持中文输入并自动翻译成英文。
description_en: "Automatically fill out the US nonimmigrant visa DS-160 form using CDP for element location, a CSV data source for user information, LLM assistance for complex cases (captchas, missing elements), and session persistence for resume functionality. Use when the user needs to: (1) automatically fill out the DS-160 visa application form, (2) resume an interrupted DS-160 application, (3) handle captchas and complex form elements with LLM assistance. Supports Chinese input with automatic translation to English."
description_ar: "املأ نموذج تأشيرة DS-160 الأمريكية غير المهاجرة تلقائيًا باستخدام CDP لتحديد العناصر ومصدر بيانات CSV لمعلومات المستخدم ومساعدة LLM للحالات المعقدة (رموز التحقق، العناصر المفقودة) واستمرارية الجلسة لوظيفة الاستئناف. استخدمه عندما يحتاج المستخدم إلى: (1) ملء نموذج طلب تأشيرة DS-160 تلقائيًا، (2) استئناف ملء نموذج DS-160 منقطع، (3) التعامل مع رموز التحقق وعناصر النماذج المعقدة بمساعدة LLM. يدعم الإدخال بالصينية والترجمة التلقائية إلى الإنجليزية."
description_ms: "Isi borang DS-160 visa bukan imigresen AS secara automatik menggunakan CDP untuk penempatan elemen, sumber data CSV untuk maklumat pengguna, bantuan LLM untuk kes kompleks (captcha, elemen hilang) dan ketekalan Sesi untuk fungsi pemulihan. Gunakan apabila pengguna perlu: (1) mengisi borang permohonan visa DS-160 secara automatik, (2) menyambung semula pengisian borang DS-160 yang terganggu, (3) mengendalikan captcha dan elemen borang kompleks dengan bantuan LLM. Menyokong input Cina dan terjemahan automatik ke bahasa Inggeris."
description_vi: "Tự động điền biểu mẫu DS-160 xin thị thực không định cư Hoa Kỳ bằng CDP để định vị phần tử, nguồn dữ liệu CSV cho thông tin người dùng, hỗ trợ LLM cho các trường hợp phức tạp (captcha, phần tử thiếu) và tính bền vững Phiên cho chức năng khôi phục. Sử dụng khi người dùng cần: (1) tự động điền đơn xin thị thực DS-160, (2) khôi phục đơn DS-160 bị gián đoạn, (3) xử lý captcha và phần tử biểu mẫu phức tạp với sự hỗ trợ của LLM. Hỗ trợ nhập tiếng Trung và tự động dịch sang tiếng Anh."

---

# DS-160 Auto-fill Skill

This skill automates the filling of US nonimmigrant visa DS-160 forms by combining:
- CDP (Chrome DevTools Protocol) for fast element location
- CSV data source for user information
- LLM assistance for complex cases (captcha, missing elements)
- Session persistence for resume capability
- Chinese to English translation for user input

## Quick Start

### Starting a New Application

1. **Provide CSV data**: User must provide a CSV file with their personal information (use `ds160-user-info.csv` as template)

2. **Open DS-160 website**: Use `browser` tool to open `https://ceac.state.gov/genniv/` with profile `openclaw`

3. **Initialize session**: Load and execute `scripts/ds160-filler.js` to parse mappings and CSV

4. **Start filling**: Begin with the home page, handle captcha with LLM, then proceed page by page

### Resuming an Application

1. **Load existing session**: Check `ds160/ds160-session.json` for saved Application ID

2. **Open application**: Use the saved Application ID to resume on DS-160 website

3. **Continue filling**: Load CSV from saved location and continue from last page

## Core Workflow

### Step 1: Prepare Data

**Always check if session exists first:**
```javascript
// Read ds160/ds160-session.json
// If exists → Resume mode
// If not → New application mode
```

**New application mode:**
- Ask user for CSV file path or content
- Save CSV to `ds160/ds160-user-info.csv` using `write` tool
- Initialize session data in `ds160/ds160-session.json`:
  ```json
  {
    "applicationId": null,
    "securityQuestion": null,
    "securityAnswer": null,
    "currentPageIndex": 0,
    "completedPages": [],
    "startDate": "2026-02-06T21:00:00Z"
  }
  ```

**Resume mode:**
- Load CSV from `ds160/ds160-user-info.csv`
- Load session from `ds160/ds160-session.json`
- Report current progress to user

### Step 2: Initialize Browser

```javascript
// Open browser with openclaw profile
browser_start: { profile: "openclaw", targetUrl: "https://ceac.state.gov/genniv/" }

// For resume mode, add Application ID to URL
// Example: https://ceac.state.gov/GenNIV/Common/ConfirmApplicationID.aspx
```

### Step 3: Fill Current Page

**For each page in sequence:**

1. **Snapshot page** to understand current state:
   ```javascript
   browser_snapshot: { refs: "role", profile: "openclaw" }
   ```

2. **Load mappings** from `references/ds160-elements.yaml`

3. **Execute fill logic** using `browser act` with evaluate:
   ```javascript
   // Load ds160-filler.js
   // Call fillPage(page, currentUrl, userData, yamlData)
   ```

4. **Handle results**:
   - **Success**: Continue to next page
   - **Needs LLM assistance**: Call LLM and retry
   - **Needs user input**: Save progress and pause

### Step 4: Handle Special Cases

**Captcha:**
- Take screenshot of captcha area
- Use `image` tool to analyze captcha
- Fill captcha code via browser evaluate

**Missing element:**
- Call LLM with page snapshot
- Ask LLM to locate element and provide alternative selector
- Retry fill operation

**Translation needed:**
- Call LLM with field context and Chinese value
- Ask LLM to translate to appropriate English value
- Update CSV and retry fill operation

**Missing user data:**
- Identify which field is missing
- Report to user with field name and description
- **Important**: Save current page using browser evaluate before pausing
- Wait for user to provide data

### Step 5: Save Progress & Continue

**After completing a page:**

1. **Update session data**:
   ```json
   {
     "applicationId": "AA00FBLCQP",
     "securityQuestion": "What is the given name of your mother's mother?",
     "securityAnswer": "LiMei",
     "currentPageIndex": 5,
     "completedPages": ["home", "security_question", "personal_1", "personal_2"],
     "startDate": "2026-02-06T21:00:00Z"
   }
   ```

2. **Save to file**: `write(ds160/ds160-session.json, JSON.stringify(sessionData))`

3. **Report progress to user**:
   - Current page completed
   - Next page name
   - Application ID
   - Security question/answer (first time only)
   - Overall progress (X/Y pages)

4. **Click "Continue" button** to proceed to next page

## Data Structures

### CSV Format

The CSV must have these columns:
1. `页面` - Page name
2. `字段名称` - Field identifier (matches YAML `name` field)
3. `英文说明` - English description
4. `中文说明` - Chinese description
5. `必填` - Required? (是/否)
6. `示例值` - Example value
7. `用户填写` - **User-provided value** (this is what gets filled)

**Important**: Users can provide values in Chinese. The script includes a built-in translation dictionary for common fields (gender, marital status, countries, etc.). For fields not in the dictionary, LLM will be called for translation automatically.

### YAML Structure

Each page in `ds160-elements.yaml` contains:
- `page_id`: Unique page identifier
- `page_name`: Human-readable page name
- `url`: Page URL pattern
- `elements`: Array of form elements with:
  - `id`: Element ID
  - `name`: Field identifier (matches CSV)
  - `type`: Element type (text, select, radio, checkbox, button)
  - `label`: English label
  - `label_cn`: Chinese label
  - `required`: Is required?
  - `options`: Available options (for select)
  - `group`: Radio group name

## Error Handling

### Element Not Found

**Symptoms**: `fillPage` returns `needsLLM: true`

**Action**:
1. Take page snapshot
2. Call LLM with:
   - Current URL
   - Element information (id, name, type)
   - Page HTML snippet
   - Ask LLM to analyze and provide alternative selector
3. Retry with LLM-suggested selector

### Translation Needed

**Symptoms**: `fillPage` returns `needsTranslation: true`

**Action**:
1. Call LLM with translation context:
   - Field name and description (EN/CN)
   - Field type and available options
   - Original Chinese value
   - Ask LLM to translate to appropriate English value for the field
2. Update CSV with translated value
3. Retry fill operation with translated value

**Example LLM prompt for translation**:
```
I need to translate this Chinese value for a DS-160 form field:

Field: ${elementName}
Type: ${elementType}
English label: ${label}
Chinese label: ${label_cn}
Chinese value: "${originalValue}"

Available options (if select): ${options}

Please provide the correct English value for this field. Consider:
- The field type and context
- Available options (if applicable)
- Standard DS-160 terminology

Return only the English value, no explanation.
```

### Data Missing

**Symptoms**: `fillPage` returns `needsUserInput: true`

**Action**:
1. **CRITICAL**: Save current page before pausing:
   ```javascript
   // Find and click "Save" button
   browser_act: {
     request: { kind: "click", ref: "save_button" }
   }
   ```
2. Report missing field to user:
   - Field name (English and Chinese)
   - Description
   - Whether it's required
3. Update CSV with new data using `write` tool
4. Resume filling

### Captcha

**Symptoms**: Captcha image detected on page

**Action**:
1. Take screenshot of captcha area
2. Use `image` tool:
   ```javascript
   image: {
     image: "/path/to/captcha.png",
     prompt: "What is the code shown in this captcha? Return only the code characters."
   }
   ```
3. Fill captcha field via browser evaluate
4. Submit form

## Page Sequence

The pages are filled in this order:

1. **home** - Start application, select location, handle captcha
2. **security_question** - Confirm Application ID, set security question
3. **personal_1** - Personal information (name, gender, DOB)
4. **personal_2** - Nationality, other nationalities, IDs
5. **travel** - Travel purpose, dates, who is paying
6. **travel_companions** - People traveling with you
7. **previous_us_travel** - Previous US visits
8. **address_phone** - Current address and phone
9. **passport** - Passport information
10. **us_contact** - US point of contact
11. **family_relatives** - Family information
12. **work_education** - Work and education history
13. **security_background** - Security questions

## Progress Reporting

**Report to user after each page:**

```
✓ Completed: Personal Information 1
📄 Next: Personal Information 2
🆔 Application ID: AA00FBLCQP
🔐 Security Question: What is the given name of your mother's mother?
🔑 Answer: LiMei
📊 Progress: 3/13 pages completed
```

**Include in every report:**
- Application ID (once obtained)
- Security question and answer (once generated)
- Current progress (X/Y pages)
- Next page name

## LLM Integration

### When to Call LLM

1. **Captcha detection**: Always use LLM to read captcha
2. **Element not found**: When multiple locator strategies fail
3. **Translation needed**: When user provides Chinese value not in built-in dictionary
4. **Complex elements**: For elements that require understanding context
5. **Validation errors**: When form submission fails with unclear reason

### LLM Prompts

**For element location:**
```
I need to find this form element on a DS-160 page:
- Element ID: {elementId}
- Field name: {fieldName}
- Element type: {elementType}
- Current URL: {url}

Please analyze the page and provide:
1. The correct way to locate this element (CSS selector or JavaScript)
2. Any visible labels or text associated with it
```

**For captcha:**
```
Please read the captcha code from this image. Return only the code characters, no explanation.
```

## Translation Dictionary

The script includes a built-in translation dictionary for common Chinese values. This covers:

**Gender**:
- 男/男性 → MALE
- 女/女性 → FEMALE

**Marital Status**:
- 已婚 → MARRIED
- 未婚 → SINGLE
- 离异 → DIVORCED
- 丧偶 → WIDOWED
- 合法分居 → LEGALLY SEPARATED
- 事实婚姻 → COMMON LAW MARRIAGE
- 民事结合 → CIVIL UNION/DOMESTIC PARTNERSHIP

**Yes/No**:
- 是/有/是，有 → Yes
- 否/没有/否，没有 → No

**Countries**:
- 中国 → CHINA
- 美国 → USA
- 英国 → UNITED KINGDOM
- 日本 → JAPAN
- 韩国 → KOREA, SOUTH

**Visa Types**:
- 旅游/商务/商务/旅游 → B1/B2
- 学生 → F1
- 访问学者 → J1
- 工作 → H1B

**Payment**:
- 自己/自费 → SELF
- 公司 → OTHER COMPANY
- 其他人 → OTHER PERSON

**Relationship (US Point of Contact)**:
- 朋友 → Friend
- 亲戚 → Relative
- 同事 → Colleague
- 配偶 → Spouse
- 同学 → Classmate
- 其他 → Other

**Other Values**:
- 不适用/不，不适用 → Does Not Apply

**For values not in this dictionary**, LLM will be automatically called for translation.

## Session Persistence

**Session file location**: `ds160/ds160-session.json`

**Session data structure**:
```json
{
  "applicationId": "AA00FBLCQP",
  "securityQuestion": "What is the given name of your mother's mother?",
  "securityAnswer": "LiMei",
  "currentPageIndex": 5,
  "completedPages": ["home", "security_question", "personal_1", "personal_2", "travel", "travel_companions"],
  "startDate": "2026-02-06T21:00:00Z",
  "lastUpdated": "2026-02-06T21:30:00Z"
}
```

**When to save session:**
- After completing each page
- Before pausing for user input
- After receiving Application ID
- After setting security question/answer

## Browser Automation Notes

**Always use `openclaw` profile** to maintain session across pages.

**Use `browser act` with `evaluate` for form filling**:
- More reliable than individual click/type actions
- Can execute complex JavaScript
- Better error handling

**Use `browser snapshot` before each page**:
- Check page state
- Identify dynamic elements
- Verify page loaded correctly

## Testing Checklist

Before using this skill with real data:

- [ ] Test element location on each page type
- [ ] Verify CSV parsing with sample data
- [ ] Test captcha handling with LLM
- [ ] Verify session save/load functionality
- [ ] Test resume from middle of application
- [ ] Verify "Save" button clicking works before pauses
- [ ] Test with various element types (text, select, radio, checkbox)
- [ ] Verify progress reporting format
- [ ] Test Chinese to English translation

## Example Usage

**User says**: "Help me fill DS-160 form with my data in this.csv"

**Agent workflow**:
1. Load SKILL.md (this file)
2. Check for existing session
3. Save CSV to ds160/ds160-user-info.csv
4. Initialize session
5. Open browser to DS-160
6. Fill page by page
7. Report progress after each page
8. Handle errors with LLM or user input
9. Save progress and continue

**User says**: "Continue filling my DS-160 form"

**Agent workflow**:
1. Load SKILL.md
2. Load existing session
3. Open browser to DS-160 with Application ID
4. Load CSV from saved location
5. Continue from last page
6. Report progress
7. Complete remaining pages

## Files Reference

- **scripts/ds160-filler.js** - Core automation logic (run via browser evaluate)
- **references/ds160-elements.yaml** - Element mappings (read-only)
- **references/ds160-user-info.csv** - User data template (copy to workspace)
- **ds160/ds160-session.json** - Session persistence (auto-created)
- **ds160/ds160-user-info.csv** - Active user data (auto-created)

## Important Notes

- **NEVER submit the final form** - this is for automation/testing only
- **Always save before pausing** - prevents data loss
- **Report progress frequently** - at least every page
- **Keep Application ID secure** - it's sensitive information
- **Use fake data for testing** - don't use real personal info
- **Chinese input is supported** - use built-in dictionary or LLM for translation

---

## 中文说明

# DS-160 自动填写技能

本技能通过组合以下能力，自动填写美国非移民签证 DS-160 表格：
- CDP（Chrome DevTools Protocol），用于快速定位元素
- CSV 数据源，用于用户信息
- LLM 协助，用于处理复杂情况（验证码、缺失元素）
- 会话持久化，用于恢复功能
- 中译英翻译，用于用户输入

## 快速开始

### 开始一份新申请

1. **提供 CSV 数据**：用户必须提供一个包含其个人信息的 CSV 文件（以 `ds160-user-info.csv` 为模板）

2. **打开 DS-160 网站**：使用 `browser` 工具以 profile `openclaw` 打开 `https://ceac.state.gov/genniv/`

3. **初始化会话**：加载并执行 `scripts/ds160-filler.js` 以解析映射和 CSV

4. **开始填写**：从主页开始，用 LLM 处理验证码，然后逐页推进

### 恢复一份申请

1. **加载已有会话**：检查 `ds160/ds160-session.json` 中保存的 Application ID

2. **打开申请**：使用保存的 Application ID 在 DS-160 网站上恢复

3. **继续填写**：从保存的位置加载 CSV 并从上次页面继续

## 核心工作流程

### 步骤 1：准备数据

**始终先检查会话是否存在：**
```javascript
// Read ds160/ds160-session.json
// If exists → Resume mode
// If not → New application mode
```

**新申请模式：**
- 向用户索取 CSV 文件路径或内容
- 使用 `write` 工具将 CSV 保存到 `ds160/ds160-user-info.csv`
- 在 `ds160/ds160-session.json` 中初始化会话数据：
  ```json
  {
    "applicationId": null,
    "securityQuestion": null,
    "securityAnswer": null,
    "currentPageIndex": 0,
    "completedPages": [],
    "startDate": "2026-02-06T21:00:00Z"
  }
  ```

**恢复模式：**
- 从 `ds160/ds160-user-info.csv` 加载 CSV
- 从 `ds160/ds160-session.json` 加载会话
- 向用户报告当前进度

### 步骤 2：初始化浏览器

```javascript
// Open browser with openclaw profile
browser_start: { profile: "openclaw", targetUrl: "https://ceac.state.gov/genniv/" }

// For resume mode, add Application ID to URL
// Example: https://ceac.state.gov/GenNIV/Common/ConfirmApplicationID.aspx
```

### 步骤 3：填写当前页面

**对每个页面依次执行：**

1. **对页面进行快照**以了解当前状态：
   ```javascript
   browser_snapshot: { refs: "role", profile: "openclaw" }
   ```

2. **从 `references/ds160-elements.yaml` 加载映射**

3. **使用带 evaluate 的 `browser act` 执行填写逻辑**：
   ```javascript
   // Load ds160-filler.js
   // Call fillPage(page, currentUrl, userData, yamlData)
   ```

4. **处理结果**：
   - **成功**：继续下一页
   - **需要 LLM 协助**：调用 LLM 并重试
   - **需要用户输入**：保存进度并暂停

### 步骤 4：处理特殊情况

**验证码：**
- 截取验证码区域的截图
- 使用 `image` 工具分析验证码
- 通过 browser evaluate 填入验证码

**缺失元素：**
- 携带页面快照调用 LLM
- 让 LLM 定位元素并提供备用选择器
- 重试填写操作

**需要翻译：**
- 携带字段上下文和中文值调用 LLM
- 让 LLM 翻译为合适的英文值
- 更新 CSV 并重试填写操作

**缺失用户数据：**
- 识别缺失的是哪个字段
- 向用户报告字段名称和描述
- **重要**：暂停前使用 browser evaluate 保存当前页面
- 等待用户提供数据

### 步骤 5：保存进度并继续

**完成一页后：**

1. **更新会话数据**：
   ```json
   {
     "applicationId": "AA00FBLCQP",
     "securityQuestion": "What is the given name of your mother's mother?",
     "securityAnswer": "LiMei",
     "currentPageIndex": 5,
     "completedPages": ["home", "security_question", "personal_1", "personal_2"],
     "startDate": "2026-02-06T21:00:00Z"
   }
   ```

2. **保存到文件**：`write(ds160/ds160-session.json, JSON.stringify(sessionData))`

3. **向用户报告进度**：
   - 当前已完成的页面
   - 下一页名称
   - Application ID
   - 安全问题/答案（仅首次）
   - 总体进度（X/Y 页）

4. **点击 "Continue" 按钮**进入下一页

## 数据结构

### CSV 格式

CSV 必须包含以下列：
1. `页面` - 页面名称
2. `字段名称` - 字段标识（与 YAML 的 `name` 字段匹配）
3. `英文说明` - 英文描述
4. `中文说明` - 中文描述
5. `必填` - 是否必填？（是/否）
6. `示例值` - 示例值
7. `用户填写` - **用户提供的值**（这是实际被填入的内容）

**重要**：用户可以用中文提供值。该脚本内置了常见字段（性别、婚姻状况、国家等）的翻译词典。对于不在词典中的字段，将自动调用 LLM 进行翻译。

### YAML 结构

`ds160-elements.yaml` 中的每个页面包含：
- `page_id`：唯一页面标识
- `page_name`：可读的页面名称
- `url`：页面 URL 模式
- `elements`：表单元素数组，每个含：
  - `id`：元素 ID
  - `name`：字段标识（与 CSV 匹配）
  - `type`：元素类型（text、select、radio、checkbox、button）
  - `label`：英文标签
  - `label_cn`：中文标签
  - `required`：是否必填？
  - `options`：可选项（用于 select）
  - `group`：单选组名

## 错误处理

### 未找到元素

**症状**：`fillPage` 返回 `needsLLM: true`

**操作**：
1. 对页面进行快照
2. 携带以下内容调用 LLM：
   - 当前 URL
   - 元素信息（id、name、type）
   - 页面 HTML 片段
   - 让 LLM 分析并提供备用选择器
3. 用 LLM 建议的选择器重试

### 需要翻译

**症状**：`fillPage` 返回 `needsTranslation: true`

**操作**：
1. 携带翻译上下文调用 LLM：
   - 字段名称和描述（EN/CN）
   - 字段类型和可选项
   - 原始中文值
   - 让 LLM 为该字段翻译出合适的英文值
2. 用翻译后的值更新 CSV
3. 用翻译后的值重试填写操作

**翻译用的 LLM 提示词示例**：
```
I need to translate this Chinese value for a DS-160 form field:

Field: ${elementName}
Type: ${elementType}
English label: ${label}
Chinese label: ${label_cn}
Chinese value: "${originalValue}"

Available options (if select): ${options}

Please provide the correct English value for this field. Consider:
- The field type and context
- Available options (if applicable)
- Standard DS-160 terminology

Return only the English value, no explanation.
```

### 数据缺失

**症状**：`fillPage` 返回 `needsUserInput: true`

**操作**：
1. **关键**：暂停前保存当前页面：
   ```javascript
   // Find and click "Save" button
   browser_act: {
     request: { kind: "click", ref: "save_button" }
   }
   ```
2. 向用户报告缺失字段：
   - 字段名称（英文和中文）
   - 描述
   - 是否必填
3. 使用 `write` 工具用新数据更新 CSV
4. 恢复填写

### 验证码

**症状**：在页面上检测到验证码图片

**操作**：
1. 截取验证码区域的截图
2. 使用 `image` 工具：
   ```javascript
   image: {
     image: "/path/to/captcha.png",
     prompt: "What is the code shown in this captcha? Return only the code characters."
   }
   ```
3. 通过 browser evaluate 填入验证码字段
4. 提交表单

## 页面顺序

页面按以下顺序填写：

1. **home** - 开始申请、选择地点、处理验证码
2. **security_question** - 确认 Application ID、设置安全问题
3. **personal_1** - 个人信息（姓名、性别、出生日期）
4. **personal_2** - 国籍、其他国籍、证件
5. **travel** - 旅行目的、日期、由谁付费
6. **travel_companions** - 同行人员
7. **previous_us_travel** - 以往的美国旅行
8. **address_phone** - 当前地址和电话
9. **passport** - 护照信息
10. **us_contact** - 美国联系人
11. **family_relatives** - 家庭信息
12. **work_education** - 工作和教育经历
13. **security_background** - 安全背景问题

## 进度报告

**每页之后向用户报告：**

```
✓ Completed: Personal Information 1
📄 Next: Personal Information 2
🆔 Application ID: AA00FBLCQP
🔐 Security Question: What is the given name of your mother's mother?
🔑 Answer: LiMei
📊 Progress: 3/13 pages completed
```

**每次报告都应包含：**
- Application ID（一经获取）
- 安全问题和答案（一经生成）
- 当前进度（X/Y 页）
- 下一页名称

## LLM 集成

### 何时调用 LLM

1. **检测到验证码**：始终使用 LLM 识别验证码
2. **未找到元素**：当多种定位策略均失败时
3. **需要翻译**：当用户提供的中文值不在内置词典中时
4. **复杂元素**：对于需要理解上下文的元素
5. **校验错误**：当表单提交因不明原因失败时

### LLM 提示词

**用于元素定位：**
```
I need to find this form element on a DS-160 page:
- Element ID: {elementId}
- Field name: {fieldName}
- Element type: {elementType}
- Current URL: {url}

Please analyze the page and provide:
1. The correct way to locate this element (CSS selector or JavaScript)
2. Any visible labels or text associated with it
```

**用于验证码：**
```
Please read the captcha code from this image. Return only the code characters, no explanation.
```

## 翻译词典

该脚本内置了常见中文值的翻译词典。涵盖：

**性别**：
- 男/男性 → MALE
- 女/女性 → FEMALE

**婚姻状况**：
- 已婚 → MARRIED
- 未婚 → SINGLE
- 离异 → DIVORCED
- 丧偶 → WIDOWED
- 合法分居 → LEGALLY SEPARATED
- 事实婚姻 → COMMON LAW MARRIAGE
- 民事结合 → CIVIL UNION/DOMESTIC PARTNERSHIP

**是/否**：
- 是/有/是，有 → Yes
- 否/没有/否，没有 → No

**国家**：
- 中国 → CHINA
- 美国 → USA
- 英国 → UNITED KINGDOM
- 日本 → JAPAN
- 韩国 → KOREA, SOUTH

**签证类型**：
- 旅游/商务/商务/旅游 → B1/B2
- 学生 → F1
- 访问学者 → J1
- 工作 → H1B

**付费方**：
- 自己/自费 → SELF
- 公司 → OTHER COMPANY
- 其他人 → OTHER PERSON

**关系（美国联系人）**：
- 朋友 → Friend
- 亲戚 → Relative
- 同事 → Colleague
- 配偶 → Spouse
- 同学 → Classmate
- 其他 → Other

**其他值**：
- 不适用/不，不适用 → Does Not Apply

**对于不在此词典中的值**，将自动调用 LLM 进行翻译。

## 会话持久化

**会话文件位置**：`ds160/ds160-session.json`

**会话数据结构**：
```json
{
  "applicationId": "AA00FBLCQP",
  "securityQuestion": "What is the given name of your mother's mother?",
  "securityAnswer": "LiMei",
  "currentPageIndex": 5,
  "completedPages": ["home", "security_question", "personal_1", "personal_2", "travel", "travel_companions"],
  "startDate": "2026-02-06T21:00:00Z",
  "lastUpdated": "2026-02-06T21:30:00Z"
}
```

**何时保存会话：**
- 完成每一页之后
- 暂停等待用户输入之前
- 收到 Application ID 之后
- 设置安全问题/答案之后

## 浏览器自动化说明

**始终使用 `openclaw` profile** 以跨页面保持会话。

**使用带 `evaluate` 的 `browser act` 进行表单填写**：
- 比单独的点击/输入操作更可靠
- 可执行复杂的 JavaScript
- 错误处理更好

**每页之前使用 `browser snapshot`**：
- 检查页面状态
- 识别动态元素
- 验证页面已正确加载

## 测试清单

在使用真实数据运行本技能之前：

- [ ] 测试每种页面类型上的元素定位
- [ ] 用样例数据验证 CSV 解析
- [ ] 用 LLM 测试验证码处理
- [ ] 验证会话保存/加载功能
- [ ] 测试从申请中途恢复
- [ ] 验证暂停前 "Save" 按钮点击是否生效
- [ ] 用各种元素类型（text、select、radio、checkbox）测试
- [ ] 验证进度报告格式
- [ ] 测试中译英翻译

## 使用示例

**用户说**："Help me fill DS-160 form with my data in this.csv"

**代理工作流程**：
1. 加载 SKILL.md（本文件）
2. 检查是否存在已有会话
3. 将 CSV 保存到 ds160/ds160-user-info.csv
4. 初始化会话
5. 打开浏览器进入 DS-160
6. 逐页填写
7. 每页之后报告进度
8. 用 LLM 或用户输入处理错误
9. 保存进度并继续

**用户说**："Continue filling my DS-160 form"

**代理工作流程**：
1. 加载 SKILL.md
2. 加载已有会话
3. 用 Application ID 打开浏览器进入 DS-160
4. 从保存的位置加载 CSV
5. 从上次页面继续
6. 报告进度
7. 完成剩余页面

## 文件参考

- **scripts/ds160-filler.js** - 核心自动化逻辑（通过 browser evaluate 运行）
- **references/ds160-elements.yaml** - 元素映射（只读）
- **references/ds160-user-info.csv** - 用户数据模板（复制到工作区）
- **ds160/ds160-session.json** - 会话持久化（自动创建）
- **ds160/ds160-user-info.csv** - 当前用户数据（自动创建）

## 重要说明

- **切勿提交最终表单** - 本技能仅用于自动化/测试
- **暂停前始终保存** - 防止数据丢失
- **频繁报告进度** - 至少每页一次
- **妥善保管 Application ID** - 它是敏感信息
- **测试时使用虚假数据** - 不要使用真实个人信息
- **支持中文输入** - 使用内置词典或 LLM 进行翻译
