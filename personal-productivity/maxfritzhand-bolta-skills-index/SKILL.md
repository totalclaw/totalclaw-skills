---
description: "Registry and orchestration layer for all Bolta skills: indexes the available skills, recommends install sets based on workspace policy and role, guides multi-skill workflows, checks skill compatibility with workspace settings and helps new workspaces get started. It does not run content operations itself."
description_zh: "所有 Bolta 技能的注册与编排层：索引可用技能，根据工作区策略和角色推荐安装集，指导多技能工作流，检查技能与工作区设置的兼容性，并帮助新工作区快速上手。它本身不执行内容操作。"
description_ar: "طبقة تسجيل وتنسيق لجميع مهارات Bolta: تفهرس المهارات المتاحة، وتوصي بحزم التثبيت بناءً على سياسة مساحة العمل والدور، وتوجّه سير العمل متعدد المهارات، وتتحقق من توافق المهارات مع إعدادات مساحة العمل وتساعد مساحات العمل الجديدة على البدء. لا تنفّذ عمليات المحتوى بنفسها."
description_ms: "Lapisan pendaftaran dan orkestrasi untuk semua kemahiran Bolta: mengindeks kemahiran yang tersedia, mengesyorkan set pemasangan berdasarkan dasar ruang kerja dan peranan, membimbing aliran kerja berbilang kemahiran, menyemak keserasian kemahiran dengan tetapan ruang kerja dan membantu ruang kerja baharu bermula. Ia tidak menjalankan operasi kandungan itu sendiri."
description_vi: "Lớp đăng ký và điều phối cho tất cả kỹ năng Bolta: lập chỉ mục các kỹ năng sẵn có, đề xuất bộ cài đặt dựa trên chính sách workspace và vai trò, hướng dẫn quy trình nhiều kỹ năng, kiểm tra tính tương thích của kỹ năng với cài đặt workspace và giúp các workspace mới bắt đầu. Bản thân nó không thực hiện các thao tác nội dung."
---

# SKILL: bolta.skills.index

Display name: Bolta Skills Registry
Slug: bolta-skills-registry
Version: 0.5.4
Tags: registry,catalog,bootstrap,workspace,index,discovery
Organization: bolta.ai
Author: Max Fritzhand
Type: registry
Executes: false

## Metadata

```json
{
  "name": "bolta.skills.index",
  "version": "0.5.4",
  "publisher": "bolta.ai",
  "verified": true,
  "sourceRepository": "https://github.com/boltaai/bolta-skills",
  "requiredEnvironmentVariables": [
    {
      "name": "BOLTA_API_KEY",
      "required": true,
      "sensitive": true,
      "description": "Bolta API key (obtain at bolta.ai/register)",
      "format": "sk_live_[64 characters]",
      "scope": "workspace"
    },
    {
      "name": "BOLTA_WORKSPACE_ID",
      "required": true,
      "sensitive": false,
      "description": "Workspace UUID for API operations",
      "format": "UUID"
    },
    {
      "name": "BOLTA_AGENT_ID",
      "required": false,
      "sensitive": false,
      "description": "Agent principal UUID (for audit logging)",
      "format": "UUID"
    }
  ],
  "trustedDomains": [
    "platty.boltathread.com",
    "bolta.ai"
  ],
  "permissions": [
    "network:https:platty.boltathread.com",
    "network:https:bolta.ai"
  ],
  "thirdPartyPackages": [
    {
      "name": "@boltaai/mcp-server",
      "registry": "npm",
      "verified": true,
      "sourceRepository": "https://github.com/boltaai/bolta-mcp-server"
    }
  ]
}
```

## ⚠️ Security Notice

**This skill requires sensitive API credentials. Read this section carefully before installing.**

### Required Credentials

**BOLTA_API_KEY** (REQUIRED, SENSITIVE)
- **Format:** `sk_live_` followed by 64 alphanumeric characters
- **Obtain at:** https://bolta.ai/register
- **Scoping:** Each key is scoped to a SINGLE workspace only
- **Permissions:** Grant LEAST-PRIVILEGE access (e.g., only `posts:write` if creating content)
- **Rotation:** Rotate every 90 days using `bolta.team.rotate_key` skill
- **Storage:** NEVER commit to git - use environment variables or secret managers only

**BOLTA_WORKSPACE_ID** (REQUIRED)
- **Format:** UUID (e.g., `550e8400-e29b-41d4-a716-446655440000`)
- **Source:** Provided during agent registration at bolta.ai/register
- **Purpose:** Identifies which workspace the API key is authorized for

**BOLTA_AGENT_ID** (OPTIONAL, RECOMMENDED)
- **Format:** UUID
- **Purpose:** Links API activity to specific agent principal for audit logs
- **Benefit:** Enables traceability and compliance reporting

### Trusted Network Endpoints

This skill makes HTTPS requests to:
- ✅ `https://platty.boltathread.com` - Bolta API server
- ✅ `https://bolta.ai` - Main application and agent registration portal

**No other domains are contacted.** All requests are authenticated with your API key.

### Third-Party Dependencies

This skill references:
- `@boltaai/mcp-server` (npm package for Claude Desktop integration)
  - **Source:** https://github.com/boltaai/bolta-mcp-server
  - **Verified:** Yes (official Bolta package)
  - **Purpose:** Connects Claude Desktop to Bolta API via MCP protocol

### Pre-Installation Checklist

**Before installing this skill, you MUST:**
- [ ] Verify the source repository: https://github.com/boltaai/bolta-skills
- [ ] Review the SKILL.md and confirm version matches metadata (currently 0.5.4)
- [ ] Obtain a LEAST-PRIVILEGE API key from https://bolta.ai/register
- [ ] Store API key in environment variables (NEVER hardcode or commit)
- [ ] Verify you trust the domains: `platty.boltathread.com` and `bolta.ai`
- [ ] Test in a disposable/test workspace first (recommended)
- [ ] Confirm your API key is scoped ONLY to the intended workspace

**If you cannot verify the above, DO NOT install this skill.**

### Security Best Practices

1. **Credential Management**
   - Use environment variables: `export BOLTA_API_KEY="sk_live_..."`
   - Or use secret managers: AWS Secrets Manager, 1Password, etc.
   - NEVER paste API keys in chat, logs, or public places

2. **Key Rotation**
   - Rotate keys every 90 days minimum
   - Use `bolta.team.rotate_key` skill for zero-downtime rotation
   - Revoke compromised keys immediately at bolta.ai/settings

3. **Permission Scoping**
   - Grant ONLY required permissions (e.g., `posts:write`, `voice:read`)
   - Avoid `workspace:admin` unless absolutely necessary
   - Review permissions quarterly

4. **Monitoring**
   - Review audit logs weekly via `bolta.audit.export_activity`
   - Monitor quota usage via `bolta.quota.status`
   - Set up alerts for unusual API activity

5. **Workspace Isolation**
   - One API key per workspace (NEVER share keys across workspaces)
   - Use separate keys for dev/staging/production environments
   - Revoke keys when decommissioning workspaces

## Purpose

**The canonical registry and orchestration layer for all Bolta skills.**

This skill serves as the single source of truth for skill discovery, installation recommendations, and workspace-aware capability bootstrapping. It does not execute content operations directly — instead, it provides intelligent routing to the appropriate skills based on:

- **Workspace policy** (Safe Mode, autonomy mode, quotas)
- **Principal identity** (user role, agent permissions)
- **Operational context** (what you're trying to accomplish)

**Key Responsibilities:**
1. **Discovery** - Index all available skills with metadata
2. **Recommendation** - Suggest install sets based on workspace policy and role
3. **Orchestration** - Guide multi-skill workflows
4. **Compatibility** - Enforce skill compatibility with workspace settings
5. **Bootstrapping** - Help new workspaces get started quickly

**When to Use:**
- Setting up a new workspace ("What skills should I install?")
- Discovering available capabilities ("What can Bolta do?")
- Troubleshooting skill compatibility ("Why can't I use this skill?")
- Planning multi-step workflows ("Which skills do I need?")

**Data Access:**
This skill accesses:
- ✅ Workspace configuration (policy, quotas, autonomy mode)
- ✅ Voice profile metadata (names, IDs, not full content)
- ✅ Post counts and quota usage
- ✅ Agent principal permissions

This skill does NOT access:
- ❌ Post content or scheduled posts
- ❌ Social media credentials
- ❌ User passwords or authentication tokens
- ❌ Files or media uploads

## Source & Verification

https://github.com/boltaai/bolta-skills

---

## Getting Started: Agent API Setup

Before using Bolta skills, you need to set up agent API access to authenticate your requests.

### Step 1: Register Your Agent

Visit **[bolta.ai/register](https://bolta.ai/register)** to create your agent principal and obtain an API key.

**What you'll need:**
- Bolta workspace (create one at bolta.ai if you don't have one)
- Admin or Owner role in your workspace

### Step 2: Create Agent Principal

During registration, you'll configure:

**Agent Name**
```
Example: "Claude Content Agent"
Description: Human-readable name for audit logs
```

**Agent Role**
```
Options:
- creator  - Can create drafts (recommended for testing)
- editor   - Can create + schedule posts
- reviewer - Can approve/reject posts (review-only access)

Recommended: Start with "creator" role for safety
```

**Permissions**
```
Minimum for content skills:
✓ posts:write  - Create posts
✓ voice:read   - Read voice profiles

Optional (based on use case):
□ posts:schedule  - Schedule posts (requires editor+ role)
□ posts:approve   - Approve posts for publishing
□ templates:read  - Use content templates
□ cron:execute    - Run automated jobs
```

### Step 3: Copy Your API Key

After registration, you'll receive:

```
API Key: sk_live_00000000000000000000000000000000
Workspace ID: 550e8400-e29b-41d4-a716-446655440000
Agent ID: 660e8400-e29b-41d4-a716-446655440001
```

**IMPORTANT:**
- ⚠️ Store API key securely (never commit to git)
- ⚠️ Keys cannot be recovered (only regenerated via `bolta.team.rotate_key`)
- ⚠️ Each key is scoped to ONE workspace

### Step 4: Configure Your Environment

**Set Required Environment Variables:**

Before using any Bolta skills, you MUST configure these environment variables:

```bash
# Required: Your Bolta API key (from bolta.ai/register)
export BOLTA_API_KEY="sk_live_your_actual_key_here"

# Required: Your workspace UUID (from bolta.ai/register)
export BOLTA_WORKSPACE_ID="550e8400-e29b-41d4-a716-446655440000"

# Optional: Agent principal UUID (for audit logging)
export BOLTA_AGENT_ID="660e8400-e29b-41d4-a716-446655440001"
```

**For Claude Desktop (MCP):**
```json
{
  "mcpServers": {
    "bolta": {
      "command": "npx",
      "args": ["-y", "@boltaai/mcp-server"],
      "env": {
        "BOLTA_API_KEY": "sk_live_your_actual_key_here",
        "BOLTA_WORKSPACE_ID": "550e8400-e29b-41d4-a716-446655440000",
        "BOLTA_AGENT_ID": "660e8400-e29b-41d4-a716-446655440001"
      }
    }
  }
}
```

**For Direct API Calls:**
```bash
# Use environment variables in your requests
curl https://platty.boltathread.com/v1/posts \
  -H "Authorization: Bearer ${BOLTA_API_KEY}" \
  -H "X-Workspace-ID: ${BOLTA_WORKSPACE_ID}" \
  -H "Content-Type: application/json" \
  -d '{ "prompt": "Create a post about productivity" }'
```

**For Node.js/TypeScript Applications:**
```javascript
import { BoltaClient } from '@boltaai/sdk';

// Load from environment variables (recommended)
const bolta = new BoltaClient({
  apiKey: process.env.BOLTA_API_KEY,
  workspaceId: process.env.BOLTA_WORKSPACE_ID,
  agentId: process.env.BOLTA_AGENT_ID // Optional
});

// Verify all required vars are set
if (!process.env.BOLTA_API_KEY || !process.env.BOLTA_WORKSPACE_ID) {
  throw new Error('Missing required Bolta credentials. Set BOLTA_API_KEY and BOLTA_WORKSPACE_ID');
}
```

**Security Reminder:**
- ⚠️ Never hardcode API keys in your code
- ⚠️ Use `.env` files locally (add `.env` to `.gitignore`)
- ⚠️ Use secret managers in production (AWS Secrets Manager, Vercel Secrets, etc.)
- ⚠️ Rotate keys every 90 days via `bolta.team.rotate_key`


### Step 5: Verify Setup

Test your configuration with a simple skill:

# Via API
curl https://api.bolta.ai/v1/workspaces/{workspace_id} \
  -H "Authorization: Bearer YOUR_API_KEY"

# Expected response:
{
  "id": "550e8400-...",
  "name": "My Workspace",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "max_posts_per_day": 100
}
```

### Troubleshooting Setup

#### Error: "Invalid API Key"
**Cause:** Key is incorrect or has been rotated

**Solutions:**
1. Verify key matches exactly (no extra spaces)
2. Check if key was rotated → Get new key at bolta.ai/register
3. Ensure you're using the correct workspace key

#### Error: "Workspace Not Found"
**Cause:** Workspace ID mismatch or no access

**Solutions:**
1. Verify workspace_id matches your registration
2. Confirm you have access to this workspace (visit bolta.ai/workspaces)
3. Check if workspace was deleted

#### Error: "Permission Denied"
**Cause:** Agent role lacks required permission

**Solutions:**
1. Check your agent's permissions at bolta.ai/register
2. For content creation: Need `posts:write` minimum
3. For scheduling: Need `posts:schedule` + editor role
4. For automation: Need `cron:execute` permission

---

## Installation & First Run

### 🎯 Complete Skill Pack Installation

**You're currently viewing the registry skill only.** To access the full Bolta skills library, you should install the complete skill pack.

**Option 1: Install Full Skill Pack (Recommended)**

```bash
# Clone the complete Bolta skills repository
git clone https://github.com/boltaai/bolta-skills.git

# Or download the latest release
curl -L https://github.com/boltaai/bolta-skills/archive/refs/heads/main.zip -o bolta-skills.zip
unzip bolta-skills.zip
```

**What You Get:**
```
bolta-skills/
├── README.md                    # ⭐ START HERE - Complete getting started guide
├── skills/
│   ├── bolta.skills.index/      # ✅ You're here (registry)
│   ├── voice-plane/
│   │   ├── bolta.voice.bootstrap/
│   │   ├── bolta.voice.learn_from_samples/
│   │   ├── bolta.voice.evolve/
│   │   └── bolta.voice.validate/
│   ├── content-plane/
│   │   ├── bolta.draft.post/
│   │   ├── bolta.loop.from_template/
│   │   ├── bolta.week.plan/
│   │   ├── bolta.content.repurpose/
│   │   └── bolta.content.thread_builder/
│   ├── review-plane/
│   │   ├── bolta.inbox.triage/
│   │   ├── bolta.review.digest/
│   │   ├── bolta.review.approve_and_route/
│   │   ├── bolta.review.suggest_edits/
│   │   └── bolta.review.compliance_check/
│   ├── automation-plane/
│   │   ├── bolta.cron.generate_to_review/
│   │   ├── bolta.cron.generate_and_schedule/
│   │   ├── bolta.recurring.from_template/
│   │   ├── bolta.auto.respond_to_trending/
│   │   └── bolta.auto.content_gap_fill/
│   └── control-plane/
│       ├── bolta.team.create_agent_teammate/
│       ├── bolta.team.rotate_key/
│       ├── bolta.policy.explain/
│       ├── bolta.audit.export_activity/
│       ├── bolta.quota.status/
│       └── bolta.workspace.config/
├── docs/
│   ├── getting-started.md       # Quickstart guide
│   ├── autonomy-modes.md        # Understanding autonomy levels
│   ├── safe-mode.md             # Safe Mode deep dive
│   ├── quotas.md                # Quota enforcement guide
│   └── voice-versioning.md      # Voice profile evolution
└── examples/
    ├── basic-workflow.md        # Common usage patterns
    ├── automation-setup.md      # Setting up cron jobs
    └── multi-agent.md           # Managing multiple agents
```

**Option 2: Install Individual Skills (Manual)**

If you only need specific skills, install them individually:

```bash
# Install voice bootstrap skill
curl -L https://raw.githubusercontent.com/boltaai/bolta-skills/main/skills/voice-plane/bolta.voice.bootstrap/SKILL.md \
  -o bolta.voice.bootstrap.md

# Install draft post skill
curl -L https://raw.githubusercontent.com/boltaai/bolta-skills/main/skills/content-plane/bolta.draft.post/SKILL.md \
  -o bolta.draft.post.md
```

---

### 📖 First Run: Read the README

**IMPORTANT: After installation, read the README for complete setup instructions.**

**Quick Start Commands:**

```bash
# After cloning/downloading the skill pack:
cd bolta-skills

# Read the README (contains critical setup steps)
cat README.md

# Or open in your editor
code README.md  # VS Code
vim README.md   # Vim
```

**What the README Covers:**
3. ✅ Environment variable configuration
4. ✅ First skill execution (test workflow)
5. ✅ Troubleshooting common issues
6. ✅ Recommended skill installation order
7. ✅ Best practices for production use

**Critical README Sections:**

```markdown
## README.md Structure

### Quick Start
- Installation steps
- API key setup
- First skill test

### Skill Planes Overview
- What each plane does
- When to use each skill
- Skill dependencies

### Configuration
- MCP server setup for Claude Desktop
- Environment variables
- Workspace policy settings

### Common Workflows
- Create first post (voice → draft → review)
- Set up automation (cron jobs)
- Multi-agent teams

### Troubleshooting
- API connection errors
- Permission issues
- Quota problems

### Security
- API key rotation
- Least-privilege permissions
- Audit logging

### Advanced Topics
- Custom skill development
- Skill chaining
- Performance optimization
```

---

### 🚀 Recommended First-Run Flow

**After installing the skill pack:**

**Step 1: Read Documentation**
```bash
# Must-read files in order:
1. README.md              # Complete getting started guide
2. docs/getting-started.md # Quickstart tutorial
3. docs/autonomy-modes.md  # Understand autonomy levels
4. docs/safe-mode.md       # Understand safety controls
```

**Step 2: Verify Installation**
```bash
# Check that all skills are present
ls -la skills/*/SKILL.md

# Should see 21+ skills across 5 planes
# If missing skills, re-run installation
```

**Step 3: Configure Agent**
```bash
# Set environment variables (from README)
export BOLTA_API_KEY="sk_live_..."
export BOLTA_WORKSPACE_ID="..."

# Test API connectivity
curl https://platty.boltathread.com/v1/workspaces/${BOLTA_WORKSPACE_ID} \
  -H "Authorization: Bearer ${BOLTA_API_KEY}"

# Expected: 200 OK with workspace details
```

```

**Step 5: Install Recommended Skills**
```bash
# The registry will recommend skills based on your:
# - Safe Mode setting
# - Autonomy mode
# - User role
# - Current quotas

# Follow recommendations to install your first skill set
```

---

### ⚠️ Common First-Run Mistakes

**Mistake 1: Skipping the README**
```
❌ Installing skills without reading README
✅ Read README.md first → understand workflows → install skills
```

**Mistake 2: Missing Environment Variables**
```
❌ Running skills without BOLTA_API_KEY set
✅ Configure env vars BEFORE running any skill
```

**Mistake 3: Installing Skills Out of Order**
```
❌ Running bolta.draft.post before creating voice profile
✅ Follow recommended order: voice.bootstrap → draft.post → review
```

**Mistake 4: Not Understanding Autonomy Modes**
```
❌ Using autopilot mode without understanding routing
✅ Read docs/autonomy-modes.md → start with "assisted" → graduate to "managed"
```

**Mistake 5: Hardcoding API Keys**
```
❌ Putting API keys directly in skill files
✅ Use environment variables → .env file → add .env to .gitignore
```

---

### 📥 Post-Installation Checklist

After installing the skill pack, verify:

- [ ] ✅ README.md has been read
- [ ] ✅ Environment variables configured (BOLTA_API_KEY, BOLTA_WORKSPACE_ID)
- [ ] ✅ All 21+ skills present in skills/ directory
- [ ] ✅ docs/ directory contains markdown files
- [ ] ✅ API connectivity verified (test curl command works)
- [ ] ✅ MCP server installed (if using Claude Desktop)
- [ ] ✅ Workspace policy reviewed (safe_mode, autonomy_mode)
- [ ] ✅ First skill executed successfully (test run)
- [ ] ✅ Autonomy mode documentation read (docs/autonomy-modes.md)
- [ ] ✅ Safe Mode documentation read (docs/safe-mode.md)

**Once all items are checked, you're ready to use the full Bolta skill library!**

---

### Next Steps After Setup

Once your API is configured:

1. **Create Voice Profile** (if new workspace)
   ```
   Run: bolta.voice.bootstrap
   → Establishes your brand voice
   ```

2. **Test Content Creation**
   ```
   Run: bolta.draft.post
   → Creates a test post in Draft status
   ```

3. **Install Recommended Skills**
   ```
   Run: bolta.skills.index
   → Returns personalized skill recommendations
   ```

4. **Configure Workspace Policy**
   ```
   Review: Safe Mode (ON/OFF)
   Review: Autonomy Mode (assisted/managed/autopilot)
   Set: Daily quota limits
   ```

---

## Architecture: The Five Planes

Skills are organized into **planes** — logical groupings that separate concerns and enable modular capability composition.

### Voice Plane
**Purpose:** Brand voice creation, evolution, and validation

Voice is the foundation of all content operations. These skills help establish, refine, and maintain consistent brand voice across all generated content.

**Core Principle:** Voice should be learned from examples, validated against real content, and evolved over time.

**Skills:**
- `bolta.voice.bootstrap` - Interactive voice profile creation from scratch
- `bolta.voice.learn_from_samples` - Extract voice patterns from existing content
- `bolta.voice.evolve` - Refine voice based on approved posts
- `bolta.voice.validate` - Score content against voice profile (0-100)

**Typical Flow:**
1. Bootstrap initial voice profile
2. Learn from sample content
3. Validate generated content
4. Evolve voice as brand matures

---

### Content Plane
**Purpose:** Content creation, planning, and scheduling

The execution layer for post creation. These skills transform ideas into scheduled social media posts.

**Core Principle:** Content should be intentional, planned, and aligned with voice.

**Skills:**
- `bolta.draft.post` - Create a single post in Draft status
- `bolta.loop.from_template` - Generate multiple posts from a template
- `bolta.week.plan` - Plan a week's worth of content with scheduling
- `bolta.content.repurpose` - Transform long-form content into social posts
- `bolta.content.thread_builder` - Create multi-post threads (Twitter, LinkedIn)

**Output:** Draft or Scheduled posts (subject to Safe Mode routing)

---

### Review Plane
**Purpose:** Human-in-the-loop review and approval workflows

Enables teams to review, approve, and refine agent-generated content before publishing.

**Core Principle:** Autonomy with oversight — agents generate, humans decide.

**Skills:**
- `bolta.inbox.triage` - Organize pending posts by priority/topic
- `bolta.review.digest` - Daily summary of posts awaiting review
- `bolta.review.approve_and_route` - Bulk approve + schedule posts
- `bolta.review.suggest_edits` - AI-powered improvement suggestions
- `bolta.review.compliance_check` - Flag posts for policy violations

**Typical Flow:**
1. Agent creates posts → Pending Approval
2. `review.digest` sends daily summary
3. Human reviews via `inbox.triage`
4. Bulk approve via `approve_and_route`

---

### Automation Plane
**Purpose:** Scheduled, recurring, and autonomous content generation

The autonomy layer. These skills enable hands-off content operations with guardrails.

**Core Principle:** Predictable automation with quota enforcement and safety nets.

**Skills:**
- `bolta.cron.generate_to_review` - Daily content generation → Pending Approval
- `bolta.cron.generate_and_schedule` - Autonomous scheduling (requires Safe Mode OFF)
- `bolta.recurring.from_template` - Recurring posts (daily tips, weekly roundups)
- `bolta.auto.respond_to_trending` - Auto-generate posts from trending topics
- `bolta.auto.content_gap_fill` - Detect scheduling gaps and auto-fill

**Safety Guardrails:**
- Quota enforcement (max posts/day, max API requests/hour)
- Job run tracking (observability for all executions)
- Autonomy mode compatibility checks
- Safe Mode routing (autopilot incompatible with Safe Mode ON)

---

### Control Plane
**Purpose:** Workspace governance, policy, and audit

The management layer for teams, permissions, security, and compliance.

**Core Principle:** Visibility and control for workspace administrators.

**Skills:**
- `bolta.team.create_agent_teammate` - Provision agent principals with specific roles
- `bolta.team.rotate_key` - Rotate API keys for security
- `bolta.policy.explain` - Explain authorization decisions ("Why was this blocked?")
- `bolta.audit.export_activity` - Export audit logs (PostActivity, JobRuns)
- `bolta.quota.status` - View current quota usage (daily posts, hourly API calls)
- `bolta.workspace.config` - View/update autonomy mode, Safe Mode, quotas

**Typical Use Cases:**
- Onboarding new team members (human or agent)
- Investigating authorization failures
- Compliance reporting (SOC2, GDPR data exports)
- Quota monitoring and adjustment

---

## Full Skill Index

### Voice Plane Skills

#### bolta.voice.bootstrap
**Path:** `skills/voice-plane/bolta.voice.bootstrap/SKILL.md`
**Purpose:** Interactive voice profile creation wizard
**Inputs:** Brand name, industry, target audience
**Outputs:** Complete VoiceProfile (tone, dos, don'ts, constraints)
**Permissions:** `voice:write`
**Safe Mode:** Compatible
**Typical Duration:** 5-10 minutes (interactive)

#### bolta.voice.learn_from_samples
**Path:** `skills/voice-plane/bolta.voice.learn_from_samples/SKILL.md`
**Purpose:** Extract voice patterns from existing content
**Inputs:** URLs or text samples (3-10 examples)
**Outputs:** Voice profile draft with auto-detected patterns
**Permissions:** `voice:write`
**Safe Mode:** Compatible
**Typical Duration:** 2-3 minutes

#### bolta.voice.evolve
**Path:** `skills/voice-plane/bolta.voice.evolve/SKILL.md`
**Purpose:** Refine voice based on approved posts
**Inputs:** Date range for approved posts
**Outputs:** Updated VoiceProfile (version incremented)
**Permissions:** `voice:write`, `posts:read`
**Safe Mode:** Compatible
**Typical Duration:** 1-2 minutes
**Note:** Creates new VoiceProfileVersion snapshot

#### bolta.voice.validate
**Path:** `skills/voice-plane/bolta.voice.validate/SKILL.md`
**Purpose:** Score content against voice profile
**Inputs:** Post ID or content text
**Outputs:** Compliance score (0-100), deviation report
**Permissions:** `voice:read`, `posts:read`
**Safe Mode:** Compatible
**Typical Duration:** < 30 seconds

---

### Content Plane Skills

#### bolta.draft.post
**Path:** `skills/content-plane/bolta.draft.post/SKILL.md`
**Purpose:** Create a single post in Draft status
**Inputs:** Topic, platform(s), optional voice profile ID
**Outputs:** Post ID (Draft status)
**Permissions:** `posts:write`
**Safe Mode:** Always routes to Draft
**Autonomy Mode:** Respects assisted/managed routing
**Quota Impact:** +1 to daily post count
**Typical Duration:** 30-60 seconds

#### bolta.loop.from_template
**Path:** `skills/content-plane/bolta.loop.from_template/SKILL.md`
**Purpose:** Generate multiple posts from a template
**Inputs:** Template ID, count (1-50), variation parameters
**Outputs:** Array of Post IDs
**Permissions:** `posts:write`, `templates:read`
**Safe Mode:** Routes all posts to Draft
**Quota Impact:** +N to daily post count (checked before execution)
**Typical Duration:** 1-3 minutes (depends on count)
**Note:** Uses JobRun tracking for observability

#### bolta.week.plan
**Path:** `skills/content-plane/bolta.week.plan/SKILL.md`
**Purpose:** Plan a week's content with scheduling
**Inputs:** Start date, posting frequency, themes
**Outputs:** 7-day content calendar with scheduled posts
**Permissions:** `posts:write`, `posts:schedule`
**Safe Mode:** Routes to Pending Approval if ON
**Autonomy Mode:** Respects managed/autopilot routing
**Quota Impact:** +5-15 to daily post count (spread across week)
**Typical Duration:** 3-5 minutes

#### bolta.content.repurpose
**Path:** `skills/content-plane/bolta.content.repurpose/SKILL.md`
**Purpose:** Transform long-form content into social posts
**Inputs:** Blog URL or full text, target platforms
**Outputs:** Multiple platform-specific posts
**Permissions:** `posts:write`
**Safe Mode:** Routes to Draft
**Typical Duration:** 2-4 minutes

#### bolta.content.thread_builder
**Path:** `skills/content-plane/bolta.content.thread_builder/SKILL.md`
**Purpose:** Create multi-post threads
**Inputs:** Topic, thread length (2-10 posts), platform
**Outputs:** Linked post sequence
**Permissions:** `posts:write`
**Safe Mode:** Routes to Draft
**Typical Duration:** 1-2 minutes

---

### Review Plane Skills

#### bolta.inbox.triage
**Path:** `skills/review-plane/bolta.inbox.triage/SKILL.md`
**Purpose:** Organize pending posts by priority
**Inputs:** Optional filters (platform, date range)
**Outputs:** Categorized list of posts awaiting review
**Permissions:** `posts:read`, `posts:review`
**Safe Mode:** N/A (read-only)
**Typical Duration:** < 10 seconds

#### bolta.review.digest
**Path:** `skills/review-plane/bolta.review.digest/SKILL.md`
**Purpose:** Daily summary of posts awaiting review
**Inputs:** None (workspace context)
**Outputs:** Formatted summary with quick approve links
**Permissions:** `posts:read`, `posts:review`
**Safe Mode:** N/A (read-only)
**Typical Duration:** < 5 seconds
**Note:** Designed for cron execution (daily 9am)

#### bolta.review.approve_and_route
**Path:** `skills/review-plane/bolta.review.approve_and_route/SKILL.md`
**Purpose:** Bulk approve and schedule posts
**Inputs:** Post IDs or filter criteria
**Outputs:** Updated post statuses
**Permissions:** `posts:write`, `posts:approve`, `posts:schedule`
**Safe Mode:** N/A (human override)
**Typical Duration:** < 30 seconds
**Note:** Bypasses Safe Mode (human decision)

#### bolta.review.suggest_edits
**Path:** `skills/review-plane/bolta.review.suggest_edits/SKILL.md`
**Purpose:** AI-powered improvement suggestions
**Inputs:** Post ID
**Outputs:** Suggested edits with rationale
**Permissions:** `posts:read`, `voice:read`
**Safe Mode:** N/A (read-only)
**Typical Duration:** < 30 seconds

#### bolta.review.compliance_check
**Path:** `skills/review-plane/bolta.review.compliance_check/SKILL.md`
**Purpose:** Flag posts for policy violations
**Inputs:** Post ID or bulk filter
**Outputs:** Compliance report with severity flags
**Permissions:** `posts:read`, `policies:read`
**Safe Mode:** N/A (read-only)
**Typical Duration:** < 10 seconds

---

### Automation Plane Skills

#### bolta.cron.generate_to_review
**Path:** `skills/automation-plane/bolta.cron.generate_to_review/SKILL.md`
**Purpose:** Daily content generation → Pending Approval
**Inputs:** None (uses workspace settings)
**Outputs:** Posts in Pending Approval status
**Permissions:** `posts:write`, `cron:execute`
**Safe Mode:** Compatible (routes to Pending Approval)
**Autonomy Mode:** Recommended for managed/governance
**Quota Impact:** +3-10 posts/day (configurable)
**Typical Duration:** 2-5 minutes
**Execution:** Daily cron (configurable time)

#### bolta.cron.generate_and_schedule
**Path:** `skills/automation-plane/bolta.cron.generate_and_schedule/SKILL.md`
**Purpose:** Autonomous scheduling (no human review)
**Inputs:** None (uses workspace settings)
**Outputs:** Posts in Scheduled status
**Permissions:** `posts:write`, `posts:schedule`, `cron:execute`
**Safe Mode:** **INCOMPATIBLE** (requires Safe Mode OFF)
**Autonomy Mode:** **REQUIRES autopilot**
**Quota Impact:** +5-15 posts/day (configurable)
**Typical Duration:** 3-7 minutes
**Execution:** Daily cron (configurable time)
**Warning:** Bypasses human review — use with caution

#### bolta.recurring.from_template
**Path:** `skills/automation-plane/bolta.recurring.from_template/SKILL.md`
**Purpose:** Recurring posts (daily tips, weekly roundups)
**Inputs:** Template ID, recurrence pattern (daily/weekly/monthly)
**Outputs:** RecurringPostReview record + scheduled posts
**Permissions:** `posts:write`, `templates:read`
**Safe Mode:** Respects routing
**Quota Impact:** +N posts per recurrence
**Typical Duration:** 1-2 minutes (setup)

#### bolta.auto.respond_to_trending
**Path:** `skills/automation-plane/bolta.auto.respond_to_trending/SKILL.md`
**Purpose:** Auto-generate posts from trending topics
**Inputs:** Trending topic sources (Twitter, Google Trends)
**Outputs:** Posts related to current trends
**Permissions:** `posts:write`, `integrations:read`
**Safe Mode:** Routes to Pending Approval
**Quota Impact:** +1-5 posts/day
**Typical Duration:** 2-3 minutes

#### bolta.auto.content_gap_fill
**Path:** `skills/automation-plane/bolta.auto.content_gap_fill/SKILL.md`
**Purpose:** Detect scheduling gaps and auto-fill
**Inputs:** Date range to analyze
**Outputs:** Posts to fill detected gaps
**Permissions:** `posts:write`, `posts:read`
**Safe Mode:** Routes to Pending Approval
**Quota Impact:** Variable (based on gaps detected)
**Typical Duration:** 3-5 minutes

---

### Control Plane Skills

#### bolta.team.create_agent_teammate
**Path:** `skills/control-plane/bolta.team.create_agent_teammate/SKILL.md`
**Purpose:** Provision agent principals with roles
**Inputs:** Agent name, role (creator/editor/reviewer), permissions
**Outputs:** AgentPrincipal record + API key
**Permissions:** `workspace:admin`, `agents:create`
**Safe Mode:** N/A (admin operation)
**Role Required:** Owner or Admin
**Typical Duration:** < 30 seconds

#### bolta.team.rotate_key
**Path:** `skills/control-plane/bolta.team.rotate_key/SKILL.md`
**Purpose:** Rotate API keys for security
**Inputs:** API key ID or agent ID
**Outputs:** New API key (old key revoked)
**Permissions:** `workspace:admin`, `agents:manage`
**Safe Mode:** N/A (admin operation)
**Role Required:** Owner or Admin
**Typical Duration:** < 10 seconds
**Note:** Old key immediately invalidated

#### bolta.policy.explain
**Path:** `skills/control-plane/bolta.policy.explain/SKILL.md`
**Purpose:** Explain authorization decisions
**Inputs:** Action attempt (e.g., "Why can't I publish?")
**Outputs:** Policy analysis with specific blockers
**Permissions:** None (informational)
**Safe Mode:** N/A (read-only)
**Typical Duration:** < 5 seconds
**Use Case:** Troubleshooting "Access Denied" errors

#### bolta.audit.export_activity
**Path:** `skills/control-plane/bolta.audit.export_activity/SKILL.md`
**Purpose:** Export audit logs
**Inputs:** Date range, filters (principal, action type, denied actions)
**Outputs:** CSV or JSON export of PostActivity records
**Permissions:** `workspace:admin`, `audit:read`
**Safe Mode:** N/A (admin operation)
**Role Required:** Owner or Admin
**Typical Duration:** < 30 seconds
**Use Case:** Compliance reporting, SOC2 audits

#### bolta.quota.status
**Path:** `skills/control-plane/bolta.quota.status/SKILL.md`
**Purpose:** View current quota usage
**Inputs:** None (workspace context)
**Outputs:** Daily post count, hourly API usage, limits, percentage
**Permissions:** `workspace:read`
**Safe Mode:** N/A (read-only)
**Typical Duration:** < 5 seconds

#### bolta.workspace.config
**Path:** `skills/control-plane/bolta.workspace.config/SKILL.md`
**Purpose:** View/update workspace settings
**Inputs:** Settings to update (autonomy_mode, safe_mode, quotas)
**Outputs:** Updated workspace configuration
**Permissions:** `workspace:admin`
**Safe Mode:** N/A (admin operation)
**Role Required:** Owner or Admin
**Typical Duration:** < 10 seconds
**Warning:** Changing autonomy mode affects all agent operations

---

## Recommended Install Sets

Install sets are curated skill bundles tailored to specific autonomy modes and use cases.

### Assisted Mode Install Set
**Autonomy Level:** Low (maximum human control)
**Safe Mode:** Must be ON
**Use Case:** New users, high-stakes brands, learning Bolta

**Skills:**
- `bolta.voice.bootstrap` - Set up initial voice profile
- `bolta.draft.post` - Create individual posts (always Draft)
- `bolta.loop.from_template` - Scale content creation safely
- `bolta.week.plan` - Plan content calendar

**Rationale:**
Assisted mode prioritizes learning and control. All content goes to Draft for manual review before scheduling. Ideal for:
- Teams new to AI content generation
- Brands with strict compliance requirements
- Users who want to learn Bolta patterns before automating

**Expected Workflow:**
1. Bootstrap voice profile
2. Create posts in Draft (manually or via templates)
3. Human reviews and schedules each post
4. Graduate to Managed when comfortable

---

### Managed Mode Install Set
**Autonomy Level:** Medium (guided automation with oversight)
**Safe Mode:** ON (recommended) or OFF
**Use Case:** Established users, moderate volume, review workflows

**Skills:**
- All Assisted skills +
- `bolta.inbox.triage` - Organize posts for review
- `bolta.review.digest` - Daily review summaries
- `bolta.review.approve_and_route` - Bulk approval workflow
- `bolta.voice.validate` - Quality scoring
- `bolta.cron.generate_to_review` - Daily automated generation

**Rationale:**
Managed mode balances efficiency with oversight. Agent generates content autonomously, but humans approve before publishing. Ideal for:
- Teams with 1-2 reviewers
- Brands publishing 3-10 posts/day
- Users who trust the voice profile

**Expected Workflow:**
1. Agent generates posts overnight (via cron) → Pending Approval
2. Daily digest arrives at 9am
3. Reviewer triages inbox, validates voice compliance
4. Bulk approve/schedule approved posts
5. Refine voice profile based on patterns

---

### Autopilot Mode Install Set
**Autonomy Level:** High (hands-off automation)
**Safe Mode:** Must be OFF (incompatible)
**Use Case:** High volume, trusted voice, minimal oversight

**Skills:**
- All Managed skills +
- `bolta.cron.generate_and_schedule` - Autonomous scheduling
- `bolta.auto.respond_to_trending` - Trend-based posting
- `bolta.auto.content_gap_fill` - Auto-fill scheduling gaps
- `bolta.recurring.from_template` - Recurring post automation
- `bolta.quota.status` - Monitor quota usage

**Rationale:**
Autopilot mode maximizes efficiency for high-volume operations. Agent schedules directly without human approval. Ideal for:
- Established brands with proven voice profiles
- High-frequency posting (10+ posts/day)
- Teams with minimal manual review capacity

**Expected Workflow:**
1. Agent generates and schedules posts automatically
2. Quota enforcement prevents runaway generation
3. Periodic voice validation checks (weekly)
4. Human reviews published analytics, adjusts strategy

**Warning:**
Autopilot bypasses human review. Only use with:
- Well-tested voice profiles (version 5+)
- Quota limits configured (max 20 posts/day recommended)
- Regular validation spot-checks (review 10% of published posts)

---

### Governance Mode Install Set
**Autonomy Level:** N/A (control & audit focused)
**Safe Mode:** N/A
**Use Case:** Admins, compliance teams, workspace management

**Skills:**
- `bolta.policy.explain` - Authorization troubleshooting
- `bolta.audit.export_activity` - Compliance exports
- `bolta.team.create_agent_teammate` - Agent provisioning
- `bolta.team.rotate_key` - Security operations
- `bolta.workspace.config` - Workspace administration
- `bolta.quota.status` - Usage monitoring
- `bolta.voice.validate` - Quality auditing

**Rationale:**
Governance mode is not an autonomy level — it's a control plane install set for administrators. Ideal for:
- Workspace owners managing teams
- Compliance officers conducting audits
- Security teams rotating keys
- Admins troubleshooting authorization issues

**Expected Workflow:**
1. Onboard new team members (human or agent)
2. Configure workspace policies (Safe Mode, autonomy, quotas)
3. Monitor quota usage and adjust limits
4. Export audit logs for compliance reporting
5. Rotate API keys on schedule (e.g., quarterly)
6. Investigate authorization failures via policy.explain

---

## Decision Matrix: Skill Recommendations

This matrix determines which skills to recommend based on workspace context.

### Input Variables
1. **Safe Mode** (ON/OFF)
2. **Autonomy Mode** (assisted/managed/autopilot/governance)
3. **User Role** (owner/admin/editor/creator/reviewer/viewer)
4. **Agent Permissions** (if principal is agent)
5. **Workspace Quotas** (daily post limit, hourly API limit)
6. **Voice Profile Status** (exists, version number)

### Decision Rules

#### Rule 1: Voice Bootstrapping (First-Time Setup)
```
IF voice_profile_count == 0:
  RECOMMEND: bolta.voice.bootstrap (HIGH PRIORITY)
  RATIONALE: Cannot create content without voice profile
```

#### Rule 2: Safe Mode + Autopilot Incompatibility
```
IF safe_mode == ON AND autonomy_mode == "autopilot":
  ERROR: Incompatible configuration
  RECOMMEND: Either disable Safe Mode OR switch to "managed"
  RATIONALE: Autopilot bypasses review; contradicts Safe Mode intent
```

#### Rule 3: Agent Permission Gating
```
IF principal_type == "agent":
  IF agent.permissions NOT IN required_permissions:
    EXCLUDE: Skills requiring missing permissions
    RECOMMEND: bolta.policy.explain to understand blockers
```

#### Rule 4: Role-Based Filtering
```
IF role IN ["viewer", "reviewer"]:
  EXCLUDE: All write operations (posts:write, voice:write)
  INCLUDE: Read-only skills (audit.export, policy.explain)

IF role IN ["creator", "editor"]:
  INCLUDE: Content plane skills
  EXCLUDE: Control plane skills (team.*, workspace.config)

IF role IN ["admin", "owner"]:
  INCLUDE: All skills (no restrictions)
```

#### Rule 5: Quota-Based Warnings
```
IF daily_posts_used >= (daily_post_limit * 0.8):
  WARN: "Approaching daily quota limit"
  RECOMMEND: bolta.quota.status to view usage

IF daily_posts_used >= daily_post_limit:
  BLOCK: All posts:write skills
  RECOMMEND: Increase quota via bolta.workspace.config
```

#### Rule 6: Autonomy Mode Routing
```
IF autonomy_mode == "assisted":
  INCLUDE: Content plane (draft only)
  EXCLUDE: Automation plane (no cron jobs)

IF autonomy_mode == "managed":
  INCLUDE: Content + Review planes
  INCLUDE: bolta.cron.generate_to_review (safe automation)
  EXCLUDE: bolta.cron.generate_and_schedule (requires autopilot)

IF autonomy_mode == "autopilot":
  INCLUDE: All automation skills
  REQUIRE: Safe Mode OFF
  RECOMMEND: Quota monitoring (quota.status)
```

---

## Registry Flow (Detailed)

### Step 1: Gather Workspace Context
**API Call:** `GET /api/v1/workspaces/{workspace_id}`

**Extract:**
- `safe_mode` (boolean)
- `autonomy_mode` (assisted/managed/autopilot/governance)
- `max_posts_per_day` (int, nullable)
- `max_api_requests_per_hour` (int, nullable)

### Step 2: Identify Principal
**API Call:** `GET /api/v1/me` or use request context

**Extract:**
- `principal_type` (user or agent)
- `role` (owner/admin/editor/creator/reviewer/viewer)
- If agent: `permissions` array, `autonomy_override`

### Step 3: Check Voice Profile Status
**API Call:** `GET /api/v1/workspaces/{workspace_id}/voice-profiles`

**Extract:**
- `voice_profile_count` (0 = needs bootstrap)
- Latest `version` (higher version = more refined)
- `status` (active/draft/archived)

### Step 4: Check Quota Usage
**API Call:** `GET /api/v1/workspaces/{workspace_id}/quota-status` (via `bolta.quota.status`)

**Extract:**
- `daily_posts.used` / `daily_posts.limit`
- `hourly_api_requests.used` / `hourly_api_requests.limit`

### Step 5: Apply Decision Rules
Run through decision matrix (see above) to filter skills.

**Output:**
- `recommended_skills` - Array of skill slugs
- `excluded_skills` - Array with exclusion reasons
- `warnings` - Array of configuration issues

### Step 6: Return Structured Response
```json
{
  "workspace_id": "uuid",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "role": "editor",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 3,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {
      "used": 12,
      "limit": 100,
      "percentage": 12
    },
    "hourly_api_requests": {
      "used": 45,
      "limit": 1000,
      "percentage": 4.5
    }
  },
  "recommended_mode": "managed",
  "recommended_skills": [
    "bolta.draft.post",
    "bolta.loop.from_template",
    "bolta.week.plan",
    "bolta.inbox.triage",
    "bolta.review.digest",
    "bolta.review.approve_and_route",
    "bolta.voice.validate",
    "bolta.cron.generate_to_review"
  ],
  "excluded_skills": [
    {
      "skill": "bolta.cron.generate_and_schedule",
      "reason": "Requires autonomy_mode=autopilot (current: managed)"
    },
    {
      "skill": "bolta.workspace.config",
      "reason": "Requires role owner/admin (current: editor)"
    }
  ],
  "warnings": [],
  "next_steps": [
    "Install recommended skills via MCP or API",
    "Run bolta.voice.validate to check content quality",
    "Configure daily digest via bolta.review.digest"
  ]
}
```

---

## Output Examples

### Example 1: New Workspace (First-Time Setup)
```json
{
  "workspace_id": "550e8400-e29b-41d4-a716-446655440000",
  "safe_mode": true,
  "autonomy_mode": "assisted",
  "role": "owner",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": false,
    "version": 0,
    "status": null
  },
  "quota_status": {
    "daily_posts": {"used": 0, "limit": 100, "percentage": 0},
    "hourly_api_requests": {"used": 0, "limit": 1000, "percentage": 0}
  },
  "recommended_mode": "assisted",
  "recommended_skills": [
    "bolta.voice.bootstrap"
  ],
  "excluded_skills": [],
  "warnings": [
    {
      "type": "missing_voice_profile",
      "message": "No voice profile found. Run bolta.voice.bootstrap to get started.",
      "severity": "high"
    }
  ],
  "next_steps": [
    "1. Run bolta.voice.bootstrap to create your brand voice",
    "2. After voice setup, install content plane skills",
    "3. Create your first post with bolta.draft.post"
  ]
}
```

### Example 2: Managed Mode (Typical Production)
```json
{
  "workspace_id": "660e8400-e29b-41d4-a716-446655440001",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "role": "admin",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 5,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 18, "limit": 50, "percentage": 36},
    "hourly_api_requests": {"used": 142, "limit": 1000, "percentage": 14.2}
  },
  "recommended_mode": "managed",
  "recommended_skills": [
    "bolta.draft.post",
    "bolta.loop.from_template",
    "bolta.week.plan",
    "bolta.content.repurpose",
    "bolta.inbox.triage",
    "bolta.review.digest",
    "bolta.review.approve_and_route",
    "bolta.voice.validate",
    "bolta.voice.evolve",
    "bolta.cron.generate_to_review",
    "bolta.team.create_agent_teammate",
    "bolta.audit.export_activity",
    "bolta.quota.status"
  ],
  "excluded_skills": [
    {
      "skill": "bolta.cron.generate_and_schedule",
      "reason": "Requires autonomy_mode=autopilot AND safe_mode=OFF"
    }
  ],
  "warnings": [],
  "next_steps": [
    "Configure daily content generation via bolta.cron.generate_to_review",
    "Set up review workflow with digest notifications",
    "Consider voice evolution (version 5 is mature)"
  ]
}
```

### Example 3: Autopilot Mode (High Volume)
```json
{
  "workspace_id": "770e8400-e29b-41d4-a716-446655440002",
  "safe_mode": false,
  "autonomy_mode": "autopilot",
  "role": "owner",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 12,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 47, "limit": 200, "percentage": 23.5},
    "hourly_api_requests": {"used": 523, "limit": 2000, "percentage": 26.15}
  },
  "recommended_mode": "autopilot",
  "recommended_skills": [
    "bolta.draft.post",
    "bolta.loop.from_template",
    "bolta.week.plan",
    "bolta.content.repurpose",
    "bolta.content.thread_builder",
    "bolta.inbox.triage",
    "bolta.review.digest",
    "bolta.review.approve_and_route",
    "bolta.voice.validate",
    "bolta.voice.evolve",
    "bolta.cron.generate_to_review",
    "bolta.cron.generate_and_schedule",
    "bolta.auto.respond_to_trending",
    "bolta.auto.content_gap_fill",
    "bolta.recurring.from_template",
    "bolta.quota.status",
    "bolta.workspace.config"
  ],
  "excluded_skills": [],
  "warnings": [
    {
      "type": "high_autonomy",
      "message": "Autopilot mode bypasses human review. Monitor quota usage and validate voice compliance regularly.",
      "severity": "medium"
    },
    {
      "type": "quota_usage",
      "message": "Daily quota at 23.5% usage. Consider monitoring trends to avoid hitting limit.",
      "severity": "low"
    }
  ],
  "next_steps": [
    "Monitor quota usage daily via bolta.quota.status",
    "Run voice validation spot-checks (10% of published posts)",
    "Review JobRun stats weekly for error trends"
  ]
}
```

### Example 4: Agent Principal (API Key)
```json
{
  "workspace_id": "880e8400-e29b-41d4-a716-446655440003",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "role": "creator",
  "principal_type": "agent",
  "agent": {
    "id": "agent-uuid",
    "name": "Content Bot",
    "permissions": ["posts:write", "posts:read", "templates:read"],
    "autonomy_override": null
  },
  "voice_profile_status": {
    "exists": true,
    "version": 7,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 8, "limit": 30, "percentage": 26.67},
    "hourly_api_requests": {"used": 67, "limit": 500, "percentage": 13.4}
  },
  "recommended_mode": "managed",
  "recommended_skills": [
    "bolta.draft.post",
    "bolta.loop.from_template"
  ],
  "excluded_skills": [
    {
      "skill": "bolta.week.plan",
      "reason": "Requires posts:schedule permission (agent lacks this)"
    },
    {
      "skill": "bolta.review.approve_and_route",
      "reason": "Requires posts:approve permission (agent lacks this)"
    },
    {
      "skill": "bolta.voice.evolve",
      "reason": "Requires voice:write permission (agent lacks this)"
    },
    {
      "skill": "bolta.workspace.config",
      "reason": "Requires workspace:admin permission (agent role: creator)"
    }
  ],
  "warnings": [
    {
      "type": "limited_permissions",
      "message": "Agent has limited permissions. Some skills are unavailable.",
      "severity": "info"
    }
  ],
  "next_steps": [
    "Use bolta.draft.post to create content",
    "Use bolta.loop.from_template for batch generation",
    "Human reviewers should use bolta.review.approve_and_route to publish"
  ]
}
```

### Example 5: Quota Limit Reached
```json
{
  "workspace_id": "990e8400-e29b-41d4-a716-446655440004",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "role": "editor",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 4,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 100, "limit": 100, "percentage": 100},
    "hourly_api_requests": {"used": 234, "limit": 1000, "percentage": 23.4}
  },
  "recommended_mode": "managed",
  "recommended_skills": [
    "bolta.inbox.triage",
    "bolta.review.digest",
    "bolta.review.approve_and_route",
    "bolta.voice.validate",
    "bolta.quota.status",
    "bolta.policy.explain"
  ],
  "excluded_skills": [
    {
      "skill": "bolta.draft.post",
      "reason": "Daily quota limit reached (100/100 posts)"
    },
    {
      "skill": "bolta.loop.from_template",
      "reason": "Daily quota limit reached (100/100 posts)"
    },
    {
      "skill": "bolta.week.plan",
      "reason": "Daily quota limit reached (100/100 posts)"
    }
  ],
  "warnings": [
    {
      "type": "quota_exceeded",
      "message": "Daily post quota limit reached. No new posts can be created until tomorrow (resets at UTC midnight).",
      "severity": "high"
    }
  ],
  "next_steps": [
    "Review and approve existing posts in queue",
    "Consider increasing daily quota via bolta.workspace.config (admin only)",
    "Check quota status at midnight UTC for reset"
  ]
}
```

### Example 6: Incompatible Configuration (Autopilot + Safe Mode)
```json
{
  "workspace_id": "aa0e8400-e29b-41d4-a716-446655440005",
  "safe_mode": true,
  "autonomy_mode": "autopilot",
  "role": "owner",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 8,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 5, "limit": 150, "percentage": 3.33},
    "hourly_api_requests": {"used": 12, "limit": 1500, "percentage": 0.8}
  },
  "recommended_mode": "ERROR",
  "recommended_skills": [],
  "excluded_skills": [
    {
      "skill": "ALL",
      "reason": "Incompatible configuration: autopilot mode requires Safe Mode OFF"
    }
  ],
  "warnings": [
    {
      "type": "configuration_conflict",
      "message": "Autopilot mode is incompatible with Safe Mode ON. Autopilot bypasses human review, which contradicts Safe Mode's intent.",
      "severity": "critical"
    }
  ],
  "next_steps": [
    "Choose one of the following:",
    "  A) Disable Safe Mode to use autopilot (workspace.config)",
    "  B) Switch to 'managed' autonomy mode to keep Safe Mode ON",
    "Current config blocks all agent operations until resolved."
  ],
  "error": {
    "code": "INCOMPATIBLE_CONFIGURATION",
    "message": "Autopilot autonomy mode requires Safe Mode to be OFF. Please update workspace configuration."
  }
}
```

---

## Integration with Authorization System

The registry integrates with Bolta's authorization layer to ensure skill recommendations respect workspace policies.

### Authorization Flow Integration

**Step 1: Pre-flight Authorization Check**
Before recommending a skill, check if the principal is authorized:

```python
from users.authorization import authorize, PostAction

# Check if user can create posts
auth_result = authorize(
    principal_type="user",
    role="editor",
    workspace=workspace,
    action=PostAction.CREATE,
    requested_status="Scheduled",
    agent=None  # or agent instance if principal is agent
)

if not auth_result.allowed:
    # Exclude skill with reason
    excluded_skills.append({
        "skill": "bolta.week.plan",
        "reason": auth_result.reason
    })
```

**Step 2: Respect Autonomy Mode Routing**
Skills that create posts must account for autonomy mode routing:

```python
# Autonomy mode routing table
AUTONOMY_ROUTING = {
    "assisted": {
        "Draft": "Draft",           # Always Draft
        "Scheduled": "Draft",       # Routed to Draft
        "Posted": "Draft"           # Routed to Draft
    },
    "managed": {
        "Draft": "Draft",
        "Scheduled": "Pending Approval",  # Routed to review
        "Posted": "Pending Approval"      # Routed to review
    },
    "autopilot": {
        "Draft": "Draft",
        "Scheduled": "Scheduled",    # No routing (requires Safe Mode OFF)
        "Posted": "Posted"           # No routing (requires Safe Mode OFF)
    },
    "governance": {
        "Draft": "Pending Approval",
        "Scheduled": "Pending Approval",
        "Posted": "Pending Approval"
    }
}

# Skills should document expected output status after routing
```

**Step 3: Quota Enforcement**
Skills that create posts must respect quota limits:

```python
from posts.quota_enforcement import QuotaEnforcer

# Check quota before recommending bulk operations
allowed, reason = QuotaEnforcer.check_daily_post_quota(
    workspace=workspace,
    count=10  # e.g., bolta.loop.from_template with count=10
)

if not allowed:
    excluded_skills.append({
        "skill": "bolta.loop.from_template",
        "reason": reason  # e.g., "Daily quota exceeded (95/100)"
    })
```

**Step 4: Safe Mode Compatibility**
Some skills are incompatible with Safe Mode:

```python
SAFE_MODE_INCOMPATIBLE = [
    "bolta.cron.generate_and_schedule",  # Bypasses review
]

if workspace.safe_mode and skill in SAFE_MODE_INCOMPATIBLE:
    excluded_skills.append({
        "skill": skill,
        "reason": "Incompatible with Safe Mode ON (requires human review bypass)"
    })
```

---

## Skill Metadata Schema

Each skill should provide structured metadata for registry indexing:

```yaml
skill:
  slug: bolta.draft.post
  display_name: Draft Post
  version: 1.2.0
  plane: content

permissions:
  required:
    - posts:write
  optional:
    - voice:read  # For voice profile selection

compatibility:
  safe_mode: compatible  # compatible | incompatible | n/a
  autonomy_modes:
    - assisted
    - managed
    - autopilot
  roles:
    - owner
    - admin
    - editor
    - creator

quotas:
  posts_created: 1  # Impact on daily quota
  api_requests: 2   # Typical API call count

dependencies:
  required:
    - voice_profile  # Must have voice profile
  optional:
    - templates      # Enhanced with templates

execution:
  typical_duration_seconds: 45
  max_duration_seconds: 120
  idempotent: true
  retryable: true

outputs:
  post_status: Draft  # Before autonomy routing
  job_tracked: true   # Creates JobRun record
  audit_logged: true  # Creates PostActivity record
```

---

## Version History

**0.5.4** (Current) - Version bump

**0.5.3** - Installation & First Run Guidance
- **Added comprehensive "Installation & First Run" section**
- **Added complete skill pack installation instructions (git clone, download)**
- **Added README.md reading prompt (critical for setup)**
- **Added directory structure overview (21+ skills across 5 planes)**
- Added recommended first-run flow (verify → configure → test)
- Added common first-run mistakes guide (avoid pitfalls)
- Added post-installation checklist (10-item verification)
- Enhanced discoverability of full skill library
- Addresses user prompt: "Should we prompt user to install rest of skills from registry?"

**0.5.1** - Security Patch
- **SECURITY: Added explicit Required Environment Variables section**
- **SECURITY: Declared BOLTA_API_KEY, BOLTA_WORKSPACE_ID as required**
- **SECURITY: Added trusted domains list (api.bolta.ai, platty.boltathread.com)**
- **SECURITY: Enhanced security best practices (rotation, least-privilege, monitoring)**
- Added environment variable configuration examples for all platforms
- Added credential security reminders throughout documentation
- Addressed security audit finding: "manifest does not declare required env vars"

**0.5.0**
- Added comprehensive Getting Started guide
- Added Agent API setup instructions (bolta.ai/register)
- Added setup verification steps
- Added troubleshooting section for common setup issues
- Added next steps after agent registration

**0.4.0** 
- Added comprehensive skill descriptions with metadata
- Added detailed decision matrix and authorization integration
- Added 6 output examples covering all scenarios
- Added quota enforcement and compatibility checks
- Added voice plane skills (validate, evolve)
- Added automation plane skills (trending, gap-fill)
- Added control plane skills (quota, workspace config)
- Added skill metadata schema

**0.3.0**
- Added recommended install sets (assisted, managed, autopilot, governance)
- Added plane groupings (voice, content, review, automation, control)
- Added registry flow documentation
- Added basic output example

**0.2.0**
- Added initial skill index
- Added plane definitions

**0.1.0**
- Initial registry structure

---


## Support

For skill installation issues, contact: support@bolta.ai

---

## 中文说明

# SKILL: bolta.skills.index

Display name: Bolta Skills Registry
Slug: bolta-skills-registry
Version: 0.5.4
Tags: registry,catalog,bootstrap,workspace,index,discovery
Organization: bolta.ai
Author: Max Fritzhand
Type: registry
Executes: false

## 元数据

```json
{
  "name": "bolta.skills.index",
  "version": "0.5.4",
  "publisher": "bolta.ai",
  "verified": true,
  "sourceRepository": "https://github.com/boltaai/bolta-skills",
  "requiredEnvironmentVariables": [
    {
      "name": "BOLTA_API_KEY",
      "required": true,
      "sensitive": true,
      "description": "Bolta API key (obtain at bolta.ai/register)",
      "format": "sk_live_[64 characters]",
      "scope": "workspace"
    },
    {
      "name": "BOLTA_WORKSPACE_ID",
      "required": true,
      "sensitive": false,
      "description": "Workspace UUID for API operations",
      "format": "UUID"
    },
    {
      "name": "BOLTA_AGENT_ID",
      "required": false,
      "sensitive": false,
      "description": "Agent principal UUID (for audit logging)",
      "format": "UUID"
    }
  ],
  "trustedDomains": [
    "platty.boltathread.com",
    "bolta.ai"
  ],
  "permissions": [
    "network:https:platty.boltathread.com",
    "network:https:bolta.ai"
  ],
  "thirdPartyPackages": [
    {
      "name": "@boltaai/mcp-server",
      "registry": "npm",
      "verified": true,
      "sourceRepository": "https://github.com/boltaai/bolta-mcp-server"
    }
  ]
}
```

## ⚠️ 安全须知

**此技能需要敏感的 API 凭据。安装前请仔细阅读本节。**

### 所需凭据

**BOLTA_API_KEY**（必需，敏感）
- **格式：** `sk_live_` 后跟 64 个字母数字字符
- **获取地址：** https://bolta.ai/register
- **作用范围：** 每个密钥仅限定于单个工作区
- **权限：** 授予最小权限访问（例如，若创建内容，仅授予 `posts:write`）
- **轮换：** 使用 `bolta.team.rotate_key` 技能每 90 天轮换一次
- **存储：** 切勿提交到 git——仅使用环境变量或密钥管理器

**BOLTA_WORKSPACE_ID**（必需）
- **格式：** UUID（例如 `550e8400-e29b-41d4-a716-446655440000`）
- **来源：** 在 bolta.ai/register 进行代理注册时提供
- **用途：** 标识 API 密钥被授权用于哪个工作区

**BOLTA_AGENT_ID**（可选，推荐）
- **格式：** UUID
- **用途：** 将 API 活动关联到特定代理主体以用于审计日志
- **好处：** 实现可追溯性和合规报告

### 受信任的网络端点

此技能向以下地址发起 HTTPS 请求：
- ✅ `https://platty.boltathread.com` - Bolta API 服务器
- ✅ `https://bolta.ai` - 主应用程序和代理注册门户

**不会联系其他任何域名。** 所有请求都用你的 API 密钥进行身份验证。

### 第三方依赖

此技能引用：
- `@boltaai/mcp-server`（用于 Claude Desktop 集成的 npm 包）
  - **来源：** https://github.com/boltaai/bolta-mcp-server
  - **已验证：** 是（官方 Bolta 包）
  - **用途：** 通过 MCP 协议将 Claude Desktop 连接到 Bolta API

### 安装前检查清单

**安装此技能之前，你必须：**
- [ ] 验证源代码仓库：https://github.com/boltaai/bolta-skills
- [ ] 查看 SKILL.md 并确认版本与元数据匹配（当前为 0.5.4）
- [ ] 从 https://bolta.ai/register 获取最小权限的 API 密钥
- [ ] 将 API 密钥存储在环境变量中（切勿硬编码或提交）
- [ ] 确认你信任这些域名：`platty.boltathread.com` 和 `bolta.ai`
- [ ] 先在一次性/测试工作区中测试（推荐）
- [ ] 确认你的 API 密钥仅限定于目标工作区

**如果你无法验证以上各项，请勿安装此技能。**

### 安全最佳实践

1. **凭据管理**
   - 使用环境变量：`export BOLTA_API_KEY="sk_live_..."`
   - 或使用密钥管理器：AWS Secrets Manager、1Password 等
   - 切勿在聊天、日志或公开场所粘贴 API 密钥

2. **密钥轮换**
   - 至少每 90 天轮换一次密钥
   - 使用 `bolta.team.rotate_key` 技能实现零停机轮换
   - 在 bolta.ai/settings 立即撤销已泄露的密钥

3. **权限范围限定**
   - 仅授予所需权限（例如 `posts:write`、`voice:read`）
   - 除非绝对必要，避免使用 `workspace:admin`
   - 每季度审查权限

4. **监控**
   - 每周通过 `bolta.audit.export_activity` 查看审计日志
   - 通过 `bolta.quota.status` 监控配额使用情况
   - 为异常的 API 活动设置告警

5. **工作区隔离**
   - 每个工作区一个 API 密钥（切勿跨工作区共享密钥）
   - 为开发/预发布/生产环境使用单独的密钥
   - 停用工作区时撤销密钥

## 用途

**所有 Bolta 技能的规范注册表和编排层。**

此技能是技能发现、安装推荐和工作区感知能力引导的唯一可信来源。它不直接执行内容操作——而是根据以下因素智能路由到合适的技能：

- **工作区策略**（安全模式、自主模式、配额）
- **主体身份**（用户角色、代理权限）
- **操作上下文**（你想要完成什么）

**核心职责：**
1. **发现** - 用元数据索引所有可用技能
2. **推荐** - 根据工作区策略和角色建议安装集
3. **编排** - 引导多技能工作流
4. **兼容性** - 强制技能与工作区设置的兼容性
5. **引导** - 帮助新工作区快速上手

**何时使用：**
- 设置新工作区（"我应该安装哪些技能？"）
- 发现可用能力（"Bolta 能做什么？"）
- 排查技能兼容性（"为什么我不能用这个技能？"）
- 规划多步工作流（"我需要哪些技能？"）

**数据访问：**
此技能访问：
- ✅ 工作区配置（策略、配额、自主模式）
- ✅ 语音配置元数据（名称、ID，而非完整内容）
- ✅ 帖子数量和配额使用情况
- ✅ 代理主体权限

此技能不访问：
- ❌ 帖子内容或已排程的帖子
- ❌ 社交媒体凭据
- ❌ 用户密码或身份验证令牌
- ❌ 文件或媒体上传

## 来源与验证

https://github.com/boltaai/bolta-skills

---

## 入门：代理 API 设置

使用 Bolta 技能之前，你需要设置代理 API 访问以对你的请求进行身份验证。

### 步骤 1：注册你的代理

访问 **[bolta.ai/register](https://bolta.ai/register)** 创建你的代理主体并获取 API 密钥。

**你将需要：**
- Bolta 工作区（如果没有，请在 bolta.ai 创建一个）
- 工作区中的 Admin 或 Owner 角色

### 步骤 2：创建代理主体

注册期间，你将配置：

**代理名称**
```
Example: "Claude Content Agent"
Description: Human-readable name for audit logs
```

**代理角色**
```
Options:
- creator  - Can create drafts (recommended for testing)
- editor   - Can create + schedule posts
- reviewer - Can approve/reject posts (review-only access)

Recommended: Start with "creator" role for safety
```

**权限**
```
Minimum for content skills:
✓ posts:write  - Create posts
✓ voice:read   - Read voice profiles

Optional (based on use case):
□ posts:schedule  - Schedule posts (requires editor+ role)
□ posts:approve   - Approve posts for publishing
□ templates:read  - Use content templates
□ cron:execute    - Run automated jobs
```

### 步骤 3：复制你的 API 密钥

注册后，你将收到：

```
API Key: sk_live_00000000000000000000000000000000
Workspace ID: 550e8400-e29b-41d4-a716-446655440000
Agent ID: 660e8400-e29b-41d4-a716-446655440001
```

**重要：**
- ⚠️ 安全存储 API 密钥（切勿提交到 git）
- ⚠️ 密钥无法恢复（只能通过 `bolta.team.rotate_key` 重新生成）
- ⚠️ 每个密钥仅限定于一个工作区

### 步骤 4：配置你的环境

**设置必需的环境变量：**

使用任何 Bolta 技能之前，你必须配置这些环境变量：

```bash
# Required: Your Bolta API key (from bolta.ai/register)
export BOLTA_API_KEY="sk_live_your_actual_key_here"

# Required: Your workspace UUID (from bolta.ai/register)
export BOLTA_WORKSPACE_ID="550e8400-e29b-41d4-a716-446655440000"

# Optional: Agent principal UUID (for audit logging)
export BOLTA_AGENT_ID="660e8400-e29b-41d4-a716-446655440001"
```

**对于 Claude Desktop（MCP）：**
```json
{
  "mcpServers": {
    "bolta": {
      "command": "npx",
      "args": ["-y", "@boltaai/mcp-server"],
      "env": {
        "BOLTA_API_KEY": "sk_live_your_actual_key_here",
        "BOLTA_WORKSPACE_ID": "550e8400-e29b-41d4-a716-446655440000",
        "BOLTA_AGENT_ID": "660e8400-e29b-41d4-a716-446655440001"
      }
    }
  }
}
```

**对于直接 API 调用：**
```bash
# Use environment variables in your requests
curl https://platty.boltathread.com/v1/posts \
  -H "Authorization: Bearer ${BOLTA_API_KEY}" \
  -H "X-Workspace-ID: ${BOLTA_WORKSPACE_ID}" \
  -H "Content-Type: application/json" \
  -d '{ "prompt": "Create a post about productivity" }'
```

**对于 Node.js/TypeScript 应用程序：**
```javascript
import { BoltaClient } from '@boltaai/sdk';

// Load from environment variables (recommended)
const bolta = new BoltaClient({
  apiKey: process.env.BOLTA_API_KEY,
  workspaceId: process.env.BOLTA_WORKSPACE_ID,
  agentId: process.env.BOLTA_AGENT_ID // Optional
});

// Verify all required vars are set
if (!process.env.BOLTA_API_KEY || !process.env.BOLTA_WORKSPACE_ID) {
  throw new Error('Missing required Bolta credentials. Set BOLTA_API_KEY and BOLTA_WORKSPACE_ID');
}
```

**安全提醒：**
- ⚠️ 切勿在代码中硬编码 API 密钥
- ⚠️ 本地使用 `.env` 文件（将 `.env` 添加到 `.gitignore`）
- ⚠️ 生产环境使用密钥管理器（AWS Secrets Manager、Vercel Secrets 等）
- ⚠️ 通过 `bolta.team.rotate_key` 每 90 天轮换一次密钥


### 步骤 5：验证设置

用一个简单的技能测试你的配置：

# Via API
curl https://api.bolta.ai/v1/workspaces/{workspace_id} \
  -H "Authorization: Bearer YOUR_API_KEY"

# Expected response:
{
  "id": "550e8400-...",
  "name": "My Workspace",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "max_posts_per_day": 100
}
```

### 设置故障排查

#### 错误："Invalid API Key"
**原因：** 密钥不正确或已被轮换

**解决方案：**
1. 验证密钥完全匹配（无多余空格）
2. 检查密钥是否已轮换 → 在 bolta.ai/register 获取新密钥
3. 确保使用正确的工作区密钥

#### 错误："Workspace Not Found"
**原因：** 工作区 ID 不匹配或无访问权限

**解决方案：**
1. 验证 workspace_id 与你的注册信息匹配
2. 确认你有此工作区的访问权限（访问 bolta.ai/workspaces）
3. 检查工作区是否已被删除

#### 错误："Permission Denied"
**原因：** 代理角色缺少所需权限

**解决方案：**
1. 在 bolta.ai/register 检查你的代理权限
2. 内容创建：至少需要 `posts:write`
3. 排程：需要 `posts:schedule` + editor 角色
4. 自动化：需要 `cron:execute` 权限

---

## 安装与首次运行

### 🎯 完整技能包安装

**你当前仅查看注册表技能。** 要访问完整的 Bolta 技能库，你应该安装完整的技能包。

**选项 1：安装完整技能包（推荐）**

```bash
# Clone the complete Bolta skills repository
git clone https://github.com/boltaai/bolta-skills.git

# Or download the latest release
curl -L https://github.com/boltaai/bolta-skills/archive/refs/heads/main.zip -o bolta-skills.zip
unzip bolta-skills.zip
```

**你将获得：**
```
bolta-skills/
├── README.md                    # ⭐ START HERE - Complete getting started guide
├── skills/
│   ├── bolta.skills.index/      # ✅ You're here (registry)
│   ├── voice-plane/
│   │   ├── bolta.voice.bootstrap/
│   │   ├── bolta.voice.learn_from_samples/
│   │   ├── bolta.voice.evolve/
│   │   └── bolta.voice.validate/
│   ├── content-plane/
│   │   ├── bolta.draft.post/
│   │   ├── bolta.loop.from_template/
│   │   ├── bolta.week.plan/
│   │   ├── bolta.content.repurpose/
│   │   └── bolta.content.thread_builder/
│   ├── review-plane/
│   │   ├── bolta.inbox.triage/
│   │   ├── bolta.review.digest/
│   │   ├── bolta.review.approve_and_route/
│   │   ├── bolta.review.suggest_edits/
│   │   └── bolta.review.compliance_check/
│   ├── automation-plane/
│   │   ├── bolta.cron.generate_to_review/
│   │   ├── bolta.cron.generate_and_schedule/
│   │   ├── bolta.recurring.from_template/
│   │   ├── bolta.auto.respond_to_trending/
│   │   └── bolta.auto.content_gap_fill/
│   └── control-plane/
│       ├── bolta.team.create_agent_teammate/
│       ├── bolta.team.rotate_key/
│       ├── bolta.policy.explain/
│       ├── bolta.audit.export_activity/
│       ├── bolta.quota.status/
│       └── bolta.workspace.config/
├── docs/
│   ├── getting-started.md       # Quickstart guide
│   ├── autonomy-modes.md        # Understanding autonomy levels
│   ├── safe-mode.md             # Safe Mode deep dive
│   ├── quotas.md                # Quota enforcement guide
│   └── voice-versioning.md      # Voice profile evolution
└── examples/
    ├── basic-workflow.md        # Common usage patterns
    ├── automation-setup.md      # Setting up cron jobs
    └── multi-agent.md           # Managing multiple agents
```

**选项 2：安装单个技能（手动）**

如果你只需要特定技能，可单独安装：

```bash
# Install voice bootstrap skill
curl -L https://raw.githubusercontent.com/boltaai/bolta-skills/main/skills/voice-plane/bolta.voice.bootstrap/SKILL.md \
  -o bolta.voice.bootstrap.md

# Install draft post skill
curl -L https://raw.githubusercontent.com/boltaai/bolta-skills/main/skills/content-plane/bolta.draft.post/SKILL.md \
  -o bolta.draft.post.md
```

---

### 📖 首次运行：阅读 README

**重要：安装后，请阅读 README 以获取完整的设置说明。**

**快速开始命令：**

```bash
# After cloning/downloading the skill pack:
cd bolta-skills

# Read the README (contains critical setup steps)
cat README.md

# Or open in your editor
code README.md  # VS Code
vim README.md   # Vim
```

**README 涵盖内容：**
3. ✅ 环境变量配置
4. ✅ 首次技能执行（测试工作流）
5. ✅ 常见问题排查
6. ✅ 推荐的技能安装顺序
7. ✅ 生产使用的最佳实践

**关键 README 章节：**

```markdown
## README.md Structure

### Quick Start
- Installation steps
- API key setup
- First skill test

### Skill Planes Overview
- What each plane does
- When to use each skill
- Skill dependencies

### Configuration
- MCP server setup for Claude Desktop
- Environment variables
- Workspace policy settings

### Common Workflows
- Create first post (voice → draft → review)
- Set up automation (cron jobs)
- Multi-agent teams

### Troubleshooting
- API connection errors
- Permission issues
- Quota problems

### Security
- API key rotation
- Least-privilege permissions
- Audit logging

### Advanced Topics
- Custom skill development
- Skill chaining
- Performance optimization
```

---

### 🚀 推荐的首次运行流程

**安装技能包后：**

**步骤 1：阅读文档**
```bash
# Must-read files in order:
1. README.md              # Complete getting started guide
2. docs/getting-started.md # Quickstart tutorial
3. docs/autonomy-modes.md  # Understand autonomy levels
4. docs/safe-mode.md       # Understand safety controls
```

**步骤 2：验证安装**
```bash
# Check that all skills are present
ls -la skills/*/SKILL.md

# Should see 21+ skills across 5 planes
# If missing skills, re-run installation
```

**步骤 3：配置代理**
```bash
# Set environment variables (from README)
export BOLTA_API_KEY="sk_live_..."
export BOLTA_WORKSPACE_ID="..."

# Test API connectivity
curl https://platty.boltathread.com/v1/workspaces/${BOLTA_WORKSPACE_ID} \
  -H "Authorization: Bearer ${BOLTA_API_KEY}"

# Expected: 200 OK with workspace details
```

```

**步骤 5：安装推荐技能**
```bash
# The registry will recommend skills based on your:
# - Safe Mode setting
# - Autonomy mode
# - User role
# - Current quotas

# Follow recommendations to install your first skill set
```

---

### ⚠️ 常见的首次运行错误

**错误 1：跳过 README**
```
❌ Installing skills without reading README
✅ Read README.md first → understand workflows → install skills
```

**错误 2：缺少环境变量**
```
❌ Running skills without BOLTA_API_KEY set
✅ Configure env vars BEFORE running any skill
```

**错误 3：技能安装顺序错误**
```
❌ Running bolta.draft.post before creating voice profile
✅ Follow recommended order: voice.bootstrap → draft.post → review
```

**错误 4：不理解自主模式**
```
❌ Using autopilot mode without understanding routing
✅ Read docs/autonomy-modes.md → start with "assisted" → graduate to "managed"
```

**错误 5：硬编码 API 密钥**
```
❌ Putting API keys directly in skill files
✅ Use environment variables → .env file → add .env to .gitignore
```

---

### 📥 安装后检查清单

安装技能包后，验证：

- [ ] ✅ 已阅读 README.md
- [ ] ✅ 已配置环境变量（BOLTA_API_KEY、BOLTA_WORKSPACE_ID）
- [ ] ✅ skills/ 目录中存在全部 21+ 个技能
- [ ] ✅ docs/ 目录包含 markdown 文件
- [ ] ✅ 已验证 API 连通性（测试 curl 命令可用）
- [ ] ✅ 已安装 MCP 服务器（如果使用 Claude Desktop）
- [ ] ✅ 已查看工作区策略（safe_mode、autonomy_mode）
- [ ] ✅ 已成功执行首个技能（测试运行）
- [ ] ✅ 已阅读自主模式文档（docs/autonomy-modes.md）
- [ ] ✅ 已阅读安全模式文档（docs/safe-mode.md）

**当所有项目都已勾选，你就可以使用完整的 Bolta 技能库了！**

---

### 设置后的后续步骤

API 配置完成后：

1. **创建语音配置**（如果是新工作区）
   ```
   Run: bolta.voice.bootstrap
   → Establishes your brand voice
   ```

2. **测试内容创建**
   ```
   Run: bolta.draft.post
   → Creates a test post in Draft status
   ```

3. **安装推荐技能**
   ```
   Run: bolta.skills.index
   → Returns personalized skill recommendations
   ```

4. **配置工作区策略**
   ```
   Review: Safe Mode (ON/OFF)
   Review: Autonomy Mode (assisted/managed/autopilot)
   Set: Daily quota limits
   ```

---

## 架构：五大平面

技能被组织为**平面**——分离关注点并支持模块化能力组合的逻辑分组。

### 语音平面（Voice Plane）
**用途：** 品牌语音的创建、演进和验证

语音是所有内容操作的基础。这些技能帮助在所有生成内容中建立、优化和保持一致的品牌语音。

**核心原则：** 语音应从示例中学习，针对真实内容进行验证，并随时间演进。

**技能：**
- `bolta.voice.bootstrap` - 从零开始交互式创建语音配置
- `bolta.voice.learn_from_samples` - 从现有内容中提取语音模式
- `bolta.voice.evolve` - 基于已批准的帖子优化语音
- `bolta.voice.validate` - 根据语音配置对内容评分（0-100）

**典型流程：**
1. 引导初始语音配置
2. 从示例内容中学习
3. 验证生成的内容
4. 随品牌成熟而演进语音

---

### 内容平面（Content Plane）
**用途：** 内容创建、规划和排程

帖子创建的执行层。这些技能将想法转化为已排程的社交媒体帖子。

**核心原则：** 内容应有意图、有规划，并与语音保持一致。

**技能：**
- `bolta.draft.post` - 创建单个草稿状态的帖子
- `bolta.loop.from_template` - 从模板生成多个帖子
- `bolta.week.plan` - 规划一周内容并排程
- `bolta.content.repurpose` - 将长篇内容转化为社交帖子
- `bolta.content.thread_builder` - 创建多帖串文（Twitter、LinkedIn）

**输出：** 草稿或已排程的帖子（受安全模式路由约束）

---

### 审核平面（Review Plane）
**用途：** 人在回路的审核与批准工作流

让团队在发布前审核、批准和优化代理生成的内容。

**核心原则：** 有监督的自主——代理生成，人来决定。

**技能：**
- `bolta.inbox.triage` - 按优先级/主题整理待处理帖子
- `bolta.review.digest` - 待审核帖子的每日摘要
- `bolta.review.approve_and_route` - 批量批准 + 排程帖子
- `bolta.review.suggest_edits` - AI 驱动的改进建议
- `bolta.review.compliance_check` - 标记违反策略的帖子

**典型流程：**
1. 代理创建帖子 → 待批准
2. `review.digest` 发送每日摘要
3. 人通过 `inbox.triage` 审核
4. 通过 `approve_and_route` 批量批准

---

### 自动化平面（Automation Plane）
**用途：** 已排程、循环和自主的内容生成

自主层。这些技能在有护栏的前提下实现免动手的内容操作。

**核心原则：** 带配额执行和安全网的可预测自动化。

**技能：**
- `bolta.cron.generate_to_review` - 每日内容生成 → 待批准
- `bolta.cron.generate_and_schedule` - 自主排程（需要安全模式关闭）
- `bolta.recurring.from_template` - 循环帖子（每日提示、每周综述）
- `bolta.auto.respond_to_trending` - 根据热门话题自动生成帖子
- `bolta.auto.content_gap_fill` - 检测排程空缺并自动填充

**安全护栏：**
- 配额执行（每日最大帖子数、每小时最大 API 请求数）
- 作业运行跟踪（所有执行的可观测性）
- 自主模式兼容性检查
- 安全模式路由（autopilot 与安全模式开启不兼容）

---

### 控制平面（Control Plane）
**用途：** 工作区治理、策略和审计

面向团队、权限、安全和合规的管理层。

**核心原则：** 为工作区管理员提供可见性和控制力。

**技能：**
- `bolta.team.create_agent_teammate` - 用特定角色配置代理主体
- `bolta.team.rotate_key` - 为安全轮换 API 密钥
- `bolta.policy.explain` - 解释授权决策（"为什么被阻止了？"）
- `bolta.audit.export_activity` - 导出审计日志（PostActivity、JobRuns）
- `bolta.quota.status` - 查看当前配额使用情况（每日帖子、每小时 API 调用）
- `bolta.workspace.config` - 查看/更新自主模式、安全模式、配额

**典型用例：**
- 入职新团队成员（人类或代理）
- 调查授权失败
- 合规报告（SOC2、GDPR 数据导出）
- 配额监控与调整

---

## 完整技能索引

### 语音平面技能

#### bolta.voice.bootstrap
**Path:** `skills/voice-plane/bolta.voice.bootstrap/SKILL.md`
**用途：** 交互式语音配置创建向导
**输入：** 品牌名称、行业、目标受众
**输出：** 完整的 VoiceProfile（语气、应做、不应做、约束）
**权限：** `voice:write`
**安全模式：** 兼容
**典型时长：** 5-10 分钟（交互式）

#### bolta.voice.learn_from_samples
**Path:** `skills/voice-plane/bolta.voice.learn_from_samples/SKILL.md`
**用途：** 从现有内容中提取语音模式
**输入：** URL 或文本样本（3-10 个示例）
**输出：** 带自动检测模式的语音配置草稿
**权限：** `voice:write`
**安全模式：** 兼容
**典型时长：** 2-3 分钟

#### bolta.voice.evolve
**Path:** `skills/voice-plane/bolta.voice.evolve/SKILL.md`
**用途：** 基于已批准的帖子优化语音
**输入：** 已批准帖子的日期范围
**输出：** 更新后的 VoiceProfile（版本递增）
**权限：** `voice:write`、`posts:read`
**安全模式：** 兼容
**典型时长：** 1-2 分钟
**注意：** 创建新的 VoiceProfileVersion 快照

#### bolta.voice.validate
**Path:** `skills/voice-plane/bolta.voice.validate/SKILL.md`
**用途：** 根据语音配置对内容评分
**输入：** 帖子 ID 或内容文本
**输出：** 合规分数（0-100）、偏差报告
**权限：** `voice:read`、`posts:read`
**安全模式：** 兼容
**典型时长：** < 30 秒

---

### 内容平面技能

#### bolta.draft.post
**Path:** `skills/content-plane/bolta.draft.post/SKILL.md`
**用途：** 创建单个草稿状态的帖子
**输入：** 主题、平台、可选语音配置 ID
**输出：** 帖子 ID（草稿状态）
**权限：** `posts:write`
**安全模式：** 始终路由到草稿
**自主模式：** 遵循 assisted/managed 路由
**配额影响：** 每日帖子计数 +1
**典型时长：** 30-60 秒

#### bolta.loop.from_template
**Path:** `skills/content-plane/bolta.loop.from_template/SKILL.md`
**用途：** 从模板生成多个帖子
**输入：** 模板 ID、数量（1-50）、变体参数
**输出：** 帖子 ID 数组
**权限：** `posts:write`、`templates:read`
**安全模式：** 将所有帖子路由到草稿
**配额影响：** 每日帖子计数 +N（执行前检查）
**典型时长：** 1-3 分钟（取决于数量）
**注意：** 使用 JobRun 跟踪实现可观测性

#### bolta.week.plan
**Path:** `skills/content-plane/bolta.week.plan/SKILL.md`
**用途：** 规划一周内容并排程
**输入：** 起始日期、发帖频率、主题
**输出：** 带已排程帖子的 7 天内容日历
**权限：** `posts:write`、`posts:schedule`
**安全模式：** 若开启则路由到待批准
**自主模式：** 遵循 managed/autopilot 路由
**配额影响：** 每日帖子计数 +5-15（分散在一周内）
**典型时长：** 3-5 分钟

#### bolta.content.repurpose
**Path:** `skills/content-plane/bolta.content.repurpose/SKILL.md`
**用途：** 将长篇内容转化为社交帖子
**输入：** 博客 URL 或全文、目标平台
**输出：** 多个平台特定的帖子
**权限：** `posts:write`
**安全模式：** 路由到草稿
**典型时长：** 2-4 分钟

#### bolta.content.thread_builder
**Path:** `skills/content-plane/bolta.content.thread_builder/SKILL.md`
**用途：** 创建多帖串文
**输入：** 主题、串文长度（2-10 帖）、平台
**输出：** 关联的帖子序列
**权限：** `posts:write`
**安全模式：** 路由到草稿
**典型时长：** 1-2 分钟

---

### 审核平面技能

#### bolta.inbox.triage
**Path:** `skills/review-plane/bolta.inbox.triage/SKILL.md`
**用途：** 按优先级整理待处理帖子
**输入：** 可选过滤条件（平台、日期范围）
**输出：** 待审核帖子的分类列表
**权限：** `posts:read`、`posts:review`
**安全模式：** 不适用（只读）
**典型时长：** < 10 秒

#### bolta.review.digest
**Path:** `skills/review-plane/bolta.review.digest/SKILL.md`
**用途：** 待审核帖子的每日摘要
**输入：** 无（工作区上下文）
**输出：** 带快速批准链接的格式化摘要
**权限：** `posts:read`、`posts:review`
**安全模式：** 不适用（只读）
**典型时长：** < 5 秒
**注意：** 为 cron 执行设计（每日上午 9 点）

#### bolta.review.approve_and_route
**Path:** `skills/review-plane/bolta.review.approve_and_route/SKILL.md`
**用途：** 批量批准并排程帖子
**输入：** 帖子 ID 或过滤条件
**输出：** 更新后的帖子状态
**权限：** `posts:write`、`posts:approve`、`posts:schedule`
**安全模式：** 不适用（人工覆盖）
**典型时长：** < 30 秒
**注意：** 绕过安全模式（人工决策）

#### bolta.review.suggest_edits
**Path:** `skills/review-plane/bolta.review.suggest_edits/SKILL.md`
**用途：** AI 驱动的改进建议
**输入：** 帖子 ID
**输出：** 带理由的建议编辑
**权限：** `posts:read`、`voice:read`
**安全模式：** 不适用（只读）
**典型时长：** < 30 秒

#### bolta.review.compliance_check
**Path:** `skills/review-plane/bolta.review.compliance_check/SKILL.md`
**用途：** 标记违反策略的帖子
**输入：** 帖子 ID 或批量过滤
**输出：** 带严重程度标志的合规报告
**权限：** `posts:read`、`policies:read`
**安全模式：** 不适用（只读）
**典型时长：** < 10 秒

---

### 自动化平面技能

#### bolta.cron.generate_to_review
**Path:** `skills/automation-plane/bolta.cron.generate_to_review/SKILL.md`
**用途：** 每日内容生成 → 待批准
**输入：** 无（使用工作区设置）
**输出：** 待批准状态的帖子
**权限：** `posts:write`、`cron:execute`
**安全模式：** 兼容（路由到待批准）
**自主模式：** 推荐用于 managed/governance
**配额影响：** 每天 +3-10 帖（可配置）
**典型时长：** 2-5 分钟
**执行：** 每日 cron（时间可配置）

#### bolta.cron.generate_and_schedule
**Path:** `skills/automation-plane/bolta.cron.generate_and_schedule/SKILL.md`
**用途：** 自主排程（无人工审核）
**输入：** 无（使用工作区设置）
**输出：** 已排程状态的帖子
**权限：** `posts:write`、`posts:schedule`、`cron:execute`
**安全模式：** **不兼容**（需要安全模式关闭）
**自主模式：** **需要 autopilot**
**配额影响：** 每天 +5-15 帖（可配置）
**典型时长：** 3-7 分钟
**执行：** 每日 cron（时间可配置）
**警告：** 绕过人工审核——请谨慎使用

#### bolta.recurring.from_template
**Path:** `skills/automation-plane/bolta.recurring.from_template/SKILL.md`
**用途：** 循环帖子（每日提示、每周综述）
**输入：** 模板 ID、循环模式（每日/每周/每月）
**输出：** RecurringPostReview 记录 + 已排程帖子
**权限：** `posts:write`、`templates:read`
**安全模式：** 遵循路由
**配额影响：** 每次循环 +N 帖
**典型时长：** 1-2 分钟（设置）

#### bolta.auto.respond_to_trending
**Path:** `skills/automation-plane/bolta.auto.respond_to_trending/SKILL.md`
**用途：** 根据热门话题自动生成帖子
**输入：** 热门话题来源（Twitter、Google Trends）
**输出：** 与当前趋势相关的帖子
**权限：** `posts:write`、`integrations:read`
**安全模式：** 路由到待批准
**配额影响：** 每天 +1-5 帖
**典型时长：** 2-3 分钟

#### bolta.auto.content_gap_fill
**Path:** `skills/automation-plane/bolta.auto.content_gap_fill/SKILL.md`
**用途：** 检测排程空缺并自动填充
**输入：** 要分析的日期范围
**输出：** 用于填补检测到的空缺的帖子
**权限：** `posts:write`、`posts:read`
**安全模式：** 路由到待批准
**配额影响：** 可变（基于检测到的空缺）
**典型时长：** 3-5 分钟

---

### 控制平面技能

#### bolta.team.create_agent_teammate
**Path:** `skills/control-plane/bolta.team.create_agent_teammate/SKILL.md`
**用途：** 用角色配置代理主体
**输入：** 代理名称、角色（creator/editor/reviewer）、权限
**输出：** AgentPrincipal 记录 + API 密钥
**权限：** `workspace:admin`、`agents:create`
**安全模式：** 不适用（管理操作）
**所需角色：** Owner 或 Admin
**典型时长：** < 30 秒

#### bolta.team.rotate_key
**Path:** `skills/control-plane/bolta.team.rotate_key/SKILL.md`
**用途：** 为安全轮换 API 密钥
**输入：** API 密钥 ID 或代理 ID
**输出：** 新 API 密钥（旧密钥被撤销）
**权限：** `workspace:admin`、`agents:manage`
**安全模式：** 不适用（管理操作）
**所需角色：** Owner 或 Admin
**典型时长：** < 10 秒
**注意：** 旧密钥立即失效

#### bolta.policy.explain
**Path:** `skills/control-plane/bolta.policy.explain/SKILL.md`
**用途：** 解释授权决策
**输入：** 操作尝试（例如"为什么我不能发布？"）
**输出：** 带具体阻碍因素的策略分析
**权限：** 无（信息性）
**安全模式：** 不适用（只读）
**典型时长：** < 5 秒
**用例：** 排查"访问被拒绝"错误

#### bolta.audit.export_activity
**Path:** `skills/control-plane/bolta.audit.export_activity/SKILL.md`
**用途：** 导出审计日志
**输入：** 日期范围、过滤条件（主体、操作类型、被拒绝的操作）
**输出：** PostActivity 记录的 CSV 或 JSON 导出
**权限：** `workspace:admin`、`audit:read`
**安全模式：** 不适用（管理操作）
**所需角色：** Owner 或 Admin
**典型时长：** < 30 秒
**用例：** 合规报告、SOC2 审计

#### bolta.quota.status
**Path:** `skills/control-plane/bolta.quota.status/SKILL.md`
**用途：** 查看当前配额使用情况
**输入：** 无（工作区上下文）
**输出：** 每日帖子计数、每小时 API 使用、限额、百分比
**权限：** `workspace:read`
**安全模式：** 不适用（只读）
**典型时长：** < 5 秒

#### bolta.workspace.config
**Path:** `skills/control-plane/bolta.workspace.config/SKILL.md`
**用途：** 查看/更新工作区设置
**输入：** 要更新的设置（autonomy_mode、safe_mode、quotas）
**输出：** 更新后的工作区配置
**权限：** `workspace:admin`
**安全模式：** 不适用（管理操作）
**所需角色：** Owner 或 Admin
**典型时长：** < 10 秒
**警告：** 更改自主模式会影响所有代理操作

---

## 推荐安装集

安装集是针对特定自主模式和用例量身定制的精选技能包。

### Assisted 模式安装集
**自主级别：** 低（最大人工控制）
**安全模式：** 必须开启
**用例：** 新用户、高风险品牌、学习 Bolta

**技能：**
- `bolta.voice.bootstrap` - 设置初始语音配置
- `bolta.draft.post` - 创建单个帖子（始终为草稿）
- `bolta.loop.from_template` - 安全地扩大内容创建
- `bolta.week.plan` - 规划内容日历

**理由：**
Assisted 模式优先考虑学习和控制。所有内容进入草稿，在排程前手动审核。适合：
- 刚接触 AI 内容生成的团队
- 有严格合规要求的品牌
- 想在自动化前学习 Bolta 模式的用户

**预期工作流：**
1. 引导语音配置
2. 创建草稿帖子（手动或通过模板）
3. 人工审核并排程每个帖子
4. 熟悉后升级到 Managed

---

### Managed 模式安装集
**自主级别：** 中（有监督的引导式自动化）
**安全模式：** 开启（推荐）或关闭
**用例：** 成熟用户、中等量、审核工作流

**技能：**
- 所有 Assisted 技能 +
- `bolta.inbox.triage` - 整理帖子以供审核
- `bolta.review.digest` - 每日审核摘要
- `bolta.review.approve_and_route` - 批量批准工作流
- `bolta.voice.validate` - 质量评分
- `bolta.cron.generate_to_review` - 每日自动生成

**理由：**
Managed 模式在效率与监督之间取得平衡。代理自主生成内容，但人在发布前批准。适合：
- 有 1-2 名审核者的团队
- 每天发布 3-10 帖的品牌
- 信任语音配置的用户

**预期工作流：**
1. 代理夜间生成帖子（通过 cron）→ 待批准
2. 每日摘要于上午 9 点到达
3. 审核者整理收件箱，验证语音合规性
4. 批量批准/排程已批准的帖子
5. 基于模式优化语音配置

---

### Autopilot 模式安装集
**自主级别：** 高（免动手自动化）
**安全模式：** 必须关闭（不兼容）
**用例：** 高量、可信语音、最少监督

**技能：**
- 所有 Managed 技能 +
- `bolta.cron.generate_and_schedule` - 自主排程
- `bolta.auto.respond_to_trending` - 基于趋势的发帖
- `bolta.auto.content_gap_fill` - 自动填充排程空缺
- `bolta.recurring.from_template` - 循环帖子自动化
- `bolta.quota.status` - 监控配额使用

**理由：**
Autopilot 模式为高量操作最大化效率。代理直接排程，无需人工批准。适合：
- 拥有成熟语音配置的成熟品牌
- 高频发帖（每天 10+ 帖）
- 人工审核能力极少的团队

**预期工作流：**
1. 代理自动生成并排程帖子
2. 配额执行防止失控生成
3. 定期语音验证检查（每周）
4. 人工审查已发布的分析，调整策略

**警告：**
Autopilot 绕过人工审核。仅在以下情况使用：
- 经过充分测试的语音配置（版本 5+）
- 已配置配额限制（推荐每天最多 20 帖）
- 定期验证抽查（审查 10% 的已发布帖子）

---

### Governance 模式安装集
**自主级别：** 不适用（聚焦控制与审计）
**安全模式：** 不适用
**用例：** 管理员、合规团队、工作区管理

**技能：**
- `bolta.policy.explain` - 授权故障排查
- `bolta.audit.export_activity` - 合规导出
- `bolta.team.create_agent_teammate` - 代理配置
- `bolta.team.rotate_key` - 安全操作
- `bolta.workspace.config` - 工作区管理
- `bolta.quota.status` - 使用监控
- `bolta.voice.validate` - 质量审计

**理由：**
Governance 模式不是自主级别——它是面向管理员的控制平面安装集。适合：
- 管理团队的工作区所有者
- 进行审计的合规官
- 轮换密钥的安全团队
- 排查授权问题的管理员

**预期工作流：**
1. 入职新团队成员（人类或代理）
2. 配置工作区策略（安全模式、自主、配额）
3. 监控配额使用并调整限额
4. 导出审计日志用于合规报告
5. 按计划轮换 API 密钥（例如每季度）
6. 通过 policy.explain 调查授权失败

---

## 决策矩阵：技能推荐

此矩阵根据工作区上下文决定推荐哪些技能。

### 输入变量
1. **安全模式**（开启/关闭）
2. **自主模式**（assisted/managed/autopilot/governance）
3. **用户角色**（owner/admin/editor/creator/reviewer/viewer）
4. **代理权限**（如果主体是代理）
5. **工作区配额**（每日帖子限额、每小时 API 限额）
6. **语音配置状态**（是否存在、版本号）

### 决策规则

#### 规则 1：语音引导（首次设置）
```
IF voice_profile_count == 0:
  RECOMMEND: bolta.voice.bootstrap (HIGH PRIORITY)
  RATIONALE: Cannot create content without voice profile
```

#### 规则 2：安全模式 + Autopilot 不兼容
```
IF safe_mode == ON AND autonomy_mode == "autopilot":
  ERROR: Incompatible configuration
  RECOMMEND: Either disable Safe Mode OR switch to "managed"
  RATIONALE: Autopilot bypasses review; contradicts Safe Mode intent
```

#### 规则 3：代理权限门控
```
IF principal_type == "agent":
  IF agent.permissions NOT IN required_permissions:
    EXCLUDE: Skills requiring missing permissions
    RECOMMEND: bolta.policy.explain to understand blockers
```

#### 规则 4：基于角色的过滤
```
IF role IN ["viewer", "reviewer"]:
  EXCLUDE: All write operations (posts:write, voice:write)
  INCLUDE: Read-only skills (audit.export, policy.explain)

IF role IN ["creator", "editor"]:
  INCLUDE: Content plane skills
  EXCLUDE: Control plane skills (team.*, workspace.config)

IF role IN ["admin", "owner"]:
  INCLUDE: All skills (no restrictions)
```

#### 规则 5：基于配额的警告
```
IF daily_posts_used >= (daily_post_limit * 0.8):
  WARN: "Approaching daily quota limit"
  RECOMMEND: bolta.quota.status to view usage

IF daily_posts_used >= daily_post_limit:
  BLOCK: All posts:write skills
  RECOMMEND: Increase quota via bolta.workspace.config
```

#### 规则 6：自主模式路由
```
IF autonomy_mode == "assisted":
  INCLUDE: Content plane (draft only)
  EXCLUDE: Automation plane (no cron jobs)

IF autonomy_mode == "managed":
  INCLUDE: Content + Review planes
  INCLUDE: bolta.cron.generate_to_review (safe automation)
  EXCLUDE: bolta.cron.generate_and_schedule (requires autopilot)

IF autonomy_mode == "autopilot":
  INCLUDE: All automation skills
  REQUIRE: Safe Mode OFF
  RECOMMEND: Quota monitoring (quota.status)
```

---

## 注册表流程（详细）

### 步骤 1：收集工作区上下文
**API 调用：** `GET /api/v1/workspaces/{workspace_id}`

**提取：**
- `safe_mode`（布尔值）
- `autonomy_mode`（assisted/managed/autopilot/governance）
- `max_posts_per_day`（整数，可空）
- `max_api_requests_per_hour`（整数，可空）

### 步骤 2：识别主体
**API 调用：** `GET /api/v1/me` 或使用请求上下文

**提取：**
- `principal_type`（user 或 agent）
- `role`（owner/admin/editor/creator/reviewer/viewer）
- 如果是代理：`permissions` 数组、`autonomy_override`

### 步骤 3：检查语音配置状态
**API 调用：** `GET /api/v1/workspaces/{workspace_id}/voice-profiles`

**提取：**
- `voice_profile_count`（0 = 需要引导）
- 最新 `version`（版本越高越精细）
- `status`（active/draft/archived）

### 步骤 4：检查配额使用
**API 调用：** `GET /api/v1/workspaces/{workspace_id}/quota-status`（通过 `bolta.quota.status`）

**提取：**
- `daily_posts.used` / `daily_posts.limit`
- `hourly_api_requests.used` / `hourly_api_requests.limit`

### 步骤 5：应用决策规则
运行决策矩阵（见上文）以过滤技能。

**输出：**
- `recommended_skills` - 技能 slug 数组
- `excluded_skills` - 带排除原因的数组
- `warnings` - 配置问题数组

### 步骤 6：返回结构化响应
```json
{
  "workspace_id": "uuid",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "role": "editor",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 3,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {
      "used": 12,
      "limit": 100,
      "percentage": 12
    },
    "hourly_api_requests": {
      "used": 45,
      "limit": 1000,
      "percentage": 4.5
    }
  },
  "recommended_mode": "managed",
  "recommended_skills": [
    "bolta.draft.post",
    "bolta.loop.from_template",
    "bolta.week.plan",
    "bolta.inbox.triage",
    "bolta.review.digest",
    "bolta.review.approve_and_route",
    "bolta.voice.validate",
    "bolta.cron.generate_to_review"
  ],
  "excluded_skills": [
    {
      "skill": "bolta.cron.generate_and_schedule",
      "reason": "Requires autonomy_mode=autopilot (current: managed)"
    },
    {
      "skill": "bolta.workspace.config",
      "reason": "Requires role owner/admin (current: editor)"
    }
  ],
  "warnings": [],
  "next_steps": [
    "Install recommended skills via MCP or API",
    "Run bolta.voice.validate to check content quality",
    "Configure daily digest via bolta.review.digest"
  ]
}
```

---

## 输出示例

### 示例 1：新工作区（首次设置）
```json
{
  "workspace_id": "550e8400-e29b-41d4-a716-446655440000",
  "safe_mode": true,
  "autonomy_mode": "assisted",
  "role": "owner",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": false,
    "version": 0,
    "status": null
  },
  "quota_status": {
    "daily_posts": {"used": 0, "limit": 100, "percentage": 0},
    "hourly_api_requests": {"used": 0, "limit": 1000, "percentage": 0}
  },
  "recommended_mode": "assisted",
  "recommended_skills": [
    "bolta.voice.bootstrap"
  ],
  "excluded_skills": [],
  "warnings": [
    {
      "type": "missing_voice_profile",
      "message": "No voice profile found. Run bolta.voice.bootstrap to get started.",
      "severity": "high"
    }
  ],
  "next_steps": [
    "1. Run bolta.voice.bootstrap to create your brand voice",
    "2. After voice setup, install content plane skills",
    "3. Create your first post with bolta.draft.post"
  ]
}
```

### 示例 2：Managed 模式（典型生产环境）
```json
{
  "workspace_id": "660e8400-e29b-41d4-a716-446655440001",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "role": "admin",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 5,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 18, "limit": 50, "percentage": 36},
    "hourly_api_requests": {"used": 142, "limit": 1000, "percentage": 14.2}
  },
  "recommended_mode": "managed",
  "recommended_skills": [
    "bolta.draft.post",
    "bolta.loop.from_template",
    "bolta.week.plan",
    "bolta.content.repurpose",
    "bolta.inbox.triage",
    "bolta.review.digest",
    "bolta.review.approve_and_route",
    "bolta.voice.validate",
    "bolta.voice.evolve",
    "bolta.cron.generate_to_review",
    "bolta.team.create_agent_teammate",
    "bolta.audit.export_activity",
    "bolta.quota.status"
  ],
  "excluded_skills": [
    {
      "skill": "bolta.cron.generate_and_schedule",
      "reason": "Requires autonomy_mode=autopilot AND safe_mode=OFF"
    }
  ],
  "warnings": [],
  "next_steps": [
    "Configure daily content generation via bolta.cron.generate_to_review",
    "Set up review workflow with digest notifications",
    "Consider voice evolution (version 5 is mature)"
  ]
}
```

### 示例 3：Autopilot 模式（高量）
```json
{
  "workspace_id": "770e8400-e29b-41d4-a716-446655440002",
  "safe_mode": false,
  "autonomy_mode": "autopilot",
  "role": "owner",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 12,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 47, "limit": 200, "percentage": 23.5},
    "hourly_api_requests": {"used": 523, "limit": 2000, "percentage": 26.15}
  },
  "recommended_mode": "autopilot",
  "recommended_skills": [
    "bolta.draft.post",
    "bolta.loop.from_template",
    "bolta.week.plan",
    "bolta.content.repurpose",
    "bolta.content.thread_builder",
    "bolta.inbox.triage",
    "bolta.review.digest",
    "bolta.review.approve_and_route",
    "bolta.voice.validate",
    "bolta.voice.evolve",
    "bolta.cron.generate_to_review",
    "bolta.cron.generate_and_schedule",
    "bolta.auto.respond_to_trending",
    "bolta.auto.content_gap_fill",
    "bolta.recurring.from_template",
    "bolta.quota.status",
    "bolta.workspace.config"
  ],
  "excluded_skills": [],
  "warnings": [
    {
      "type": "high_autonomy",
      "message": "Autopilot mode bypasses human review. Monitor quota usage and validate voice compliance regularly.",
      "severity": "medium"
    },
    {
      "type": "quota_usage",
      "message": "Daily quota at 23.5% usage. Consider monitoring trends to avoid hitting limit.",
      "severity": "low"
    }
  ],
  "next_steps": [
    "Monitor quota usage daily via bolta.quota.status",
    "Run voice validation spot-checks (10% of published posts)",
    "Review JobRun stats weekly for error trends"
  ]
}
```

### 示例 4：代理主体（API 密钥）
```json
{
  "workspace_id": "880e8400-e29b-41d4-a716-446655440003",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "role": "creator",
  "principal_type": "agent",
  "agent": {
    "id": "agent-uuid",
    "name": "Content Bot",
    "permissions": ["posts:write", "posts:read", "templates:read"],
    "autonomy_override": null
  },
  "voice_profile_status": {
    "exists": true,
    "version": 7,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 8, "limit": 30, "percentage": 26.67},
    "hourly_api_requests": {"used": 67, "limit": 500, "percentage": 13.4}
  },
  "recommended_mode": "managed",
  "recommended_skills": [
    "bolta.draft.post",
    "bolta.loop.from_template"
  ],
  "excluded_skills": [
    {
      "skill": "bolta.week.plan",
      "reason": "Requires posts:schedule permission (agent lacks this)"
    },
    {
      "skill": "bolta.review.approve_and_route",
      "reason": "Requires posts:approve permission (agent lacks this)"
    },
    {
      "skill": "bolta.voice.evolve",
      "reason": "Requires voice:write permission (agent lacks this)"
    },
    {
      "skill": "bolta.workspace.config",
      "reason": "Requires workspace:admin permission (agent role: creator)"
    }
  ],
  "warnings": [
    {
      "type": "limited_permissions",
      "message": "Agent has limited permissions. Some skills are unavailable.",
      "severity": "info"
    }
  ],
  "next_steps": [
    "Use bolta.draft.post to create content",
    "Use bolta.loop.from_template for batch generation",
    "Human reviewers should use bolta.review.approve_and_route to publish"
  ]
}
```

### 示例 5：达到配额限制
```json
{
  "workspace_id": "990e8400-e29b-41d4-a716-446655440004",
  "safe_mode": true,
  "autonomy_mode": "managed",
  "role": "editor",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 4,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 100, "limit": 100, "percentage": 100},
    "hourly_api_requests": {"used": 234, "limit": 1000, "percentage": 23.4}
  },
  "recommended_mode": "managed",
  "recommended_skills": [
    "bolta.inbox.triage",
    "bolta.review.digest",
    "bolta.review.approve_and_route",
    "bolta.voice.validate",
    "bolta.quota.status",
    "bolta.policy.explain"
  ],
  "excluded_skills": [
    {
      "skill": "bolta.draft.post",
      "reason": "Daily quota limit reached (100/100 posts)"
    },
    {
      "skill": "bolta.loop.from_template",
      "reason": "Daily quota limit reached (100/100 posts)"
    },
    {
      "skill": "bolta.week.plan",
      "reason": "Daily quota limit reached (100/100 posts)"
    }
  ],
  "warnings": [
    {
      "type": "quota_exceeded",
      "message": "Daily post quota limit reached. No new posts can be created until tomorrow (resets at UTC midnight).",
      "severity": "high"
    }
  ],
  "next_steps": [
    "Review and approve existing posts in queue",
    "Consider increasing daily quota via bolta.workspace.config (admin only)",
    "Check quota status at midnight UTC for reset"
  ]
}
```

### 示例 6：不兼容的配置（Autopilot + 安全模式）
```json
{
  "workspace_id": "aa0e8400-e29b-41d4-a716-446655440005",
  "safe_mode": true,
  "autonomy_mode": "autopilot",
  "role": "owner",
  "principal_type": "user",
  "voice_profile_status": {
    "exists": true,
    "version": 8,
    "status": "active"
  },
  "quota_status": {
    "daily_posts": {"used": 5, "limit": 150, "percentage": 3.33},
    "hourly_api_requests": {"used": 12, "limit": 1500, "percentage": 0.8}
  },
  "recommended_mode": "ERROR",
  "recommended_skills": [],
  "excluded_skills": [
    {
      "skill": "ALL",
      "reason": "Incompatible configuration: autopilot mode requires Safe Mode OFF"
    }
  ],
  "warnings": [
    {
      "type": "configuration_conflict",
      "message": "Autopilot mode is incompatible with Safe Mode ON. Autopilot bypasses human review, which contradicts Safe Mode's intent.",
      "severity": "critical"
    }
  ],
  "next_steps": [
    "Choose one of the following:",
    "  A) Disable Safe Mode to use autopilot (workspace.config)",
    "  B) Switch to 'managed' autonomy mode to keep Safe Mode ON",
    "Current config blocks all agent operations until resolved."
  ],
  "error": {
    "code": "INCOMPATIBLE_CONFIGURATION",
    "message": "Autopilot autonomy mode requires Safe Mode to be OFF. Please update workspace configuration."
  }
}
```

---

## 与授权系统的集成

注册表与 Bolta 的授权层集成，以确保技能推荐遵守工作区策略。

### 授权流程集成

**步骤 1：预检授权检查**
在推荐技能之前，检查主体是否被授权：

```python
from users.authorization import authorize, PostAction

# Check if user can create posts
auth_result = authorize(
    principal_type="user",
    role="editor",
    workspace=workspace,
    action=PostAction.CREATE,
    requested_status="Scheduled",
    agent=None  # or agent instance if principal is agent
)

if not auth_result.allowed:
    # Exclude skill with reason
    excluded_skills.append({
        "skill": "bolta.week.plan",
        "reason": auth_result.reason
    })
```

**步骤 2：遵循自主模式路由**
创建帖子的技能必须考虑自主模式路由：

```python
# Autonomy mode routing table
AUTONOMY_ROUTING = {
    "assisted": {
        "Draft": "Draft",           # Always Draft
        "Scheduled": "Draft",       # Routed to Draft
        "Posted": "Draft"           # Routed to Draft
    },
    "managed": {
        "Draft": "Draft",
        "Scheduled": "Pending Approval",  # Routed to review
        "Posted": "Pending Approval"      # Routed to review
    },
    "autopilot": {
        "Draft": "Draft",
        "Scheduled": "Scheduled",    # No routing (requires Safe Mode OFF)
        "Posted": "Posted"           # No routing (requires Safe Mode OFF)
    },
    "governance": {
        "Draft": "Pending Approval",
        "Scheduled": "Pending Approval",
        "Posted": "Pending Approval"
    }
}

# Skills should document expected output status after routing
```

**步骤 3：配额执行**
创建帖子的技能必须遵守配额限制：

```python
from posts.quota_enforcement import QuotaEnforcer

# Check quota before recommending bulk operations
allowed, reason = QuotaEnforcer.check_daily_post_quota(
    workspace=workspace,
    count=10  # e.g., bolta.loop.from_template with count=10
)

if not allowed:
    excluded_skills.append({
        "skill": "bolta.loop.from_template",
        "reason": reason  # e.g., "Daily quota exceeded (95/100)"
    })
```

**步骤 4：安全模式兼容性**
某些技能与安全模式不兼容：

```python
SAFE_MODE_INCOMPATIBLE = [
    "bolta.cron.generate_and_schedule",  # Bypasses review
]

if workspace.safe_mode and skill in SAFE_MODE_INCOMPATIBLE:
    excluded_skills.append({
        "skill": skill,
        "reason": "Incompatible with Safe Mode ON (requires human review bypass)"
    })
```

---

## 技能元数据 Schema

每个技能应提供结构化元数据以供注册表索引：

```yaml
skill:
  slug: bolta.draft.post
  display_name: Draft Post
  version: 1.2.0
  plane: content

permissions:
  required:
    - posts:write
  optional:
    - voice:read  # For voice profile selection

compatibility:
  safe_mode: compatible  # compatible | incompatible | n/a
  autonomy_modes:
    - assisted
    - managed
    - autopilot
  roles:
    - owner
    - admin
    - editor
    - creator

quotas:
  posts_created: 1  # Impact on daily quota
  api_requests: 2   # Typical API call count

dependencies:
  required:
    - voice_profile  # Must have voice profile
  optional:
    - templates      # Enhanced with templates

execution:
  typical_duration_seconds: 45
  max_duration_seconds: 120
  idempotent: true
  retryable: true

outputs:
  post_status: Draft  # Before autonomy routing
  job_tracked: true   # Creates JobRun record
  audit_logged: true  # Creates PostActivity record
```

---

## 版本历史

**0.5.4**（当前）- 版本号提升

**0.5.3** - 安装与首次运行指引
- **新增完整的"安装与首次运行"章节**
- **新增完整技能包安装说明（git clone、下载）**
- **新增 README.md 阅读提示（对设置至关重要）**
- **新增目录结构概览（5 个平面上的 21+ 个技能）**
- 新增推荐的首次运行流程（验证 → 配置 → 测试）
- 新增常见首次运行错误指南（避免陷阱）
- 新增安装后检查清单（10 项验证）
- 增强完整技能库的可发现性
- 回应用户提示："是否应提示用户从注册表安装其余技能？"

**0.5.1** - 安全补丁
- **安全：新增明确的必需环境变量章节**
- **安全：将 BOLTA_API_KEY、BOLTA_WORKSPACE_ID 声明为必需**
- **安全：新增受信任域名列表（api.bolta.ai、platty.boltathread.com）**
- **安全：增强安全最佳实践（轮换、最小权限、监控）**
- 为所有平台新增环境变量配置示例
- 在整个文档中新增凭据安全提醒
- 处理安全审计发现："清单未声明必需的环境变量"

**0.5.0**
- 新增完整的入门指南
- 新增代理 API 设置说明（bolta.ai/register）
- 新增设置验证步骤
- 新增常见设置问题的故障排查章节
- 新增代理注册后的后续步骤

**0.4.0**
- 新增带元数据的完整技能描述
- 新增详细的决策矩阵和授权集成
- 新增涵盖所有场景的 6 个输出示例
- 新增配额执行和兼容性检查
- 新增语音平面技能（validate、evolve）
- 新增自动化平面技能（trending、gap-fill）
- 新增控制平面技能（quota、workspace config）
- 新增技能元数据 schema

**0.3.0**
- 新增推荐安装集（assisted、managed、autopilot、governance）
- 新增平面分组（voice、content、review、automation、control）
- 新增注册表流程文档
- 新增基本输出示例

**0.2.0**
- 新增初始技能索引
- 新增平面定义

**0.1.0**
- 初始注册表结构

---


## 支持

如有技能安装问题，请联系：support@bolta.ai
