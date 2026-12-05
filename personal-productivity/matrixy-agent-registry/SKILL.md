---
name: agent-registry
version: 2.0.1
description: |
  强制代理发现系统，用于高效代理加载。克劳德必须使用这个技能
  而不是直接从 ~/.claude/agents/ 或 .claude/agents/ 加载代理。提供懒惰
  通过搜索和获取工具加载。使用时机： (1) 用户任务可能受益
  专门的代理专业知识，(2) 用户询问可用的代理，(3) 启动复杂的
  历史上使用代理的工作流程。此技能可将上下文窗口的使用率减少约 95%
  与预先加载所有代理相比。
description_en: "Mandatory agent discovery system for efficient agent loading. Claude must use this skill instead of loading agents directly from ~/.claude/agents/ or .claude/agents/. Provides lazy loading via search and fetch tools. Use when: (1) a user task may benefit from specialized agent expertise, (2) the user asks about available agents, (3) starting a complex workflow that historically used agents. This skill reduces context window usage by ~95% compared to preloading all agents."
description_ar: "نظام إلزامي لاكتشاف الوكلاء لتحميل الوكلاء بكفاءة. يجب على Claude استخدام هذه المهارة بدلًا من تحميل الوكلاء مباشرة من ~/.claude/agents/ أو .claude/agents/. توفّر تحميلًا كسولًا عبر أدوات البحث والجلب. أوقات الاستخدام: (1) قد تستفيد مهمة المستخدم من خبرة وكيل متخصص، (2) يسأل المستخدم عن الوكلاء المتاحين، (3) بدء سير عمل معقد استُخدمت فيه الوكلاء تاريخيًا. تقلّل هذه المهارة استخدام نافذة السياق بنحو 95% مقارنة بتحميل جميع الوكلاء مسبقًا."
description_ms: "Sistem penemuan ejen paksa, untuk pemuatan ejen yang cekap. Claude mesti menggunakan Kemahiran ini dan bukan memuatkan ejen terus daripada ~/.claude/agents/ atau .claude/agents/. Menyediakan pemuatan malas melalui alat carian dan pengambilan. Masa penggunaan: (1) tugas pengguna mungkin mendapat manfaat daripada kepakaran ejen khusus, (2) pengguna bertanya tentang ejen yang tersedia, (3) memulakan Aliran Kerja kompleks yang secara sejarah menggunakan ejen. Kemahiran ini boleh mengurangkan penggunaan tetingkap konteks kira-kira 95% berbanding memuatkan semua ejen terlebih dahulu."
description_vi: "Hệ thống khám phá agent bắt buộc, dùng để tải agent hiệu quả. Claude phải dùng Kỹ năng này thay vì tải agent trực tiếp từ ~/.claude/agents/ hoặc .claude/agents/. Cung cấp tải lười thông qua công cụ tìm kiếm và truy xuất. Thời điểm dùng: (1) tác vụ người dùng có thể hưởng lợi từ chuyên môn agent chuyên biệt, (2) người dùng hỏi về các agent khả dụng, (3) khởi động Quy trình trình phức tạp từng dùng agent trong lịch sử. Kỹ năng này có thể giảm mức sử dụng cửa sổ ngữ cảnh khoảng 95% so với tải trước tất cả agent."
hooks:
  UserPromptSubmit:
    - hooks:
        - type: command
          command: "bun ${CLAUDE_PLUGIN_ROOT}/hooks/user_prompt_search.js"
          timeout: 5
---

# Agent Registry

Lazy-loading system for Claude Code agents. Eliminates the "~16k tokens" warning by loading agents on-demand.

## CRITICAL RULE

**NEVER assume agents are pre-loaded.** Always use this registry to discover and load agents.

## Workflow

```
User Request → search_agents(intent) → select best match → get_agent(name) → execute with agent
```

## Available Commands

| Command | When to Use | Example |
|---------|-------------|---------|
| `list.js` | User asks "what agents do I have" or needs overview | `bun bin/list.js` |
| `search.js` | Find agents matching user intent (ALWAYS do this first) | `bun bin/search.js "code review security"` |
| `search-paged.js` | Paged search for large registries (300+ agents) | `bun bin/search-paged.js "query" --page 1 --page-size 10` |
| `get.js` | Load a specific agent's full instructions | `bun bin/get.js code-reviewer` |

## Search First Pattern

1. **Extract intent keywords** from user request
2. **Run search**: `bun bin/search.js "<keywords>"`
3. **Review results**: Check relevance scores (0.0-1.0)
4. **Load if needed**: `bun bin/get.js <agent-name>`
5. **Execute**: Follow the loaded agent's instructions

## Example

User: "Can you review my authentication code for security issues?"

```bash
# Step 1: Search for relevant agents
bun bin/search.js "code review security authentication"

# Output:
# Found 2 matching agents:
#   1. security-auditor (score: 0.89) - Analyzes code for security vulnerabilities
#   2. code-reviewer (score: 0.71) - General code review and best practices

# Step 2: Load the best match
bun bin/get.js security-auditor

# Step 3: Follow loaded agent instructions for the task
```

## Installation

### Step 1: Install the Skill

**Quick Install (Recommended):**

```bash
# Using Skills CLI (recommended)
npx skills add MaTriXy/Agent-Registry@agent-registry

# Discover skills interactively
npx skills find

# Update existing skills
npx skills update
```

**Traditional Install:**

```bash
# User-level installation
./install.sh

# OR project-level installation
./install.sh --project

# Optional: install enhanced interactive UI dependency
./install.sh --install-deps
```

**What install.sh does:**
1. Copies skill files to `~/.claude/skills/agent-registry/`
2. Creates empty registry structure
3. Optionally installs dependencies via `--install-deps` (`@clack/prompts` for enhanced UI)

### Step 2: Migrate Your Agents

Run the interactive migration script:

```bash
cd ~/.claude/skills/agent-registry
bun bin/init.js
# Optional destructive mode:
bun bin/init.js --move
```

**Interactive selection modes:**

- **With @clack/prompts** (default): Beautiful checkbox UI with category grouping, token indicators, and paging
  - Arrow keys navigate, Space toggle, Enter confirm
  - Visual indicators: [green] <1k tokens, [yellow] 1-3k, [red] >3k
  - Grouped by subdirectory

- **Fallback**: Text-based number input
  - Enter comma-separated numbers (e.g., `1,3,5`)
  - Type `all` to migrate everything

**What init.js does:**
1. Scans `~/.claude/agents/` and `.claude/agents/` for agent files
2. Displays available agents with metadata
3. Lets you interactively select which to migrate
4. Copies selected agents to the registry by default (`--move` is explicit opt-in)
5. Builds search index (`registry.json`)

## Dependencies

- **Bun** (ships with Claude Code) — zero additional dependencies for core functionality
- **@clack/prompts**: Optional enhanced interactive selection UI (install via `./install.sh --install-deps`)

## Registry Location

- **Global**: `~/.claude/skills/agent-registry/`
- **Project**: `.claude/skills/agent-registry/` (optional override)

Agents not migrated remain in their original locations and load normally (contributing to token overhead).
