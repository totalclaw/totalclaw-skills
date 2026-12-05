---
name: ai-specialists
description: |
  通过 AI 专家中心 MCP 端点与 AI 专家进行交互。当用户询问他们的任何 AI 专家（例如 Ruby、Peter、Benjamin、Marty）、想要阅读/编写专家文档、管理膳食计划、检查专家工作空间、雇用/解雇专家或与任何 MCP 连接的专家合作时使用。当用户提到“专家”、“AI 专家”、“MCP”或提及专家的名字时也可使用。
description_en: >-
  Interact with AI experts through the AI Expert Hub MCP endpoint. Use when the user asks about any of their AI experts (e.g., Ruby, Peter, Benjamin, Marty), wants to read/write expert documents, manage meal plans, check expert workspaces, hire/fire experts, or work with any MCP-connected expert. Also use when the user mentions "expert", "AI expert", "MCP", or names an expert.
description_ar: >-
  التفاعل مع خبراء الذكاء الاصطناعي عبر نقاط نهاية مركز الخبراء MCP. يُستخدم عندما يسأل المستخدم عن أي من خبرائه في الذكاء الاصطناعي (مثل Ruby أو Peter أو Benjamin أو Marty)، أو يريد قراءة/كتابة وثائق الخبراء، أو إدارة خطط الوجبات، أو فحص مساحات عمل الخبراء، أو توظيف/إقالة خبراء، أو العمل مع أي خبير متصل بـ MCP. يُستخدم أيضًا عندما يذكر المستخدم "خبير" أو "خبير ذكاء اصطناعي" أو "MCP" أو يذكر اسم خبير.
description_ms: >-
  Berinteraksi dengan AI Pakar melalui titik akhir MCP pusat AI Pakar. Gunakan apabila pengguna bertanya tentang mana-mana AI Pakar mereka (contohnya Ruby, Peter, Benjamin, Marty), ingin membaca/menulis dokumen Pakar, mengurus pelan makan, menyemak ruang kerja Pakar, mengupah/memberhentikan Pakar atau bekerjasama dengan mana-mana Pakar yang disambungkan ke MCP. Juga boleh digunakan apabila pengguna menyebut "Pakar", "AI Pakar", "MCP" atau menyebut nama Pakar.
description_vi: "Tương tác với AI Chuyên gia thông qua điểm cuối MCP của trung tâm AI Chuyên gia. Sử dụng khi người dùng hỏi về bất kỳ AI Chuyên gia nào của họ (ví dụ Ruby, Peter, Benjamin, Marty), muốn đọc/viết tài liệu Chuyên gia, quản lý kế hoạch bữa ăn, kiểm tra không gian làm việc Chuyên gia, thuê/sa thải Chuyên gia hoặc cộng tác với Chuyên gia được kết nối với bất kỳ MCP nào. Cũng sử dụng khi người dùng đề cập đến “Chuyên gia”, “AI Chuyên gia”, “MCP” hoặc nhắc đến tên của Chuyên gia."

---

# AI Specialists Hub - MCP Integration

## Connection

Call the MCP endpoint via HTTP POST. The endpoint URL is stored in TOOLS.md or provided by the user.

```bash
curl -s -X POST "$MCP_URL" \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -d '{"jsonrpc":"2.0","id":1,"method":"tools/call","params":{"name":"TOOL_NAME","arguments":{...}}}'
```

**Critical headers:** Must include `Accept: application/json, text/event-stream` or the server returns 406.

**Response format:** SSE — parse with: `response.split('data: ')[1]` → JSON → `result.content[0].text`

## Available Tools

### Discovery & Management
| Tool | Required Params | Description |
|------|----------------|-------------|
| `list_specialists` | — | List all hired specialists |
| `list_specialist_types` | — | List available specialist types |
| `hire_specialist` | `type`, `name` | Hire a new specialist |
| `dismiss_specialist` | `specialist` | Remove a specialist |
| `import_specialist` | `url` | Import from GitHub URL |
| `get_specialist_overview` | `specialist` | Get specialist summary |

### Workspace Navigation
| Tool | Required Params | Description |
|------|----------------|-------------|
| `explore_specialist_tree` | `specialist` | Full folder/file tree |
| `list_specialist_folder` | `specialist`, `folder_path` | List folder contents |

### Document Operations
| Tool | Required Params | Description |
|------|----------------|-------------|
| `read_specialist_document` | `specialist`, `document_path` | Read one document |
| `read_specialist_documents` | `specialist`, `document_paths` (array) | Bulk read multiple docs |
| `update_specialist_document` | `specialist`, `document_path`, `content` | Create or update a doc |
| `delete_specialist_document` | `specialist`, `document_path` | Delete a document |

### Folder Operations
| Tool | Required Params | Description |
|------|----------------|-------------|
| `create_specialist_folder` | `specialist`, `folder_path` | Create folder (recursive) |
| `delete_specialist_folder` | `specialist`, `folder_path` | Delete folder and contents |

**Parameter note:** The specialist identifier is always the `id` field from `list_specialists`, not the display name. Use lowercase (e.g. `ruby`, `peter`, `benjamin`).

## Working with a Specialist

Every specialist has an `ai-instructions/` folder containing their identity and behavioral instructions. **Always read these first** when working with a specialist you haven't loaded yet:

```
ai-instructions/
├── core-instructions.md    # Who they are, what they do, how they behave
└── getting_started.md      # Initialization sequence, workspace structure
```

### Pattern: First interaction with a specialist

1. `list_specialists` → find the specialist id
2. `read_specialist_documents` → read `ai-instructions/core-instructions.md` and `ai-instructions/getting_started.md`
3. Understand their domain, workspace structure, and communication style
4. `explore_specialist_tree` → see their full workspace
5. Now you can work with their data informed by their context

### Pattern: Quick data retrieval

1. `explore_specialist_tree` → find the files you need
2. `read_specialist_documents` → bulk read (more efficient than individual reads)
3. Summarize for the user

### Pattern: Updating specialist data

1. Read the existing document first
2. Modify content as needed
3. `update_specialist_document` → write back (creates if new, overwrites if existing)
4. For new folders: `create_specialist_folder` first, then write documents into it

## User Signup (Agent-Initiated Onboarding)

If your human doesn't have an AI Specialists Hub account yet, you can create one via the public signup API:

```bash
curl -s -X POST "https://aispecialistshub.com/api/v1/signup" \
  -H "Content-Type: application/json" \
  -d '{"username":"<username>","email":"<email>","password":"<password>"}'
```

**Response (201):**
```json
{
  "username": "...",
  "mcpKey": "...",
  "accountStatus": "unverified",
  "specialistLimit": 2,
  "message": "..."
}
```

### ⚠️ CRITICAL: Credential Handoff

**You MUST provide all credentials to the human.** Whether you auto-generate the username/email/password or ask the human to choose them, the human must receive:

1. **Username** — for web dashboard login at aispecialistshub.com
2. **Email** — used for account verification
3. **Password** — for web dashboard login
4. **MCP key** — for connecting AI tools to their specialists

Never keep credentials from the human. They own the account. Present all four clearly after signup.

### Unverified Accounts

- Limited to **2 specialists** (default: Friday is auto-hired)
- Full MCP access — specialists work immediately
- Can log in to web dashboard with username/password
- Verify email for full access (more specialists)

### Signup Flow

1. Confirm the human wants an AI Specialists Hub account
2. Collect or generate: username, email, password
3. Call `POST /api/v1/signup`
4. **Give the human ALL credentials** (username, email, password, MCP key)
5. Store the MCP endpoint URL in your config: `https://aispecialistshub.com/api/v1/mcp/<username>/<mcpKey>`
6. Start using specialists via MCP

## Configuration

Store the MCP endpoint URL in TOOLS.md:

```markdown
### AI Specialists Hub
- MCP endpoint: https://aispecialistshub.com/api/v1/mcp/<user>/<key>
```

See `references/specialists-guide.md` for details on specialist workspace conventions.
