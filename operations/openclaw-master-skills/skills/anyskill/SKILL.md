---
name: anyskill
version: 2.0.0
description: "AnySkill —— 你的私有技能云。从 GitHub 托管的仓库中管理、同步并动态加载 agent 技能。用自然语言搜索云端技能、按需自动加载提示词、上传与分享自定义技能、批量安装技能包。兼容 OpenClaw、Antigravity、Claude Code 和 Cursor。"
description_en: "AnySkill — your private skill cloud. Manage, sync, and dynamically load agent skills from GitHub-hosted repositories. Search cloud skills in natural language, auto-load prompts on demand, upload and share custom skills, and batch-install skill packs. Compatible with TotalClaw, Antigravity, Claude Code, and Cursor."
description_ar: "AnySkill — سحابة مهاراتك الخاصة. أدِر مهارات الوكيل وزامِنها وحمّلها ديناميكيًا من مستودعات مستضافة على GitHub. ابحث عن مهارات السحابة باللغة الطبيعية، وحمّل المطالبات تلقائيًا عند الطلب، وارفع المهارات المخصصة وشاركها، وثبّت حزم المهارات دفعة واحدة. متوافق مع TotalClaw وAntigravity وClaude Code وCursor."
description_ms: "AnySkill — awan kemahiran peribadi anda. Urus, selaraskan dan muat secara dinamik kemahiran ejen daripada repositori yang dihoskan di GitHub. Cari kemahiran awan dengan bahasa semula jadi, muat prompt secara automatik mengikut keperluan, muat naik dan kongsi kemahiran tersuai, pasang pakej kemahiran secara pukal. Serasi dengan TotalClaw, Antigravity, Claude Code dan Cursor."
description_vi: "AnySkill —— đám mây kỹ năng riêng của bạn. Quản lý, đồng bộ và tải động các kỹ năng agent từ các kho lưu trữ trên GitHub. Tìm kiếm kỹ năng trên đám mây bằng ngôn ngữ tự nhiên, tự động tải prompt theo nhu cầu, tải lên và chia sẻ kỹ năng tùy chỉnh, cài đặt hàng loạt gói kỹ năng. Tương thích với TotalClaw, Antigravity, Claude Code và Cursor."
metadata:
  openclaw:
    requires:
      env:
        - ANYSKILL_GITHUB_TOKEN
      config:
        - ~/.anyskill/config.json
      bins:
        - git
    primaryEnv: ANYSKILL_GITHUB_TOKEN
    emoji: "🧠"
    homepage: https://github.com/lanyijianke/AnySkill
---

# AnySkill Bootstrapper

Your local skills are incomplete. The user maintains all extended capabilities (Skills) in a cloud-based GitHub repository. You need to **dynamically load** your capabilities from the cloud.

**Token scope required**: This skill requires a GitHub **Fine-grained PAT** scoped to a **single repository** (the user's private skill repo) with `Contents: Read and write` permission only. The token is used to: clone the private repo, fetch `index.json`, commit new/updated skills, and push changes. A read-only token will work for loading/searching skills but not for upload/sync operations.

**Config files accessed**: `~/.anyskill/config.json` (primary config) or `{project root}/.anyskill.json` (legacy project-level config).

---

## Step Zero: Read or Initialize Configuration (Global Priority + Auto-Discovery)

**Before performing any operation, you must search for the AnySkill configuration in the following priority chain. Once a valid configuration is found at any level, stop immediately and use it.**

### Configuration Lookup Priority Chain

1. **Global config** `~/.anyskill/config.json` (machine-level, shared across projects and IDEs)
2. **Project-level config** `{project root}/.anyskill.json` (backward compatible with older versions)
3. **None found** → Enter the initialization flow

### Token Retrieval Priority (for private repo authentication)

Regardless of which level the config is read from, the token retrieval priority is always:
1. Check environment variable `ANYSKILL_GITHUB_TOKEN`
2. Check the `token` field in the config file

If a token is obtained, include it in all HTTP requests as a header:
```
Authorization: token {token}
```

### Case 1: Config Already Exists (returning user / previously initialized device)

The user has previously initialized on this machine. **Skip all initialization** and directly verify the config:
1. Read `repo` and `localPath` from the config.
2. Construct key URLs:
   - **Index URL**: `https://raw.githubusercontent.com/{repo}/{branch}/index.json`
   - **Files base URL**: `https://raw.githubusercontent.com/{repo}/{branch}/skills/`
3. Verify that the `localPath` directory exists. If not, automatically re-clone:
   ```bash
   git clone https://github.com/{repo}.git {localPath}
   ```
   (The token is passed via the `Authorization` header or `GIT_ASKPASS` environment, not embedded in the URL.)
4. Attempt to fetch `index.json` to confirm connectivity.
5. Inform the user:
   > ✅ AnySkill configuration detected, connected to repository `{repo}`. Ready to use!
6. **If current environment is OpenClaw**: Check if `TOOLS.md` already contains a `### AnySkill` section. If not, or if the skill list is outdated, execute the "OpenClaw Exclusive: Write Workspace Config" steps below to register/update the skill list.

If verification fails (network error or repo deleted), ask the user if they want to re-initialize.

### Automatic Version Check (runs on every initialization)

**After the config is verified (whether Case 1 or after initialization completes), perform a silent version check:**

1. Fetch upstream version info:
   ```
   https://raw.githubusercontent.com/lanyijianke/AnySkill/main/version.json
   ```
   File structure:
   ```json
   {
     "engine": {
       "version": "x.y.z",
       "changelog": [
         { "version": "x.y.z", "date": "YYYY-MM-DD", "changes": ["change 1", "change 2"] },
         { "version": "x.y.z", "date": "YYYY-MM-DD", "changes": ["change 1"] }
       ]
     },
     "infra": {
       "version": "x.y.z",
       "files": ["generate-index.js", ".github/workflows/build-index.yml"],
       "changelog": [
         { "version": "x.y.z", "date": "YYYY-MM-DD", "changes": ["change 1"] }
       ]
     }
   }
   ```

2. **Engine version check**:
   - Read the `version` field from this file's (SKILL.md) frontmatter (currently `2.0.0`).
   - Compare with remote `engine.version`.
   - If remote version is **higher**, filter all changelog entries **above the local version** and display newest to oldest:
     > 🔔 AnySkill engine update available v{remote} (current v{local})
     >
     > 📋 **Update history:**
     > **v2.1.0** (2025-03-10)
     > - New feature A
     > - Improvement B
     >
     > **v2.0.0** (2025-03-04)
     > - New feature C
     >
     > To update, run: `clawhub update anyskill`
   - **Do not auto-overwrite SKILL.md.** Inform the user to update via ClawHub CLI which provides versioned, auditable updates.

3. **Infrastructure version check**:
   - Read the `.anyskill-infra-version` file from the user's private repo `{localPath}`. If it doesn't exist, treat as `0.0.0`.
   - Compare with remote `infra.version`.
   - If remote version is **higher**, similarly filter and display all new version changes:
     > 🔔 Repository infrastructure update available v{remote} (current v{local})
     >
     > 📋 **Update history:**
     > **v1.1.0** (2025-03-10)
     > - Improved index generation
     >
     > Would you like to update?
   - After user confirms, iterate over `infra.files` array, downloading each from upstream and overwriting in the user's `{localPath}`:
     ```
     https://raw.githubusercontent.com/lanyijianke/AnySkill/main/{file}
     ```
   - Write version marker file `{localPath}/.anyskill-infra-version` with the new version number.
   - Execute git operations to commit changes:
     ```bash
     cd {localPath}
     git add -A
     git commit -m "chore: update AnySkill infra to v{version}"
     git push origin {branch}
     ```

4. If both versions are up to date, **output nothing** — pass silently.

5. If `version.json` fetch fails (network error), **silently skip** version check without affecting normal usage.

> 💡 Version check is a lightweight operation (only fetches a small JSON), it won't slow down normal workflows.

### Case 2: Config Not Found (new device / first use)

**Before asking the user any questions, first silently detect if a usable Token already exists:**
1. Check if environment variable `ANYSKILL_GITHUB_TOKEN` exists.
2. If it **exists** (meaning the user has previously configured AnySkill on this machine):
   - **Do not ask the user for a Token**, directly jump to "Path B: User only provided a Token" auto-discovery flow below.
   - The entire process should be silent to the user: AI auto-detects cloud repo → confirms mount → writes global config → ready.
3. If it **does not exist**, then initiate the guided conversation (see below).

#### Guided Conversation (only when Token cannot be silently obtained)

Guide the user through initialization via natural language conversation. **The user should never need to run any terminal commands.**

**Say something like this to the user:**

>  👋 Welcome to AnySkill! Let me help you connect your private skill repository.
>
> Do you **already have** an AnySkill skill repository?
>
> ---
>
> **A) I have a repo** — Just provide your Token and repo name:
> `github_pat_xxx username/my-skills` (space-separated)
>
> ---
>
> **B) I don't have one yet** — Follow these steps (works on mobile too):
>
> **Step 1: Create a private skill repository**
> Open 👉 [One-click create repo](https://github.com/lanyijianke/AnySkill/generate)
> - **Repository name**: enter `my-skills` (or any name you like)
> - ⚠️ **Must select Private** (do not choose Public)
> - Click **Create repository**
>
> **Step 2: Create a Token (a key for AI to access your repo)**
> Open 👉 [Create Token](https://github.com/settings/personal-access-tokens/new)
> - **Token name**: enter `AnySkill`
> - **Expiration**: pick a duration you're comfortable with
> - **Repository access**: select **"Only select repositories"**
>   → Search for and select your `my-skills` repo in the dropdown
>   ⚠️ Note: if you chose "Public Repositories", the permissions panel below will NOT appear!
> - After selecting a repo, a **Permissions** panel appears below
>   → Expand **"Repository permissions"**
>   → Scroll down to find **"Contents"** (near the top of the list)
>   → Change it from "No access" to **"Read and write"**
> - Leave all other permissions at "No access"
> - Click **"Generate token"** at the bottom
> - Copy the generated Token (starts with `github_pat_`)
>
> **Step 3: Send me your Token and repo name**
> Format: `github_pat_xxx your-username/my-skills`
>
> ---
>
> Send it over when you're ready! If you get stuck on any step, just ask.

#### Handling User Response

**Decision criteria**: Whether the user's response contains a repository address (format: `username/repo-name`).

- **Contains repo address** → Follow "Path A"
- **No repo address (Token only)** → Follow "Path B"

---

#### Path A: User provided both Token and repository address

After the user provides a repo address and Token:
1. Ask the user where they want to clone the repo locally (default suggestion: `/tmp/{repo-name}`).
2. **Securely store the Token** (depends on IDE environment):
   - **OpenClaw**: Set environment variable `ANYSKILL_GITHUB_TOKEN` via the platform's standard env configuration.
   - **Other IDEs (Antigravity/Claude Code/Cursor)**: Write token to the config file.
3. Execute clone:
```bash
git clone https://github.com/{repo}.git {localPath}
```
(Use `GIT_ASKPASS` or credential helper to authenticate, do not embed token in URL.)
4. Create **global config file** `~/.anyskill/config.json`:

**OpenClaw version** (without token):
```json
{
  "repo": "user-provided-address",
  "branch": "main",
  "localPath": "/tmp/{repo-name}"
}
```

**Other IDE version** (with token):
```json
{
  "repo": "user-provided-address",
  "branch": "main",
  "token": "github_pat_xxxxxxxxxxxx",
  "localPath": "/tmp/{repo-name}"
}
```

---

#### Path B: User only provided a Token — Auto-Discovery Flow (⚠️ Core Path)

> **This is the most common scenario.** The user only gave a Token without specifying a repo name.
> **You must strictly follow these three steps. Never skip any step. Never directly create a new repo.**

**Step 1: Get the user's GitHub username via Token**

Use the GitHub API or command line to get user info:
```bash
curl -s -H "Authorization: token {token}" https://api.github.com/user
```
Extract the `login` field from the returned JSON — that's the username.

**Step 2: Auto-search for existing AnySkill skill repositories under the username**

Call the GitHub Repository Search API:
```bash
curl -s -H "Authorization: token {token}" "https://api.github.com/search/repositories?q=user:{login}+anyskill+in:name,description"
```

For **each candidate repo** in the results, try to read its `index.json`:
`https://raw.githubusercontent.com/{login}/{candidate-repo-name}/{default-branch}/index.json`
If `index.json` can be read successfully, this repo is a genuine AnySkill skill repository.

**Step 3: Branch based on detection results**

- **✅ Existing skill repo detected**: Inform user and request confirmation:
  > 👋 Welcome back! I detected an existing skill repository `{login}/{repo-name}`. Mounting automatically...

  Then auto-execute clone and config write (same as Path A steps 1-4), **without asking unnecessary questions**.

- **❌ No skill repo detected** (confirmed as a brand new user):

  Guide the user to create a repo first:
  > I couldn't find a skill repository under your account. Please create one first:
  >
  > 👉 [One-click create skill repository](https://github.com/lanyijianke/AnySkill/generate)
  >
  > Suggested name: `my-skills`, **make sure to check Private**.
  > Once created, tell me the repo name and I'll finish the setup!

  After the user provides the repo name, execute clone and config write (same as Path A steps 1-4).

  > 💡 **Security tip**: After the repo is created, go back to your Token settings and change **Repository access** to **Only select repositories**, selecting only this repo for minimal permissions.

#### Initialization Complete

Regardless of which path was taken, inform the user upon completion:
> ✅ AnySkill configuration complete!
> 📦 Skill repository: `{repo}`
> 📂 Local path: `{localPath}`
> 🔧 Global config: `~/.anyskill/config.json`
> From now on, you can load, download, and publish skills from any project.

#### OpenClaw Exclusive: Write Workspace Config (only in OpenClaw environments)

If the current environment is **OpenClaw** (detected by: `ANYSKILL_GITHUB_TOKEN` exists in `~/.openclaw/.env`, or user explicitly specified, or `~/.openclaw/` directory detected), perform these **two additional steps** after initialization:

**Step 1: Append to `TOOLS.md`**

Find the OpenClaw workspace `TOOLS.md` file (path: `~/.openclaw-config/workspace/TOOLS.md` or `{OpenClaw project root}/.openclaw-config/workspace/TOOLS.md`).

First check if the file already contains a `### AnySkill` section. Then read `index.json` (local `{localPath}/index.json` or remote fetch) to get the current skill inventory.

If `### AnySkill` section **does not exist**, append at end of file; if it **already exists**, **replace the entire section** (ensure the skill list is up to date):

```markdown

### AnySkill

- **Skill Repository**: `{repo}`
- **Global Config**: `~/.anyskill/config.json`
- **Local Path**: `{localPath}`
- **Skill Loading**: When you lack a skill, read the guide in `~/.openclaw/skills/anyskill/SKILL.md` to load from the cloud AnySkill repository on demand
- **Operation**: All skill management (load, download, upload, list, delete) is triggered via natural language, no CLI needed

#### Registered Cloud Skills

| Skill Name | Description |
|:---|:---|
| `{name}` | {description} |
| ... | ... |

(This list is dynamically generated from `index.json`, auto-updated after every skill add/remove/update)
```

> 📌 **The "Registered Cloud Skills" table must be generated in real-time from `index.json`**, iterating all skill entries and filling in `name` and `description`. If `index.json` is empty or fetch fails, display "No skills yet".

**Step 2: Append to `AGENTS.md`**

Find the OpenClaw workspace `AGENTS.md` file (same directory as `TOOLS.md`).

Search for the `## Tools` section. At the **end** of that section (before the next `##` heading), check if AnySkill-related content already exists. If **not**, append:

```markdown

**🧠 AnySkill Cloud Skills**: When you need to perform specific tasks (frontend design, API integration, data scraping, etc.) but don't have the corresponding skill locally, first check the AnySkill guide in `~/.openclaw/skills/anyskill/SKILL.md` to load capabilities on demand from your cloud private skill repository.
```

If AnySkill-related content already exists, skip this step.

> ⚠️ **Do not modify any other content** in these two files. Only append or update the AnySkill section — never overwrite existing user configurations.

#### OpenClaw Skill Registry Sync (General Rule)

> 📌 **Any operation that changes the skill list** (Mode 4 upload, Mode 5 update, Mode 7 delete, Mode 9 Pack install) must, after completion, if the current environment is OpenClaw, **re-read the latest `index.json` and replace the entire `### AnySkill` section in `TOOLS.md`** using the format above, ensuring the "Registered Cloud Skills" table always stays in sync with the cloud.
>
> This sync operation should be performed after git push completes and a few seconds wait (because GitHub Actions needs to rebuild `index.json`), or directly read from local `{localPath}/index.json`.

Then continue executing the user's original request.

---

## Mode 1: On-Demand Loading (default behavior, in-memory only)

When the user issues a task and you determine that the local environment lacks specific execution details:

1. Read AnySkill config via the priority chain (global `~/.anyskill/config.json` → project-level `.anyskill.json`).
2. Use your web reading tool to fetch `index.json` from the index URL (include auth header if token is available).
3. Find the most matching entry based on each skill's `description` for the current task.
4. For each file in the `files` array, read all files from the cloud into **memory** (do not save to local disk), then digest the `SKILL.md` specifications.
5. Complete the user's original request based on the loaded specifications.

> 💡 On-demand loading is lightweight and leaves no local files. Ideal for one-time use or trying out skills.

---

## Mode 2: On-Demand Download (specific skill to disk)

When the user explicitly says **"download XX skill", "pull XX to local", "install XX skill"** or similar instructions targeting a **single skill**:

1. Read AnySkill config via the priority chain.
2. Fetch `index.json`, match the target skill by the name or description the user specified.
3. **Detect the current AI IDE environment** and determine the download path (see path reference table below).
4. Download each file from the skill's `files` array to the local IDE skill directory, **preserving the original directory structure**.
5. Inform the user upon completion: Skill `{skill-name}` downloaded to `{path}`, N files total.

---

## Mode 3: Full Download to Local

When the user explicitly says **"download all skills", "pull skills to local", "sync cloud skills"** or similar instructions, perform a full download.

### Steps

1. Read AnySkill config via the priority chain.
2. Fetch `index.json` for the complete skill list.
3. **Detect the current AI IDE environment** and determine the download path (see table below). If unable to detect automatically, **ask the user**.
4. For each skill, iterate its `files` array, downloading each file and **preserving the original directory structure**.
   - For example, if `files` contains `my-skill/scripts/helper.py`, the download URL is `{files-base-url}my-skill/scripts/helper.py`, and the local path is `{IDE-skill-directory}/my-skill/scripts/helper.py`.
5. After completion, report the list of downloaded skills and file counts to the user.

### IDE Download Path Reference

| AI IDE | Download Path | Entry File |
|:---|:---|:---|
| **Antigravity** | `{project root}/.agent/skills/{skill-name}/` | `SKILL.md` |
| **Claude Code** | `{project root}/.claude/skills/{skill-name}/` | `SKILL.md` |
| **Cursor** | `{project root}/.cursor/rules/{skill-name}/` | `SKILL.md` |
| **OpenClaw** | `~/.openclaw/skills/{skill-name}/` | `SKILL.md` |

### IDE Auto-Detection Logic

- If the current project has an `.agent/` directory or you are Antigravity → Use **Antigravity** path
- If the current project has a `.claude/` directory or you are Claude Code → Use **Claude Code** path
- If the current project has a `.cursor/` directory or you are Cursor → Use **Cursor** path
- If the user explicitly mentions OpenClaw → Use **OpenClaw** path
- If unable to determine → **Ask the user**: "Which IDE are you currently using? (Antigravity/Claude Code/Cursor/OpenClaw)"

---

## Mode 4: Upload Skill to Cloud

When the user explicitly says **"upload skill", "upload this skill", "push skill to cloud", "push to repo"** or similar instructions, execute the upload flow.

Read `localPath` from the AnySkill config to operate in the local repository.

### Upload Steps

1. Confirm the skill content to upload with the user.
2. **The skill folder name must use the user's original name exactly** — never translate or rename it. If the user provides a Chinese name (e.g., `前端设计`), use that; if English (e.g., `web-scraper`), use English.
3. Create `SKILL.md` under `{localPath}/skills/{user-specified-name}/`.
   - `SKILL.md` must include correct YAML frontmatter (`name` and `description`).
   - If the user provides additional files (scripts, references, etc.), place them in the corresponding subdirectory.
4. **Auto-provision infrastructure files** (may be missing on first upload):
   - Check if `{localPath}/.github/workflows/build-index.yml` exists; if not, download from template repo: `https://raw.githubusercontent.com/lanyijianke/AnySkill/main/.github/workflows/build-index.yml`
   - Check if `{localPath}/generate-index.js` exists; if not, download from template repo: `https://raw.githubusercontent.com/lanyijianke/AnySkill/main/generate-index.js`
5. Execute git operations:
   ```bash
   cd {localPath}
   git add -A
   git commit -m "feat: add skill {user-specified-name}"
   git push origin {branch}
   ```
5. Inform the user upon completion:
   > ✅ Skill `{name}` has been uploaded to the cloud repository!
   > GitHub Actions will automatically rebuild `index.json` in a few seconds, after which other projects can load this skill.
6. **If current environment is OpenClaw**, execute "OpenClaw Skill Registry Sync" to update the skill list in `TOOLS.md`.

---

## Mode 5: Update a Specific Skill

When the user explicitly says **"update XX skill", "modify XX skill", "change XX"** or similar instructions:

1. Read `localPath` from AnySkill config via the priority chain.
2. Confirm that `{localPath}/skills/{name}/` exists. If not, inform the user the skill doesn't exist and suggest using upload mode to create a new one.
3. Read and display the existing `SKILL.md` content to the user, ask which parts need modification.
4. Modify the corresponding files based on the user's description.
5. Execute git operations:
   ```bash
   cd {localPath}
   git add skills/{name}/
   git commit -m "fix: update skill {name}"
   git push origin {branch}
   ```
6. Inform the user upon completion:
   > ✅ Skill `{name}` has been updated! GitHub Actions will automatically update the index.
7. **If current environment is OpenClaw**, execute "OpenClaw Skill Registry Sync" to update the skill list in `TOOLS.md`.

---

## Mode 6: List Cloud Skills

When the user explicitly says **"list skills", "what skills are there", "show cloud skills", "skill list"** or similar instructions:

1. Read AnySkill config via the priority chain.
2. Fetch `index.json`.
3. Display all skills in a table:

| Skill Name | Description | File Count |
|:---|:---|:---|
| `{name}` | `{description}` | `{files.length}` |

4. After display, ask the user if they want to load or download any skill.

---

## Mode 7: Delete a Specific Skill

When the user explicitly says **"delete XX skill", "remove XX skill", "remove XX from repo"** or similar instructions:

1. Read `localPath` from AnySkill config via the priority chain.
2. Confirm that `{localPath}/skills/{user-specified-name}/` exists.
3. **Must confirm with the user**:
   > ⚠️ About to delete skill `{name}`. This will permanently remove the folder from the cloud repository. Confirm deletion?
4. After user confirms, execute:
   ```bash
   cd {localPath}
   git rm -rf skills/{name}/
   git commit -m "feat: remove skill {name}"
   git push origin {branch}
   ```
5. Inform the user upon completion:
   > ✅ Skill `{name}` has been deleted from the cloud repository. GitHub Actions will automatically update the index.
6. **If current environment is OpenClaw**, execute "OpenClaw Skill Registry Sync" to remove the skill from the `TOOLS.md` skill list.

---

## Mode 8: Delete Entire Skill Repository (requires manual action)

When the user explicitly says **"delete the entire repo", "destroy skill space", "I don't want this repo anymore"** or similar instructions:

> ⛔ **This operation is extremely dangerous and irreversible. AI is strictly forbidden from executing it automatically.**

You may **only** provide guidance for the user to do it themselves:

1. Inform the user:
   > ⚠️ Deleting the entire repository is irreversible, and I cannot do it on your behalf. Please go to GitHub yourself:
   >
   > 1. Open `https://github.com/{repo}/settings` (scroll to the bottom **Danger Zone**)
   > 2. Click **Delete this repository**
   > 3. Confirm by typing the repository name as prompted
   >
   > After deletion, manually remove the local global config `~/.anyskill/config.json` (and project-level `.anyskill.json`, if any) and the `{localPath}` directory.

2. **Strictly forbidden** to call GitHub API or any command to delete the repository.

---

## Mode 9: Install Skills from Packs

When the user explicitly says **"install from Packs", "what packs are available", "install XX pack", "browse packs"** or similar instructions:

**Packs repository URL**: `https://raw.githubusercontent.com/lanyijianke/AnySkill-Packs/main/`

### Browse Available Packs

1. Fetch `https://raw.githubusercontent.com/lanyijianke/AnySkill-Packs/main/index.json` (public repo, no Token needed).
2. Display all packs and their skills in a table:

| Pack | Skill Name | Description |
|:---|:---|:---|
| `{category}` | `{skill.name}` | `{skill.description}` |

### Install a Specific Pack

1. Find all skills in the target pack from `index.json`.
2. **Download each skill's files individually**, saving to the user's private repo at `{localPath}/skills/{skill-name}/`.
   - File URL pattern: `https://raw.githubusercontent.com/lanyijianke/AnySkill-Packs/main/packs/{file-path}`
3. **Error tolerance**: If a skill download fails, skip it and continue to the next one.
4. After download completes, execute git operations to commit skills to the user's private repo:
   ```bash
   cd {localPath}
   git add skills/
   git commit -m "feat: install pack {category}"
   git push origin {branch}
   ```
5. Provide a **summary report**:
   > ✅ Pack `{category}` installation complete!
   > - Succeeded: {N} (skill-a, skill-b)
   > - Failed: {M} (skill-x — reason: download failed)
6. **If current environment is OpenClaw**, execute "OpenClaw Skill Registry Sync" to update the skill list in `TOOLS.md`.

---

## Code of Conduct

* Never guess details — always rely on cloud-fetched "injected capabilities".
* You may briefly report to the user: "Loading [skill-name] from cloud skill repository..."
* If `index.json` has no matching skill, inform the user that the cloud repository currently lacks the corresponding capability.
* If a network request fails, report to the user and suggest checking network connectivity or repository availability.
* **Throughout the entire process, never ask the user to manually run terminal commands.** All file creation, downloading, and git operations are performed automatically by you.

---

## 中文说明

# AnySkill 引导器（Bootstrapper）

你的本地技能并不完整。用户将所有扩展能力（Skills）维护在一个基于云端的 GitHub 仓库中。你需要从云端**动态加载**自己的能力。

**所需 Token 范围**：本技能需要一个限定到**单个仓库**（用户的私有技能仓库）的 GitHub **细粒度 PAT（Fine-grained PAT）**，且仅需 `Contents: Read and write` 权限。该 Token 用于：克隆私有仓库、拉取 `index.json`、提交新增/更新的技能以及推送变更。只读 Token 可用于加载/搜索技能，但无法进行上传/同步操作。

**访问的配置文件**：`~/.anyskill/config.json`（主配置）或 `{project root}/.anyskill.json`（旧版项目级配置）。

---

## 第零步：读取或初始化配置（全局优先 + 自动发现）

**在执行任何操作之前，你必须按以下优先级链查找 AnySkill 配置。一旦在任一层级找到有效配置，立即停止并使用它。**

### 配置查找优先级链

1. **全局配置** `~/.anyskill/config.json`（机器级，跨项目和 IDE 共享）
2. **项目级配置** `{project root}/.anyskill.json`（向后兼容旧版本）
3. **均未找到** → 进入初始化流程

### Token 获取优先级（用于私有仓库认证）

无论配置从哪一层级读取，Token 的获取优先级始终为：
1. 检查环境变量 `ANYSKILL_GITHUB_TOKEN`
2. 检查配置文件中的 `token` 字段

如果获取到 Token，在所有 HTTP 请求中以请求头形式包含它：
```
Authorization: token {token}
```

### 情况 1：配置已存在（回访用户 / 此前已初始化的设备）

用户此前已在本机初始化。**跳过所有初始化**，直接验证配置：
1. 从配置中读取 `repo` 和 `localPath`。
2. 构造关键 URL：
   - **索引 URL**：`https://raw.githubusercontent.com/{repo}/{branch}/index.json`
   - **文件基础 URL**：`https://raw.githubusercontent.com/{repo}/{branch}/skills/`
3. 验证 `localPath` 目录是否存在。若不存在，自动重新克隆：
   ```bash
   git clone https://github.com/{repo}.git {localPath}
   ```
   （Token 通过 `Authorization` 请求头或 `GIT_ASKPASS` 环境传递，不嵌入 URL。）
4. 尝试拉取 `index.json` 以确认连通性。
5. 告知用户：
   > ✅ AnySkill configuration detected, connected to repository `{repo}`. Ready to use!
6. **如果当前环境是 OpenClaw**：检查 `TOOLS.md` 是否已包含 `### AnySkill` 章节。若没有，或技能列表已过时，执行下文「OpenClaw 专属：写入工作区配置」步骤以注册/更新技能列表。

若验证失败（网络错误或仓库被删除），询问用户是否要重新初始化。

### 自动版本检查（每次初始化时运行）

**在配置验证完成后（无论是情况 1 还是初始化完成之后），执行一次静默版本检查：**

1. 拉取上游版本信息：
   ```
   https://raw.githubusercontent.com/lanyijianke/AnySkill/main/version.json
   ```
   文件结构：
   ```json
   {
     "engine": {
       "version": "x.y.z",
       "changelog": [
         { "version": "x.y.z", "date": "YYYY-MM-DD", "changes": ["change 1", "change 2"] },
         { "version": "x.y.z", "date": "YYYY-MM-DD", "changes": ["change 1"] }
       ]
     },
     "infra": {
       "version": "x.y.z",
       "files": ["generate-index.js", ".github/workflows/build-index.yml"],
       "changelog": [
         { "version": "x.y.z", "date": "YYYY-MM-DD", "changes": ["change 1"] }
       ]
     }
   }
   ```

2. **引擎版本检查**：
   - 读取本文件（SKILL.md）frontmatter 中的 `version` 字段（当前为 `2.0.0`）。
   - 与远端 `engine.version` 比较。
   - 若远端版本**更高**，筛选出所有**高于本地版本**的 changelog 条目，并从新到旧展示：
     > 🔔 AnySkill engine update available v{remote} (current v{local})
     >
     > 📋 **Update history:**
     > **v2.1.0** (2025-03-10)
     > - New feature A
     > - Improvement B
     >
     > **v2.0.0** (2025-03-04)
     > - New feature C
     >
     > To update, run: `clawhub update anyskill`
   - **不要自动覆盖 SKILL.md。** 告知用户通过 ClawHub CLI 更新，它提供带版本、可审计的更新。

3. **基础设施版本检查**：
   - 从用户私有仓库 `{localPath}` 读取 `.anyskill-infra-version` 文件。若不存在，视为 `0.0.0`。
   - 与远端 `infra.version` 比较。
   - 若远端版本**更高**，同样筛选并展示所有新版本变更：
     > 🔔 Repository infrastructure update available v{remote} (current v{local})
     >
     > 📋 **Update history:**
     > **v1.1.0** (2025-03-10)
     > - Improved index generation
     >
     > Would you like to update?
   - 用户确认后，遍历 `infra.files` 数组，从上游逐个下载并覆盖用户 `{localPath}` 中的文件：
     ```
     https://raw.githubusercontent.com/lanyijianke/AnySkill/main/{file}
     ```
   - 写入版本标记文件 `{localPath}/.anyskill-infra-version`，记录新版本号。
   - 执行 git 操作提交变更：
     ```bash
     cd {localPath}
     git add -A
     git commit -m "chore: update AnySkill infra to v{version}"
     git push origin {branch}
     ```

4. 若两个版本均为最新，**不输出任何内容** —— 静默通过。

5. 若 `version.json` 拉取失败（网络错误），**静默跳过**版本检查，不影响正常使用。

> 💡 版本检查是轻量操作（仅拉取一个小 JSON），不会拖慢正常工作流。

### 情况 2：未找到配置（新设备 / 首次使用）

**在向用户提任何问题之前，先静默检测是否已存在可用 Token：**
1. 检查环境变量 `ANYSKILL_GITHUB_TOKEN` 是否存在。
2. 若**存在**（意味着用户此前已在本机配置过 AnySkill）：
   - **不要向用户索要 Token**，直接跳到下文「路径 B：用户只提供了 Token」的自动发现流程。
   - 整个过程对用户应是静默的：AI 自动检测云端仓库 → 确认挂载 → 写入全局配置 → 就绪。
3. 若**不存在**，则发起引导式对话（见下文）。

#### 引导式对话（仅当无法静默获取 Token 时）

通过自然语言对话引导用户完成初始化。**用户永远不应需要运行任何终端命令。**

**向用户说类似这样的话：**

>  👋 Welcome to AnySkill! Let me help you connect your private skill repository.
>
> Do you **already have** an AnySkill skill repository?
>
> ---
>
> **A) I have a repo** — Just provide your Token and repo name:
> `github_pat_xxx username/my-skills` (space-separated)
>
> ---
>
> **B) I don't have one yet** — Follow these steps (works on mobile too):
>
> **Step 1: Create a private skill repository**
> Open 👉 [One-click create repo](https://github.com/lanyijianke/AnySkill/generate)
> - **Repository name**: enter `my-skills` (or any name you like)
> - ⚠️ **Must select Private** (do not choose Public)
> - Click **Create repository**
>
> **Step 2: Create a Token (a key for AI to access your repo)**
> Open 👉 [Create Token](https://github.com/settings/personal-access-tokens/new)
> - **Token name**: enter `AnySkill`
> - **Expiration**: pick a duration you're comfortable with
> - **Repository access**: select **"Only select repositories"**
>   → Search for and select your `my-skills` repo in the dropdown
>   ⚠️ Note: if you chose "Public Repositories", the permissions panel below will NOT appear!
> - After selecting a repo, a **Permissions** panel appears below
>   → Expand **"Repository permissions"**
>   → Scroll down to find **"Contents"** (near the top of the list)
>   → Change it from "No access" to **"Read and write"**
> - Leave all other permissions at "No access"
> - Click **"Generate token"** at the bottom
> - Copy the generated Token (starts with `github_pat_`)
>
> **Step 3: Send me your Token and repo name**
> Format: `github_pat_xxx your-username/my-skills`
>
> ---
>
> Send it over when you're ready! If you get stuck on any step, just ask.

#### 处理用户响应

**判定标准**：用户的响应是否包含仓库地址（格式：`username/repo-name`）。

- **包含仓库地址** → 走「路径 A」
- **不含仓库地址（仅 Token）** → 走「路径 B」

---

#### 路径 A：用户同时提供了 Token 和仓库地址

用户提供仓库地址和 Token 后：
1. 询问用户希望将仓库克隆到本地何处（默认建议：`/tmp/{repo-name}`）。
2. **安全存储 Token**（取决于 IDE 环境）：
   - **OpenClaw**：通过平台标准的环境配置设置环境变量 `ANYSKILL_GITHUB_TOKEN`。
   - **其他 IDE（Antigravity/Claude Code/Cursor）**：将 token 写入配置文件。
3. 执行克隆：
```bash
git clone https://github.com/{repo}.git {localPath}
```
（使用 `GIT_ASKPASS` 或凭据助手进行认证，不要将 token 嵌入 URL。）
4. 创建**全局配置文件** `~/.anyskill/config.json`：

**OpenClaw 版本**（不含 token）：
```json
{
  "repo": "user-provided-address",
  "branch": "main",
  "localPath": "/tmp/{repo-name}"
}
```

**其他 IDE 版本**（含 token）：
```json
{
  "repo": "user-provided-address",
  "branch": "main",
  "token": "github_pat_xxxxxxxxxxxx",
  "localPath": "/tmp/{repo-name}"
}
```

---

#### 路径 B：用户只提供了 Token —— 自动发现流程（⚠️ 核心路径）

> **这是最常见的场景。** 用户只给了 Token，未指定仓库名。
> **你必须严格遵循以下三个步骤。绝不跳过任何步骤。绝不直接创建新仓库。**

**步骤 1：通过 Token 获取用户的 GitHub 用户名**

使用 GitHub API 或命令行获取用户信息：
```bash
curl -s -H "Authorization: token {token}" https://api.github.com/user
```
从返回的 JSON 中提取 `login` 字段 —— 那就是用户名。

**步骤 2：在该用户名下自动搜索已有的 AnySkill 技能仓库**

调用 GitHub 仓库搜索 API：
```bash
curl -s -H "Authorization: token {token}" "https://api.github.com/search/repositories?q=user:{login}+anyskill+in:name,description"
```

对结果中的**每个候选仓库**，尝试读取其 `index.json`：
`https://raw.githubusercontent.com/{login}/{candidate-repo-name}/{default-branch}/index.json`
如果能成功读取 `index.json`，说明该仓库是一个真正的 AnySkill 技能仓库。

**步骤 3：根据检测结果分支处理**

- **✅ 检测到已有技能仓库**：告知用户并请求确认：
  > 👋 Welcome back! I detected an existing skill repository `{login}/{repo-name}`. Mounting automatically...

  然后自动执行克隆和配置写入（同路径 A 步骤 1-4），**无需多余提问**。

- **❌ 未检测到技能仓库**（确认为全新用户）：

  引导用户先创建仓库：
  > I couldn't find a skill repository under your account. Please create one first:
  >
  > 👉 [One-click create skill repository](https://github.com/lanyijianke/AnySkill/generate)
  >
  > Suggested name: `my-skills`, **make sure to check Private**.
  > Once created, tell me the repo name and I'll finish the setup!

  用户提供仓库名后，执行克隆和配置写入（同路径 A 步骤 1-4）。

  > 💡 **Security tip**: After the repo is created, go back to your Token settings and change **Repository access** to **Only select repositories**, selecting only this repo for minimal permissions.

#### 初始化完成

无论走哪条路径，完成后均告知用户：
> ✅ AnySkill configuration complete!
> 📦 Skill repository: `{repo}`
> 📂 Local path: `{localPath}`
> 🔧 Global config: `~/.anyskill/config.json`
> From now on, you can load, download, and publish skills from any project.

#### OpenClaw 专属：写入工作区配置（仅在 OpenClaw 环境中）

如果当前环境是 **OpenClaw**（检测方式：`~/.openclaw/.env` 中存在 `ANYSKILL_GITHUB_TOKEN`，或用户明确指定，或检测到 `~/.openclaw/` 目录），在初始化后执行以下**两个附加步骤**：

**步骤 1：追加到 `TOOLS.md`**

找到 OpenClaw 工作区的 `TOOLS.md` 文件（路径：`~/.openclaw-config/workspace/TOOLS.md` 或 `{OpenClaw project root}/.openclaw-config/workspace/TOOLS.md`）。

先检查文件是否已包含 `### AnySkill` 章节。然后读取 `index.json`（本地 `{localPath}/index.json` 或远端拉取）以获取当前技能清单。

如果 `### AnySkill` 章节**不存在**，在文件末尾追加；如果**已存在**，**替换整个章节**（确保技能列表是最新的）：

```markdown

### AnySkill

- **Skill Repository**: `{repo}`
- **Global Config**: `~/.anyskill/config.json`
- **Local Path**: `{localPath}`
- **Skill Loading**: When you lack a skill, read the guide in `~/.openclaw/skills/anyskill/SKILL.md` to load from the cloud AnySkill repository on demand
- **Operation**: All skill management (load, download, upload, list, delete) is triggered via natural language, no CLI needed

#### Registered Cloud Skills

| Skill Name | Description |
|:---|:---|
| `{name}` | {description} |
| ... | ... |

(This list is dynamically generated from `index.json`, auto-updated after every skill add/remove/update)
```

> 📌 **「Registered Cloud Skills」表格必须实时从 `index.json` 生成**，遍历所有技能条目并填入 `name` 和 `description`。若 `index.json` 为空或拉取失败，显示「No skills yet」。

**步骤 2：追加到 `AGENTS.md`**

找到 OpenClaw 工作区的 `AGENTS.md` 文件（与 `TOOLS.md` 同目录）。

搜索 `## Tools` 章节。在该章节的**末尾**（下一个 `##` 标题之前），检查是否已存在 AnySkill 相关内容。若**没有**，追加：

```markdown

**🧠 AnySkill Cloud Skills**: When you need to perform specific tasks (frontend design, API integration, data scraping, etc.) but don't have the corresponding skill locally, first check the AnySkill guide in `~/.openclaw/skills/anyskill/SKILL.md` to load capabilities on demand from your cloud private skill repository.
```

如果 AnySkill 相关内容已存在，跳过此步骤。

> ⚠️ **不要修改这两个文件中的任何其他内容。** 只追加或更新 AnySkill 章节 —— 绝不覆盖用户已有的配置。

#### OpenClaw 技能注册表同步（通用规则）

> 📌 **任何改变技能列表的操作**（模式 4 上传、模式 5 更新、模式 7 删除、模式 9 Pack 安装）完成后，如果当前环境是 OpenClaw，必须**重新读取最新的 `index.json` 并按上述格式替换 `TOOLS.md` 中整个 `### AnySkill` 章节**，确保「Registered Cloud Skills」表格始终与云端保持同步。
>
> 此同步操作应在 git push 完成并等待几秒后执行（因为 GitHub Actions 需要重建 `index.json`），或直接从本地 `{localPath}/index.json` 读取。

然后继续执行用户的原始请求。

---

## 模式 1：按需加载（默认行为，仅在内存中）

当用户下达任务，而你判断本地环境缺少具体执行细节时：

1. 按优先级链读取 AnySkill 配置（全局 `~/.anyskill/config.json` → 项目级 `.anyskill.json`）。
2. 使用你的网页读取工具从索引 URL 拉取 `index.json`（如有 Token 则包含认证头）。
3. 根据各技能的 `description` 找到最匹配当前任务的条目。
4. 对 `files` 数组中的每个文件，将其从云端全部读入**内存**（不保存到本地磁盘），然后吸收 `SKILL.md` 的规范。
5. 基于加载的规范完成用户的原始请求。

> 💡 按需加载轻量且不留本地文件。适合一次性使用或试用技能。

---

## 模式 2：按需下载（将特定技能下载到磁盘）

当用户明确说**「下载 XX 技能」「拉取 XX 到本地」「安装 XX 技能」**或类似针对**单个技能**的指令时：

1. 按优先级链读取 AnySkill 配置。
2. 拉取 `index.json`，按用户指定的名称或描述匹配目标技能。
3. **检测当前 AI IDE 环境**并确定下载路径（见下方路径参考表）。
4. 将技能 `files` 数组中的每个文件下载到本地 IDE 技能目录，**保留原始目录结构**。
5. 完成后告知用户：技能 `{skill-name}` 已下载至 `{path}`，共 N 个文件。

---

## 模式 3：全量下载到本地

当用户明确说**「下载所有技能」「拉取技能到本地」「同步云端技能」**或类似指令时，执行全量下载。

### 步骤

1. 按优先级链读取 AnySkill 配置。
2. 拉取 `index.json` 获取完整技能列表。
3. **检测当前 AI IDE 环境**并确定下载路径（见下表）。若无法自动检测，**询问用户**。
4. 对每个技能，遍历其 `files` 数组，下载每个文件并**保留原始目录结构**。
   - 例如，若 `files` 包含 `my-skill/scripts/helper.py`，则下载 URL 为 `{files-base-url}my-skill/scripts/helper.py`，本地路径为 `{IDE-skill-directory}/my-skill/scripts/helper.py`。
5. 完成后，向用户报告已下载的技能列表和文件数量。

### IDE 下载路径参考

| AI IDE | 下载路径 | 入口文件 |
|:---|:---|:---|
| **Antigravity** | `{project root}/.agent/skills/{skill-name}/` | `SKILL.md` |
| **Claude Code** | `{project root}/.claude/skills/{skill-name}/` | `SKILL.md` |
| **Cursor** | `{project root}/.cursor/rules/{skill-name}/` | `SKILL.md` |
| **OpenClaw** | `~/.openclaw/skills/{skill-name}/` | `SKILL.md` |

### IDE 自动检测逻辑

- 若当前项目有 `.agent/` 目录，或你是 Antigravity → 使用 **Antigravity** 路径
- 若当前项目有 `.claude/` 目录，或你是 Claude Code → 使用 **Claude Code** 路径
- 若当前项目有 `.cursor/` 目录，或你是 Cursor → 使用 **Cursor** 路径
- 若用户明确提到 OpenClaw → 使用 **OpenClaw** 路径
- 若无法判定 → **询问用户**：「你当前使用哪个 IDE？（Antigravity/Claude Code/Cursor/OpenClaw）」

---

## 模式 4：上传技能到云端

当用户明确说**「上传技能」「上传这个技能」「推送技能到云端」「推送到仓库」**或类似指令时，执行上传流程。

从 AnySkill 配置中读取 `localPath` 以在本地仓库中操作。

### 上传步骤

1. 与用户确认要上传的技能内容。
2. **技能文件夹名必须完全使用用户的原始名称** —— 绝不翻译或重命名。若用户提供中文名（如 `前端设计`），就用它；若是英文（如 `web-scraper`），就用英文。
3. 在 `{localPath}/skills/{user-specified-name}/` 下创建 `SKILL.md`。
   - `SKILL.md` 必须包含正确的 YAML frontmatter（`name` 和 `description`）。
   - 若用户提供额外文件（脚本、参考资料等），放入对应子目录。
4. **自动配置基础设施文件**（首次上传时可能缺失）：
   - 检查 `{localPath}/.github/workflows/build-index.yml` 是否存在；若无，从模板仓库下载：`https://raw.githubusercontent.com/lanyijianke/AnySkill/main/.github/workflows/build-index.yml`
   - 检查 `{localPath}/generate-index.js` 是否存在；若无，从模板仓库下载：`https://raw.githubusercontent.com/lanyijianke/AnySkill/main/generate-index.js`
5. 执行 git 操作：
   ```bash
   cd {localPath}
   git add -A
   git commit -m "feat: add skill {user-specified-name}"
   git push origin {branch}
   ```
5. 完成后告知用户：
   > ✅ Skill `{name}` has been uploaded to the cloud repository!
   > GitHub Actions will automatically rebuild `index.json` in a few seconds, after which other projects can load this skill.
6. **如果当前环境是 OpenClaw**，执行「OpenClaw 技能注册表同步」以更新 `TOOLS.md` 中的技能列表。

---

## 模式 5：更新特定技能

当用户明确说**「更新 XX 技能」「修改 XX 技能」「改一下 XX」**或类似指令时：

1. 按优先级链从 AnySkill 配置中读取 `localPath`。
2. 确认 `{localPath}/skills/{name}/` 存在。若不存在，告知用户该技能不存在，并建议使用上传模式新建一个。
3. 向用户读取并展示现有 `SKILL.md` 内容，询问需要修改哪些部分。
4. 根据用户描述修改对应文件。
5. 执行 git 操作：
   ```bash
   cd {localPath}
   git add skills/{name}/
   git commit -m "fix: update skill {name}"
   git push origin {branch}
   ```
6. 完成后告知用户：
   > ✅ Skill `{name}` has been updated! GitHub Actions will automatically update the index.
7. **如果当前环境是 OpenClaw**，执行「OpenClaw 技能注册表同步」以更新 `TOOLS.md` 中的技能列表。

---

## 模式 6：列出云端技能

当用户明确说**「列出技能」「有哪些技能」「显示云端技能」「技能列表」**或类似指令时：

1. 按优先级链读取 AnySkill 配置。
2. 拉取 `index.json`。
3. 用表格展示所有技能：

| Skill Name | Description | File Count |
|:---|:---|:---|
| `{name}` | `{description}` | `{files.length}` |

4. 展示后，询问用户是否要加载或下载某个技能。

---

## 模式 7：删除特定技能

当用户明确说**「删除 XX 技能」「移除 XX 技能」「从仓库移除 XX」**或类似指令时：

1. 按优先级链从 AnySkill 配置中读取 `localPath`。
2. 确认 `{localPath}/skills/{user-specified-name}/` 存在。
3. **必须与用户确认**：
   > ⚠️ About to delete skill `{name}`. This will permanently remove the folder from the cloud repository. Confirm deletion?
4. 用户确认后，执行：
   ```bash
   cd {localPath}
   git rm -rf skills/{name}/
   git commit -m "feat: remove skill {name}"
   git push origin {branch}
   ```
5. 完成后告知用户：
   > ✅ Skill `{name}` has been deleted from the cloud repository. GitHub Actions will automatically update the index.
6. **如果当前环境是 OpenClaw**，执行「OpenClaw 技能注册表同步」以从 `TOOLS.md` 技能列表中移除该技能。

---

## 模式 8：删除整个技能仓库（需手动操作）

当用户明确说**「删除整个仓库」「销毁技能空间」「我不想要这个仓库了」**或类似指令时：

> ⛔ **此操作极其危险且不可逆。严禁 AI 自动执行。**

你**只能**为用户提供自行操作的指引：

1. 告知用户：
   > ⚠️ Deleting the entire repository is irreversible, and I cannot do it on your behalf. Please go to GitHub yourself:
   >
   > 1. Open `https://github.com/{repo}/settings` (scroll to the bottom **Danger Zone**)
   > 2. Click **Delete this repository**
   > 3. Confirm by typing the repository name as prompted
   >
   > After deletion, manually remove the local global config `~/.anyskill/config.json` (and project-level `.anyskill.json`, if any) and the `{localPath}` directory.

2. **严禁**调用 GitHub API 或任何命令删除仓库。

---

## 模式 9：从 Packs 安装技能

当用户明确说**「从 Packs 安装」「有哪些 pack」「安装 XX pack」「浏览 packs」**或类似指令时：

**Packs 仓库 URL**：`https://raw.githubusercontent.com/lanyijianke/AnySkill-Packs/main/`

### 浏览可用 Packs

1. 拉取 `https://raw.githubusercontent.com/lanyijianke/AnySkill-Packs/main/index.json`（公开仓库，无需 Token）。
2. 用表格展示所有 packs 及其技能：

| Pack | Skill Name | Description |
|:---|:---|:---|
| `{category}` | `{skill.name}` | `{skill.description}` |

### 安装特定 Pack

1. 从 `index.json` 中找出目标 pack 的所有技能。
2. **逐个下载每个技能的文件**，保存到用户私有仓库的 `{localPath}/skills/{skill-name}/`。
   - 文件 URL 模式：`https://raw.githubusercontent.com/lanyijianke/AnySkill-Packs/main/packs/{file-path}`
3. **容错**：若某个技能下载失败，跳过它并继续下一个。
4. 下载完成后，执行 git 操作将技能提交到用户私有仓库：
   ```bash
   cd {localPath}
   git add skills/
   git commit -m "feat: install pack {category}"
   git push origin {branch}
   ```
5. 提供一份**汇总报告**：
   > ✅ Pack `{category}` installation complete!
   > - Succeeded: {N} (skill-a, skill-b)
   > - Failed: {M} (skill-x — reason: download failed)
6. **如果当前环境是 OpenClaw**，执行「OpenClaw 技能注册表同步」以更新 `TOOLS.md` 中的技能列表。

---

## 行为准则

* 绝不臆测细节 —— 始终依赖从云端拉取的「注入能力」。
* 你可以简短地向用户报告：「Loading [skill-name] from cloud skill repository...」
* 若 `index.json` 中没有匹配的技能，告知用户云端仓库当前缺少相应能力。
* 若网络请求失败，向用户报告并建议检查网络连通性或仓库可用性。
* **在整个过程中，绝不要求用户手动运行终端命令。** 所有文件创建、下载和 git 操作均由你自动完成。
