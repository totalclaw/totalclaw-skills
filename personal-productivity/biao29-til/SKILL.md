---
name: til
description: |
  捕获和管理 OpenTIL 上的 TIL（今天我学到了）条目。
  使用 /til <content> 捕获，/til 从对话中提取见解，
  或 /til 列表|发布|编辑|搜索|删除|状态|同步|标签|类别|批次
  管理条目——所有这些都无需离开 CLI。
description_en: "Capture and manage TIL (Today I Learned) entries on OpenTIL. Use /til <content> to capture, /til to extract insights from the conversation, or /til list|publish|edit|search|delete|status|sync|tags|categories|batch to manage entries—all without leaving CLI."
description_ar: "التقط وأدر إدخالات TIL (اليوم تعلمت) على OpenTIL. استخدم /til <content> للالتقاط، و/til لاستخراج الرؤى من المحادثة، أو /til list|publish|edit|search|delete|status|sync|tags|categories|batch لإدارة الإدخالات — كل ذلك دون مغادرة CLI."
description_ms: "Tangkap dan urus entri TIL (Hari Ini Saya Belajar) pada OpenTIL. Gunakan /til <content> untuk menangkap, /til untuk mengekstrak pandangan daripada Sembang, atau /til senarai|terbit|sunting|cari|padam|status|segerak|tag|kategori|kelompok untuk mengurus entri—semuanya tanpa meninggalkan CLI."
description_vi: "Ghi lại và quản lý các mục TIL (Hôm nay tôi đã học) trên OpenTIL. Dùng /til <content> để ghi lại, /til để trích xuất hiểu biết từ Trò chuyện, hoặc /til danh sách|xuất bản|sửa|tìm kiếm|xóa|trạng thái|đồng bộ|thẻ|danh mục|lô để quản lý mục — tất cả mà không cần rời CLI."
homepage: https://opentil.ai
license: MIT
metadata:
  author: opentil
  version: "1.11.0"
  primaryEnv: OPENTIL_TOKEN
---

# til

Capture and manage "Today I Learned" entries on OpenTIL -- from drafting to publishing, all within the CLI.

## Setup

1. Go to https://opentil.ai/dashboard/settings/tokens and create a Personal Access Token with `read:entries`, `write:entries`, and `delete:entries` scopes
2. Copy the token (starts with `til_`)
3. Set the environment variable:

```bash
export OPENTIL_TOKEN="til_xxx"
```

### Token Resolution

Token resolution order:
1. `$OPENTIL_TOKEN` environment variable (overrides all profiles)
2. `~/.til/credentials` file — active profile's token (created by `/til auth`)

If neither is set, entries are saved locally to `~/.til/drafts/`.

### Credential File Format

`~/.til/credentials` stores named profiles in YAML:

```yaml
active: personal
profiles:
  personal:
    token: til_abc...
    nickname: hong
    site_url: https://opentil.ai/@hong
    host: https://opentil.ai
  work:
    token: til_xyz...
    nickname: hong-corp
    site_url: https://opentil.ai/@hong-corp
    host: https://opentil.ai
```

- `active`: name of the currently active profile
- `profiles`: map of profile name → credentials
- Each profile stores: `token`, `nickname` (from API), `site_url`, `host`

**Backward compatibility**: If `~/.til/credentials` contains a plain text token (old format), silently migrate it to a `default` profile in YAML format and write back.

## Subcommand Routing

The first word after `/til` determines the action. Reserved words route to management subcommands; anything else is treated as content to capture.

| Invocation | Action |
|------------|--------|
| `/til list [drafts\|published\|all]` | List entries (default: drafts) |
| `/til publish [<id> \| last]` | Publish an entry |
| `/til unpublish <id>` | Unpublish (revert to draft) |
| `/til edit <id> [instructions]` | AI-assisted edit |
| `/til search <keyword>` | Search entries by title |
| `/til delete <id>` | Delete entry (with confirmation) |
| `/til status` | Show site status and connection info |
| `/til sync` | Sync local drafts to OpenTIL |
| `/til tags` | List site tags with usage counts |
| `/til categories` | List site categories |
| `/til batch <topics>` | Batch-capture multiple TIL entries |
| `/til auth` | Connect OpenTIL account (browser auth) |
| `/til auth switch [name]` | Switch active profile (by profile name or @nickname) |
| `/til auth list` | List all profiles |
| `/til auth remove <name>` | Remove a profile |
| `/til auth rename <old> <new>` | Rename a profile |
| `/til <anything else>` | Capture content as a new TIL |
| `/til` | Extract insights from conversation (multi-candidate) |

Reserved words: `list`, `publish`, `unpublish`, `edit`, `search`, `delete`, `status`, `sync`, `tags`, `categories`, `batch`, `auth`.

## Reference Loading

⚠️ DO NOT read reference files unless specified below. SKILL.md contains enough inline context for most operations.

### On subcommand dispatch (load before execution):

| Subcommand | References to load |
|------------|--------------------|
| `/til <content>` | none |
| `/til` (extract from conversation) | none |
| `/til list\|status\|tags\|categories` | [references/management.md](references/management.md) |
| `/til publish\|unpublish\|edit\|search\|delete\|batch` | [references/management.md](references/management.md) |
| `/til sync` | [references/management.md](references/management.md), [references/local-drafts.md](references/local-drafts.md) |
| `/til auth` | [references/management.md](references/management.md), [references/api.md](references/api.md) |
| `/til auth switch\|list\|remove\|rename` | [references/management.md](references/management.md) |

### On-demand (load only when the situation arises):

| Trigger | Reference to load |
|---------|-------------------|
| API returns non-2xx after inline error handling is insufficient | [references/api.md](references/api.md) |
| Auto-detection context (proactive TIL suggestion) | [references/auto-detection.md](references/auto-detection.md) |
| No token found (first-run local fallback) | [references/local-drafts.md](references/local-drafts.md) |

## API Quick Reference

**Create and publish an entry:**

```bash
curl -X POST "https://opentil.ai/api/v1/entries" \
  -H "Authorization: Bearer $OPENTIL_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "entry": {
      "title": "Go interfaces are satisfied implicitly",
      "content": "In Go, a type implements an interface...",
      "summary": "Go types implement interfaces implicitly by implementing their methods, with no explicit declaration needed.",
      "tag_names": ["go", "interfaces"],
      "published": true,
      "lang": "en"
    }
  }'
```

**Key create parameters:**

| Field | Type | Required | Description |
|-------|------|----------|-------------|
| `content` | string | yes | Markdown body (max 100,000 chars) |
| `title` | string | no | Entry title (max 200 chars). Auto-generates slug. |
| `tag_names` | array | no | 1-3 lowercase tags, e.g. `["go", "concurrency"]` |
| `published` | boolean | no | `false` for draft (default), `true` to publish immediately |
| `lang` | string | no | Language code: `en`, `zh-CN`, `zh-TW`, `ja`, `ko`, etc. |
| `slug` | string | no | Custom URL slug. Auto-generated from title if omitted. |
| `visibility` | string | no | `public` (default), `unlisted`, or `private` |
| `summary` | string | no | AI-generated summary for listing pages (max 500 chars) |

**Management endpoints:**

| Endpoint | Method | Description |
|----------|--------|-------------|
| `/entries?status=draft&q=keyword` | GET | List/search entries |
| `/entries/:id` | GET | Get a single entry |
| `/entries/:id` | PATCH | Update entry fields |
| `/entries/:id` | DELETE | Permanently delete entry |
| `/entries/:id/publish` | POST | Publish a draft |
| `/entries/:id/unpublish` | POST | Revert to draft |
| `/site` | GET | Site info (username, entry counts, etc.) |
| `/tags?sort=popular` | GET | List tags with usage counts |
| `/categories` | GET | List categories with entry counts |

> Full parameter list, response format, and error handling: see references/api.md

## Execution Flow

Every `/til` invocation follows this flow:

1. **Generate** -- craft the TIL entry (title, body, summary, tags, lang)
2. **Check token** -- resolve token (env var → active profile in `~/.til/credentials`)
   - If `~/.til/credentials` exists in old plain-text format, migrate to YAML `default` profile first
   - **Found** -> POST to API with `published: true` -> show published URL
   - **Not found** -> save to `~/.til/drafts/` -> show first-run guide with connect prompt
   - **401 response** -> save locally -> inline re-authentication (see Error Handling):
     - Token from `~/.til/credentials` (active profile) or no prior token: prompt to reconnect via device flow → on success, update the active profile's token and auto-retry the original operation
     - Token from `$OPENTIL_TOKEN` env var: cannot auto-fix — guide user to update/unset the variable
3. **Show identity** -- when ≥2 profiles are configured, include `Account: @nickname (profile_name)` in result messages so the user always knows which account was used
4. **Never lose content** -- the entry is always persisted somewhere
5. **On API failure** -> save locally as draft (fallback unchanged)

## `/til <content>` -- Explicit Capture

The user's input is **raw material** -- a seed, not the final entry. Generate a complete TIL from it:

- Short input (a sentence or phrase) -> expand into a full entry with context and examples
- Long input (a paragraph or more) -> refine and structure, but preserve the user's intent

**Steps:**

1. Treat the user's input as a seed -- craft a complete title + body from it
2. Generate a concise title (5-15 words) in the same language as the content
3. Write a self-contained Markdown body (see Content Guidelines below)
4. Generate a summary (see Summary Guidelines below)
5. Infer 1-3 lowercase tags from technical domain (e.g. `rails`, `postgresql`, `go`)
6. Detect language -> set `lang` (`en`, `zh-CN`, `zh-TW`, `ja`, `ko`, `es`, `fr`, `de`, `pt-BR`, `pt`, `ru`, `ar`, `bs`, `da`, `nb`, `pl`, `th`, `tr`, `it`)
7. Follow Execution Flow above (check token -> POST or save locally)

No confirmation needed -- the user explicitly asked to capture. Execute directly.

## `/til` -- Extract from Conversation

When `/til` is used without arguments, analyze the current conversation for learnable insights.

**Steps:**

1. Scan the conversation for knowledge worth preserving -- surprising facts, useful techniques, debugging breakthroughs, "aha" moments
2. Identify **all** TIL-worthy insights (not just one), up to 5
3. Branch based on count:

**0 insights:**
```
No clear TIL insights found in this conversation.
```

**1 insight:** Generate the full draft (title, body, tags), show it, ask for confirmation. On confirmation -> follow Execution Flow.

**2+ insights:** Show a numbered list (max 5), let the user choose:
```
Found 3 TIL-worthy insights:

  1. Go interfaces are satisfied implicitly
  2. PostgreSQL JSONB arrays don't support GIN @>
  3. CSS :has() enables parent selection

Which to capture? (1/2/3/all/none)
```

- Single number -> generate draft for that insight, show confirmation, proceed
- Comma-separated list (e.g. `1,3`) -> generate drafts for selected, show all for confirmation, POST sequentially
- `all` -> generate drafts for each, show all for confirmation, POST sequentially
- `none` -> cancel

4. For each selected insight, generate a standalone TIL entry following Content Guidelines
5. **Show the generated entry to the user and ask for confirmation before proceeding**
6. On confirmation -> follow Execution Flow above (check token -> POST or save locally)

## Auto-Detection

When working alongside a user, proactively detect moments worth capturing as TIL entries.

### When to Suggest

Suggest when the conversation produces a genuine "aha" moment — something surprising, non-obvious, or worth remembering. Examples:

- Debugging uncovered a non-obvious root cause
- A language/framework behavior contradicted common assumptions
- Refactoring revealed a clearly superior pattern
- Performance optimization yielded measurable improvement
- An obscure but useful tool flag or API parameter was discovered
- Two technologies interacting produced unexpected behavior

Do NOT suggest for: standard tool usage, documented behavior, typo-caused bugs, or widely known best practices.

### Rate Limiting

1. **Once per session** — after suggesting once (accepted or declined), never suggest again
2. **Natural pauses only** — suggest at resolution points or task boundaries, never mid-problem-solving
3. **Respect rejection** — if declined, move on without persuasion

### Suggestion Format

Append at the end of your normal response. Never interrupt workflow.

**Template:**
```
💡 TIL: [concise title of the insight]
   Tags: [tag1, tag2] · Capture? (yes/no)
```

**Example** (at the end of a debugging response):
```
...so the fix is to close the channel before the goroutine exits.

💡 TIL: Unclosed Go channels in goroutines cause silent memory leaks
   Tags: go, concurrency · Capture? (yes/no)
```

### Capture Flow

Auto-detected TILs bypass the extract flow. The suggestion itself is the candidate.

1. User replies `yes` / `y` / `ok` / `sure` → agent generates full entry (title, body, tags, lang) from the suggested insight → follows Execution Flow (POST or save locally)
2. User replies `no` / ignores / continues other topic → move on, do not ask again

Non-affirmative responses (continuing the conversation about something else) are treated as implicit decline.

> Detailed trigger examples, state machine, and anti-patterns: see references/auto-detection.md

## Management Subcommands

Management subcommands require a token. There is no local fallback -- management operations need the API.

### `/til list [drafts|published|all]`

List entries. Default filter: `drafts`.

- API: `GET /entries?status=<filter>&per_page=10`
- Display as a compact table with short IDs (last 8 chars, prefixed with `...`)
- Show pagination info at the bottom

### `/til publish [<id> | last]`

Publish a draft entry.

- `last` resolves to the most recently created entry in this session (tracked via `last_created_entry_id` set on every successful POST)
- Fetch the entry first, show title/tags, ask for confirmation
- On success, display the published URL
- If already published, show informational message (not an error)

### `/til unpublish <id>`

Revert a published entry to draft.

- Fetch the entry first, confirm before unpublishing
- If already a draft, show informational message

### `/til edit <id> [instructions]`

AI-assisted editing of an existing entry.

- Fetch the full entry via `GET /entries/:id`
- Apply changes based on instructions (or ask what to change if none given)
- Show a diff preview of proposed changes
- On confirmation, `PATCH /entries/:id` with only the changed fields

### `/til search <keyword>`

Search entries by title.

- API: `GET /entries?q=<keyword>&per_page=10`
- Same compact table format as `list`

### `/til delete <id>`

Permanently delete an entry.

- Fetch the entry, show title and status
- Double-confirm: "This cannot be undone. Type 'delete' to confirm."
- On confirmation, `DELETE /entries/:id`

### `/til status`

Show site status and connection info. **Works without a token** (degraded display).

- With token: `GET /site` -> show username, entry breakdown (total/published/drafts), token status, local draft count, dashboard link
- Without token: show "not connected", local draft count, setup link

### `/til sync`

Explicitly sync local drafts from `~/.til/drafts/` to OpenTIL. Requires token.

- List pending drafts, POST each one, delete local file on success
- Show summary with success/failure per draft

### `/til tags`

List site tags sorted by usage count (top 20). Requires token.

- API: `GET /tags?sort=popular&per_page=20&with_entries=true`
- Show as compact table with tag name and entry count

### `/til categories`

List site categories. Requires token.

- API: `GET /categories`
- Show as compact table with name, entry count, and description

### `/til batch <topics>`

Batch-capture multiple TIL entries in one invocation. Requires explicit topic list.

- User lists topics separated by newlines, semicolons, or markdown list items (`-` / `1.`)
- Generate a draft for each -> show all drafts for confirmation -> POST sequentially
- On partial failure, show per-entry success/failure (same format as `/til sync`)

### ID Resolution

- In listings, show IDs in short form: `...` + last 8 characters
- Accept both short and full IDs as input
- Resolve short IDs by suffix match against the current listing
- If ambiguous (multiple matches), ask for clarification

### Session State

Track the following session state (not persisted across sessions):
- `last_created_entry_id` -- set on every successful `POST /entries` (201). Used by `/til publish last`.
- `active_profile` -- the profile name resolved at first token access. Reflects the `active` field from `~/.til/credentials` (or `$OPENTIL_TOKEN` override). Used for identity display and draft attribution.

> Detailed subcommand flows, display formats, and error handling: see references/management.md

## Agent Identity

Three layers of attribution signal distinguish human-initiated from agent-initiated TILs.

### Layer 1: HTTP Headers

Include these headers on every API call:

```
X-OpenTIL-Source: human | agent
X-OpenTIL-Agent: <your agent display name>
X-OpenTIL-Model: <human-readable model name>
```

- Source: `/til <content>` and `/til` -> `human`; Auto-detected -> `agent`
- Agent: use your tool's display name (e.g. `Claude Code`, `Cursor`, `GitHub Copilot`). Do not use a slug.
- Model: use a human-readable model name (e.g. `Claude Opus 4.6`, `GPT-4o`, `Gemini 2.5 Pro`). Do not use a model ID.
- Agent and Model are optional -- omit them if you are unsure.

### Layer 2: Tag Convention

- Auto-detected TILs: automatically add `agent-assisted` to the tag list
- `/til <content>` and `/til`: do **not** add the tag (unless the Agent substantially rewrote the content)

### Layer 3: Attribution Rendering (Backend)

Agent-initiated TILs are visually marked on OpenTIL automatically based on the
`source` field. No content modification needed -- the backend renders attribution
in the display layer.

- Public page: shows `✨ via {agent_name}`, or `✨ AI` when agent_name is absent
- Tooltip (hover): shows `{agent_name} · {model}` when both are present
- Dashboard: shows ✨ badge + agent_name, or "Agent" when agent_name is absent

Do NOT append any footer or attribution text to the content body.

### Summary

| Dimension | `/til <content>` | `/til` | Auto-detected |
|-----------|-----------------|--------|---------------|
| Trigger | User explicit | User command | Agent proactive |
| Confirmations | 0 (direct publish) | 1 (review before publish) | 1 (suggest → capture) |
| Source header | `human` | `human` | `agent` |
| Agent header | Yes | Yes | Yes |
| Model header | Yes | Yes | Yes |
| `agent-assisted` tag | No | No | Yes |
| Attribution | Automatic (backend) | Automatic (backend) | Automatic (backend) |

## Content Guidelines

Every TIL entry must follow these rules:

- **Self-contained**: The reader must understand the entry without any conversation context. Never write "as we discussed", "the above error", "this project's config", etc.
- **Desensitized**: Remove project names, company details, colleague names, internal URLs, and proprietary business logic. Generalize specifics: "our User model" -> "a model", "the production server" -> "a production environment", "the Acme payment service" -> "a payment gateway".
- **Universally valuable**: Write to StackOverflow-answer standards. A stranger searching for this topic should find the entry immediately useful. Content only useful to the author belongs in private notes, not TIL.
- **Factual tone**: State facts, show examples, explain why. Avoid first-person narrative ("I was debugging...", "I discovered..."). Exception: brief situational context is fine ("When upgrading Rails from 7.2 to 8.0...").
- **One insight per entry**: Each TIL teaches exactly ONE thing. If there are multiple insights, create separate entries.
- **Concrete examples**: Include code snippets, commands, or specific data whenever relevant. Avoid vague descriptions.
- **Title**: 5-15 words. Descriptive, same language as content. No "TIL:" prefix.
- **Content**: Use the most efficient format for the knowledge — tables for comparisons, code blocks for examples, lists for enumerations, math (`$inline$` / `$$display$$`) for formulas with fractions/subscripts/superscripts/greek letters, Mermaid diagrams (` ```mermaid `) for flows/states/sequences that text cannot clearly express. Simple expressions like `O(n)` stay as inline code; use math only when notation complexity warrants it. Only use prose when explaining causation or context. Never pad content; if one sentence suffices, don't write a paragraph.
- **Tags**: 1-3 lowercase tags from the technical domain (`go`, `rails`, `postgresql`, `css`, `linux`). No generic tags like `programming` or `til`.
- **Lang**: Detect from content. Chinese -> `zh-CN`, Traditional Chinese -> `zh-TW`, English -> `en`, Japanese -> `ja`, Korean -> `ko`.
- **Category**: Do not auto-infer `category_name` -- only include it if the user explicitly specifies a category/topic.
- **Summary**: 1-2 sentences, plain text (no markdown). Max 500 chars and must be shorter than the content body. Same language as content. Self-contained: the reader should understand the core takeaway from the summary alone. Be specific about what the reader will learn, not meta ("this article discusses..."). No first person, no meta-descriptions. Omit if the content is already very short (under ~200 chars) -- the excerpt fallback is sufficient.

## Result Messages

### API Success (token configured, 201)

```
Published to OpenTIL

  Title:  Go interfaces are satisfied implicitly
  Tags:   go, interfaces
  URL:    https://opentil.ai/@username/go-interfaces-are-satisfied-implicitly
```

When ≥2 profiles are configured, add an `Account` line:

```
Published to OpenTIL

  Account: @hong (personal)
  Title:   Go interfaces are satisfied implicitly
  Tags:    go, interfaces
  URL:     https://opentil.ai/@hong/go-interfaces-are-satisfied-implicitly
```

Single-profile users see no `Account` line — keep the output clean.

Extract the `url` field from the API response for the URL.

### Sync Local Drafts

After the first successful API call, check `~/.til/drafts/` for pending files. If any exist, offer to sync:

```
Draft saved to OpenTIL

  Title:  Go interfaces are satisfied implicitly
  Tags:   go, interfaces
  Review: https://opentil.ai/@username/go-interfaces-are-satisfied-implicitly

Found 3 local drafts from before. Sync them to OpenTIL?
```

On confirmation, POST each draft to the API. Delete the local file after each successful sync. Keep files that fail. Show summary:

```
Synced 3 local drafts to OpenTIL

  + Go defer runs in LIFO order
  + PostgreSQL JSONB indexes support GIN operators
  + CSS :has() selector enables parent selection
```

If the user declines, keep the local files and do not ask again in this session.

### First Run (no token)

Save the draft locally, then proactively offer to connect. This is NOT an error -- the user successfully captured a TIL.

```
TIL captured

  Title:  Go interfaces are satisfied implicitly
  Tags:   go, interfaces
  File:   ~/.til/drafts/20260210-143022-go-interfaces.md

Connect to OpenTIL to publish entries online.
Connect now? (y/n)
```

- `y` → run inline device flow (same as `/til auth`) → on success, sync the just-saved draft + any other pending drafts in `~/.til/drafts/`
- `n` → show manual setup instructions (see Manual Setup Instructions below)

Only show the connect prompt on the **first** local save in this session. On subsequent saves, use the short form (no prompt):

```
TIL captured

  Title:  Go interfaces are satisfied implicitly
  Tags:   go, interfaces
  File:   ~/.til/drafts/20260210-143022-go-interfaces.md
```

## Error Handling

**On ANY API failure, always save the draft locally first.** Never let user content be lost.

**422 -- Validation error:** Analyze the error response, fix the issue (e.g. truncate title to 200 chars, correct lang code), and retry. Only save locally if the retry also fails.

**401 -- Token invalid or expired (token from `~/.til/credentials` active profile):**

```
TIL captured (saved locally)

  File: ~/.til/drafts/20260210-143022-go-interfaces.md

Token expired for @hong (personal). Reconnect now? (y/n)
```

- `y` → run inline device flow (same as `/til auth`) → on success, update the active profile's token in `~/.til/credentials` and auto-retry the original POST (publish the just-saved draft, then delete the local file)
- `n` → show manual setup instructions (see Manual Setup Instructions below)

When only one profile exists, omit the `@nickname (profile)` from the message.

**401 -- Token invalid or expired (token from `$OPENTIL_TOKEN` env var):**

The env var takes priority over `~/.til/credentials`, so saving a new token via device flow would not help — the env var would still be used. Guide the user instead:

```
TIL captured (saved locally)

  File: ~/.til/drafts/20260210-143022-go-interfaces.md

Your $OPENTIL_TOKEN is expired or invalid. To fix:
  • Update the variable with a new token, or
  • unset OPENTIL_TOKEN, then run /til auth

Create a new token: https://opentil.ai/dashboard/settings/tokens
```

**Network failure or 5xx:**

```
TIL captured (saved locally -- API unavailable)

  File: ~/.til/drafts/20260210-143022-go-interfaces.md
```

> Full error codes, 422 auto-fix logic, and rate limit details: see references/api.md

### Re-authentication Safeguards

| Rule | Behavior |
|------|----------|
| No retry loops | If re-auth succeeds but the retry still returns 401 → stop and show the error. Do not re-authenticate again. |
| Batch-aware | During batch/sync operations, re-authenticate at most once. On success, continue processing remaining items with the new token. |
| Respect refusal | If the user declines re-authentication (`n`), do not prompt again for the rest of this session. Use the short local-save format silently. |
| Env var awareness | When the active token comes from `$OPENTIL_TOKEN`, never attempt device flow — it cannot override the env var. Always show the env var guidance instead. |
| Profile-aware re-auth | On successful re-authentication, update the corresponding profile's token in `~/.til/credentials`. Do not create a new profile. |

### Manual Setup Instructions

When the user declines inline authentication (answers `n`), show:

```
Or set up manually:
  1. Visit https://opentil.ai/dashboard/settings/tokens
  2. Create a token (select read + write + delete scopes)
  3. Add to shell profile:
     export OPENTIL_TOKEN="til_..."
```

## Local Draft Fallback

When the API is unavailable or no token is configured, drafts are saved locally to `~/.til/drafts/`.

**File format:** `YYYYMMDD-HHMMSS-<slug>.md`

```markdown
---
title: "Go interfaces are satisfied implicitly"
tags: [go, interfaces]
lang: en
summary: "Go types implement interfaces implicitly by implementing their methods, with no explicit declaration needed."
profile: personal
---

In Go, a type implements an interface...
```

The `profile` field records the active profile name at save time, ensuring sync uses the correct account's token. Omitted when no profiles are configured (backward-compatible).

> Full directory structure, metadata fields, and sync protocol: see references/local-drafts.md

## Notes

- **UI language adaptation**: All prompts, result messages, and error messages in this document are written in English as canonical examples. At runtime, adapt them to match the user's language in the current session (e.g. if the user writes in Chinese, display messages in Chinese). Entry content language (`lang` field) is independent -- it is always detected from the content itself.
- Entries are published immediately by default (`published: true`) -- use `/til unpublish <id>` to revert to draft
- The API auto-generates a URL slug from the title
- Tags are created automatically if they don't exist on the site
- Content is rendered to HTML server-side (GFM Markdown with syntax highlighting, KaTeX math, and Mermaid diagrams)
- Management subcommands (`list`, `publish`, `edit`, `search`, `delete`, `tags`, `categories`, `sync`, `batch`) require a token -- no local fallback. Exception: `status` and `auth` (including `auth switch`, `auth list`, `auth remove`, `auth rename`) work without a token.
- Scope errors map to specific scopes: `list`/`search`/`tags`/`categories` need `read:entries`, `publish`/`unpublish`/`edit`/`sync`/`batch` need `write:entries`, `delete` needs `delete:entries`. `status` uses `read:entries` when available but works without a token.

---

## 中文说明

# til

在 OpenTIL 上捕获和管理“今天我学到了”（Today I Learned）条目——从起草到发布，全部在 CLI 内完成。

## 设置

1. 前往 https://opentil.ai/dashboard/settings/tokens 创建一个具有 `read:entries`、`write:entries` 和 `delete:entries` 权限范围的个人访问令牌
2. 复制令牌（以 `til_` 开头）
3. 设置环境变量：

```bash
export OPENTIL_TOKEN="til_xxx"
```

### 令牌解析

令牌解析顺序：
1. `$OPENTIL_TOKEN` 环境变量（覆盖所有配置档案）
2. `~/.til/credentials` 文件——当前活动档案的令牌（由 `/til auth` 创建）

若二者均未设置，条目将本地保存到 `~/.til/drafts/`。

### 凭据文件格式

`~/.til/credentials` 以 YAML 存储命名档案：

```yaml
active: personal
profiles:
  personal:
    token: til_abc...
    nickname: hong
    site_url: https://opentil.ai/@hong
    host: https://opentil.ai
  work:
    token: til_xyz...
    nickname: hong-corp
    site_url: https://opentil.ai/@hong-corp
    host: https://opentil.ai
```

- `active`：当前活动档案的名称
- `profiles`：档案名称 → 凭据的映射
- 每个档案存储：`token`、`nickname`（来自 API）、`site_url`、`host`

**向后兼容**：若 `~/.til/credentials` 包含纯文本令牌（旧格式），静默将其迁移为 YAML 格式的 `default` 档案并写回。

## 子命令路由

`/til` 之后的第一个词决定执行的操作。保留词路由到管理子命令；其他任何内容都被视为待捕获的内容。

| 调用 | 操作 |
|------------|--------|
| `/til list [drafts\|published\|all]` | 列出条目（默认：drafts） |
| `/til publish [<id> \| last]` | 发布一个条目 |
| `/til unpublish <id>` | 取消发布（恢复为草稿） |
| `/til edit <id> [instructions]` | AI 辅助编辑 |
| `/til search <keyword>` | 按标题搜索条目 |
| `/til delete <id>` | 删除条目（需确认） |
| `/til status` | 显示站点状态和连接信息 |
| `/til sync` | 将本地草稿同步到 OpenTIL |
| `/til tags` | 列出站点标签及使用次数 |
| `/til categories` | 列出站点分类 |
| `/til batch <topics>` | 批量捕获多个 TIL 条目 |
| `/til auth` | 连接 OpenTIL 账户（浏览器认证） |
| `/til auth switch [name]` | 切换活动档案（按档案名或 @nickname） |
| `/til auth list` | 列出所有档案 |
| `/til auth remove <name>` | 移除一个档案 |
| `/til auth rename <old> <new>` | 重命名一个档案 |
| `/til <anything else>` | 将内容捕获为新的 TIL |
| `/til` | 从对话中提取见解（多候选） |

保留词：`list`、`publish`、`unpublish`、`edit`、`search`、`delete`、`status`、`sync`、`tags`、`categories`、`batch`、`auth`。

## 参考资料加载

⚠️ 除非下文指定，否则请勿读取参考文件。SKILL.md 已包含足以应对大多数操作的内联上下文。

### 子命令分派时（执行前加载）：

| 子命令 | 需加载的参考资料 |
|------------|--------------------|
| `/til <content>` | 无 |
| `/til`（从对话中提取） | 无 |
| `/til list\|status\|tags\|categories` | [references/management.md](references/management.md) |
| `/til publish\|unpublish\|edit\|search\|delete\|batch` | [references/management.md](references/management.md) |
| `/til sync` | [references/management.md](references/management.md), [references/local-drafts.md](references/local-drafts.md) |
| `/til auth` | [references/management.md](references/management.md), [references/api.md](references/api.md) |
| `/til auth switch\|list\|remove\|rename` | [references/management.md](references/management.md) |

### 按需加载（仅在相应情况出现时加载）：

| 触发条件 | 需加载的参考资料 |
|---------|-------------------|
| 内联错误处理不足后 API 返回非 2xx | [references/api.md](references/api.md) |
| 自动检测上下文（主动 TIL 建议） | [references/auto-detection.md](references/auto-detection.md) |
| 未找到令牌（首次运行本地回退） | [references/local-drafts.md](references/local-drafts.md) |

## API 快速参考

**创建并发布一个条目：**

```bash
curl -X POST "https://opentil.ai/api/v1/entries" \
  -H "Authorization: Bearer $OPENTIL_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "entry": {
      "title": "Go interfaces are satisfied implicitly",
      "content": "In Go, a type implements an interface...",
      "summary": "Go types implement interfaces implicitly by implementing their methods, with no explicit declaration needed.",
      "tag_names": ["go", "interfaces"],
      "published": true,
      "lang": "en"
    }
  }'
```

**关键创建参数：**

| 字段 | 类型 | 必填 | 描述 |
|-------|------|----------|-------------|
| `content` | string | 是 | Markdown 正文（最多 100,000 字符） |
| `title` | string | 否 | 条目标题（最多 200 字符）。自动生成 slug。 |
| `tag_names` | array | 否 | 1-3 个小写标签，例如 `["go", "concurrency"]` |
| `published` | boolean | 否 | `false` 为草稿（默认），`true` 立即发布 |
| `lang` | string | 否 | 语言代码：`en`、`zh-CN`、`zh-TW`、`ja`、`ko` 等 |
| `slug` | string | 否 | 自定义 URL slug。若省略则从标题自动生成。 |
| `visibility` | string | 否 | `public`（默认）、`unlisted` 或 `private` |
| `summary` | string | 否 | 用于列表页的 AI 生成摘要（最多 500 字符） |

**管理端点：**

| 端点 | 方法 | 描述 |
|----------|--------|-------------|
| `/entries?status=draft&q=keyword` | GET | 列出/搜索条目 |
| `/entries/:id` | GET | 获取单个条目 |
| `/entries/:id` | PATCH | 更新条目字段 |
| `/entries/:id` | DELETE | 永久删除条目 |
| `/entries/:id/publish` | POST | 发布一个草稿 |
| `/entries/:id/unpublish` | POST | 恢复为草稿 |
| `/site` | GET | 站点信息（用户名、条目数等） |
| `/tags?sort=popular` | GET | 列出标签及使用次数 |
| `/categories` | GET | 列出分类及条目数 |

> 完整参数列表、响应格式和错误处理：见 references/api.md

## 执行流程

每次 `/til` 调用都遵循以下流程：

1. **生成**——撰写 TIL 条目（标题、正文、摘要、标签、语言）
2. **检查令牌**——解析令牌（环境变量 → `~/.til/credentials` 中的活动档案）
   - 若 `~/.til/credentials` 为旧版纯文本格式，先迁移为 YAML 的 `default` 档案
   - **找到** -> 以 `published: true` POST 到 API -> 显示已发布的 URL
   - **未找到** -> 保存到 `~/.til/drafts/` -> 显示带连接提示的首次运行指南
   - **401 响应** -> 本地保存 -> 内联重新认证（见错误处理）：
     - 令牌来自 `~/.til/credentials`（活动档案）或此前无令牌：提示通过设备流程重新连接 → 成功后更新活动档案的令牌并自动重试原操作
     - 令牌来自 `$OPENTIL_TOKEN` 环境变量：无法自动修复——引导用户更新/取消设置该变量
3. **显示身份**——当配置了 ≥2 个档案时，在结果消息中包含 `Account: @nickname (profile_name)`，让用户始终知道使用的是哪个账户
4. **绝不丢失内容**——条目始终会被持久化到某处
5. **API 失败时** -> 本地保存为草稿（回退逻辑不变）

## `/til <content>` —— 显式捕获

用户的输入是**原材料**——一颗种子，而非最终条目。请据此生成一个完整的 TIL：

- 简短输入（一句话或短语） -> 扩展为带上下文和示例的完整条目
- 较长输入（一段或更多） -> 精炼并结构化，但保留用户的本意

**步骤：**

1. 将用户输入视为种子——据此撰写完整的标题 + 正文
2. 用与内容相同的语言生成简洁的标题（5-15 个词）
3. 撰写自包含的 Markdown 正文（见下文内容准则）
4. 生成摘要（见下文摘要准则）
5. 从技术领域推断 1-3 个小写标签（例如 `rails`、`postgresql`、`go`）
6. 检测语言 -> 设置 `lang`（`en`、`zh-CN`、`zh-TW`、`ja`、`ko`、`es`、`fr`、`de`、`pt-BR`、`pt`、`ru`、`ar`、`bs`、`da`、`nb`、`pl`、`th`、`tr`、`it`）
7. 遵循上文的执行流程（检查令牌 -> POST 或本地保存）

无需确认——用户已明确要求捕获。直接执行。

## `/til` —— 从对话中提取

当 `/til` 不带参数使用时，分析当前对话以寻找可学习的见解。

**步骤：**

1. 扫描对话，寻找值得保留的知识——令人惊讶的事实、有用的技巧、调试突破、“顿悟”时刻
2. 识别**所有**值得做成 TIL 的见解（不止一个），最多 5 个
3. 根据数量分支：

**0 个见解：**
```
No clear TIL insights found in this conversation.
```

**1 个见解：** 生成完整草稿（标题、正文、标签），展示并请求确认。确认后 -> 遵循执行流程。

**2+ 个见解：** 显示一个编号列表（最多 5 个），让用户选择：
```
Found 3 TIL-worthy insights:

  1. Go interfaces are satisfied implicitly
  2. PostgreSQL JSONB arrays don't support GIN @>
  3. CSS :has() enables parent selection

Which to capture? (1/2/3/all/none)
```

- 单个数字 -> 为该见解生成草稿，显示确认，继续
- 逗号分隔的列表（例如 `1,3`） -> 为所选项生成草稿，全部显示以供确认，依次 POST
- `all` -> 为每一项生成草稿，全部显示以供确认，依次 POST
- `none` -> 取消

4. 对每个所选见解，按内容准则生成一个独立的 TIL 条目
5. **将生成的条目展示给用户，并在继续前请求确认**
6. 确认后 -> 遵循上文的执行流程（检查令牌 -> POST 或本地保存）

## 自动检测

在与用户协作时，主动检测值得捕获为 TIL 条目的时刻。

### 何时建议

当对话产生真正的“顿悟”时刻时建议——某些令人惊讶、不显而易见或值得记住的内容。例如：

- 调试发现了不显而易见的根本原因
- 某种语言/框架的行为与常见假设相悖
- 重构揭示了明显更优的模式
- 性能优化带来了可衡量的提升
- 发现了一个晦涩但有用的工具标志或 API 参数
- 两种技术交互产生了意外行为

不要在以下情况建议：标准工具用法、有文档记载的行为、由拼写错误导致的 bug，或广为人知的最佳实践。

### 频率限制

1. **每会话一次**——建议过一次后（无论被接受还是拒绝），不再建议
2. **仅在自然停顿处**——在解决点或任务边界处建议，绝不在解决问题中途
3. **尊重拒绝**——若被拒绝，继续推进而不再劝说

### 建议格式

附在你正常回应的末尾。绝不打断工作流。

**模板：**
```
💡 TIL: [concise title of the insight]
   Tags: [tag1, tag2] · Capture? (yes/no)
```

**示例**（在一次调试回应的末尾）：
```
...so the fix is to close the channel before the goroutine exits.

💡 TIL: Unclosed Go channels in goroutines cause silent memory leaks
   Tags: go, concurrency · Capture? (yes/no)
```

### 捕获流程

自动检测到的 TIL 会绕过提取流程。建议本身即为候选。

1. 用户回复 `yes` / `y` / `ok` / `sure` → 代理根据建议的见解生成完整条目（标题、正文、标签、语言）→ 遵循执行流程（POST 或本地保存）
2. 用户回复 `no` / 忽略 / 继续其他话题 → 继续推进，不再询问

非肯定性回应（继续讨论其他事情）被视为隐式拒绝。

> 详细的触发示例、状态机和反模式：见 references/auto-detection.md

## 管理子命令

管理子命令需要令牌。没有本地回退——管理操作需要 API。

### `/til list [drafts|published|all]`

列出条目。默认过滤器：`drafts`。

- API：`GET /entries?status=<filter>&per_page=10`
- 以紧凑表格显示，使用短 ID（后 8 位，前缀为 `...`）
- 在底部显示分页信息

### `/til publish [<id> | last]`

发布一个草稿条目。

- `last` 解析为本会话中最近创建的条目（通过每次成功 POST 时设置的 `last_created_entry_id` 跟踪）
- 先获取条目，显示标题/标签，请求确认
- 成功后显示已发布的 URL
- 若已发布，显示提示性消息（而非错误）

### `/til unpublish <id>`

将已发布的条目恢复为草稿。

- 先获取条目，取消发布前确认
- 若已是草稿，显示提示性消息

### `/til edit <id> [instructions]`

对现有条目进行 AI 辅助编辑。

- 通过 `GET /entries/:id` 获取完整条目
- 根据指令应用更改（若未给出，则询问要改什么）
- 显示拟议更改的 diff 预览
- 确认后，仅以更改的字段执行 `PATCH /entries/:id`

### `/til search <keyword>`

按标题搜索条目。

- API：`GET /entries?q=<keyword>&per_page=10`
- 与 `list` 相同的紧凑表格格式

### `/til delete <id>`

永久删除一个条目。

- 获取条目，显示标题和状态
- 双重确认："This cannot be undone. Type 'delete' to confirm."
- 确认后执行 `DELETE /entries/:id`

### `/til status`

显示站点状态和连接信息。**无需令牌即可工作**（降级显示）。

- 有令牌：`GET /site` -> 显示用户名、条目明细（总数/已发布/草稿）、令牌状态、本地草稿数量、仪表盘链接
- 无令牌：显示“未连接”、本地草稿数量、设置链接

### `/til sync`

显式地将本地草稿从 `~/.til/drafts/` 同步到 OpenTIL。需要令牌。

- 列出待处理的草稿，逐一 POST，成功后删除本地文件
- 显示每个草稿的成功/失败汇总

### `/til tags`

列出按使用次数排序的站点标签（前 20）。需要令牌。

- API：`GET /tags?sort=popular&per_page=20&with_entries=true`
- 以紧凑表格显示标签名和条目数

### `/til categories`

列出站点分类。需要令牌。

- API：`GET /categories`
- 以紧凑表格显示名称、条目数和描述

### `/til batch <topics>`

在一次调用中批量捕获多个 TIL 条目。需要显式的主题列表。

- 用户用换行、分号或 markdown 列表项（`-` / `1.`）分隔列出主题
- 为每个生成草稿 -> 全部显示以供确认 -> 依次 POST
- 部分失败时，显示每条目的成功/失败（格式与 `/til sync` 相同）

### ID 解析

- 在列表中，以短形式显示 ID：`...` + 后 8 个字符
- 同时接受短 ID 和完整 ID 作为输入
- 通过与当前列表的后缀匹配来解析短 ID
- 若有歧义（多个匹配），请求澄清

### 会话状态

跟踪以下会话状态（不跨会话持久化）：
- `last_created_entry_id` —— 每次成功的 `POST /entries`（201）时设置。供 `/til publish last` 使用。
- `active_profile` —— 首次访问令牌时解析的档案名。反映 `~/.til/credentials` 中的 `active` 字段（或 `$OPENTIL_TOKEN` 覆盖）。用于身份显示和草稿归属。

> 详细的子命令流程、显示格式和错误处理：见 references/management.md

## 代理身份

三层归属信号用于区分人发起与代理发起的 TIL。

### 第 1 层：HTTP 头

在每次 API 调用中包含这些头：

```
X-OpenTIL-Source: human | agent
X-OpenTIL-Agent: <your agent display name>
X-OpenTIL-Model: <human-readable model name>
```

- Source：`/til <content>` 和 `/til` -> `human`；自动检测 -> `agent`
- Agent：使用你工具的显示名称（例如 `Claude Code`、`Cursor`、`GitHub Copilot`）。不要使用 slug。
- Model：使用人类可读的模型名称（例如 `Claude Opus 4.6`、`GPT-4o`、`Gemini 2.5 Pro`）。不要使用模型 ID。
- Agent 和 Model 为可选——若不确定可省略。

### 第 2 层：标签约定

- 自动检测的 TIL：自动向标签列表添加 `agent-assisted`
- `/til <content>` 和 `/til`：**不**添加该标签（除非代理实质性重写了内容）

### 第 3 层：归属渲染（后端）

代理发起的 TIL 会根据 `source` 字段在 OpenTIL 上自动进行视觉标记。无需修改内容——后端在显示层渲染归属。

- 公开页面：显示 `✨ via {agent_name}`，或在缺少 agent_name 时显示 `✨ AI`
- 工具提示（悬停）：当两者都存在时显示 `{agent_name} · {model}`
- 仪表盘：显示 ✨ 徽章 + agent_name，或在缺少 agent_name 时显示 "Agent"

不要向内容正文追加任何页脚或归属文本。

### 小结

| 维度 | `/til <content>` | `/til` | 自动检测 |
|-----------|-----------------|--------|---------------|
| 触发 | 用户显式 | 用户命令 | 代理主动 |
| 确认次数 | 0（直接发布） | 1（发布前审阅） | 1（建议 → 捕获） |
| Source 头 | `human` | `human` | `agent` |
| Agent 头 | 是 | 是 | 是 |
| Model 头 | 是 | 是 | 是 |
| `agent-assisted` 标签 | 否 | 否 | 是 |
| 归属 | 自动（后端） | 自动（后端） | 自动（后端） |

## 内容准则

每个 TIL 条目都必须遵循以下规则：

- **自包含**：读者无需任何对话上下文即可理解条目。绝不要写“如我们所讨论的”、“上面的错误”、“本项目的配置”等。
- **脱敏**：移除项目名称、公司细节、同事姓名、内部 URL 和专有业务逻辑。将具体内容泛化："our User model" -> "a model"，"the production server" -> "a production environment"，"the Acme payment service" -> "a payment gateway"。
- **普遍有价值**：以 StackOverflow 答案的标准撰写。一个搜索该主题的陌生人应能立刻发现条目有用。仅对作者有用的内容应放入私人笔记，而非 TIL。
- **事实性语气**：陈述事实、展示示例、解释原因。避免第一人称叙述（"I was debugging..."、"I discovered..."）。例外：简短的情境上下文可以接受（"When upgrading Rails from 7.2 to 8.0..."）。
- **每条目一个见解**：每个 TIL 只讲一件事。若有多个见解，创建独立条目。
- **具体示例**：相关时尽可能包含代码片段、命令或具体数据。避免含糊的描述。
- **标题**：5-15 个词。描述性、与内容同语言。不加 "TIL:" 前缀。
- **内容**：为知识选用最高效的格式——对比用表格，示例用代码块，枚举用列表，含分数/下标/上标/希腊字母的公式用数学（`$inline$` / `$$display$$`），文本无法清晰表达的流程/状态/时序用 Mermaid 图（` ```mermaid `）。像 `O(n)` 这样的简单表达式保持为内联代码；仅在符号复杂度确有必要时才用数学。仅在解释因果或上下文时使用散文。绝不堆砌内容；若一句话足够，就别写一段。
- **标签**：来自技术领域的 1-3 个小写标签（`go`、`rails`、`postgresql`、`css`、`linux`）。不要用 `programming` 或 `til` 之类的通用标签。
- **语言**：从内容检测。中文 -> `zh-CN`，繁体中文 -> `zh-TW`，英语 -> `en`，日语 -> `ja`，韩语 -> `ko`。
- **分类**：不要自动推断 `category_name`——仅在用户显式指定分类/主题时才包含。
- **摘要**：1-2 句，纯文本（无 markdown）。最多 500 字符且必须短于内容正文。与内容同语言。自包含：读者应仅凭摘要就能理解核心要点。具体说明读者将学到什么，而非元描述（"this article discusses..."）。无第一人称，无元描述。若内容本就很短（约 200 字符以下）则省略——摘录回退已足够。

## 结果消息

### API 成功（已配置令牌，201）

```
Published to OpenTIL

  Title:  Go interfaces are satisfied implicitly
  Tags:   go, interfaces
  URL:    https://opentil.ai/@username/go-interfaces-are-satisfied-implicitly
```

当配置了 ≥2 个档案时，添加一行 `Account`：

```
Published to OpenTIL

  Account: @hong (personal)
  Title:   Go interfaces are satisfied implicitly
  Tags:    go, interfaces
  URL:     https://opentil.ai/@hong/go-interfaces-are-satisfied-implicitly
```

单档案用户不显示 `Account` 行——保持输出简洁。

从 API 响应中提取 `url` 字段作为 URL。

### 同步本地草稿

首次成功 API 调用后，检查 `~/.til/drafts/` 中是否有待处理文件。若有，提议同步：

```
Draft saved to OpenTIL

  Title:  Go interfaces are satisfied implicitly
  Tags:   go, interfaces
  Review: https://opentil.ai/@username/go-interfaces-are-satisfied-implicitly

Found 3 local drafts from before. Sync them to OpenTIL?
```

确认后，将每个草稿 POST 到 API。每次成功同步后删除本地文件。失败的文件保留。显示汇总：

```
Synced 3 local drafts to OpenTIL

  + Go defer runs in LIFO order
  + PostgreSQL JSONB indexes support GIN operators
  + CSS :has() selector enables parent selection
```

若用户拒绝，保留本地文件，且本会话内不再询问。

### 首次运行（无令牌）

将草稿本地保存，然后主动提议连接。这不是错误——用户已成功捕获一个 TIL。

```
TIL captured

  Title:  Go interfaces are satisfied implicitly
  Tags:   go, interfaces
  File:   ~/.til/drafts/20260210-143022-go-interfaces.md

Connect to OpenTIL to publish entries online.
Connect now? (y/n)
```

- `y` → 运行内联设备流程（同 `/til auth`）→ 成功后同步刚保存的草稿 + `~/.til/drafts/` 中任何其他待处理草稿
- `n` → 显示手动设置说明（见下文手动设置说明）

仅在本会话**首次**本地保存时显示连接提示。后续保存使用短形式（无提示）：

```
TIL captured

  Title:  Go interfaces are satisfied implicitly
  Tags:   go, interfaces
  File:   ~/.til/drafts/20260210-143022-go-interfaces.md
```

## 错误处理

**在任何 API 失败时，始终先将草稿本地保存。** 绝不让用户内容丢失。

**422 —— 校验错误：** 分析错误响应，修复问题（例如将标题截断为 200 字符、纠正 lang 代码），然后重试。仅在重试也失败时才本地保存。

**401 —— 令牌无效或过期（令牌来自 `~/.til/credentials` 活动档案）：**

```
TIL captured (saved locally)

  File: ~/.til/drafts/20260210-143022-go-interfaces.md

Token expired for @hong (personal). Reconnect now? (y/n)
```

- `y` → 运行内联设备流程（同 `/til auth`）→ 成功后更新 `~/.til/credentials` 中活动档案的令牌并自动重试原 POST（发布刚保存的草稿，然后删除本地文件）
- `n` → 显示手动设置说明（见下文手动设置说明）

当仅存在一个档案时，从消息中省略 `@nickname (profile)`。

**401 —— 令牌无效或过期（令牌来自 `$OPENTIL_TOKEN` 环境变量）：**

环境变量优先于 `~/.til/credentials`，因此通过设备流程保存新令牌也无济于事——仍会使用环境变量。改为引导用户：

```
TIL captured (saved locally)

  File: ~/.til/drafts/20260210-143022-go-interfaces.md

Your $OPENTIL_TOKEN is expired or invalid. To fix:
  • Update the variable with a new token, or
  • unset OPENTIL_TOKEN, then run /til auth

Create a new token: https://opentil.ai/dashboard/settings/tokens
```

**网络失败或 5xx：**

```
TIL captured (saved locally -- API unavailable)

  File: ~/.til/drafts/20260210-143022-go-interfaces.md
```

> 完整错误代码、422 自动修复逻辑和速率限制细节：见 references/api.md

### 重新认证保护措施

| 规则 | 行为 |
|------|----------|
| 无重试循环 | 若重新认证成功但重试仍返回 401 → 停止并显示错误。不再次重新认证。 |
| 批处理感知 | 在批处理/同步操作期间，最多重新认证一次。成功后使用新令牌继续处理剩余项。 |
| 尊重拒绝 | 若用户拒绝重新认证（`n`），本会话剩余时间内不再提示。静默使用短本地保存格式。 |
| 环境变量感知 | 当活动令牌来自 `$OPENTIL_TOKEN` 时，绝不尝试设备流程——它无法覆盖环境变量。始终改为显示环境变量指引。 |
| 档案感知重新认证 | 重新认证成功后，更新 `~/.til/credentials` 中对应档案的令牌。不创建新档案。 |

### 手动设置说明

当用户拒绝内联认证（回答 `n`）时，显示：

```
Or set up manually:
  1. Visit https://opentil.ai/dashboard/settings/tokens
  2. Create a token (select read + write + delete scopes)
  3. Add to shell profile:
     export OPENTIL_TOKEN="til_..."
```

## 本地草稿回退

当 API 不可用或未配置令牌时，草稿将本地保存到 `~/.til/drafts/`。

**文件格式：** `YYYYMMDD-HHMMSS-<slug>.md`

```markdown
---
title: "Go interfaces are satisfied implicitly"
tags: [go, interfaces]
lang: en
summary: "Go types implement interfaces implicitly by implementing their methods, with no explicit declaration needed."
profile: personal
---

In Go, a type implements an interface...
```

`profile` 字段记录保存时的活动档案名，确保同步使用正确账户的令牌。未配置任何档案时省略（向后兼容）。

> 完整目录结构、元数据字段和同步协议：见 references/local-drafts.md

## 说明

- **UI 语言适配**：本文档中所有提示、结果消息和错误消息均以英语作为规范示例书写。运行时请将其调整为匹配当前会话中用户的语言（例如用户用中文书写，则用中文显示消息）。条目内容语言（`lang` 字段）是独立的——始终从内容本身检测。
- 条目默认立即发布（`published: true`）——使用 `/til unpublish <id>` 恢复为草稿
- API 会从标题自动生成 URL slug
- 若标签在站点上不存在，会自动创建
- 内容在服务端渲染为 HTML（GFM Markdown，带语法高亮、KaTeX 数学和 Mermaid 图）
- 管理子命令（`list`、`publish`、`edit`、`search`、`delete`、`tags`、`categories`、`sync`、`batch`）需要令牌——无本地回退。例外：`status` 和 `auth`（包括 `auth switch`、`auth list`、`auth remove`、`auth rename`）无需令牌即可工作。
- 权限范围错误对应特定范围：`list`/`search`/`tags`/`categories` 需要 `read:entries`，`publish`/`unpublish`/`edit`/`sync`/`batch` 需要 `write:entries`，`delete` 需要 `delete:entries`。`status` 在可用时使用 `read:entries`，但无令牌也能工作。
