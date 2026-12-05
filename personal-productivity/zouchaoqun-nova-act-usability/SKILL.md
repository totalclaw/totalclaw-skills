---
name: nova-act-usability
version: 1.0.5
description: |
  使用 Amazon Nova Act 进行人工智能精心策划的可用性测试。该代理生成角色，运行测试以收集原始数据，解释响应以确定目标实现情况，并生成 HTML 报告。使用安全护栏测试真实用户工作流程（预订、结帐、发布）。当被要求“测试网站可用性”、“运行可用性测试”、“生成可用性报告”、“评估用户体验”、“测试结账流程”、“测试预订流程”或“分析网站用户体验”时使用。
description_en: >-
  Use Amazon Nova Act for AI-curated usability testing. The agent generates personas, runs tests to collect raw data, interprets responses to determine goal achievement, and generates HTML reports. Test real user workflows (booking, checkout, publishing) with safety guardrails. Use when asked to "test website usability", "run a usability test", "generate a usability report", "evaluate user experience", "test the checkout flow", "test the booking flow", or "analyze website user experience".
description_ar: >-
  استخدم Amazon Nova Act لإجراء اختبارات قابلية الاستخدام المنسقة بالذكاء الاصطناعي. يولّد الوكيل شخصيات، ويشغّل الاختبارات لجمع البيانات الأولية، ويفسّر الاستجابات لتحديد تحقيق الأهداف، وينشئ تقارير HTML. اختبر سير عمل المستخدمين الحقيقيين (الحجز، والدفع، والنشر) باستخدام حواجز أمان. استخدمه عند طلب "اختبار قابلية استخدام موقع ويب"، أو "تشغيل اختبار قابلية الاستخدام"، أو "إنشاء تقرير قابلية استخدام"، أو "تقييم تجربة المستخدم"، أو "اختبار عملية الدفع"، أو "اختبار عملية الحجز"، أو "تحليل تجربة مستخدم موقع ويب".
description_ms: "Ujian kebolehgunaan yang dikurasi AI menggunakan Amazon Nova Act. Ejen ini menjana Peranan, menjalankan ujian untuk mengumpul data mentah, mentafsir respons untuk menentukan pencapaian matlamat dan menjana laporan HTML. Uji Aliran Kerja pengguna sebenar (tempahan, pembayaran, penerbitan) dengan pengawal keselamatan. Gunakan apabila diminta untuk 'uji kebolehgunaan laman web', 'jalankan ujian kebolehgunaan', 'jana laporan kebolehgunaan', 'nilai pengalaman pengguna', 'uji aliran pembayaran', 'uji aliran tempahan' atau 'analisis pengalaman pengguna laman web'."
description_vi: >-
  Kiểm thử khả dụng được AI tuyển chọn bằng Amazon Nova Act. Tác nhân này tạo Vai trò, chạy thử nghiệm để thu thập dữ liệu thô, diễn giải phản hồi để xác định mức độ đạt được mục tiêu và tạo báo cáo HTML. Kiểm thử quy trình Quy trình của người dùng thực (đặt chỗ, thanh toán, đăng bài) với các rào chắn an toàn. Sử dụng khi được yêu cầu "kiểm thử khả dụng trang web", "chạy kiểm thử khả dụng", "tạo báo cáo khả dụng", "đánh giá trải nghiệm người dùng", "kiểm thử quy trình thanh toán", "kiểm thử quy trình đặt chỗ" hoặc "phân tích trải nghiệm người dùng trang web".
metadata:
  openclaw:
    requires:
      config:
        - /home/ubuntu/.openclaw/config/nova-act.json
      bins:
        - python3
---

# Nova Act Usability Testing v1.0.2

**AI-orchestrated** usability testing with digital twin personas powered by Amazon Nova Act.

## ⚠️ Prerequisites & Credentials

**This skill requires an Amazon Nova Act API key.**

| Requirement | Details |
|-------------|---------|
| **API Key** | Nova Act API key from [AWS Console](https://console.aws.amazon.com/) |
| **Config Location** | `~/.openclaw/config/nova-act.json` |
| **Format** | `{"apiKey": "your-nova-act-api-key-here"}` |
| **Dependencies** | `pip3 install nova-act pydantic playwright` |
| **Browser** | `playwright install chromium` (~300MB download) |

## 🔒 Data & Privacy Notice

**What this skill accesses:**
- **Reads:** `~/.openclaw/config/nova-act.json` (your API key)
- **Writes:** `./nova_act_logs/` (trace files with screenshots), `./test_results_adaptive.json`, `./nova_act_usability_report.html`

**What trace files contain:**
- Screenshots of every page visited
- Full page content (HTML, text)
- Browser actions and AI decisions

**Recommendations:**
- Run tests only on **non-production** or **test environments**
- Be aware traces may capture **PII or sensitive data** visible on tested pages
- Review/delete trace files after use if they contain sensitive content
- Consider running in a **sandboxed environment** (container/VM) for untrusted sites

---

## Features

**Agent-Driven Interpretation**: The script no longer interprets responses. YOU (the agent) must:
1. Run the test script → collect raw data
2. Read JSON → interpret each `raw_response` 
3. Set `goal_achieved` and `overall_success`
4. Generate the report

No hardcoded regex. No extra API calls. The agent doing the work is already running.

## Quick Start (For AI Agents)

**When a user asks to test a website, YOU (the AI agent) must complete ALL 4 phases:**

| Phase | What Happens | Who Does It |
|-------|--------------|-------------|
| 1. Setup | Generate personas, run test script | Agent + Script |
| 2. Collect | Script captures raw Nova Act responses | Script |
| 3. Interpret | Read JSON, determine goal_achieved for each step | **Agent** |
| 4. Report | Generate HTML report with interpreted results | Agent |

**⚠️ The script does NOT interpret responses or generate the final report. You must do phases 3-4.**

### 🎯 Recommended: AI Agent Generates Personas

**You're already an AI (Claude) - use your intelligence to generate contextual personas!**

```python
import subprocess
import os
import sys
import json
import tempfile

# Step 1: Check dependencies
try:
    import nova_act
    print("✅ Dependencies ready")
except ImportError:
    print("📦 Dependencies not installed. Please run:")
    print("   pip3 install nova-act pydantic playwright")
    print("   playwright install chromium")
    sys.exit(1)

# Step 2: Verify Nova Act API key
config_file = os.path.expanduser("~/.openclaw/config/nova-act.json")
with open(config_file, 'r') as f:
    config = json.load(f)
    if config.get('apiKey') == 'your-nova-act-api-key-here':
        print(f"⚠️  Please add your Nova Act API key to {config_file}")
        sys.exit(1)

# Step 3: YOU (the AI agent) generate personas
# Example for https://www.pgatour.com/ (golf tournament site)
website_url = "https://www.pgatour.com/"

personas = [
    {
        "name": "Marcus Chen",
        "archetype": "tournament_follower",
        "age": 42,
        "tech_proficiency": "high",
        "description": "Avid golf fan who follows multiple tours and tracks player stats",
        "goals": [
            "Check current tournament leaderboard",
            "View recent tournament results",
            "Track favorite player performance"
        ]
    },
    {
        "name": "Dorothy Williams",
        "archetype": "casual_viewer",
        "age": 68,
        "tech_proficiency": "low",
        "description": "Occasional golf viewer who watches major tournaments",
        "goals": [
            "Find when the next tournament is",
            "See who won recently",
            "Understand how to watch online"
        ]
    }
]

# Step 4: Save personas and run test
with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
    json.dump(personas, f, indent=2)
    personas_file = f.name

skill_dir = os.path.expanduser("~/.openclaw/skills/nova-act-usability")
test_script = os.path.join(skill_dir, "scripts", "run_adaptive_test.py")

# Run with AI-generated personas
subprocess.run([sys.executable, test_script, website_url, personas_file])

# Clean up temp file
os.unlink(personas_file)
```

**Persona Template:**
```json
{
  "name": "FirstName LastName",
  "archetype": "descriptive_identifier",
  "age": 30,
  "tech_proficiency": "low|medium|high",
  "description": "One sentence about who they are",
  "goals": [
    "First goal relevant to this website",
    "Second goal relevant to this website",
    "Third goal relevant to this website"
  ]
}
```

### 📝 Alternative: Simple Custom Persona

If user specifies a persona description, pass it as a string:

```python
# User: "Test PGA Tour site as a golf enthusiast"
website_url = "https://www.pgatour.com/"
user_persona = "golf enthusiast who follows tournaments closely"

subprocess.run([sys.executable, test_script, website_url, user_persona])
# Script will parse this and create personas automatically
```

### ⚠️ Fallback: Auto-Generation (Not Recommended)

Let the script guess personas based on basic category keywords:

```python
# Generic, less contextual personas
subprocess.run([sys.executable, test_script, website_url])
```

### Why YOU Should Generate Personas

**✅ Advantages:**
- **Better context:** You have full conversation history and domain knowledge
- **Smarter inference:** You can analyze the URL, industry, and user intent
- **No duplicate API calls:** You're already Claude - don't call yourself again!
- **User preferences:** You can adapt based on stated preferences
- **Clarifying questions:** You can ask the user about target demographics

**❌ What to avoid:**
- Don't let Python script make its own Claude API call (wasteful)
- Don't rely on generic fallback personas (less accurate)
- Don't skip persona generation (hurts test quality)

### 💡 Tips for Persona Generation

**Analyze the website:**
- **URL domain:** `.gov` → citizens, `.edu` → students/faculty
- **Keywords:** "shop" → shoppers, "book" → travelers, "play" → gamers
- **Industry:** Golf → fans/players, Banking → customers/businesses

**Create diverse personas:**
- Mix experience levels (beginner, intermediate, expert)
- Mix tech proficiency (low, medium, high)  
- Mix age ranges (young, middle-aged, senior)
- Mix motivations (casual, professional, enthusiastic)

**Generate realistic goals:**
- Specific to the website's purpose
- Actionable and measurable
- Match the persona's characteristics

**Examples by industry:**
- **E-commerce:** bargain_hunter, comparison_shopper, impulse_buyer
- **News:** daily_reader, topic_follower, casual_browser
- **Sports:** die_hard_fan, casual_viewer, stats_tracker
- **Travel:** business_traveler, vacation_planner, deal_seeker
- **SaaS:** power_user, evaluator, beginner
## User Invocation

Users can trigger this skill by saying:
- "Test the usability of [website URL]"
- "Run a usability test on [website URL]"
- "Generate a usability report for [website URL]"
- "Evaluate the UX of [website URL]"
- "Analyze [website URL] for usability issues"
- **NEW:** "Test the booking flow on [website]"
- **NEW:** "Test the checkout process on [e-commerce site]"
- **NEW:** "Test posting workflow on [social media site]"

**The AI will automatically:**
1. Load the Nova Act cookbook for guidance
2. Analyze the page to understand it
3. Detect if it's a workflow-based site (booking, e-commerce, social, etc.)
4. **Generate contextual personas:**
   - If custom persona specified → Create persona matching that description
   - If no custom persona → Use Claude AI to infer the 3 most plausible real-world user types
   - Fallback to category-based personas if AI unavailable
5. Create realistic test cases (including full workflows when appropriate)
6. Run adaptive, iterative tests with Nova Act
7. **NEW:** Apply safety stops before material impact actions (payment, posting, account creation)
8. Generate comprehensive HTML report with trace links
9. Provide viewing instructions

## Workflow Testing

**NEW in this version:** The skill now tests complete user journeys, not just information-finding!

### Supported Workflows

**E-Commerce:**
- Product search → Add to cart → Checkout → **STOP before payment**

**Flight/Hotel Booking:**
- Search → Select → Fill details → **STOP before booking**

**Social Media:**
- Create post → Add content → **STOP before publishing**

**Account Signup:**
- Fill registration → **STOP before final submission**

**Form Submission:**
- Fill form → **STOP before submit**

### Safety Guarantees

The skill will **NEVER:**
- Complete actual purchases
- Create real accounts
- Post publicly
- Send emails/messages
- Subscribe to newsletters
- Make any action with monetary/legal/reputational impact

The skill will **ALWAYS:**
- Test up to (but not including) the final action
- Verify the final button exists and is accessible
- Document the safety stop in observations

## 🧠 Agent Analysis (CRITICAL)

**You (the AI agent) must analyze test results!** The script collects raw responses but does NOT interpret them.

### Why Agent Analysis?

The script returns raw Nova Act responses like:
- `"No"` - Is there a pricing link?
- `"I don't see any documentation"` - Is there docs?
- `"Amazon Nova Act"` - What is the headline?

**You must determine if each response means the goal was achieved:**

| Response | Goal Achieved? |
|----------|---------------|
| `"No"` | ❌ NOT achieved |
| `"I don't see..."` | ❌ NOT achieved |
| `"Not found"` | ❌ NOT achieved |
| `"Yes, I found..."` | ✅ Achieved |
| `"Amazon Nova Act"` (content) | ✅ Achieved |
| `"The pricing is $29/mo"` | ✅ Achieved |

### Result Data Structure

After the test script runs, read the JSON results. Each step contains:

```json
{
    "step_name": "check_nav_for_pricing",
    "prompt": "Is there a pricing link in the navigation?",
    "expected_outcome": "Find pricing in navigation",
    "raw_response": "No",
    "api_success": true,
    "needs_agent_analysis": true,
    "attempts": [
        {
            "prompt": "Is there a pricing link in the navigation?",
            "response": "No",
            "approach": "original"
        }
    ]
}
```

**Key fields you analyze:**
- `raw_response`: The actual Nova Act response - YOU determine what it means
- `api_success`: Did the API call work? (script handles this)
- `needs_agent_analysis`: Always `true` - your cue to interpret
- `attempts`: All attempts made (script tries up to 3 alternative approaches)

### How to Analyze

**For each step, determine:**
1. `goal_achieved`: Did the response indicate success or failure?
2. `friction_level`: How hard was it? (attempts.length > 1 = friction)
3. `observations`: UX insights from the response

**Analysis example:**

```
Step 1: "Is there a pricing link?" 
  → Response: "No" (1 attempt)
  → Goal achieved: NO (explicit negative)
  → Friction: HIGH (not discoverable)

Step 2: "What is the headline?" 
  → Response: "Amazon Nova Act" (1 attempt)
  → Goal achieved: YES (actual content)
  → Friction: LOW (immediately visible)

Step 3: "Find documentation" 
  → Response: "I found a docs link in the footer" (3 attempts)
  → Goal achieved: YES (found eventually)
  → Friction: MEDIUM (required multiple approaches)
```

### Helper Functions (For Script Integration)

The `response_interpreter.py` provides helpers if you want structured prompts:

```python
from scripts.response_interpreter import (
    format_for_agent_analysis,
    create_agent_prompt_for_interpretation,
    create_agent_prompt_for_alternative
)

# Format all results for analysis
formatted = format_for_agent_analysis(results)

# Get interpretation prompt for one step
prompt = create_agent_prompt_for_interpretation(step_result)

# Get retry prompt when goal not achieved  
retry_prompt = create_agent_prompt_for_alternative(
    original_prompt="Is there a pricing link?",
    failed_response="No",
    attempt_number=2
)
```

### Complete Analysis Workflow (MANDATORY)

**The script does NOT generate the final report automatically.** You (the agent) must:

1. **Run the test script** → outputs `test_results_adaptive.json` with raw data
2. **Read the JSON** into your context
3. **Interpret each step** → set `goal_achieved: true/false` based on `raw_response`
4. **Set overall success** → set `overall_success: true/false` on each test
5. **Save updated JSON**
6. **Call report generator** with interpreted results

**Step-by-step code for the agent to execute:**

```python
import json
import os
import sys

# Add skill scripts to path
sys.path.insert(0, os.path.expanduser("~/.openclaw/skills/nova-act-usability/scripts"))
from enhanced_report_generator import generate_enhanced_report

# 1. Read raw results
with open('test_results_adaptive.json', 'r') as f:
    results = json.load(f)

# 2. YOU (the agent) interpret each step
for test in results:
    goals_achieved = 0
    for step in test.get('steps', []):
        raw = step.get('raw_response', '')
        
        # AGENT INTERPRETS: Does this response indicate goal was achieved?
        # You decide based on the response content and expected outcome
        # Example interpretations:
        #   "No" → goal_achieved = False
        #   "Leaderboard, News, Schedule, Players" → goal_achieved = True (content found)
        #   "Yes" → goal_achieved = True
        #   "I don't see any..." → goal_achieved = False
        
        step['goal_achieved'] = ???  # YOU set this based on your interpretation
        if step['goal_achieved']:
            goals_achieved += 1
    
    # 3. Set overall success (e.g., >= 50% goals achieved)
    total = len(test.get('steps', []))
    test['goals_achieved'] = goals_achieved
    test['overall_success'] = (goals_achieved / total >= 0.5) if total > 0 else False

# 4. Save interpreted results
with open('test_results_adaptive.json', 'w') as f:
    json.dump(results, f, indent=2)

# 5. Generate report with interpreted data
page_analysis = {
    'title': '...',  # From your earlier analysis
    'purpose': '...',
    'navigation': [...]
}
all_traces = []
for r in results:
    all_traces.extend(r.get('trace_files', []))

report_path = generate_enhanced_report(page_analysis, results, all_traces)
print(f"Report: {report_path}")
```

**Why the agent must interpret:**
- No hardcoded regex or pattern matching
- You understand context (what "Yes" means for this specific question)
- You can reason about partial success, edge cases
- No duplicate Claude API calls - you're already running!

## ⚠️ Critical: Keep Nova Act Prompts Simple

**Nova Act is a browser automation tool, NOT a reasoning engine.**

The Claude agent (you) does all reasoning about:
- What to test based on the persona
- Whether results are good or bad
- What the UX implications are

Nova Act just:
- Clicks, types, scrolls
- Reports what it sees

### ❌ WRONG: Asking Nova Act to reason

```python
# DON'T ask Nova Act to think about personas
nova.act("As a beginner user, can you easily find the documentation?")
nova.act("Would a business professional find the pricing clear?")
nova.act("Is this task accomplishable for someone with low technical skills?")
```

### ✅ RIGHT: Simple, direct browser commands

```python
# Simple browser actions
nova.act("Click the Documentation link in the navigation")
nova.act("Find and click a link containing 'Pricing'")
nova.act_get("What text is displayed in the main heading?")
nova.act_get("List the navigation menu items visible on this page")
```

### The Correct Workflow

1. **Agent** (you) decides what to test based on persona: "Dorothy is 68 with low tech skills - she wants to know how to watch golf online"
2. **Agent** generates simple Nova Act prompts: "Click 'Watch & Listen' in the navigation"
3. **Nova Act** executes browser task and returns raw results: "Clicked Watch & Listen, now on video page"
4. **Agent** interprets results: "Dorothy would find this confusing because the options are unclear..."

## How This Works

**You (the AI) are the orchestrator.** This skill provides:
1. **Nova Act cookbook** (`references/nova-act-cookbook.md`) - Best practices, workflow patterns, and safety guidelines (automatically loaded at test start)
2. **Adaptive test orchestrator** (`run_adaptive_test.py`) - Main execution script with workflow detection
3. **Dynamic strategy generator** (`scripts/dynamic_exploration.py`) - Generates workflow-appropriate test strategies
4. **Session management** (`scripts/nova_session.py`) - Nova Act wrapper
5. **Report generator** (`enhanced_report_generator.py`) - Auto-generated HTML reports

**Execution Flow:**

### CRITICAL: Check Dependencies First

**Before running ANY test, check if dependencies are installed:**

```bash
# Check if nova-act is installed
python3 -c "import nova_act" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Dependencies not installed. Please run:"
    echo "  pip3 install nova-act pydantic playwright"
    echo "  playwright install chromium"
    exit 1
fi

# Check API key
if ! grep -q '"apiKey":.*[^"]' ~/.openclaw/config/nova-act.json; then
    echo "⚠️  Please add your Nova Act API key to ~/.openclaw/config/nova-act.json"
    exit 1
fi
```

**Or use Python to check:**

```python
import sys

# Check if nova-act is installed
try:
    import nova_act
    print("✅ Dependencies already installed")
except ImportError:
    print("📦 Dependencies not installed. Please run:")
    print("   pip3 install nova-act pydantic playwright")
    print("   playwright install chromium")
    sys.exit(1)
```

### Running Tests (After Dependencies Confirmed)

When a user asks for usability testing:

```bash
# Find the skill directory
SKILL_DIR=~/.openclaw/skills/nova-act-usability

# Run the adaptive test script
python3 "$SKILL_DIR/scripts/run_adaptive_test.py" "https://example.com"

# This will:
# - Create nova_act_logs/ in current directory
# - Create test_results_adaptive.json in current directory
# - Create nova_act_usability_report.html in current directory
# - Provide 60-second status updates during test
```

### ⏱️ Timeout Guidance

**Recommended timeout: 30 minutes (1800 seconds)**

Full usability tests with 3 personas × 3 goals = 9 tests can take 10-20+ minutes depending on:
- Website load times (slow sites like media-heavy sports sites take longer)
- Nova Act API response times (each act() call takes 5-60 seconds)
- Network conditions

**Graceful shutdown:** If the test is interrupted (timeout, SIGTERM, SIGINT), it will:
1. Save all completed test results to `test_results_adaptive.json`
2. Generate a **partial report** clearly marked as incomplete
3. Show how many tests completed vs planned

**For shorter tests:** Use fewer personas or goals:
```python
# Quick test with 1 persona
personas = [{"name": "Test User", "archetype": "casual", ...}]
```

### What You (the AI) Need to Do:

1. **Check dependencies** (run the check above)
2. **If missing**: Tell user to run `pip3 install nova-act pydantic playwright && playwright install chromium`
3. **If present**: Extract the website URL from user's request
4. **Run the test** with the URL as argument
5. **Monitor progress** (status updates every 60 seconds)
6. **Share the report** viewing instructions with user

## Quick Start

**When user requests usability testing:**

```python
import subprocess
import os

# Get skill directory
skill_dir = os.path.expanduser("~/.openclaw/skills/nova-act-usability")
if not os.path.exists(skill_dir):
    # Try workspace location
    skill_dir = os.path.join(os.getcwd(), "nova-act-usability")

script_path = os.path.join(skill_dir, "scripts", "run_adaptive_test.py")

# Run test
result = subprocess.run(
    ["python3", script_path, "https://example.com"],
    env={**os.environ, "NOVA_ACT_SKIP_PLAYWRIGHT_INSTALL": "1"},
    capture_output=True,
    text=True
)

print(result.stdout)
```

## Detailed Workflow (Internal)

The adaptive test script (`run_adaptive_test.py`) handles:

### Step 1: Page Analysis
- Loads the page with Nova Act
- Extracts title, navigation, purpose
- Identifies key elements (docs, demo, pricing)

### Step 2: Contextual Persona Generation
- Creates personas based on what the page offers
- Developer persona if API/code focused
- Business persona for evaluation
- Beginner persona if demo available

### Step 3: Realistic Test Case Generation
- Top 3 use cases per persona
- Based on actual page content
- Matched to persona goals

### Step 4: Iterative Test Execution

For each persona + task combination:

```python
from scripts.nova_session import nova_session
from nova_act import BOOL_SCHEMA
import time

observations = []

with nova_session(website_url) as nova:
    start_time = time.time()
    
    # Initial navigation
    observations.append({
        "step": "navigate",
        "action": f"Loaded {website_url}",
        "success": True,
        "notes": "Initial page load"
    })
    
    # Execute task step-by-step (AI-orchestrated)
    # Break into small act() calls based on cookbook guidance
    
    # Example: "Find pricing information" task
    
    # Step 1: Look for pricing link
    nova.act("Look for a link or button for pricing, plans, or subscription")
    found = nova.act_get(
        "Is there a visible pricing or plans link?",
        schema=BOOL_SCHEMA
    )
    
    observations.append({
        "step": "find_pricing_link",
        "action": "Search for pricing navigation",
        "success": found.parsed_response,
        "notes": "Easy to find" if found.parsed_response else "Not immediately visible - UX friction"
    })
    
    if found.parsed_response:
        # Step 2: Navigate to pricing
        nova.act("Click on the pricing or plans link")
        
        # Step 3: Analyze pricing page
        is_clear = nova.act_get(
            "Is the pricing information clearly displayed with prices and features?",
            schema=BOOL_SCHEMA
        )
        
        observations.append({
            "step": "view_pricing",
            "action": "Accessed pricing page",
            "success": is_clear.parsed_response,
            "notes": "Clear pricing display" if is_clear.parsed_response else "Pricing unclear or confusing"
        })
    else:
        # Alternative path - try search
        nova.act("Look for a search function")
        # ... continue orchestrating
    
    duration = time.time() - start_time
    
    # Document overall task result
    task_success = all(obs["success"] for obs in observations if obs["success"] is not None)
    
    results.append({
        "persona": persona_name,
        "task": task_description,
        "success": task_success,
        "duration": duration,
        "observations": observations,
        "friction_points": [obs for obs in observations if not obs.get("success")]
    })
```

### Step 5: Pool and Analyze Results

After all tests:
1. Identify common friction points across personas
2. Note accessibility issues for low-tech personas
3. Flag efficiency problems (too many steps)
4. Document task failures (major UX issues)

### Step 6: Generate Report

```python
import json
from scripts.enhanced_report_generator import generate_enhanced_report

# Save results
with open("test_results_adaptive.json", "w") as f:
    json.dump(results, f, indent=2)

# Generate HTML report
report_path = generate_enhanced_report(
    page_analysis=page_analysis,
    results=test_results
)

print(f"Report: {report_path}")
```

## Key Principles

### Dynamic Task Decomposition

The AI should decide how to break down each task based on:
- Website complexity
- Persona's technical level
- Task nature (navigation vs data entry vs search)

**Low-tech persona example:**
```python
# More explicit, step-by-step
nova.act("Look for a button labeled 'Contact' or 'Contact Us'")
nova.act("Click on the Contact button")
result = nova.act_get("Is there a phone number or email address visible?")
```

**High-tech persona example:**
```python
# Test efficiency features
nova.act("Look for keyboard shortcuts or quick access features")
nova.act("Try to use search (Ctrl+K or Cmd+K)")
```

### Real-Time Observation

After EVERY `act()` call, analyze:
- Did it succeed?
- Was the UI element easy to find?
- Was the label clear?
- How many attempts needed?
- Any error messages?

Document friction immediately in observations.

### Persona-Aware Prompting

Adapt `act()` prompts to persona characteristics:
- **Elderly/low-tech:** Look for obvious, labeled buttons; read everything
- **Power users:** Try keyboard shortcuts, advanced features
- **Mobile users:** Test mobile responsiveness, touch targets
- **Screen reader users:** Test keyboard navigation, ARIA labels

## Resources

### `references/nova-act-cookbook.md`
**MUST READ before starting any test.** Contains best practices for:
- Effective act() prompting
- Task decomposition strategies
- Data extraction patterns
- Error handling
- Persona adaptation

### `references/persona-examples.md`
Template personas with detailed profiles:
- Tech-savvy millennial
- Elderly first-timer
- Busy professional
- Student/budget-conscious
- Accessibility-focused
- International/non-native speaker

### `scripts/nova_session.py`
Thin wrapper providing Nova Act session primitive:
```python
with nova_session(url, headless=True, logs_dir="./logs") as nova:
    nova.act("action")
    result = nova.act_get("query", schema=Schema)
```

### `scripts/enhanced_report_generator.py`
Compiles observations into HTML usability report with trace file links.

### `assets/report-template.html`
Professional HTML template for usability reports.

## ⚠️ IMPORTANT: First-Time Setup Required

**This skill requires dependencies that must be installed before use.**

### For AI Agents: Dependency Check

**ALWAYS check if dependencies are installed before running tests:**

```python
# Quick dependency check
try:
    import nova_act
    print("✅ Dependencies installed")
except ImportError:
    print("📦 Dependencies not installed. Please run:")
    print("   pip3 install nova-act pydantic playwright")
    print("   playwright install chromium")
    print("")
    print("This will take 2-3 minutes to download browsers (~300MB)")
```

### For Users: One-Time Setup

**Step 1: Install Python packages**
```bash
pip3 install nova-act pydantic playwright
```

**Step 2: Install Playwright browser**
```bash
playwright install chromium
```

**Step 3: Configure API key**
1. Get your Nova Act API key from [AWS Console](https://console.aws.amazon.com/)
2. Create config file:
```bash
mkdir -p ~/.openclaw/config
echo '{"apiKey": "your-key-here"}' > ~/.openclaw/config/nova-act.json
```
3. Replace `your-key-here` with your actual Nova Act API key

## Example: AI-Orchestrated Test

**User request:** "Test example.com for elderly users"

**AI orchestration:**

1. Read `references/nova-act-cookbook.md`
2. Read `references/persona-examples.md`
3. Generate elderly persona (Dorothy, 72, low tech proficiency)
4. Generate tasks:
   - "Find contact information"
   - "Read about services"
   - "Navigate to FAQ"
5. For each task, dynamically orchestrate Nova Act:
   - Start session
   - Execute small act() steps
   - Observe and analyze each result
   - Take notes on friction (small text, unclear labels, etc.)
   - Continue or adapt based on observations
6. Pool observations
7. Generate HTML report with findings and recommendations

**The AI decides every step.** The skill just provides tools and guidance.

## File Structure

```
nova-act-usability/
├── SKILL.md                          # This file
├── README.md                         # User documentation
├── skill.json                        # Skill manifest
├── scripts/
│   ├── run_adaptive_test.py          # Main orchestrator (accepts URL arg)
│   ├── nova_session.py               # Session wrapper
│   ├── enhanced_report_generator.py  # HTML report generator
│   └── trace_finder.py               # Extract trace file paths
├── references/
│   ├── nova-act-cookbook.md          # Best practices
│   └── persona-examples.md           # Template personas
└── assets/
    └── report-template.html          # HTML template

```

## Output Files (Created in Working Directory)

When you run a test, these files are created in your current working directory:

```
./
├── nova_act_logs/                    # Nova Act trace files
│   ├── act_<id>_output.html         # Session recordings
│   └── ...
├── test_results_adaptive.json        # Raw test results
└── nova_act_usability_report.html   # Final report
```

All paths are relative - works from any installation location!

---

## 中文说明

# Nova Act 可用性测试 v1.0.2

由 Amazon Nova Act 驱动、使用数字孪生角色进行的**AI 编排**可用性测试。

## ⚠️ 前置条件与凭据

**本技能需要 Amazon Nova Act API 密钥。**

| 要求 | 详情 |
|-------------|---------|
| **API 密钥** | 来自 [AWS Console](https://console.aws.amazon.com/) 的 Nova Act API 密钥 |
| **配置位置** | `~/.openclaw/config/nova-act.json` |
| **格式** | `{"apiKey": "your-nova-act-api-key-here"}` |
| **依赖项** | `pip3 install nova-act pydantic playwright` |
| **浏览器** | `playwright install chromium`（约 300MB 下载） |

## 🔒 数据与隐私声明

**本技能访问的内容：**
- **读取：** `~/.openclaw/config/nova-act.json`（你的 API 密钥）
- **写入：** `./nova_act_logs/`（含截图的追踪文件）、`./test_results_adaptive.json`、`./nova_act_usability_report.html`

**追踪文件包含的内容：**
- 每个访问页面的截图
- 完整的页面内容（HTML、文本）
- 浏览器操作与 AI 决策

**建议：**
- 仅在**非生产**或**测试环境**中运行测试
- 注意追踪文件可能捕获被测页面上可见的 **PII 或敏感数据**
- 若追踪文件包含敏感内容，使用后请审查/删除
- 对于不可信站点，考虑在**沙箱环境**（容器/虚拟机）中运行

---

## 功能特性

**代理驱动的解释**：脚本不再解释响应。你（代理）必须：
1. 运行测试脚本 → 收集原始数据
2. 读取 JSON → 解释每个 `raw_response`
3. 设置 `goal_achieved` 与 `overall_success`
4. 生成报告

没有硬编码的正则。没有额外的 API 调用。执行工作的代理已经在运行。

## 快速开始（面向 AI 代理）

**当用户要求测试某个网站时，你（AI 代理）必须完成全部 4 个阶段：**

| 阶段 | 发生什么 | 由谁执行 |
|-------|--------------|-------------|
| 1. 设置 | 生成角色、运行测试脚本 | 代理 + 脚本 |
| 2. 收集 | 脚本捕获 Nova Act 原始响应 | 脚本 |
| 3. 解释 | 读取 JSON，为每一步确定 goal_achieved | **代理** |
| 4. 报告 | 用解释后的结果生成 HTML 报告 | 代理 |

**⚠️ 脚本不会解释响应，也不会生成最终报告。你必须执行第 3-4 阶段。**

### 🎯 推荐：由 AI 代理生成角色

**你本身就是 AI（Claude）—— 用你的智能来生成有上下文的角色！**

```python
import subprocess
import os
import sys
import json
import tempfile

# Step 1: Check dependencies
try:
    import nova_act
    print("✅ Dependencies ready")
except ImportError:
    print("📦 Dependencies not installed. Please run:")
    print("   pip3 install nova-act pydantic playwright")
    print("   playwright install chromium")
    sys.exit(1)

# Step 2: Verify Nova Act API key
config_file = os.path.expanduser("~/.openclaw/config/nova-act.json")
with open(config_file, 'r') as f:
    config = json.load(f)
    if config.get('apiKey') == 'your-nova-act-api-key-here':
        print(f"⚠️  Please add your Nova Act API key to {config_file}")
        sys.exit(1)

# Step 3: YOU (the AI agent) generate personas
# Example for https://www.pgatour.com/ (golf tournament site)
website_url = "https://www.pgatour.com/"

personas = [
    {
        "name": "Marcus Chen",
        "archetype": "tournament_follower",
        "age": 42,
        "tech_proficiency": "high",
        "description": "Avid golf fan who follows multiple tours and tracks player stats",
        "goals": [
            "Check current tournament leaderboard",
            "View recent tournament results",
            "Track favorite player performance"
        ]
    },
    {
        "name": "Dorothy Williams",
        "archetype": "casual_viewer",
        "age": 68,
        "tech_proficiency": "low",
        "description": "Occasional golf viewer who watches major tournaments",
        "goals": [
            "Find when the next tournament is",
            "See who won recently",
            "Understand how to watch online"
        ]
    }
]

# Step 4: Save personas and run test
with tempfile.NamedTemporaryFile(mode='w', suffix='.json', delete=False) as f:
    json.dump(personas, f, indent=2)
    personas_file = f.name

skill_dir = os.path.expanduser("~/.openclaw/skills/nova-act-usability")
test_script = os.path.join(skill_dir, "scripts", "run_adaptive_test.py")

# Run with AI-generated personas
subprocess.run([sys.executable, test_script, website_url, personas_file])

# Clean up temp file
os.unlink(personas_file)
```

**角色模板：**
```json
{
  "name": "FirstName LastName",
  "archetype": "descriptive_identifier",
  "age": 30,
  "tech_proficiency": "low|medium|high",
  "description": "One sentence about who they are",
  "goals": [
    "First goal relevant to this website",
    "Second goal relevant to this website",
    "Third goal relevant to this website"
  ]
}
```

### 📝 备选方案：简单的自定义角色

如果用户指定了角色描述，将其作为字符串传入：

```python
# User: "Test PGA Tour site as a golf enthusiast"
website_url = "https://www.pgatour.com/"
user_persona = "golf enthusiast who follows tournaments closely"

subprocess.run([sys.executable, test_script, website_url, user_persona])
# Script will parse this and create personas automatically
```

### ⚠️ 兜底方案：自动生成（不推荐）

让脚本根据基本类别关键字猜测角色：

```python
# Generic, less contextual personas
subprocess.run([sys.executable, test_script, website_url])
```

### 为什么应该由你来生成角色

**✅ 优势：**
- **更好的上下文：** 你拥有完整的对话历史和领域知识
- **更聪明的推断：** 你可以分析 URL、行业和用户意图
- **无重复 API 调用：** 你本身就是 Claude —— 不要再调用一次自己！
- **用户偏好：** 你可以根据陈述的偏好进行调整
- **澄清式提问：** 你可以向用户询问目标受众

**❌ 应避免的事：**
- 不要让 Python 脚本自行进行 Claude API 调用（浪费）
- 不要依赖通用的兜底角色（不够准确）
- 不要跳过角色生成（会损害测试质量）

### 💡 角色生成提示

**分析网站：**
- **URL 域名：** `.gov` → 公民，`.edu` → 学生/教职工
- **关键字：** "shop" → 购物者，"book" → 旅客，"play" → 玩家
- **行业：** 高尔夫 → 球迷/球员，银行 → 客户/企业

**创建多样化的角色：**
- 混合经验水平（初学者、中级、专家）
- 混合技术熟练度（低、中、高）
- 混合年龄段（年轻、中年、老年）
- 混合动机（随意、专业、热情）

**生成现实的目标：**
- 针对网站的用途
- 可执行且可衡量
- 匹配角色的特征

**按行业举例：**
- **电商：** bargain_hunter、comparison_shopper、impulse_buyer
- **新闻：** daily_reader、topic_follower、casual_browser
- **体育：** die_hard_fan、casual_viewer、stats_tracker
- **旅游：** business_traveler、vacation_planner、deal_seeker
- **SaaS：** power_user、evaluator、beginner

## 用户调用

用户可以通过以下方式触发本技能：
- "Test the usability of [website URL]"
- "Run a usability test on [website URL]"
- "Generate a usability report for [website URL]"
- "Evaluate the UX of [website URL]"
- "Analyze [website URL] for usability issues"
- **新增：** "Test the booking flow on [website]"
- **新增：** "Test the checkout process on [e-commerce site]"
- **新增：** "Test posting workflow on [social media site]"

**AI 将自动：**
1. 加载 Nova Act 食谱以获取指导
2. 分析页面以理解它
3. 检测它是否为基于工作流的站点（预订、电商、社交等）
4. **生成有上下文的角色：**
   - 若指定了自定义角色 → 创建匹配该描述的角色
   - 若未指定自定义角色 → 使用 Claude AI 推断 3 种最合理的真实用户类型
   - 若 AI 不可用，则回退到基于类别的角色
5. 创建现实的测试用例（必要时包含完整工作流）
6. 用 Nova Act 运行自适应、迭代式的测试
7. **新增：** 在产生实质性影响的操作（付款、发布、创建账户）前应用安全停止
8. 生成带追踪链接的完整 HTML 报告
9. 提供查看说明

## 工作流测试

**本版本新增：** 该技能现在测试完整的用户旅程，而不仅仅是查找信息！

### 支持的工作流

**电商：**
- 商品搜索 → 加入购物车 → 结账 → **在付款前停止**

**机票/酒店预订：**
- 搜索 → 选择 → 填写详情 → **在预订前停止**

**社交媒体：**
- 创建帖子 → 添加内容 → **在发布前停止**

**账户注册：**
- 填写注册表 → **在最终提交前停止**

**表单提交：**
- 填写表单 → **在提交前停止**

### 安全保证

该技能**绝不会：**
- 完成实际购买
- 创建真实账户
- 公开发帖
- 发送邮件/消息
- 订阅新闻通讯
- 执行任何具有金钱/法律/声誉影响的操作

该技能**始终会：**
- 测试到（但不包括）最终操作
- 验证最终按钮存在且可访问
- 在观察记录中记录安全停止

## 🧠 代理分析（关键）

**你（AI 代理）必须分析测试结果！** 脚本收集原始响应，但不对其进行解释。

### 为什么需要代理分析？

脚本返回的是 Nova Act 原始响应，例如：
- `"No"` —— 有定价链接吗？
- `"I don't see any documentation"` —— 有文档吗？
- `"Amazon Nova Act"` —— 标题是什么？

**你必须判断每个响应是否意味着目标已达成：**

| 响应 | 目标是否达成？ |
|----------|---------------|
| `"No"` | ❌ 未达成 |
| `"I don't see..."` | ❌ 未达成 |
| `"Not found"` | ❌ 未达成 |
| `"Yes, I found..."` | ✅ 已达成 |
| `"Amazon Nova Act"`（内容） | ✅ 已达成 |
| `"The pricing is $29/mo"` | ✅ 已达成 |

### 结果数据结构

测试脚本运行后，读取 JSON 结果。每一步包含：

```json
{
    "step_name": "check_nav_for_pricing",
    "prompt": "Is there a pricing link in the navigation?",
    "expected_outcome": "Find pricing in navigation",
    "raw_response": "No",
    "api_success": true,
    "needs_agent_analysis": true,
    "attempts": [
        {
            "prompt": "Is there a pricing link in the navigation?",
            "response": "No",
            "approach": "original"
        }
    ]
}
```

**你需要分析的关键字段：**
- `raw_response`：实际的 Nova Act 响应 —— 由你判断其含义
- `api_success`：API 调用是否成功？（由脚本处理）
- `needs_agent_analysis`：始终为 `true` —— 提示你去解释
- `attempts`：所有尝试（脚本最多尝试 3 种备选方法）

### 如何分析

**对于每一步，判断：**
1. `goal_achieved`：响应是否表明成功或失败？
2. `friction_level`：难度如何？（attempts.length > 1 = 存在摩擦）
3. `observations`：来自响应的 UX 洞察

**分析示例：**

```
Step 1: "Is there a pricing link?" 
  → Response: "No" (1 attempt)
  → Goal achieved: NO (explicit negative)
  → Friction: HIGH (not discoverable)

Step 2: "What is the headline?" 
  → Response: "Amazon Nova Act" (1 attempt)
  → Goal achieved: YES (actual content)
  → Friction: LOW (immediately visible)

Step 3: "Find documentation" 
  → Response: "I found a docs link in the footer" (3 attempts)
  → Goal achieved: YES (found eventually)
  → Friction: MEDIUM (required multiple approaches)
```

### 辅助函数（用于脚本集成）

如果你想要结构化提示，`response_interpreter.py` 提供了辅助函数：

```python
from scripts.response_interpreter import (
    format_for_agent_analysis,
    create_agent_prompt_for_interpretation,
    create_agent_prompt_for_alternative
)

# Format all results for analysis
formatted = format_for_agent_analysis(results)

# Get interpretation prompt for one step
prompt = create_agent_prompt_for_interpretation(step_result)

# Get retry prompt when goal not achieved  
retry_prompt = create_agent_prompt_for_alternative(
    original_prompt="Is there a pricing link?",
    failed_response="No",
    attempt_number=2
)
```

### 完整分析工作流（强制）

**脚本不会自动生成最终报告。** 你（代理）必须：

1. **运行测试脚本** → 输出含原始数据的 `test_results_adaptive.json`
2. **将 JSON 读入**你的上下文
3. **解释每一步** → 根据 `raw_response` 设置 `goal_achieved: true/false`
4. **设置整体成功** → 在每个测试上设置 `overall_success: true/false`
5. **保存更新后的 JSON**
6. **用解释后的结果调用报告生成器**

**供代理执行的分步代码：**

```python
import json
import os
import sys

# Add skill scripts to path
sys.path.insert(0, os.path.expanduser("~/.openclaw/skills/nova-act-usability/scripts"))
from enhanced_report_generator import generate_enhanced_report

# 1. Read raw results
with open('test_results_adaptive.json', 'r') as f:
    results = json.load(f)

# 2. YOU (the agent) interpret each step
for test in results:
    goals_achieved = 0
    for step in test.get('steps', []):
        raw = step.get('raw_response', '')
        
        # AGENT INTERPRETS: Does this response indicate goal was achieved?
        # You decide based on the response content and expected outcome
        # Example interpretations:
        #   "No" → goal_achieved = False
        #   "Leaderboard, News, Schedule, Players" → goal_achieved = True (content found)
        #   "Yes" → goal_achieved = True
        #   "I don't see any..." → goal_achieved = False
        
        step['goal_achieved'] = ???  # YOU set this based on your interpretation
        if step['goal_achieved']:
            goals_achieved += 1
    
    # 3. Set overall success (e.g., >= 50% goals achieved)
    total = len(test.get('steps', []))
    test['goals_achieved'] = goals_achieved
    test['overall_success'] = (goals_achieved / total >= 0.5) if total > 0 else False

# 4. Save interpreted results
with open('test_results_adaptive.json', 'w') as f:
    json.dump(results, f, indent=2)

# 5. Generate report with interpreted data
page_analysis = {
    'title': '...',  # From your earlier analysis
    'purpose': '...',
    'navigation': [...]
}
all_traces = []
for r in results:
    all_traces.extend(r.get('trace_files', []))

report_path = generate_enhanced_report(page_analysis, results, all_traces)
print(f"Report: {report_path}")
```

**为什么必须由代理来解释：**
- 没有硬编码的正则或模式匹配
- 你理解上下文（针对这个特定问题，"Yes" 意味着什么）
- 你能够对部分成功、边界情况进行推理
- 没有重复的 Claude API 调用 —— 你已经在运行了！

## ⚠️ 关键：保持 Nova Act 提示简单

**Nova Act 是一个浏览器自动化工具，而非推理引擎。**

Claude 代理（你）负责所有推理：
- 根据角色决定测试什么
- 结果是好是坏
- UX 含义是什么

Nova Act 只负责：
- 点击、输入、滚动
- 报告它所看到的内容

### ❌ 错误：让 Nova Act 进行推理

```python
# DON'T ask Nova Act to think about personas
nova.act("As a beginner user, can you easily find the documentation?")
nova.act("Would a business professional find the pricing clear?")
nova.act("Is this task accomplishable for someone with low technical skills?")
```

### ✅ 正确：简单、直接的浏览器命令

```python
# Simple browser actions
nova.act("Click the Documentation link in the navigation")
nova.act("Find and click a link containing 'Pricing'")
nova.act_get("What text is displayed in the main heading?")
nova.act_get("List the navigation menu items visible on this page")
```

### 正确的工作流

1. **代理**（你）根据角色决定测试什么："Dorothy 68 岁，技术能力低 —— 她想知道如何在线观看高尔夫"
2. **代理**生成简单的 Nova Act 提示："点击导航中的 'Watch & Listen'"
3. **Nova Act** 执行浏览器任务并返回原始结果："已点击 Watch & Listen，现在位于视频页面"
4. **代理**解释结果："Dorothy 会觉得这令人困惑，因为选项不清晰……"

## 工作原理

**你（AI）是编排者。** 本技能提供：
1. **Nova Act 食谱**（`references/nova-act-cookbook.md`）—— 最佳实践、工作流模式和安全准则（在测试开始时自动加载）
2. **自适应测试编排器**（`run_adaptive_test.py`）—— 带工作流检测的主执行脚本
3. **动态策略生成器**（`scripts/dynamic_exploration.py`）—— 生成适合工作流的测试策略
4. **会话管理**（`scripts/nova_session.py`）—— Nova Act 封装
5. **报告生成器**（`enhanced_report_generator.py`）—— 自动生成的 HTML 报告

**执行流程：**

### 关键：先检查依赖项

**在运行任何测试之前，检查依赖项是否已安装：**

```bash
# Check if nova-act is installed
python3 -c "import nova_act" 2>/dev/null
if [ $? -ne 0 ]; then
    echo "Dependencies not installed. Please run:"
    echo "  pip3 install nova-act pydantic playwright"
    echo "  playwright install chromium"
    exit 1
fi

# Check API key
if ! grep -q '"apiKey":.*[^"]' ~/.openclaw/config/nova-act.json; then
    echo "⚠️  Please add your Nova Act API key to ~/.openclaw/config/nova-act.json"
    exit 1
fi
```

**或使用 Python 检查：**

```python
import sys

# Check if nova-act is installed
try:
    import nova_act
    print("✅ Dependencies already installed")
except ImportError:
    print("📦 Dependencies not installed. Please run:")
    print("   pip3 install nova-act pydantic playwright")
    print("   playwright install chromium")
    sys.exit(1)
```

### 运行测试（在确认依赖项之后）

当用户请求可用性测试时：

```bash
# Find the skill directory
SKILL_DIR=~/.openclaw/skills/nova-act-usability

# Run the adaptive test script
python3 "$SKILL_DIR/scripts/run_adaptive_test.py" "https://example.com"

# This will:
# - Create nova_act_logs/ in current directory
# - Create test_results_adaptive.json in current directory
# - Create nova_act_usability_report.html in current directory
# - Provide 60-second status updates during test
```

### ⏱️ 超时指南

**推荐超时：30 分钟（1800 秒）**

使用 3 个角色 × 3 个目标 = 9 个测试的完整可用性测试可能需要 10-20 分钟以上，具体取决于：
- 网站加载时间（媒体内容密集的体育站点等慢站点耗时更长）
- Nova Act API 响应时间（每个 act() 调用需要 5-60 秒）
- 网络状况

**优雅关闭：** 如果测试被中断（超时、SIGTERM、SIGINT），它会：
1. 将所有已完成的测试结果保存到 `test_results_adaptive.json`
2. 生成一份明确标记为不完整的**部分报告**
3. 显示已完成的测试数量与计划数量之比

**对于更短的测试：** 使用更少的角色或目标：
```python
# Quick test with 1 persona
personas = [{"name": "Test User", "archetype": "casual", ...}]
```

### 你（AI）需要做什么：

1. **检查依赖项**（运行上面的检查）
2. **若缺失**：让用户运行 `pip3 install nova-act pydantic playwright && playwright install chromium`
3. **若存在**：从用户请求中提取网站 URL
4. **运行测试**，将 URL 作为参数
5. **监控进度**（每 60 秒状态更新）
6. **与用户分享报告**查看说明

## 快速开始

**当用户请求可用性测试时：**

```python
import subprocess
import os

# Get skill directory
skill_dir = os.path.expanduser("~/.openclaw/skills/nova-act-usability")
if not os.path.exists(skill_dir):
    # Try workspace location
    skill_dir = os.path.join(os.getcwd(), "nova-act-usability")

script_path = os.path.join(skill_dir, "scripts", "run_adaptive_test.py")

# Run test
result = subprocess.run(
    ["python3", script_path, "https://example.com"],
    env={**os.environ, "NOVA_ACT_SKIP_PLAYWRIGHT_INSTALL": "1"},
    capture_output=True,
    text=True
)

print(result.stdout)
```

## 详细工作流（内部）

自适应测试脚本（`run_adaptive_test.py`）负责处理：

### 步骤 1：页面分析
- 用 Nova Act 加载页面
- 提取标题、导航、用途
- 识别关键元素（文档、演示、定价）

### 步骤 2：上下文化角色生成
- 根据页面所提供的内容创建角色
- 若以 API/代码为重点，则生成开发者角色
- 用于评估的业务角色
- 若有演示，则生成初学者角色

### 步骤 3：现实测试用例生成
- 每个角色的前 3 个用例
- 基于实际页面内容
- 与角色目标相匹配

### 步骤 4：迭代式测试执行

对于每个角色 + 任务组合：

```python
from scripts.nova_session import nova_session
from nova_act import BOOL_SCHEMA
import time

observations = []

with nova_session(website_url) as nova:
    start_time = time.time()
    
    # Initial navigation
    observations.append({
        "step": "navigate",
        "action": f"Loaded {website_url}",
        "success": True,
        "notes": "Initial page load"
    })
    
    # Execute task step-by-step (AI-orchestrated)
    # Break into small act() calls based on cookbook guidance
    
    # Example: "Find pricing information" task
    
    # Step 1: Look for pricing link
    nova.act("Look for a link or button for pricing, plans, or subscription")
    found = nova.act_get(
        "Is there a visible pricing or plans link?",
        schema=BOOL_SCHEMA
    )
    
    observations.append({
        "step": "find_pricing_link",
        "action": "Search for pricing navigation",
        "success": found.parsed_response,
        "notes": "Easy to find" if found.parsed_response else "Not immediately visible - UX friction"
    })
    
    if found.parsed_response:
        # Step 2: Navigate to pricing
        nova.act("Click on the pricing or plans link")
        
        # Step 3: Analyze pricing page
        is_clear = nova.act_get(
            "Is the pricing information clearly displayed with prices and features?",
            schema=BOOL_SCHEMA
        )
        
        observations.append({
            "step": "view_pricing",
            "action": "Accessed pricing page",
            "success": is_clear.parsed_response,
            "notes": "Clear pricing display" if is_clear.parsed_response else "Pricing unclear or confusing"
        })
    else:
        # Alternative path - try search
        nova.act("Look for a search function")
        # ... continue orchestrating
    
    duration = time.time() - start_time
    
    # Document overall task result
    task_success = all(obs["success"] for obs in observations if obs["success"] is not None)
    
    results.append({
        "persona": persona_name,
        "task": task_description,
        "success": task_success,
        "duration": duration,
        "observations": observations,
        "friction_points": [obs for obs in observations if not obs.get("success")]
    })
```

### 步骤 5：汇集并分析结果

所有测试完成后：
1. 识别各角色间的共同摩擦点
2. 记录低技术角色的可访问性问题
3. 标记效率问题（步骤过多）
4. 记录任务失败（重大 UX 问题）

### 步骤 6：生成报告

```python
import json
from scripts.enhanced_report_generator import generate_enhanced_report

# Save results
with open("test_results_adaptive.json", "w") as f:
    json.dump(results, f, indent=2)

# Generate HTML report
report_path = generate_enhanced_report(
    page_analysis=page_analysis,
    results=test_results
)

print(f"Report: {report_path}")
```

## 关键原则

### 动态任务分解

AI 应根据以下因素决定如何分解每个任务：
- 网站复杂度
- 角色的技术水平
- 任务性质（导航 vs 数据录入 vs 搜索）

**低技术角色示例：**
```python
# More explicit, step-by-step
nova.act("Look for a button labeled 'Contact' or 'Contact Us'")
nova.act("Click on the Contact button")
result = nova.act_get("Is there a phone number or email address visible?")
```

**高技术角色示例：**
```python
# Test efficiency features
nova.act("Look for keyboard shortcuts or quick access features")
nova.act("Try to use search (Ctrl+K or Cmd+K)")
```

### 实时观察

在每次 `act()` 调用之后，分析：
- 它成功了吗？
- UI 元素容易找到吗？
- 标签清晰吗？
- 需要多少次尝试？
- 有任何错误消息吗？

立即在观察记录中记录摩擦。

### 角色感知的提示

根据角色特征调整 `act()` 提示：
- **老年/低技术：** 寻找明显、带标签的按钮；阅读所有内容
- **高级用户：** 尝试键盘快捷键、高级功能
- **移动用户：** 测试移动响应式、触摸目标
- **屏幕阅读器用户：** 测试键盘导航、ARIA 标签

## 资源

### `references/nova-act-cookbook.md`
**在开始任何测试前必读。** 包含以下方面的最佳实践：
- 有效的 act() 提示
- 任务分解策略
- 数据提取模式
- 错误处理
- 角色适配

### `references/persona-examples.md`
带详细档案的模板角色：
- 精通技术的千禧一代
- 老年初次使用者
- 忙碌的专业人士
- 学生/注重预算者
- 注重可访问性者
- 国际/非母语使用者

### `scripts/nova_session.py`
提供 Nova Act 会话原语的轻量封装：
```python
with nova_session(url, headless=True, logs_dir="./logs") as nova:
    nova.act("action")
    result = nova.act_get("query", schema=Schema)
```

### `scripts/enhanced_report_generator.py`
将观察记录编译成带追踪文件链接的 HTML 可用性报告。

### `assets/report-template.html`
用于可用性报告的专业 HTML 模板。

## ⚠️ 重要：需要首次设置

**本技能需要在使用前安装依赖项。**

### 面向 AI 代理：依赖项检查

**在运行测试前始终检查依赖项是否已安装：**

```python
# Quick dependency check
try:
    import nova_act
    print("✅ Dependencies installed")
except ImportError:
    print("📦 Dependencies not installed. Please run:")
    print("   pip3 install nova-act pydantic playwright")
    print("   playwright install chromium")
    print("")
    print("This will take 2-3 minutes to download browsers (~300MB)")
```

### 面向用户：一次性设置

**步骤 1：安装 Python 包**
```bash
pip3 install nova-act pydantic playwright
```

**步骤 2：安装 Playwright 浏览器**
```bash
playwright install chromium
```

**步骤 3：配置 API 密钥**
1. 从 [AWS Console](https://console.aws.amazon.com/) 获取你的 Nova Act API 密钥
2. 创建配置文件：
```bash
mkdir -p ~/.openclaw/config
echo '{"apiKey": "your-key-here"}' > ~/.openclaw/config/nova-act.json
```
3. 将 `your-key-here` 替换为你的实际 Nova Act API 密钥

## 示例：AI 编排的测试

**用户请求：** "Test example.com for elderly users"

**AI 编排：**

1. 阅读 `references/nova-act-cookbook.md`
2. 阅读 `references/persona-examples.md`
3. 生成老年角色（Dorothy，72 岁，低技术熟练度）
4. 生成任务：
   - "Find contact information"
   - "Read about services"
   - "Navigate to FAQ"
5. 对每个任务，动态编排 Nova Act：
   - 启动会话
   - 执行小的 act() 步骤
   - 观察并分析每个结果
   - 记录摩擦（小字体、不清晰的标签等）
   - 根据观察继续或调整
6. 汇集观察
7. 生成带发现与建议的 HTML 报告

**AI 决定每一步。** 该技能只提供工具和指导。

## 文件结构

```
nova-act-usability/
├── SKILL.md                          # This file
├── README.md                         # User documentation
├── skill.json                        # Skill manifest
├── scripts/
│   ├── run_adaptive_test.py          # Main orchestrator (accepts URL arg)
│   ├── nova_session.py               # Session wrapper
│   ├── enhanced_report_generator.py  # HTML report generator
│   └── trace_finder.py               # Extract trace file paths
├── references/
│   ├── nova-act-cookbook.md          # Best practices
│   └── persona-examples.md           # Template personas
└── assets/
    └── report-template.html          # HTML template

```

## 输出文件（在工作目录中创建）

当你运行测试时，这些文件会在你当前的工作目录中创建：

```
./
├── nova_act_logs/                    # Nova Act trace files
│   ├── act_<id>_output.html         # Session recordings
│   └── ...
├── test_results_adaptive.json        # Raw test results
└── nova_act_usability_report.html   # Final report
```

所有路径都是相对路径 —— 在任何安装位置都能工作！
