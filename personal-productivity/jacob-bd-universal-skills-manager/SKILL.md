---
name: universal-skills-manager
description: |
  AI技能的总协调员。从多个来源（SkillsMP.com、SkillHub 和 ClawHub）发现技能，管理 Claude Code、Gemini CLI、Google Anti-Gravity、OpenCode 和其他 AI 工具的安装和同步。处理用户级（全局）和项目级（本地）范围。
description_en: "The chief coordinator for AI skills. Discovers skills from multiple sources (SkillsMP.com, SkillHub, and ClawHub), manages installation and synchronization for Claude Code, Gemini CLI, Google Anti-Gravity, OpenCode, and other AI tools. Handles both user-level (global) and project-level (local) scopes."
description_ar: "المنسق العام لمهارات الذكاء الاصطناعي. يكتشف المهارات من مصادر متعددة (SkillsMP.com وSkillHub وClawHub) ويدير تثبيت ومزامنة Claude Code و Gemini CLI وGoogle Anti-Gravity وOpenCode وأدوات الذكاء الاصطناعي الأخرى. يتعامل مع النطاق على مستوى المستخدم (عام) وعلى مستوى المشروع (محلي)."
description_ms: "Penyelaras utama Kemahiran AI. Temui Kemahiran daripada pelbagai sumber (SkillsMP.com, SkillHub dan ClawHub), urus pemasangan dan penyegerakan Claude Code, Gemini CLI, Google Anti-Gravity, OpenCode dan alat AI lain. Kendalikan skop peringkat pengguna (global) dan peringkat projek (tempatan)."
description_vi: "Điều phối viên chính của Kỹ năng AI. Khám phá Kỹ năng từ nhiều nguồn (SkillsMP.com, SkillHub và ClawHub), quản lý cài đặt và đồng bộ hóa Claude Code, Gemini CLI, Google Anti-Gravity, OpenCode và các công cụ AI khác. Xử lý phạm vi cấp người dùng (toàn cầu) và cấp dự án (cục bộ)."
compatibility: "Requires python3, curl, and network access to skillsmp.com, skills.palebluedot.live, clawhub.ai, and github.com"
metadata:
  homepage: https://github.com/jacob-bd/universal-skills-manager
  disable-model-invocation: "true"
  requires-bins: "python3, curl"
  primaryEnv: SKILLSMP_API_KEY
---

<!-- Version: 1.7.0 -->

# Universal Skills Manager

This skill empowers the agent to act as a centralized skill manager for AI capabilities. It discovers skills from multiple sources — SkillsMP.com (curated, AI semantic search), SkillHub (community skills, no API key required), and ClawHub (versioned skills, semantic search, no API key required) — and unifies skill management across multiple AI tools (Claude Code, Gemini, Anti-Gravity, OpenCode, Cline, Cursor, etc.), ensuring consistency and synchronization.

## When to Use This Skill

Activate this skill when the user:
- Wants to **find or search** for new skills.
- Wants to **install** a skill (from a search result or local file).
- Wants to **sync** skills between different AI tools (e.g., "Copy this Gemini skill to OpenCode").
- Asks to **move or copy** skills between scopes (User vs. Project).
- Mentions "Google Anti-Gravity", "OpenCode", or "Gemini" in the context of skills/extensions.
- Wants to **package a skill for claude.ai, Claude Desktop, or ChatGPT** (ZIP upload).

## Supported Ecosystem

This skill manages the following tools and scopes. Always verify these paths exist before acting.

| Tool | User Scope (Global) | Project Scope (Local) |
| :--- | :--- | :--- |
| **Gemini CLI** | `~/.gemini/skills/` | `./.gemini/skills/` |
| **Google Anti-Gravity** | `~/.gemini/antigravity/skills/` | `./.antigravity/extensions/` |
| **OpenCode** | `~/.config/opencode/skills/` | `./.opencode/skills/` |
| **OpenClaw** | `~/.openclaw/workspace/skills/` | `./.openclaw/skills/` |
| **Claude Code** | `~/.claude/skills/` | `./.claude/skills/` |
| **OpenAI Codex** | `~/.codex/skills/` | `./.codex/skills/` |
| **block/goose** | `~/.config/goose/skills/` | `./.goose/agents/` |
| **Roo Code** | `~/.roo/skills/` | `./.roo/skills/` |
| **Cursor** | `~/.cursor/skills/` | `./.cursor/skills/` |
| **Cline** | `~/.cline/skills/` | `./.cline/skills/` |

**Cloud Platforms (ZIP Upload Required):**

| Platform | Installation Method |
| :--- | :--- |
| **claude.ai** | Upload ZIP via Settings → Capabilities → Upload Skill |
| **Claude Desktop** | Upload ZIP via Settings → Capabilities → Upload Skill |
| **ChatGPT** | Upload ZIP via Profile → Skills → New skill → Upload from your computer |

*Note: claude.ai, Claude Desktop, and ChatGPT don't have access to local environment variables. Use the "Package for Cloud Upload" capability (Section 5) to create a ZIP. Embedding an API key is optional — SkillHub and ClawHub search work without one. If you do include a key, do NOT share the ZIP publicly (see Section 5 for credential safety guidance).*

*ChatGPT Skills are currently in beta and available on Business, Enterprise, Edu, Teachers, and Healthcare plans. Skills are off by default for Enterprise/Edu — workspace admins must enable them in Permissions & roles.*

**IMPORTANT - Universal Skills Manager Platform Limitations:**

This skill (Universal Skills Manager) requires network access to call the SkillsMP API, SkillHub API, ClawHub API, and GitHub. Handle these scenarios:

- **If user asks to package/ZIP the Universal Skills Manager itself for claude.ai or ChatGPT:**
  Tell the user: "The Universal Skills Manager won't work on claude.ai or ChatGPT because it requires network access to call the SkillsMP API, SkillHub API, ClawHub API, and GitHub APIs. These platforms' code execution environments don't allow outbound network requests. However, I can package OTHER skills for cloud upload - those will work as long as they don't require network access."

- **If user wants to try the Universal Skills Manager on Claude Desktop:**
  Tell the user: "Claude Desktop has network access capabilities, but there is a **known bug** where custom domains added to the 'Additional allowed domains' setting are not included in the network egress JWT token. This means the skill cannot reach the required APIs even after whitelisting them.

  **Required domains** (for when the bug is fixed):
  - `skillsmp.com` (for SkillsMP skill searches)
  - `skills.palebluedot.live` (for SkillHub skill searches)
  - `clawhub.ai` (for ClawHub skill searches and direct file downloads)
  - `api.github.com` and `raw.githubusercontent.com` (for skill downloads from GitHub)

  **Workaround:** Use Claude Code CLI instead, which has unrestricted network access and works with all three skill sources. You can install via: `curl -fsSL https://raw.githubusercontent.com/jacob-bd/universal-skills-manager/main/install.sh | sh -s -- --tools claude`"

*(Note: If a tool uses a different directory structure, ask the user to confirm the path, then note it for future reference.)*

## Core Capabilities

### 1. Smart Installation & Synchronization
**Trigger:** User asks to install a skill (e.g., "Install the debugging skill" or "Install skill ID xyz").

**Procedure:**
1.  **Identify Source:**
    *   If from SkillsMP search result: Use the `githubUrl` from the API response
    *   If from SkillHub search result: Fetch skill details via `/api/skills/{id}` to get `skillPath` and `branch`, then construct GitHub tree URL
    *   If from ClawHub search result: Use the `slug` to fetch content via ClawHub's `/file` endpoint (see Section C below)
    *   If from skill name/ID: Search available sources (SkillsMP, SkillHub, and/or ClawHub) to find the skill
    *   If local: Identify the source path
2.  **Verify Repository Structure (CRITICAL):**
    *   Before downloading, browse the GitHub repo to confirm the skill folder location
    *   Use GitHub API to list directory contents: `GET /repos/{owner}/{repo}/contents?ref={branch}`
    *   Look for folders containing `SKILL.md` - this is the actual skill directory
    *   Common patterns: `skill/`, `skills/{name}/`, root level, or custom folder names
    *   Confirm the correct path before generating the download URL
3.  **Download Using Helper Script:**
    *   Use `install_skill.py` (located in this skill's `scripts/` folder):
    ```bash
    python3 ~/.claude/skills/universal-skills-manager/scripts/install_skill.py \
      --url "https://github.com/{owner}/{repo}/tree/{branch}/{skill-folder}" \
      --dest "{target-path}" \
      --dry-run  # Preview first, then remove flag to install
    ```
    *   The script handles: atomic install, validation, subdirectories, safety checks
    *   **Safety feature**: Script will abort (exit code 4) if destination is a root skills directory
    *   **Update detection**: If skill exists, shows diff and prompts for confirmation
    *   **Security scan**: The install script automatically scans downloaded skills for security threats (invisible characters, data exfiltration, prompt injection). Review any findings before proceeding.
4.  **Determine Primary Target:**
    *   Ask: "Should this be installed Globally (User) or Locally (Project)?"
    *   Determine the primary tool (e.g., if user is in Claude Code, Claude is primary)
    *   **If the user specifies claude.ai, Claude Desktop, or ChatGPT as the target**, go to Step 4a instead of Step 5.

    **4a. Cloud Platform Target Flow (claude.ai / Claude Desktop / ChatGPT):**
    If the user wants the skill for claude.ai, Claude Desktop, or ChatGPT:
    1.  **Validate frontmatter** by running `validate_frontmatter.py` against the downloaded SKILL.md:
        ```bash
        python3 scripts/validate_frontmatter.py /path/to/downloaded/SKILL.md
        ```
    2.  **If the skill passes validation**, package it as a ZIP and provide upload instructions (see Step 6a below).
    3.  **If the skill fails validation**, notify the user with the exact issues before doing anything:
        > "This skill isn't formatted correctly for cloud upload. I found these issues:
        > - [list each issue from the validator, e.g., 'Unsupported top-level key: version', 'Description uses a YAML block scalar']
        >
        > I can fix these automatically — unsupported keys will be moved into metadata, block scalars will be converted to inline strings, etc. The skill's functionality won't change.
        >
        > Would you like me to fix it and package it?"
    4.  **If the user agrees**: Run the fix and re-validate:
        ```bash
        python3 scripts/validate_frontmatter.py /path/to/downloaded/SKILL.md --fix
        ```
        Then package as ZIP (Step 6a).
    5.  **If the user declines**: Skip cloud packaging. Offer to install the skill as-is to other locally detected tools instead.

    **6a. Package and deliver ZIP:**
    *   Create a ZIP containing the skill folder (with fixed SKILL.md if applicable)
    *   Provide upload instructions based on the target platform:
        > **For claude.ai / Claude Desktop:**
        > "Your skill is packaged and ready. To install:
        > 1. Go to Settings → Capabilities
        > 2. Click 'Upload skill' in the Skills section
        > 3. Select the ZIP file and upload"
        >
        > **For ChatGPT:**
        > "Your skill is packaged and ready. To install:
        > 1. Click your profile icon and select Skills (or go to chatgpt.com/skills)
        > 2. Click 'New skill'
        > 3. Select 'Upload from your computer'
        > 4. Select the ZIP file and upload"
    *   Continue to Step 5 to offer syncing to other local tools as well.

5.  **The "Sync Check" (CRITICAL):**
    *   **Scan:** Check if other supported tools are installed on the system (look for their config folders)
    *   **Propose:** "I see you also have OpenCode and Cursor installed. Do you want to sync this skill to them as well?"
6.  **Execute:**
    *   For each target location, ensure the parent directory exists: `mkdir -p {target-skills-dir}`
    *   Run the install script for each target location
    *   Ensure the standard structure is maintained
7.  **Report Success:**
    *   Show installed skill name, author, and location(s)
    *   Display GitHub URL and stars count for reference

### 2. The "Updates & Consistency" Check
**Trigger:** User modifies a skill or asks to "sync" skills.

**Procedure:**
1.  **Compare:** Check the modification times or content of the skill across all installed locations.
2.  **Report:** "The 'code-review' skill in Gemini is newer than the one in OpenCode."
3.  **Action:** Offer to overwrite older versions with the newer version to ensure consistency.

### 3. Skill Discovery (Multi-Source)
**Trigger:** User searches for skills (e.g., "Find a debugging skill" or "Search for React skills").

**Procedure:**
1.  **Discover API Key and Select Source:**
    *   **Step 1 - Environment Variable:** Check `$SKILLSMP_API_KEY`
        ```bash
        printenv SKILLSMP_API_KEY
        ```
        If set and non-empty, use SkillsMP as the primary search source.
        **Note:** Use `printenv` (not `echo $VAR`) — it queries the process environment directly and is more reliable across shell contexts.

    *   **Step 2 - Config File:** Check for `config.json` in this skill's directory
        ```bash
        # Look for config.json in skill directory (path varies by tool)
        cat ~/.claude/skills/universal-skills-manager/config.json 2>/dev/null
        ```
        If `skillsmp_api_key` field has a non-empty value, use SkillsMP as primary source.

    *   **Step 3 - Source Selection:** If no API key found, present the user with a choice:
        > "I don't see a SkillsMP API key configured. You have three options:
        >
        > A) Provide your SkillsMP API key (get one at skillsmp.com) — curated skills with AI semantic search
        >
        > B) Search SkillHub's open catalog — community skills, no API key needed
        >
        > C) Search ClawHub — versioned skills with semantic search, no API key needed
        >
        > Which would you prefer?"

        -   If user chooses **A**: Collect key, **validate it** (see below), store in memory for this session, proceed with SkillsMP
        -   If user chooses **B**: Proceed with SkillHub search (no key needed)
        -   If user chooses **C**: Proceed with ClawHub search (no key needed)

    *   **Key Validation:** SkillsMP API keys always start with `sk_live_skillsmp_`. If the user provides a key that does not match this prefix, reject it immediately:
        > "That doesn't look like a valid SkillsMP API key. Keys start with `sk_live_skillsmp_`. You can get one at https://skillsmp.com — or choose SkillHub/ClawHub search instead (no key needed)."

    *   **Security:** Never log, display, or echo the full API key value.

    **Note for claude.ai/Desktop/ChatGPT users:** Environment variables are not available. Use the "Package for Cloud Upload" capability (Section 5) to create a ZIP with your API key embedded, or provide your key when prompted.

2.  **Execute Search Based on Selected Source:**

    **If using SkillsMP (primary, curated):**
    -   **Choose method:**
        -   **Keyword Search** (`/api/v1/skills/search`): For specific terms, exact matches
        -   **AI Semantic Search** (`/api/v1/skills/ai-search`): For natural language queries (e.g., "help me debug code")
    -   **IMPORTANT:** Always capture the API key into a local variable first, then use it. Direct `$SKILLSMP_API_KEY` expansion in curl can fail in some shell contexts.
    -   **IMPORTANT:** Always include a `User-Agent` header. SkillsMP is behind Cloudflare, which blocks bare curl requests (403 Forbidden).
        ```bash
        # Step 1: Capture key (do this once per session)
        API_KEY=$(printenv SKILLSMP_API_KEY)

        # Step 2: Use ${API_KEY} in curl commands (User-Agent required)
        # Keyword Search
        curl -X GET "https://skillsmp.com/api/v1/skills/search?q={query}&limit=20&sortBy=recent" \
          -H "Authorization: Bearer ${API_KEY}" \
          -H "User-Agent: Universal-Skills-Manager"

        # AI Semantic Search (for natural language queries)
        curl -X GET "https://skillsmp.com/api/v1/skills/ai-search?q={query}" \
          -H "Authorization: Bearer ${API_KEY}" \
          -H "User-Agent: Universal-Skills-Manager"
        ```
    -   **Parse:** Extract from `data.skills[]` (keyword) or `data.data[]` (AI search)
    -   Available fields: `id`, `name`, `author`, `description`, `githubUrl`, `skillUrl`, `stars`, `updatedAt`
    -   **Note:** SkillsMP requires a `q` parameter — there is no browse/list endpoint. However, `q=*` works as a wildcard to surface top skills (combine with `sortBy=stars` for popularity). For dedicated browsing, use SkillHub or ClawHub instead (both support browsing by stars/downloads).

    **If using SkillHub (open catalog, no auth):**
    -   **Execute:**
        ```bash
        # SkillHub Search (no authentication required)
        curl -X GET "https://skills.palebluedot.live/api/skills?q={query}&limit=20" \
          -H "User-Agent: Universal-Skills-Manager"
        ```
    -   **Parse:** Extract from `skills[]` array
    -   Available fields: `id`, `name`, `description`, `githubOwner`, `githubRepo`, `githubStars`, `downloadCount`, `securityScore`
    -   **Note:** SkillHub does not have an AI semantic search — keyword search only

    **If using ClawHub (versioned skills, semantic search, no auth):**
    -   **Choose method:**
        -   **Semantic Search** (`/api/v1/search`): For natural language queries — returns results ranked by vector similarity `score`
        -   **Browse/List** (`/api/v1/skills`): For browsing by popularity, stars, or recency
    -   **Execute:**
        ```bash
        # Semantic Search (vector/similarity search)
        curl -X GET "https://clawhub.ai/api/v1/search?q={query}&limit=20" \
          -H "User-Agent: Universal-Skills-Manager"

        # Browse by stars, downloads, or trending
        curl -X GET "https://clawhub.ai/api/v1/skills?limit=20&sort=stars" \
          -H "User-Agent: Universal-Skills-Manager"
        # Other sort options: sort=downloads, sort=trending, sort=updated
        ```
    -   **Parse:**
        -   Semantic search: Extract from `results[]` array — each has `score`, `slug`, `displayName`, `summary`, `version`, `updatedAt`
        -   Browse: Extract from `items[]` array — each has `slug`, `displayName`, `summary`, `version`, `stats.stars`, `stats.downloads`
    -   **Note:** ClawHub hosts skill files directly (not on GitHub). Use the `slug` field when installing — see Section C.

3.  **Display Results (Unified Format):**
    Display results in a consistent table format regardless of source. Include the **Source** column to indicate origin:

    ```
    | # | Skill | Author | Stars | Source | Description |
    |---|-------|--------|-------|--------|-------------|
    | 1 | debugging-strategies | wshobson | 27,021 | SkillHub | Master systematic debugging... |
    | 2 | code-debugging | AuthorX | 15 | SkillsMP | Systematic debugging methodology... |
    | 3 | self-improving-agent | clawhub-user | 42 | ClawHub | Agent that improves itself... |
    ```

    -   For SkillsMP AI search: Also show relevance score
    -   For SkillHub: Show `securityScore` if available
    -   For ClawHub semantic search: Show similarity `score` if available
    -   Limit to top 10-15 results for readability

4.  **Search More Sources:**
    After displaying results from any source, offer to search the remaining unsearched sources:

    -   **If 2 sources remain:** "Want to also search {source1} or {source2}? Or both?"
    -   **If 1 source remains:** "Want to also search {source}?"

    Available sources: SkillsMP (requires API key), SkillHub (no key), ClawHub (no key)

    If yes:
    -   Query the selected source(s) with the same search terms
    -   **Deduplicate:** Compare results across sources:
        -   SkillsMP ↔ SkillHub: By full skill ID (`{owner}/{repo}/{path}`)
        -   ClawHub ↔ others: By skill name (ClawHub uses slugs, not GitHub paths)
    -   Append unique results to the display, labeled with their source tag

5.  **Offer Installation:**
    -   After displaying results, ask: "Which skill would you like to install?"
    -   For SkillsMP results: Note the skill's `githubUrl` for content fetching
    -   For SkillHub results: Note the skill's `id` for detail fetching (needed to get `skillPath` and `branch`)
    -   For ClawHub results: Note the skill's `slug` for direct file fetching via ClawHub's `/file` endpoint

### 4. Skill Matrix Report
**Trigger:** User asks for skill report/overview (e.g., "Show my skills", "What skills do I have?", "Skill report", "Compare my tools").

**Procedure:**
1.  **Detect Installed Tools:**
    Check which AI tools are installed by verifying their user-level skills directories exist:
    ```bash
    # Check each tool's skills directory
    ls -d ~/.claude/skills 2>/dev/null && echo "Claude: ✓"
    ls -d ~/.codex/skills 2>/dev/null && echo "Codex: ✓"
    ls -d ~/.gemini/skills 2>/dev/null && echo "Gemini: ✓"
    ls -d ~/.gemini/antigravity/skills 2>/dev/null && echo "Antigravity: ✓"
    ls -d ~/.openclaw/workspace/skills 2>/dev/null && echo "OpenClaw: ✓"
    ls -d ~/.cursor/skills 2>/dev/null && echo "Cursor: ✓"
    ls -d ~/.config/opencode/skills 2>/dev/null && echo "OpenCode: ✓"
    ls -d ~/.roo/skills 2>/dev/null && echo "Roo: ✓"
    ls -d ~/.config/goose/skills 2>/dev/null && echo "Goose: ✓"
    ls -d ~/.cline/skills 2>/dev/null && echo "Cline: ✓"
    ```

2.  **Collect All Skills:**
    For each detected tool, list skill folders:
    ```bash
    find ~/.{claude,codex,gemini,gemini/antigravity,openclaw/workspace,cursor,config/opencode,config/goose,roo,cline}/skills -maxdepth 1 -type d 2>/dev/null | \
      xargs -I{} basename {} | sort -u
    ```

3.  **Generate Matrix Table:**
    Create a markdown table where:
    - **Rows** = skill names (deduplicated across all tools)
    - **Columns** = only tools that are installed on the system
    - **Cells** = ✅ (installed) or ❌ (not installed)

    Example output:
    ```
    | Skill | Claude | Codex | Gemini |
    |-------|--------|-------|--------|
    | humanizer | ✅ | ❌ | ✅ |
    | skill-creator | ❌ | ✅ | ❌ |
    | using-superpowers | ✅ | ✅ | ✅ |
    ```

4.  **Show Summary:**
    - Total skills across all tools
    - Skills unique to one tool
    - Skills installed everywhere

### 5. Package for Cloud Upload (claude.ai / Claude Desktop / ChatGPT)

**Trigger:** User wants to use this skill in claude.ai, Claude Desktop, or ChatGPT (e.g., "Package this for claude.ai", "Create a ZIP for Claude Desktop", "Package for ChatGPT", "I want to upload this skill to claude.ai", "Prepare skill for web upload", "Package this for chatgpt.com").

**Procedure:**
1.  **Explain the Process:**
    "I'll create a ZIP file with this skill ready for upload to claude.ai, Claude Desktop, or ChatGPT. Since cloud environments don't have access to your local environment variables, I can optionally embed your API key in the package. Note: the API key is optional — SkillHub and ClawHub search work without one."

2.  **Validate Frontmatter Compatibility (CRITICAL — do this BEFORE packaging):**
    Run `validate_frontmatter.py` to check the SKILL.md against the Agent Skills spec (used by both claude.ai/Claude Desktop and ChatGPT):
    ```bash
    # Validate only (report issues)
    python3 scripts/validate_frontmatter.py /path/to/SKILL.md

    # Validate and auto-fix (overwrites file)
    python3 scripts/validate_frontmatter.py /path/to/SKILL.md --fix

    # Validate a ZIP file
    python3 scripts/validate_frontmatter.py /path/to/skill.zip --fix
    ```
    The script checks for unsupported top-level keys, nested metadata, non-string metadata values, and field length violations. With `--fix`, it automatically moves unsupported keys into `metadata`, flattens nested objects, and converts values to strings. Tell the user what was fixed. See Operational Rule 5 for the full spec.

3.  **Collect API Key (Optional):**
    *   Ask: "Would you like to include your SkillsMP API key for curated search? This is optional — SkillHub and ClawHub work without a key. If you skip this, the packaged skill will still work for SkillHub and ClawHub searches."
    *   If user wants to include a key:
        -   Ask: "Please provide your SkillsMP API key. You can get one at https://skillsmp.com"
        -   Wait for user to provide the key
        -   **Validate:** Key must start with `sk_live_skillsmp_`. If invalid, reject and re-prompt or offer to skip.
        -   **Security:** Do not echo or display the key back to the user
    *   If user skips, create the ZIP without `config.json`
    *   **Credential safety warning (IMPORTANT — always display this if a key is included):**
        > "**Security note:** This ZIP will contain your API key in plain text. Please follow these precautions:
        > - **Do NOT share** this ZIP publicly, post it online, or commit it to version control
        > - **Do NOT distribute** this ZIP to others — each user should package their own
        > - **Use a scoped/least-privilege key** if your provider supports it
        > - **Rotate your key** if you suspect the ZIP was exposed
        > - The key is stored locally in `config.json` inside the ZIP and is only used at runtime to authenticate with the SkillsMP API"

4.  **Create Package Contents:**
    *   Create a temporary directory structure:
        ```
        universal-skills-manager/
        ├── SKILL.md          # Copy from current skill
        ├── config.json       # Create with embedded API key
        └── scripts/
            └── install_skill.py  # Copy from current skill
        ```
    *   Generate `config.json` with the user's API key:
        ```json
        {
          "skillsmp_api_key": "USER_PROVIDED_KEY_HERE"
        }
        ```

5.  **Create ZIP File:**
    *   Use Python to create the ZIP:
        ```python
        import zipfile
        import json
        import tempfile
        from pathlib import Path
        
        # Create ZIP in user's Downloads or current directory
        zip_path = Path.home() / "Downloads" / "universal-skills-manager.zip"
        skill_dir = Path("~/.claude/skills/universal-skills-manager").expanduser()
        
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # Copy skill files
            for file_path in skill_dir.rglob('*'):
                if file_path.is_file() and file_path.name != 'config.json':
                    rel_path = file_path.relative_to(skill_dir)
                    dest = temp_path / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(file_path.read_bytes())
            
            # Create config.json with API key
            config = {"skillsmp_api_key": "USER_API_KEY"}
            (temp_path / "config.json").write_text(json.dumps(config, indent=2))
            
            # Create ZIP
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                for file_path in temp_path.rglob('*'):
                    if file_path.is_file():
                        arcname = f"universal-skills-manager/{file_path.relative_to(temp_path)}"
                        zf.write(file_path, arcname)
        ```
    *   Alternatively, provide the ZIP as a downloadable artifact

6.  **Provide Upload Instructions:**
    *   "Your skill package is ready! To use it:"
    *   **For claude.ai / Claude Desktop:**
        *   "1. Download the ZIP file"
        *   "2. Go to Settings → Capabilities"
        *   "3. Click 'Upload skill' in the Skills section"
        *   "4. Select the ZIP file and upload"
        *   "5. Enable the skill and start using it!"
    *   **For ChatGPT:**
        *   "1. Download the ZIP file"
        *   "2. Click your profile icon and select Skills (or go to chatgpt.com/skills)"
        *   "3. Click 'New skill'"
        *   "4. Select 'Upload from your computer'"
        *   "5. Select the ZIP file and upload"
        *   "6. The skill is now installed and ChatGPT will use it when relevant!"

7.  **Security Reminder:**
    *   If a key was embedded: "This ZIP contains your API key. Do NOT share it publicly, distribute it to others, or commit it to version control. If you need to share the skill, create a key-free version (without `config.json`) and let each user add their own key."
    *   If no key was embedded: "This ZIP is safe to share — it contains no credentials. Recipients can add their own API key later, or use SkillHub/ClawHub search which requires no key."

## Operational Rules

1.  **Structure Integrity:** When installing, always ensure the skill has its own folder (e.g., `.../skills/my-skill/`). Do not dump loose files into the root skills directory. Always run `mkdir -p` on the target path before copying files.
2.  **Conflict Safety:** If a skill already exists at a target location, **always** ask before overwriting, unless the user explicitly requested a "Force Sync."
3.  **User-Agent Required:** Always include `-H "User-Agent: Universal-Skills-Manager"` in all curl requests. APIs behind Cloudflare (like SkillsMP) return 403 Forbidden for bare curl requests without a User-Agent header.
4.  **OpenClaw Note:** OpenClaw may require a restart to pick up new skills if `skills.load.watch` is not enabled in `openclaw.json`. Warn the user of this after installation.
5.  **Cross-Platform Adaptation:**
    *   Gemini uses `SKILL.md`.
    *   Cline uses the same `SKILL.md` format with `name` and `description` frontmatter. The `name` field must match the directory name. No manifest generation required. Note: Cline also reads `.claude/skills/` at the project level, so Claude Code project skills work in Cline automatically.
    *   If OpenCode or Anti-Gravity require a specific manifest (e.g., `manifest.json`), generate a basic one based on the `SKILL.md` frontmatter during installation.
6.  **Cloud Platform Frontmatter Compatibility Check (claude.ai / Claude Desktop / ChatGPT):**
    When a user wants to upload or package a skill for **claude.ai**, **Claude Desktop**, or **ChatGPT**, validate the SKILL.md frontmatter against the [Agent Skills specification](https://agentskills.io/specification). All three platforms use strict frontmatter validation that rejects ambiguous YAML constructs like block scalars. Non-compliant skills will be rejected with "malformed YAML frontmatter" or "unexpected key" errors.

    **Allowed top-level frontmatter fields (Agent Skills spec):**

    | Field | Required | Constraints |
    | :--- | :--- | :--- |
    | `name` | Yes | Max 64 chars, lowercase letters/numbers/hyphens only, must match directory name |
    | `description` | Yes | Max 1024 chars. No angle brackets (`<` or `>`). Avoid literal block scalars (`\|`) — known to fail with blank lines. Folded scalars (`>`) work but inline strings are safest |
    | `license` | No | License name or reference to bundled file |
    | `compatibility` | No | Max 500 chars, environment requirements |
    | `metadata` | No | Flat key-value pairs only (string keys to string values — no nested objects, no arrays) |
    | `allowed-tools` | No | Space-delimited list of pre-approved tools (experimental) |

    **Use the validation script (preferred — avoids manual YAML errors):**
    ```bash
    # Validate a SKILL.md
    python3 scripts/validate_frontmatter.py /path/to/SKILL.md

    # Validate and auto-fix in place
    python3 scripts/validate_frontmatter.py /path/to/SKILL.md --fix

    # Validate and fix a ZIP file (rewrites SKILL.md inside the ZIP)
    python3 scripts/validate_frontmatter.py /path/to/skill.zip --fix
    ```
    The script (`scripts/validate_frontmatter.py`) is zero-dependency Python 3. It checks all constraints and with `--fix` automatically applies these corrections:
    -   Moves unsupported top-level keys (e.g., `version`, `author`, `homepage`, `category`) into `metadata` as string values
    -   Flattens nested `metadata` objects (e.g., `metadata.clawdbot.requires.bins: [x, y]` → `metadata.clawdbot-requires-bins: "x, y"`)
    -   Converts non-string metadata values to quoted strings (e.g., `true` → `"true"`)
    -   Collapses literal block scalar (`|`) descriptions to inline quoted strings (known to fail with blank lines). Folded scalars (`>`) trigger a warning but work in current Claude Desktop
    -   Strips angle brackets (`<` `>`) from description (Anthropic's validator rejects them)
    -   Converts YAML list-format `allowed-tools` to space-delimited string
    -   Truncates `description` if over 1024 chars
    -   Validates the fix and reports if any issues remain

    **If the script is not available**, do the validation manually:
    1.  Read the SKILL.md frontmatter
    2.  Check all top-level keys are in the allowed set: `name`, `description`, `license`, `compatibility`, `metadata`, `allowed-tools`
    3.  If `metadata` is present, verify all values are strings (no nested objects or arrays)
    4.  Verify `name` is lowercase with hyphens only, max 64 chars
    5.  Verify `description` is max 1024 chars

    **If validation fails**, tell the user exactly what's wrong and offer to fix it (run the script with `--fix`, or apply the fixes manually).

## Available Tools
- `bash` (curl): Make API calls to SkillsMP.com, SkillHub (skills.palebluedot.live), and ClawHub (clawhub.ai); fetch skill content from GitHub or ClawHub directly.
- `web_fetch`: Fetch skill content from GitHub raw URLs, SkillHub API, or ClawHub API (alternative to curl).
- `read_file` / `write_file`: Manage local skill files.
- `glob`: Find existing skills in local directories.

## Implementation Details

### Skill Structure
Skills typically contain:
- **SKILL.md** (required): Main instructions with frontmatter.
- **Reference docs**: Additional documentation files.
- **Scripts**: Helper scripts (Python, shell, etc.).
- **Config files**: JSON, YAML configurations.

### Installation Logic

#### A. Installing from SkillsMP API
1.  **Fetch Skill Content:**
    -   Convert `githubUrl` to raw content URL:
        ```
        Input:  https://github.com/{user}/{repo}/tree/{branch}/{path}
        Output: https://raw.githubusercontent.com/{user}/{repo}/{branch}/{path}/SKILL.md
        ```
    -   Fetch the SKILL.md content using curl or web_fetch

2.  **Create Directory:**
    -   Use skill `name` from API response for directory: `.../skills/{skill-name}/`
    -   Example: `.../skills/code-debugging/`

3.  **Save SKILL.md:**
    -   Write the fetched content to `SKILL.md` in the new directory
    -   Preserve the original YAML frontmatter and content

4.  **Handle Additional Files (Optional):**
    -   Check if GitHub repo has additional files (reference docs, scripts)
    -   Optionally fetch and save them to maintain complete skill package

5.  **Confirm:**
    -   Report: "Installed '{name}' by {author} to {path}"
    -   Show GitHub URL and stars count
    -   Offer sync to other AI tools

#### B. Installing from SkillHub
1.  **Fetch Skill Details:**
    -   Use the skill's `id` from the search result to get full details:
        ```bash
        curl -X GET "https://skills.palebluedot.live/api/skills/{id}"
        ```
    -   **IMPORTANT:** The `id` field (e.g., `wshobson/agents/debugging-strategies`) does NOT map to the file path within the repo. You MUST use the detail endpoint to get the actual `skillPath` and `branch`.
    -   Extract from response: `githubOwner`, `githubRepo`, `branch`, `skillPath`

2.  **Construct GitHub URL:**
    -   Build the GitHub tree URL from the detail response:
        ```
        https://github.com/{githubOwner}/{githubRepo}/tree/{branch}/{skillPath}
        ```
    -   Example: `https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/debugging-strategies`

3.  **Download Using Helper Script:**
    -   From this point, the flow is identical to SkillsMP installation:
        ```bash
        python3 ~/.claude/skills/universal-skills-manager/scripts/install_skill.py \
          --url "https://github.com/{githubOwner}/{githubRepo}/tree/{branch}/{skillPath}" \
          --dest "{target-path}"
        ```

4.  **Confirm:**
    -   Report: "Installed '{name}' from SkillHub to {path}"
    -   Show GitHub URL and stars count
    -   Offer sync to other AI tools

#### C. Installing from ClawHub
ClawHub hosts skill files directly (not on GitHub), so the install flow bypasses `install_skill.py` and fetches content via ClawHub's API.

1.  **Fetch SKILL.md Content:**
    -   Use ClawHub's file endpoint to get the raw SKILL.md:
        ```bash
        curl -s "https://clawhub.ai/api/v1/skills/{slug}/file?path=SKILL.md" \
          -H "User-Agent: Universal-Skills-Manager" \
          -o /tmp/clawhub-{slug}/SKILL.md
        ```
    -   **IMPORTANT:** This endpoint returns raw `text/plain` content, NOT JSON. Save the response body directly as the file.
    -   The `x-content-sha256` response header can be used to verify file integrity.

2.  **Handle Multi-File Skills (if applicable):**
    -   If the skill has additional files (scripts, configs), use ClawHub's download endpoint:
        ```bash
        curl -s "https://clawhub.ai/api/v1/download?slug={slug}" \
          -H "User-Agent: Universal-Skills-Manager" \
          -o /tmp/clawhub-{slug}.zip
        unzip -o /tmp/clawhub-{slug}.zip -d /tmp/clawhub-{slug}/
        ```
    -   To check if a skill has multiple files, inspect the detail response from `GET /api/v1/skills/{slug}` — the `latestVersion` object may indicate file count.

3.  **Run Security Scan:**
    -   Since `install_skill.py` is bypassed, run the security scanner manually:
        ```bash
        python3 ~/.claude/skills/universal-skills-manager/scripts/scan_skill.py /tmp/clawhub-{slug}/
        ```
    -   Review any findings before proceeding. ClawHub has VirusTotal integration but our scan provides an additional layer.

4.  **Validate YAML Frontmatter:**
    -   Verify the SKILL.md has valid YAML frontmatter (name, description fields).
    -   If invalid, warn the user and ask whether to proceed.

5.  **Create Directory and Install:**
    -   Create the target directory: `.../skills/{slug}/`
    -   Copy all files from the temp directory to the destination:
        ```bash
        mkdir -p {target-path}/{slug}
        cp -r /tmp/clawhub-{slug}/* {target-path}/{slug}/
        ```

6.  **Confirm:**
    -   Report: "Installed '{displayName}' (v{version}) from ClawHub to {path}"
    -   Show version info and stars count
    -   Offer sync to other AI tools

7.  **Cleanup:**
    -   Remove the temporary directory:
        ```bash
        rm -rf /tmp/clawhub-{slug}/ /tmp/clawhub-{slug}.zip
        ```

#### D. Installing from Local Source (Sync/Copy)
1.  **Retrieve:** Read all files from the source directory.
2.  **Create Directory:** Create the target directory `.../skills/{slug}/`.
3.  **Save Files:** Copy all files to the new location, preserving filenames.

### SkillsMP API Configuration

**Base URL:** `https://skillsmp.com/api/v1`

**Authentication:**
```bash
Authorization: Bearer $SKILLSMP_API_KEY
```

**Available Endpoints:**
- `GET /api/v1/skills/search?q={query}&page={1}&limit={20}&sortBy={recent|stars}`
- `GET /api/v1/skills/ai-search?q={query}`

**Response Format (Keyword Search):**
```json
{
  "success": true,
  "data": {
    "skills": [
      {
        "id": "...",
        "name": "skill-name",
        "author": "AuthorName",
        "description": "...",
        "githubUrl": "https://github.com/user/repo/tree/main/path",
        "skillUrl": "https://skillsmp.com/skills/...",
        "stars": 10,
        "updatedAt": 1768838561
      }
    ],
    "pagination": {
      "page": 1,
      "limit": 20,
      "total": 3601,
      "totalPages": 1801,
      "hasNext": true
    }
  }
}
```

**Response Format (AI Search):**
```json
{
  "success": true,
  "data": {
    "search_query": "...",
    "data": [
      {
        "file_id": "...",
        "filename": "...",
        "score": 0.656,
        "skill": {
          "id": "...",
          "name": "...",
          "author": "...",
          "description": "...",
          "githubUrl": "...",
          "skillUrl": "...",
          "stars": 0,
          "updatedAt": 1769542668
        }
      }
    ]
  }
}
```

**Error Handling:**
- `401`: Invalid or missing API key
- `400`: Missing required query parameter
- `500`: Internal server error

### SkillHub API Configuration

**Base URL:** `https://skills.palebluedot.live/api`

**Authentication:** None required (open API)

**Available Endpoints:**
- `GET /api/skills?q={query}&limit={20}` — Search skills by keyword
- `GET /api/skills/{id}` — Get full skill details (includes `skillPath`, `branch`, `rawContent`)
- `GET /api/categories` — List skill categories
- `GET /api/health` — Health check

**Search Response Format:**
```json
{
  "skills": [
    {
      "id": "wshobson/agents/debugging-strategies",
      "name": "debugging-strategies",
      "description": "Master systematic debugging...",
      "githubOwner": "wshobson",
      "githubRepo": "agents",
      "githubStars": 27021,
      "downloadCount": 0,
      "securityScore": 100,
      "securityStatus": null,
      "rating": 0,
      "isVerified": false,
      "compatibility": { "platforms": [] }
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 1000,
    "totalPages": 50
  },
  "searchEngine": "meilisearch",
  "processingTimeMs": 10
}
```

**Detail Response Format (GET /api/skills/{id}):**
```json
{
  "id": "wshobson/agents/debugging-strategies",
  "name": "debugging-strategies",
  "description": "...",
  "githubOwner": "wshobson",
  "githubRepo": "agents",
  "skillPath": "plugins/developer-essentials/skills/debugging-strategies",
  "branch": "main",
  "githubStars": 27021,
  "rawContent": "---\nname: debugging-strategies\n..."
}
```

**Key Fields for Installation:**
- `skillPath`: The actual directory path within the GitHub repo (CRITICAL — the `id` does NOT match the file path)
- `branch`: The branch name (e.g., `main`)
- `githubOwner` + `githubRepo`: Used to construct the GitHub URL
- `rawContent`: Full SKILL.md content (can be used as fallback if GitHub is unreachable)

**Error Handling:**
- `404`: Skill not found
- `500`: Internal server error

### ClawHub API Configuration

**Base URL:** `https://clawhub.ai/api/v1`

**Authentication:** None required (open API)

**Rate Limits:** 120 reads/min per IP (shown in `x-ratelimit-remaining` and `x-ratelimit-reset` response headers)

**Available Endpoints:**
- `GET /api/v1/search?q={query}&limit={20}` — Semantic/vector search (ranked by similarity score)
- `GET /api/v1/skills?limit={20}&sort={stars|downloads|updated|trending}&cursor={cursor}` — Browse/list with cursor pagination
- `GET /api/v1/skills/{slug}` — Get full skill details (owner, version, moderation status)
- `GET /api/v1/skills/{slug}/file?path={filepath}&version={ver}` — Get raw file content (text/plain, NOT JSON)
- `GET /api/v1/download?slug={slug}&version={ver}` — Download full skill as ZIP

**Search Response Format (GET /api/v1/search):**
```json
{
  "results": [
    {
      "score": 0.82,
      "slug": "self-improving-agent",
      "displayName": "Self-Improving Agent",
      "summary": "An agent that iteratively improves itself...",
      "version": "1.0.0",
      "updatedAt": "2026-01-15T10:30:00Z"
    }
  ]
}
```

**Browse Response Format (GET /api/v1/skills):**
```json
{
  "items": [
    {
      "slug": "self-improving-agent",
      "displayName": "Self-Improving Agent",
      "summary": "...",
      "version": "1.0.0",
      "stats": {
        "stars": 42,
        "downloads": 150
      }
    }
  ],
  "nextCursor": "eyJ..."
}
```

**Detail Response Format (GET /api/v1/skills/{slug}):**
```json
{
  "skill": {
    "slug": "self-improving-agent",
    "displayName": "Self-Improving Agent",
    "summary": "...",
    "version": "1.0.0"
  },
  "owner": {
    "handle": "username",
    "displayName": "User Name"
  },
  "latestVersion": "1.0.0",
  "moderation": "approved"
}
```

**File Endpoint (GET /api/v1/skills/{slug}/file?path=SKILL.md):**
- Returns raw `text/plain` content (NOT JSON)
- Response headers include `x-content-sha256` (integrity hash) and `x-content-size` (byte count)
- Use `version` query param to fetch a specific version (defaults to latest)

**Key Differences from SkillsMP/SkillHub:**
- **Direct hosting:** ClawHub hosts skill files directly — no GitHub URL construction needed
- **Versioned skills:** Each skill has explicit version numbers; use `version` param to pin
- **Slug-based IDs:** Skills are identified by `slug` (e.g., `self-improving-agent`), not GitHub paths
- **Semantic search built-in:** The `/search` endpoint uses vector similarity, not keyword matching
- **VirusTotal integration:** ClawHub scans skills via VirusTotal partnership; `moderation` field indicates status

**Error Handling:**
- `404`: Skill or file not found
- `429`: Rate limit exceeded (120 reads/min)
- `500`: Internal server error

### Guidelines
-   **Multi-Source Search:** Use SkillsMP as the primary source when an API key is available. Offer SkillHub and ClawHub as alternative or additional sources.
-   **Prefer AI/Semantic Search:** For natural language queries, use SkillsMP `/ai-search` or ClawHub `/search` (both support semantic matching). SkillHub only supports keyword search.
-   **Source Labeling:** Always label results with their source (`[SkillsMP]`, `[SkillHub]`, or `[ClawHub]`) so users can distinguish between sources.
-   **SkillHub Detail Lookup:** When installing from SkillHub, always fetch the detail endpoint first to get the correct `skillPath` and `branch`. Never try to parse the `id` field as a file path.
-   **ClawHub Direct Hosting:** ClawHub hosts skill files directly — use the `/file` endpoint to fetch content. No GitHub URL construction is needed. Use the `slug` field as the skill identifier.
-   **ClawHub Versioning:** ClawHub skills have explicit version numbers. Show the version in install confirmations. Use the `version` query param to pin a specific version if needed.
-   **Deduplication:** When showing results from multiple sources, deduplicate: SkillsMP ↔ SkillHub by full skill ID (`{owner}/{repo}/{path}`); ClawHub ↔ others by skill name (since ClawHub uses slugs, not GitHub paths).
-   **Verify Content:** After fetching from any source, verify the SKILL.md has valid YAML frontmatter.
-   **Structure Integrity:** Maintain the `.../skills/{skill-name}/SKILL.md` structure.
-   **Syncing:** After installing a skill, offer to sync (copy) it to other detected AI tools.
-   **GitHub URLs:** For SkillsMP/SkillHub installs, always convert tree URLs to raw.githubusercontent.com URLs for content fetching.
-   **Security:** Security scanning runs on all installs regardless of source (SkillsMP, SkillHub, or ClawHub). SkillHub's `securityScore` and ClawHub's VirusTotal `moderation` status are informational only — our own `scan_skill.py` at install time is authoritative.

---

## 中文说明

<!-- Version: 1.7.0 -->

# 通用技能管理器（Universal Skills Manager）

本技能使智能体能够充当 AI 能力的集中式技能管理器。它从多个来源发现技能——SkillsMP.com（精选、AI 语义搜索）、SkillHub（社区技能，无需 API 密钥）以及 ClawHub（带版本的技能、语义搜索、无需 API 密钥）——并在多种 AI 工具（Claude Code、Gemini、Anti-Gravity、OpenCode、Cline、Cursor 等）之间统一技能管理，确保一致性与同步。

## 何时使用本技能

当用户出现以下情形时激活本技能：
- 想要**查找或搜索**新技能。
- 想要**安装**某个技能（从搜索结果或本地文件）。
- 想要在不同 AI 工具之间**同步**技能（例如"将这个 Gemini 技能复制到 OpenCode"）。
- 要求在不同范围之间**移动或复制**技能（用户 vs. 项目）。
- 在技能/扩展的语境中提到 "Google Anti-Gravity"、"OpenCode" 或 "Gemini"。
- 想要**为 claude.ai、Claude Desktop 或 ChatGPT 打包技能**（ZIP 上传）。

## 支持的生态系统

本技能管理以下工具与范围。在操作前请始终验证这些路径存在。

| 工具 | 用户范围（全局） | 项目范围（本地） |
| :--- | :--- | :--- |
| **Gemini CLI** | `~/.gemini/skills/` | `./.gemini/skills/` |
| **Google Anti-Gravity** | `~/.gemini/antigravity/skills/` | `./.antigravity/extensions/` |
| **OpenCode** | `~/.config/opencode/skills/` | `./.opencode/skills/` |
| **OpenClaw** | `~/.openclaw/workspace/skills/` | `./.openclaw/skills/` |
| **Claude Code** | `~/.claude/skills/` | `./.claude/skills/` |
| **OpenAI Codex** | `~/.codex/skills/` | `./.codex/skills/` |
| **block/goose** | `~/.config/goose/skills/` | `./.goose/agents/` |
| **Roo Code** | `~/.roo/skills/` | `./.roo/skills/` |
| **Cursor** | `~/.cursor/skills/` | `./.cursor/skills/` |
| **Cline** | `~/.cline/skills/` | `./.cline/skills/` |

**云平台（需 ZIP 上传）：**

| 平台 | 安装方式 |
| :--- | :--- |
| **claude.ai** | 通过 Settings → Capabilities → Upload Skill 上传 ZIP |
| **Claude Desktop** | 通过 Settings → Capabilities → Upload Skill 上传 ZIP |
| **ChatGPT** | 通过 Profile → Skills → New skill → Upload from your computer 上传 ZIP |

*注意：claude.ai、Claude Desktop 和 ChatGPT 无法访问本地环境变量。使用"为云上传打包"能力（第 5 节）来创建 ZIP。嵌入 API 密钥是可选的——SkillHub 与 ClawHub 搜索无需密钥即可工作。如果你确实包含密钥，请勿公开分享该 ZIP（凭证安全指引见第 5 节）。*

*ChatGPT Skills 目前处于测试阶段，可用于 Business、Enterprise、Edu、Teachers 和 Healthcare 套餐。对于 Enterprise/Edu，技能默认关闭——工作区管理员必须在 Permissions & roles 中启用它们。*

**重要 —— 通用技能管理器的平台限制：**

本技能（通用技能管理器）需要网络访问以调用 SkillsMP API、SkillHub API、ClawHub API 和 GitHub。请处理以下场景：

- **如果用户要求为 claude.ai 或 ChatGPT 打包/压缩通用技能管理器本身：**
  告诉用户："通用技能管理器无法在 claude.ai 或 ChatGPT 上工作，因为它需要网络访问来调用 SkillsMP API、SkillHub API、ClawHub API 和 GitHub API。这些平台的代码执行环境不允许出站网络请求。不过，我可以为云上传打包其他技能——只要它们不需要网络访问，就能正常工作。"

- **如果用户想在 Claude Desktop 上尝试通用技能管理器：**
  告诉用户："Claude Desktop 具备网络访问能力，但存在一个**已知 bug**：添加到 'Additional allowed domains' 设置中的自定义域名不会被纳入网络出口的 JWT token。这意味着即使将这些 API 加入白名单，技能也无法访问它们。

  **所需域名**（待 bug 修复后）：
  - `skillsmp.com`（用于 SkillsMP 技能搜索）
  - `skills.palebluedot.live`（用于 SkillHub 技能搜索）
  - `clawhub.ai`（用于 ClawHub 技能搜索和直接文件下载）
  - `api.github.com` 和 `raw.githubusercontent.com`（用于从 GitHub 下载技能）

  **变通方案：** 改用 Claude Code CLI，它具有不受限的网络访问并能与全部三个技能来源协同工作。你可以通过以下方式安装：`curl -fsSL https://raw.githubusercontent.com/jacob-bd/universal-skills-manager/main/install.sh | sh -s -- --tools claude`"

*（注意：如果某个工具使用不同的目录结构，请让用户确认路径，然后将其记录下来以备日后参考。）*

## 核心能力

### 1. 智能安装与同步
**触发：** 用户要求安装技能（例如"安装这个调试技能"或"安装技能 ID xyz"）。

**流程：**
1.  **确定来源：**
    *   若来自 SkillsMP 搜索结果：使用 API 响应中的 `githubUrl`
    *   若来自 SkillHub 搜索结果：通过 `/api/skills/{id}` 获取技能详情以得到 `skillPath` 和 `branch`，然后构造 GitHub tree URL
    *   若来自 ClawHub 搜索结果：使用 `slug` 通过 ClawHub 的 `/file` 端点获取内容（见下方 C 节）
    *   若来自技能名/ID：搜索可用来源（SkillsMP、SkillHub 和/或 ClawHub）以找到该技能
    *   若为本地：确定来源路径
2.  **验证仓库结构（关键）：**
    *   下载前，浏览 GitHub 仓库以确认技能文件夹的位置
    *   使用 GitHub API 列出目录内容：`GET /repos/{owner}/{repo}/contents?ref={branch}`
    *   查找包含 `SKILL.md` 的文件夹——这就是实际的技能目录
    *   常见模式：`skill/`、`skills/{name}/`、根级别，或自定义文件夹名
    *   在生成下载 URL 之前确认正确路径
3.  **使用辅助脚本下载：**
    *   使用 `install_skill.py`（位于本技能的 `scripts/` 文件夹）：
    ```bash
    python3 ~/.claude/skills/universal-skills-manager/scripts/install_skill.py \
      --url "https://github.com/{owner}/{repo}/tree/{branch}/{skill-folder}" \
      --dest "{target-path}" \
      --dry-run  # Preview first, then remove flag to install
    ```
    *   该脚本处理：原子安装、校验、子目录、安全检查
    *   **安全特性**：如果目标是根技能目录，脚本将中止（退出码 4）
    *   **更新检测**：如果技能已存在，显示差异并提示确认
    *   **安全扫描**：安装脚本会自动扫描下载的技能是否存在安全威胁（不可见字符、数据外泄、提示词注入）。在继续之前请审查任何发现。
4.  **确定主目标：**
    *   询问："这应该全局（用户）安装还是本地（项目）安装？"
    *   确定主工具（例如，如果用户在 Claude Code 中，则 Claude 为主）
    *   **如果用户指定 claude.ai、Claude Desktop 或 ChatGPT 作为目标**，转到步骤 4a 而非步骤 5。

    **4a. 云平台目标流程（claude.ai / Claude Desktop / ChatGPT）：**
    如果用户想要为 claude.ai、Claude Desktop 或 ChatGPT 获取技能：
    1.  **校验 frontmatter**，对下载的 SKILL.md 运行 `validate_frontmatter.py`：
        ```bash
        python3 scripts/validate_frontmatter.py /path/to/downloaded/SKILL.md
        ```
    2.  **如果技能通过校验**，将其打包为 ZIP 并提供上传说明（见下方步骤 6a）。
    3.  **如果技能未通过校验**，在做任何事之前用确切的问题通知用户：
        > "这个技能的格式不适合云上传。我发现了以下问题：
        > - [逐条列出校验器报告的问题，例如 'Unsupported top-level key: version'、'Description uses a YAML block scalar']
        >
        > 我可以自动修复——不受支持的键会被移入 metadata，块标量会被转换为内联字符串，等等。技能的功能不会改变。
        >
        > 你希望我修复并打包它吗？"
    4.  **如果用户同意**：运行修复并重新校验：
        ```bash
        python3 scripts/validate_frontmatter.py /path/to/downloaded/SKILL.md --fix
        ```
        然后打包为 ZIP（步骤 6a）。
    5.  **如果用户拒绝**：跳过云打包。改为提供将技能按原样安装到其他本地检测到的工具。

    **6a. 打包并交付 ZIP：**
    *   创建一个包含技能文件夹的 ZIP（如适用，含已修复的 SKILL.md）
    *   根据目标平台提供上传说明：
        > **对于 claude.ai / Claude Desktop：**
        > "你的技能已打包就绪。安装方法：
        > 1. 前往 Settings → Capabilities
        > 2. 在 Skills 区域点击 'Upload skill'
        > 3. 选择 ZIP 文件并上传"
        >
        > **对于 ChatGPT：**
        > "你的技能已打包就绪。安装方法：
        > 1. 点击你的个人资料图标并选择 Skills（或前往 chatgpt.com/skills）
        > 2. 点击 'New skill'
        > 3. 选择 'Upload from your computer'
        > 4. 选择 ZIP 文件并上传"
    *   继续步骤 5，同时提供向其他本地工具同步。

5.  **"同步检查"（关键）：**
    *   **扫描：** 检查系统上是否安装了其他受支持的工具（查找它们的配置文件夹）
    *   **提议：** "我看到你还安装了 OpenCode 和 Cursor。你想把这个技能也同步到它们吗？"
6.  **执行：**
    *   对每个目标位置，确保父目录存在：`mkdir -p {target-skills-dir}`
    *   对每个目标位置运行安装脚本
    *   确保维持标准结构
7.  **报告成功：**
    *   显示已安装的技能名称、作者和位置
    *   显示 GitHub URL 和 stars 数以供参考

### 2. "更新与一致性"检查
**触发：** 用户修改某个技能或要求"同步"技能。

**流程：**
1.  **比较：** 检查该技能在所有已安装位置的修改时间或内容。
2.  **报告：** "Gemini 中的 'code-review' 技能比 OpenCode 中的更新。"
3.  **操作：** 提议用较新版本覆盖较旧版本以确保一致性。

### 3. 技能发现（多来源）
**触发：** 用户搜索技能（例如"找一个调试技能"或"搜索 React 技能"）。

**流程：**
1.  **发现 API 密钥并选择来源：**
    *   **步骤 1 - 环境变量：** 检查 `$SKILLSMP_API_KEY`
        ```bash
        printenv SKILLSMP_API_KEY
        ```
        若已设置且非空，使用 SkillsMP 作为主搜索来源。
        **注意：** 使用 `printenv`（而非 `echo $VAR`）——它直接查询进程环境，在不同 shell 上下文中更可靠。

    *   **步骤 2 - 配置文件：** 在本技能目录中检查 `config.json`
        ```bash
        # Look for config.json in skill directory (path varies by tool)
        cat ~/.claude/skills/universal-skills-manager/config.json 2>/dev/null
        ```
        若 `skillsmp_api_key` 字段有非空值，使用 SkillsMP 作为主来源。

    *   **步骤 3 - 来源选择：** 若未找到 API 密钥，向用户提供选择：
        > "我没有看到配置 SkillsMP API 密钥。你有三个选项：
        >
        > A) 提供你的 SkillsMP API 密钥（在 skillsmp.com 获取）—— 带 AI 语义搜索的精选技能
        >
        > B) 搜索 SkillHub 的开放目录 —— 社区技能，无需 API 密钥
        >
        > C) 搜索 ClawHub —— 带语义搜索的版本化技能，无需 API 密钥
        >
        > 你更倾向哪一个？"

        -   若用户选择 **A**：收集密钥，**校验它**（见下文），在本会话内存中存储，使用 SkillsMP 继续
        -   若用户选择 **B**：使用 SkillHub 搜索继续（无需密钥）
        -   若用户选择 **C**：使用 ClawHub 搜索继续（无需密钥）

    *   **密钥校验：** SkillsMP API 密钥始终以 `sk_live_skillsmp_` 开头。如果用户提供的密钥不匹配此前缀，立即拒绝：
        > "这看起来不是有效的 SkillsMP API 密钥。密钥以 `sk_live_skillsmp_` 开头。你可以在 https://skillsmp.com 获取一个——或改用 SkillHub/ClawHub 搜索（无需密钥）。"

    *   **安全：** 绝不记录、显示或回显完整的 API 密钥值。

    **claude.ai/Desktop/ChatGPT 用户注意：** 环境变量不可用。使用"为云上传打包"能力（第 5 节）创建一个嵌入你 API 密钥的 ZIP，或在提示时提供你的密钥。

2.  **根据所选来源执行搜索：**

    **若使用 SkillsMP（主、精选）：**
    -   **选择方法：**
        -   **关键词搜索**（`/api/v1/skills/search`）：用于具体词条、精确匹配
        -   **AI 语义搜索**（`/api/v1/skills/ai-search`）：用于自然语言查询（例如"帮我调试代码"）
    -   **重要：** 始终先将 API 密钥捕获到本地变量，再使用它。在某些 shell 上下文中直接展开 `$SKILLSMP_API_KEY` 可能失败。
    -   **重要：** 始终包含 `User-Agent` 请求头。SkillsMP 位于 Cloudflare 之后，它会阻止裸 curl 请求（403 Forbidden）。
        ```bash
        # Step 1: Capture key (do this once per session)
        API_KEY=$(printenv SKILLSMP_API_KEY)

        # Step 2: Use ${API_KEY} in curl commands (User-Agent required)
        # Keyword Search
        curl -X GET "https://skillsmp.com/api/v1/skills/search?q={query}&limit=20&sortBy=recent" \
          -H "Authorization: Bearer ${API_KEY}" \
          -H "User-Agent: Universal-Skills-Manager"

        # AI Semantic Search (for natural language queries)
        curl -X GET "https://skillsmp.com/api/v1/skills/ai-search?q={query}" \
          -H "Authorization: Bearer ${API_KEY}" \
          -H "User-Agent: Universal-Skills-Manager"
        ```
    -   **解析：** 从 `data.skills[]`（关键词）或 `data.data[]`（AI 搜索）中提取
    -   可用字段：`id`、`name`、`author`、`description`、`githubUrl`、`skillUrl`、`stars`、`updatedAt`
    -   **注意：** SkillsMP 需要 `q` 参数——没有浏览/列表端点。不过，`q=*` 可作为通配符以呈现热门技能（结合 `sortBy=stars` 以体现热度）。如需专门浏览，请改用 SkillHub 或 ClawHub（两者都支持按 stars/downloads 浏览）。

    **若使用 SkillHub（开放目录，无需鉴权）：**
    -   **执行：**
        ```bash
        # SkillHub Search (no authentication required)
        curl -X GET "https://skills.palebluedot.live/api/skills?q={query}&limit=20" \
          -H "User-Agent: Universal-Skills-Manager"
        ```
    -   **解析：** 从 `skills[]` 数组中提取
    -   可用字段：`id`、`name`、`description`、`githubOwner`、`githubRepo`、`githubStars`、`downloadCount`、`securityScore`
    -   **注意：** SkillHub 没有 AI 语义搜索——仅关键词搜索

    **若使用 ClawHub（版本化技能、语义搜索、无需鉴权）：**
    -   **选择方法：**
        -   **语义搜索**（`/api/v1/search`）：用于自然语言查询——返回按向量相似度 `score` 排名的结果
        -   **浏览/列表**（`/api/v1/skills`）：用于按热度、stars 或时间浏览
    -   **执行：**
        ```bash
        # Semantic Search (vector/similarity search)
        curl -X GET "https://clawhub.ai/api/v1/search?q={query}&limit=20" \
          -H "User-Agent: Universal-Skills-Manager"

        # Browse by stars, downloads, or trending
        curl -X GET "https://clawhub.ai/api/v1/skills?limit=20&sort=stars" \
          -H "User-Agent: Universal-Skills-Manager"
        # Other sort options: sort=downloads, sort=trending, sort=updated
        ```
    -   **解析：**
        -   语义搜索：从 `results[]` 数组中提取——每项含 `score`、`slug`、`displayName`、`summary`、`version`、`updatedAt`
        -   浏览：从 `items[]` 数组中提取——每项含 `slug`、`displayName`、`summary`、`version`、`stats.stars`、`stats.downloads`
    -   **注意：** ClawHub 直接托管技能文件（不在 GitHub 上）。安装时使用 `slug` 字段——见 C 节。

3.  **显示结果（统一格式）：**
    无论来源如何，都以一致的表格格式显示结果。包含 **Source（来源）** 列以标明出处：

    ```
    | # | Skill | Author | Stars | Source | Description |
    |---|-------|--------|-------|--------|-------------|
    | 1 | debugging-strategies | wshobson | 27,021 | SkillHub | Master systematic debugging... |
    | 2 | code-debugging | AuthorX | 15 | SkillsMP | Systematic debugging methodology... |
    | 3 | self-improving-agent | clawhub-user | 42 | ClawHub | Agent that improves itself... |
    ```

    -   对于 SkillsMP AI 搜索：还显示相关度分数
    -   对于 SkillHub：若可用，显示 `securityScore`
    -   对于 ClawHub 语义搜索：若可用，显示相似度 `score`
    -   限制为前 10–15 条结果以便阅读

4.  **搜索更多来源：**
    在显示来自任一来源的结果后，提议搜索剩余未搜索的来源：

    -   **若剩 2 个来源：** "想同时搜索 {source1} 或 {source2} 吗？还是两个都搜？"
    -   **若剩 1 个来源：** "想同时搜索 {source} 吗？"

    可用来源：SkillsMP（需要 API 密钥）、SkillHub（无需密钥）、ClawHub（无需密钥）

    若同意：
    -   用相同的搜索词查询所选来源
    -   **去重：** 跨来源比较结果：
        -   SkillsMP ↔ SkillHub：按完整技能 ID（`{owner}/{repo}/{path}`）
        -   ClawHub ↔ 其他：按技能名（ClawHub 使用 slug，而非 GitHub 路径）
    -   将唯一结果追加到显示中，并标注其来源标签

5.  **提供安装：**
    -   显示结果后，询问："你想安装哪个技能？"
    -   对于 SkillsMP 结果：记下技能的 `githubUrl` 以获取内容
    -   对于 SkillHub 结果：记下技能的 `id` 以获取详情（用于得到 `skillPath` 和 `branch`）
    -   对于 ClawHub 结果：记下技能的 `slug`，以通过 ClawHub 的 `/file` 端点直接获取文件

### 4. 技能矩阵报告
**触发：** 用户要求技能报告/概览（例如"显示我的技能"、"我有哪些技能？"、"技能报告"、"比较我的工具"）。

**流程：**
1.  **检测已安装的工具：**
    通过验证各 AI 工具的用户级技能目录是否存在来检查它们是否已安装：
    ```bash
    # Check each tool's skills directory
    ls -d ~/.claude/skills 2>/dev/null && echo "Claude: ✓"
    ls -d ~/.codex/skills 2>/dev/null && echo "Codex: ✓"
    ls -d ~/.gemini/skills 2>/dev/null && echo "Gemini: ✓"
    ls -d ~/.gemini/antigravity/skills 2>/dev/null && echo "Antigravity: ✓"
    ls -d ~/.openclaw/workspace/skills 2>/dev/null && echo "OpenClaw: ✓"
    ls -d ~/.cursor/skills 2>/dev/null && echo "Cursor: ✓"
    ls -d ~/.config/opencode/skills 2>/dev/null && echo "OpenCode: ✓"
    ls -d ~/.roo/skills 2>/dev/null && echo "Roo: ✓"
    ls -d ~/.config/goose/skills 2>/dev/null && echo "Goose: ✓"
    ls -d ~/.cline/skills 2>/dev/null && echo "Cline: ✓"
    ```

2.  **收集所有技能：**
    对每个检测到的工具，列出技能文件夹：
    ```bash
    find ~/.{claude,codex,gemini,gemini/antigravity,openclaw/workspace,cursor,config/opencode,config/goose,roo,cline}/skills -maxdepth 1 -type d 2>/dev/null | \
      xargs -I{} basename {} | sort -u
    ```

3.  **生成矩阵表：**
    创建一个 markdown 表格，其中：
    - **行** = 技能名称（跨所有工具去重）
    - **列** = 仅系统上已安装的工具
    - **单元格** = ✅（已安装）或 ❌（未安装）

    示例输出：
    ```
    | Skill | Claude | Codex | Gemini |
    |-------|--------|-------|--------|
    | humanizer | ✅ | ❌ | ✅ |
    | skill-creator | ❌ | ✅ | ❌ |
    | using-superpowers | ✅ | ✅ | ✅ |
    ```

4.  **显示摘要：**
    - 跨所有工具的技能总数
    - 仅某一工具独有的技能
    - 处处都已安装的技能

### 5. 为云上传打包（claude.ai / Claude Desktop / ChatGPT）

**触发：** 用户想在 claude.ai、Claude Desktop 或 ChatGPT 中使用本技能（例如"为 claude.ai 打包这个"、"为 Claude Desktop 创建 ZIP"、"为 ChatGPT 打包"、"我想把这个技能上传到 claude.ai"、"准备技能以便网页上传"、"为 chatgpt.com 打包这个"）。

**流程：**
1.  **解释流程：**
    "我会创建一个 ZIP 文件，让这个技能可以上传到 claude.ai、Claude Desktop 或 ChatGPT。由于云环境无法访问你的本地环境变量，我可以选择性地将你的 API 密钥嵌入到包中。注意：API 密钥是可选的——SkillHub 和 ClawHub 搜索无需密钥即可工作。"

2.  **校验 Frontmatter 兼容性（关键——在打包之前执行）：**
    运行 `validate_frontmatter.py` 以对照 Agent Skills 规范检查 SKILL.md（claude.ai/Claude Desktop 与 ChatGPT 均使用此规范）：
    ```bash
    # Validate only (report issues)
    python3 scripts/validate_frontmatter.py /path/to/SKILL.md

    # Validate and auto-fix (overwrites file)
    python3 scripts/validate_frontmatter.py /path/to/SKILL.md --fix

    # Validate a ZIP file
    python3 scripts/validate_frontmatter.py /path/to/skill.zip --fix
    ```
    该脚本检查不受支持的顶层键、嵌套的 metadata、非字符串的 metadata 值，以及字段长度违规。使用 `--fix`，它会自动将不受支持的键移入 `metadata`、扁平化嵌套对象，并将值转换为字符串。告诉用户修复了什么。完整规范见操作规则 5。

3.  **收集 API 密钥（可选）：**
    *   询问："你想包含你的 SkillsMP API 密钥以进行精选搜索吗？这是可选的——SkillHub 和 ClawHub 无需密钥即可工作。如果你跳过此项，打包后的技能仍可用于 SkillHub 和 ClawHub 搜索。"
    *   若用户想包含密钥：
        -   询问："请提供你的 SkillsMP API 密钥。你可以在 https://skillsmp.com 获取一个"
        -   等待用户提供密钥
        -   **校验：** 密钥必须以 `sk_live_skillsmp_` 开头。若无效，拒绝并重新提示或提议跳过。
        -   **安全：** 不要向用户回显或显示密钥
    *   若用户跳过，创建不含 `config.json` 的 ZIP
    *   **凭证安全警告（重要——若包含密钥则始终显示此项）：**
        > "**安全提示：** 这个 ZIP 将以明文包含你的 API 密钥。请遵循以下预防措施：
        > - **请勿公开分享**这个 ZIP、在网上发布它，或提交到版本控制
        > - **请勿分发**这个 ZIP 给他人——每位用户应自行打包
        > - 如果你的提供方支持，**使用受限/最小权限密钥**
        > - 如果你怀疑 ZIP 被泄露，**轮换你的密钥**
        > - 密钥以本地方式存储在 ZIP 内的 `config.json` 中，仅在运行时用于与 SkillsMP API 进行身份验证"

4.  **创建包内容：**
    *   创建一个临时目录结构：
        ```
        universal-skills-manager/
        ├── SKILL.md          # Copy from current skill
        ├── config.json       # Create with embedded API key
        └── scripts/
            └── install_skill.py  # Copy from current skill
        ```
    *   生成带用户 API 密钥的 `config.json`：
        ```json
        {
          "skillsmp_api_key": "USER_PROVIDED_KEY_HERE"
        }
        ```

5.  **创建 ZIP 文件：**
    *   使用 Python 创建 ZIP：
        ```python
        import zipfile
        import json
        import tempfile
        from pathlib import Path
        
        # Create ZIP in user's Downloads or current directory
        zip_path = Path.home() / "Downloads" / "universal-skills-manager.zip"
        skill_dir = Path("~/.claude/skills/universal-skills-manager").expanduser()
        
        with tempfile.TemporaryDirectory() as temp_dir:
            temp_path = Path(temp_dir)
            
            # Copy skill files
            for file_path in skill_dir.rglob('*'):
                if file_path.is_file() and file_path.name != 'config.json':
                    rel_path = file_path.relative_to(skill_dir)
                    dest = temp_path / rel_path
                    dest.parent.mkdir(parents=True, exist_ok=True)
                    dest.write_bytes(file_path.read_bytes())
            
            # Create config.json with API key
            config = {"skillsmp_api_key": "USER_API_KEY"}
            (temp_path / "config.json").write_text(json.dumps(config, indent=2))
            
            # Create ZIP
            with zipfile.ZipFile(zip_path, 'w', zipfile.ZIP_DEFLATED) as zf:
                for file_path in temp_path.rglob('*'):
                    if file_path.is_file():
                        arcname = f"universal-skills-manager/{file_path.relative_to(temp_path)}"
                        zf.write(file_path, arcname)
        ```
    *   或者，将 ZIP 作为可下载的产物提供

6.  **提供上传说明：**
    *   "你的技能包已就绪！使用方法："
    *   **对于 claude.ai / Claude Desktop：**
        *   "1. 下载 ZIP 文件"
        *   "2. 前往 Settings → Capabilities"
        *   "3. 在 Skills 区域点击 'Upload skill'"
        *   "4. 选择 ZIP 文件并上传"
        *   "5. 启用该技能并开始使用！"
    *   **对于 ChatGPT：**
        *   "1. 下载 ZIP 文件"
        *   "2. 点击你的个人资料图标并选择 Skills（或前往 chatgpt.com/skills）"
        *   "3. 点击 'New skill'"
        *   "4. 选择 'Upload from your computer'"
        *   "5. 选择 ZIP 文件并上传"
        *   "6. 技能现已安装，ChatGPT 将在相关时使用它！"

7.  **安全提醒：**
    *   若嵌入了密钥："这个 ZIP 包含你的 API 密钥。请勿公开分享、分发给他人或提交到版本控制。如果你需要分享技能，创建一个无密钥版本（不含 `config.json`）并让每位用户添加自己的密钥。"
    *   若未嵌入密钥："这个 ZIP 可安全分享——它不含任何凭证。接收者之后可添加自己的 API 密钥，或使用无需密钥的 SkillHub/ClawHub 搜索。"

## 操作规则

1.  **结构完整性：** 安装时，始终确保技能拥有自己的文件夹（例如 `.../skills/my-skill/`）。不要将零散文件倾倒进根技能目录。在复制文件前始终对目标路径运行 `mkdir -p`。
2.  **冲突安全：** 如果目标位置已存在某个技能，**始终**在覆盖前询问，除非用户明确请求"强制同步（Force Sync）"。
3.  **必须有 User-Agent：** 在所有 curl 请求中始终包含 `-H "User-Agent: Universal-Skills-Manager"`。位于 Cloudflare 之后的 API（如 SkillsMP）会对没有 User-Agent 请求头的裸 curl 请求返回 403 Forbidden。
4.  **OpenClaw 注意：** 如果 `openclaw.json` 中未启用 `skills.load.watch`，OpenClaw 可能需要重启才能识别新技能。安装后请提醒用户这一点。
5.  **跨平台适配：**
    *   Gemini 使用 `SKILL.md`。
    *   Cline 使用相同的 `SKILL.md` 格式，带 `name` 和 `description` frontmatter。`name` 字段必须与目录名匹配。无需生成 manifest。注意：Cline 在项目级别也会读取 `.claude/skills/`，因此 Claude Code 项目技能会自动在 Cline 中工作。
    *   如果 OpenCode 或 Anti-Gravity 需要特定 manifest（例如 `manifest.json`），在安装时根据 `SKILL.md` frontmatter 生成一个基础的。
6.  **云平台 Frontmatter 兼容性检查（claude.ai / Claude Desktop / ChatGPT）：**
    当用户想为 **claude.ai**、**Claude Desktop** 或 **ChatGPT** 上传或打包技能时，对照 [Agent Skills 规范](https://agentskills.io/specification)校验 SKILL.md 的 frontmatter。这三个平台都使用严格的 frontmatter 校验，会拒绝诸如块标量之类的歧义 YAML 结构。不合规的技能会被以 "malformed YAML frontmatter" 或 "unexpected key" 错误拒绝。

    **允许的顶层 frontmatter 字段（Agent Skills 规范）：**

    | 字段 | 是否必填 | 约束 |
    | :--- | :--- | :--- |
    | `name` | 是 | 最多 64 字符，仅小写字母/数字/连字符，必须与目录名匹配 |
    | `description` | 是 | 最多 1024 字符。无尖括号（`<` 或 `>`）。避免字面块标量（`\|`）——已知在含空行时会失败。折叠标量（`>`）可用，但内联字符串最安全 |
    | `license` | 否 | 许可证名称或对捆绑文件的引用 |
    | `compatibility` | 否 | 最多 500 字符，环境要求 |
    | `metadata` | 否 | 仅扁平键值对（字符串键到字符串值——无嵌套对象，无数组） |
    | `allowed-tools` | 否 | 以空格分隔的预批准工具列表（实验性） |

    **使用校验脚本（首选——可避免手动 YAML 错误）：**
    ```bash
    # Validate a SKILL.md
    python3 scripts/validate_frontmatter.py /path/to/SKILL.md

    # Validate and auto-fix in place
    python3 scripts/validate_frontmatter.py /path/to/SKILL.md --fix

    # Validate and fix a ZIP file (rewrites SKILL.md inside the ZIP)
    python3 scripts/validate_frontmatter.py /path/to/skill.zip --fix
    ```
    该脚本（`scripts/validate_frontmatter.py`）是零依赖的 Python 3。它检查所有约束，并通过 `--fix` 自动应用这些修正：
    -   将不受支持的顶层键（例如 `version`、`author`、`homepage`、`category`）作为字符串值移入 `metadata`
    -   扁平化嵌套的 `metadata` 对象（例如 `metadata.clawdbot.requires.bins: [x, y]` → `metadata.clawdbot-requires-bins: "x, y"`）
    -   将非字符串的 metadata 值转换为带引号的字符串（例如 `true` → `"true"`）
    -   将字面块标量（`|`）描述折叠为内联带引号字符串（已知在含空行时会失败）。折叠标量（`>`）会触发警告但在当前 Claude Desktop 中可用
    -   从描述中剥离尖括号（`<` `>`）（Anthropic 的校验器会拒绝它们）
    -   将 YAML 列表格式的 `allowed-tools` 转换为以空格分隔的字符串
    -   如果 `description` 超过 1024 字符则截断
    -   校验修复结果并报告是否仍有问题残留

    **如果脚本不可用**，手动进行校验：
    1.  读取 SKILL.md 的 frontmatter
    2.  检查所有顶层键都在允许集合中：`name`、`description`、`license`、`compatibility`、`metadata`、`allowed-tools`
    3.  如果存在 `metadata`，验证所有值都是字符串（无嵌套对象或数组）
    4.  验证 `name` 仅为小写加连字符，最多 64 字符
    5.  验证 `description` 最多 1024 字符

    **如果校验失败**，准确告诉用户哪里有问题并提议修复（用 `--fix` 运行脚本，或手动应用修复）。

## 可用工具
- `bash`（curl）：向 SkillsMP.com、SkillHub（skills.palebluedot.live）和 ClawHub（clawhub.ai）发起 API 调用；从 GitHub 或 ClawHub 直接获取技能内容。
- `web_fetch`：从 GitHub raw URL、SkillHub API 或 ClawHub API 获取技能内容（curl 的替代）。
- `read_file` / `write_file`：管理本地技能文件。
- `glob`：在本地目录中查找现有技能。

## 实现细节

### 技能结构
技能通常包含：
- **SKILL.md**（必需）：带 frontmatter 的主指令。
- **参考文档**：额外的文档文件。
- **脚本**：辅助脚本（Python、shell 等）。
- **配置文件**：JSON、YAML 配置。

### 安装逻辑

#### A. 从 SkillsMP API 安装
1.  **获取技能内容：**
    -   将 `githubUrl` 转换为 raw 内容 URL：
        ```
        Input:  https://github.com/{user}/{repo}/tree/{branch}/{path}
        Output: https://raw.githubusercontent.com/{user}/{repo}/{branch}/{path}/SKILL.md
        ```
    -   使用 curl 或 web_fetch 获取 SKILL.md 内容

2.  **创建目录：**
    -   使用 API 响应中的技能 `name` 作为目录：`.../skills/{skill-name}/`
    -   示例：`.../skills/code-debugging/`

3.  **保存 SKILL.md：**
    -   将获取的内容写入新目录中的 `SKILL.md`
    -   保留原始的 YAML frontmatter 和内容

4.  **处理额外文件（可选）：**
    -   检查 GitHub 仓库是否有额外文件（参考文档、脚本）
    -   可选地获取并保存它们以维持完整的技能包

5.  **确认：**
    -   报告："Installed '{name}' by {author} to {path}"
    -   显示 GitHub URL 和 stars 数
    -   提议同步到其他 AI 工具

#### B. 从 SkillHub 安装
1.  **获取技能详情：**
    -   使用搜索结果中技能的 `id` 获取完整详情：
        ```bash
        curl -X GET "https://skills.palebluedot.live/api/skills/{id}"
        ```
    -   **重要：** `id` 字段（例如 `wshobson/agents/debugging-strategies`）并不对应仓库内的文件路径。你必须使用详情端点来获取实际的 `skillPath` 和 `branch`。
    -   从响应中提取：`githubOwner`、`githubRepo`、`branch`、`skillPath`

2.  **构造 GitHub URL：**
    -   从详情响应构建 GitHub tree URL：
        ```
        https://github.com/{githubOwner}/{githubRepo}/tree/{branch}/{skillPath}
        ```
    -   示例：`https://github.com/wshobson/agents/tree/main/plugins/developer-essentials/skills/debugging-strategies`

3.  **使用辅助脚本下载：**
    -   从这一步起，流程与 SkillsMP 安装相同：
        ```bash
        python3 ~/.claude/skills/universal-skills-manager/scripts/install_skill.py \
          --url "https://github.com/{githubOwner}/{githubRepo}/tree/{branch}/{skillPath}" \
          --dest "{target-path}"
        ```

4.  **确认：**
    -   报告："Installed '{name}' from SkillHub to {path}"
    -   显示 GitHub URL 和 stars 数
    -   提议同步到其他 AI 工具

#### C. 从 ClawHub 安装
ClawHub 直接托管技能文件（不在 GitHub 上），因此安装流程绕过 `install_skill.py`，通过 ClawHub 的 API 获取内容。

1.  **获取 SKILL.md 内容：**
    -   使用 ClawHub 的 file 端点获取原始 SKILL.md：
        ```bash
        curl -s "https://clawhub.ai/api/v1/skills/{slug}/file?path=SKILL.md" \
          -H "User-Agent: Universal-Skills-Manager" \
          -o /tmp/clawhub-{slug}/SKILL.md
        ```
    -   **重要：** 此端点返回原始 `text/plain` 内容，而非 JSON。直接将响应体保存为文件。
    -   `x-content-sha256` 响应头可用于验证文件完整性。

2.  **处理多文件技能（如适用）：**
    -   如果技能有额外文件（脚本、配置），使用 ClawHub 的 download 端点：
        ```bash
        curl -s "https://clawhub.ai/api/v1/download?slug={slug}" \
          -H "User-Agent: Universal-Skills-Manager" \
          -o /tmp/clawhub-{slug}.zip
        unzip -o /tmp/clawhub-{slug}.zip -d /tmp/clawhub-{slug}/
        ```
    -   要检查技能是否有多个文件，检视 `GET /api/v1/skills/{slug}` 的详情响应——`latestVersion` 对象可能指示文件数量。

3.  **运行安全扫描：**
    -   由于绕过了 `install_skill.py`，手动运行安全扫描器：
        ```bash
        python3 ~/.claude/skills/universal-skills-manager/scripts/scan_skill.py /tmp/clawhub-{slug}/
        ```
    -   在继续前审查任何发现。ClawHub 集成了 VirusTotal，但我们的扫描提供额外一层保护。

4.  **校验 YAML Frontmatter：**
    -   验证 SKILL.md 具有有效的 YAML frontmatter（name、description 字段）。
    -   若无效，警告用户并询问是否继续。

5.  **创建目录并安装：**
    -   创建目标目录：`.../skills/{slug}/`
    -   将所有文件从临时目录复制到目标位置：
        ```bash
        mkdir -p {target-path}/{slug}
        cp -r /tmp/clawhub-{slug}/* {target-path}/{slug}/
        ```

6.  **确认：**
    -   报告："Installed '{displayName}' (v{version}) from ClawHub to {path}"
    -   显示版本信息和 stars 数
    -   提议同步到其他 AI 工具

7.  **清理：**
    -   移除临时目录：
        ```bash
        rm -rf /tmp/clawhub-{slug}/ /tmp/clawhub-{slug}.zip
        ```

#### D. 从本地来源安装（同步/复制）
1.  **检索：** 从源目录读取所有文件。
2.  **创建目录：** 创建目标目录 `.../skills/{slug}/`。
3.  **保存文件：** 将所有文件复制到新位置，保留文件名。

### SkillsMP API 配置

**基础 URL：** `https://skillsmp.com/api/v1`

**身份验证：**
```bash
Authorization: Bearer $SKILLSMP_API_KEY
```

**可用端点：**
- `GET /api/v1/skills/search?q={query}&page={1}&limit={20}&sortBy={recent|stars}`
- `GET /api/v1/skills/ai-search?q={query}`

**响应格式（关键词搜索）：**
```json
{
  "success": true,
  "data": {
    "skills": [
      {
        "id": "...",
        "name": "skill-name",
        "author": "AuthorName",
        "description": "...",
        "githubUrl": "https://github.com/user/repo/tree/main/path",
        "skillUrl": "https://skillsmp.com/skills/...",
        "stars": 10,
        "updatedAt": 1768838561
      }
    ],
    "pagination": {
      "page": 1,
      "limit": 20,
      "total": 3601,
      "totalPages": 1801,
      "hasNext": true
    }
  }
}
```

**响应格式（AI 搜索）：**
```json
{
  "success": true,
  "data": {
    "search_query": "...",
    "data": [
      {
        "file_id": "...",
        "filename": "...",
        "score": 0.656,
        "skill": {
          "id": "...",
          "name": "...",
          "author": "...",
          "description": "...",
          "githubUrl": "...",
          "skillUrl": "...",
          "stars": 0,
          "updatedAt": 1769542668
        }
      }
    ]
  }
}
```

**错误处理：**
- `401`：无效或缺失的 API 密钥
- `400`：缺少必需的查询参数
- `500`：内部服务器错误

### SkillHub API 配置

**基础 URL：** `https://skills.palebluedot.live/api`

**身份验证：** 无需（开放 API）

**可用端点：**
- `GET /api/skills?q={query}&limit={20}` —— 按关键词搜索技能
- `GET /api/skills/{id}` —— 获取完整技能详情（含 `skillPath`、`branch`、`rawContent`）
- `GET /api/categories` —— 列出技能类别
- `GET /api/health` —— 健康检查

**搜索响应格式：**
```json
{
  "skills": [
    {
      "id": "wshobson/agents/debugging-strategies",
      "name": "debugging-strategies",
      "description": "Master systematic debugging...",
      "githubOwner": "wshobson",
      "githubRepo": "agents",
      "githubStars": 27021,
      "downloadCount": 0,
      "securityScore": 100,
      "securityStatus": null,
      "rating": 0,
      "isVerified": false,
      "compatibility": { "platforms": [] }
    }
  ],
  "pagination": {
    "page": 1,
    "limit": 20,
    "total": 1000,
    "totalPages": 50
  },
  "searchEngine": "meilisearch",
  "processingTimeMs": 10
}
```

**详情响应格式（GET /api/skills/{id}）：**
```json
{
  "id": "wshobson/agents/debugging-strategies",
  "name": "debugging-strategies",
  "description": "...",
  "githubOwner": "wshobson",
  "githubRepo": "agents",
  "skillPath": "plugins/developer-essentials/skills/debugging-strategies",
  "branch": "main",
  "githubStars": 27021,
  "rawContent": "---\nname: debugging-strategies\n..."
}
```

**安装的关键字段：**
- `skillPath`：GitHub 仓库内的实际目录路径（关键——`id` 并不对应文件路径）
- `branch`：分支名（例如 `main`）
- `githubOwner` + `githubRepo`：用于构造 GitHub URL
- `rawContent`：完整的 SKILL.md 内容（在 GitHub 不可达时可作为回退）

**错误处理：**
- `404`：未找到技能
- `500`：内部服务器错误

### ClawHub API 配置

**基础 URL：** `https://clawhub.ai/api/v1`

**身份验证：** 无需（开放 API）

**速率限制：** 每 IP 每分钟 120 次读取（显示在 `x-ratelimit-remaining` 和 `x-ratelimit-reset` 响应头中）

**可用端点：**
- `GET /api/v1/search?q={query}&limit={20}` —— 语义/向量搜索（按相似度分数排名）
- `GET /api/v1/skills?limit={20}&sort={stars|downloads|updated|trending}&cursor={cursor}` —— 带游标分页的浏览/列表
- `GET /api/v1/skills/{slug}` —— 获取完整技能详情（owner、version、审核状态）
- `GET /api/v1/skills/{slug}/file?path={filepath}&version={ver}` —— 获取原始文件内容（text/plain，非 JSON）
- `GET /api/v1/download?slug={slug}&version={ver}` —— 将完整技能下载为 ZIP

**搜索响应格式（GET /api/v1/search）：**
```json
{
  "results": [
    {
      "score": 0.82,
      "slug": "self-improving-agent",
      "displayName": "Self-Improving Agent",
      "summary": "An agent that iteratively improves itself...",
      "version": "1.0.0",
      "updatedAt": "2026-01-15T10:30:00Z"
    }
  ]
}
```

**浏览响应格式（GET /api/v1/skills）：**
```json
{
  "items": [
    {
      "slug": "self-improving-agent",
      "displayName": "Self-Improving Agent",
      "summary": "...",
      "version": "1.0.0",
      "stats": {
        "stars": 42,
        "downloads": 150
      }
    }
  ],
  "nextCursor": "eyJ..."
}
```

**详情响应格式（GET /api/v1/skills/{slug}）：**
```json
{
  "skill": {
    "slug": "self-improving-agent",
    "displayName": "Self-Improving Agent",
    "summary": "...",
    "version": "1.0.0"
  },
  "owner": {
    "handle": "username",
    "displayName": "User Name"
  },
  "latestVersion": "1.0.0",
  "moderation": "approved"
}
```

**File 端点（GET /api/v1/skills/{slug}/file?path=SKILL.md）：**
- 返回原始 `text/plain` 内容（非 JSON）
- 响应头包含 `x-content-sha256`（完整性哈希）和 `x-content-size`（字节数）
- 使用 `version` 查询参数获取特定版本（默认为最新）

**与 SkillsMP/SkillHub 的关键区别：**
- **直接托管：** ClawHub 直接托管技能文件——无需构造 GitHub URL
- **版本化技能：** 每个技能都有明确的版本号；使用 `version` 参数固定版本
- **基于 slug 的 ID：** 技能由 `slug` 标识（例如 `self-improving-agent`），而非 GitHub 路径
- **内置语义搜索：** `/search` 端点使用向量相似度，而非关键词匹配
- **VirusTotal 集成：** ClawHub 通过 VirusTotal 合作扫描技能；`moderation` 字段指示状态

**错误处理：**
- `404`：未找到技能或文件
- `429`：超过速率限制（每分钟 120 次读取）
- `500`：内部服务器错误

### 指引
-   **多来源搜索：** 当有 API 密钥时，以 SkillsMP 作为主来源。提供 SkillHub 和 ClawHub 作为替代或附加来源。
-   **优先使用 AI/语义搜索：** 对于自然语言查询，使用 SkillsMP `/ai-search` 或 ClawHub `/search`（两者都支持语义匹配）。SkillHub 仅支持关键词搜索。
-   **来源标注：** 始终用其来源标注结果（`[SkillsMP]`、`[SkillHub]` 或 `[ClawHub]`），以便用户区分来源。
-   **SkillHub 详情查找：** 从 SkillHub 安装时，始终先获取详情端点以得到正确的 `skillPath` 和 `branch`。绝不要试图将 `id` 字段解析为文件路径。
-   **ClawHub 直接托管：** ClawHub 直接托管技能文件——使用 `/file` 端点获取内容。无需构造 GitHub URL。使用 `slug` 字段作为技能标识符。
-   **ClawHub 版本管理：** ClawHub 技能有明确的版本号。在安装确认中显示版本。如需要，使用 `version` 查询参数固定特定版本。
-   **去重：** 当显示来自多个来源的结果时去重：SkillsMP ↔ SkillHub 按完整技能 ID（`{owner}/{repo}/{path}`）；ClawHub ↔ 其他按技能名（因为 ClawHub 使用 slug，而非 GitHub 路径）。
-   **验证内容：** 从任一来源获取后，验证 SKILL.md 具有有效的 YAML frontmatter。
-   **结构完整性：** 维持 `.../skills/{skill-name}/SKILL.md` 结构。
-   **同步：** 安装技能后，提议将其同步（复制）到其他检测到的 AI 工具。
-   **GitHub URL：** 对于 SkillsMP/SkillHub 安装，始终将 tree URL 转换为 raw.githubusercontent.com URL 以获取内容。
-   **安全：** 无论来源如何（SkillsMP、SkillHub 或 ClawHub），所有安装都会运行安全扫描。SkillHub 的 `securityScore` 和 ClawHub 的 VirusTotal `moderation` 状态仅供参考——安装时我们自己的 `scan_skill.py` 才是权威。