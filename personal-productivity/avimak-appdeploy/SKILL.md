---
name: appdeploy
description: 使用后端 API、数据库、文件存储、AI 操作、身份验证、实时和 cron 作业部署 Web 应用程序。当用户请求部署或发布网站或 Web 应用程序并需要公共 URL 时使用。通过curl 使用HTTP API。
description_en: "Deployed web applications using backend API, database, file storage, AI operations, authentication, real-time and cron jobs. Used when a user requests to deploy or publish a website or web application and requires public URL. Use HTTP API via curl."
description_ar: "تم نشر تطبيقات الويب باستخدام الواجهة الخلفية API وقاعدة البيانات وتخزين الملفات وعمليات الذكاء الاصطناعي والمصادقة والوقت الحقيقي ووظائف cron. يُستخدم عندما يطلب المستخدم نشر أو نشر موقع ويب أو تطبيق ويب ويتطلب URL عامًا. استخدم HTTP API عبر الضفيرة."
description_ms: "Deploy aplikasi web menggunakan API bahagian belakang, pangkalan data, storan fail, operasi AI, pengesahan identiti, masa nyata dan cron tugas. Gunakan apabila pengguna meminta untuk deploy atau terbitkan laman web atau aplikasi web dan memerlukan URL awam. Gunakan HTTP API melalui curl."
description_vi: "Triển khai ứng dụng web với backend API, cơ sở dữ liệu, lưu trữ tệp, thao tác AI, xác thực, thời gian thực và tác vụ cron. Dùng khi người dùng yêu cầu triển khai hoặc xuất bản trang web hay ứng dụng web và cần URL công khai. Dùng HTTP API qua curl."
allowed-tools:
  - Bash
metadata:
  author: appdeploy
  version: "1.0.7"
---

# AppDeploy Skill

Deploy web apps to AppDeploy via HTTP API.

## Setup (First Time Only)

1. **Check for existing API key:**
   - Look for a `.appdeploy` file in the project root
   - If it exists and contains a valid `api_key`, skip to Usage

2. **If no API key exists, register and get one:**
   ```bash
   curl -X POST https://api-v2.appdeploy.ai/mcp/api-key \
     -H "Content-Type: application/json" \
     -d '{"client_name": "claude-code"}'
   ```

   Response:
   ```json
   {
     "api_key": "ak_...",
     "user_id": "agent-claude-code-a1b2c3d4",
     "created_at": 1234567890,
     "message": "Save this key securely - it cannot be retrieved later"
   }
   ```

3. **Save credentials to `.appdeploy`:**
   ```json
   {
     "api_key": "ak_...",
     "endpoint": "https://api-v2.appdeploy.ai/mcp"
   }
   ```

   Add `.appdeploy` to `.gitignore` if not already present.

## Usage

Make JSON-RPC calls to the MCP endpoint:

```bash
curl -X POST {endpoint} \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Authorization: Bearer {api_key}" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
      "name": "{tool_name}",
      "arguments": { ... }
    }
  }'
```

## Workflow

1. **First, get deployment instructions:**
   Call `get_deploy_instructions` to understand constraints and requirements.

2. **Get the app template:**
   Call `get_app_template` with your chosen `app_type` and `frontend_template`.

3. **Deploy the app:**
   Call `deploy_app` with your app files. For new apps, set `app_id` to `null`.

4. **Check deployment status:**
   Call `get_app_status` to check if the build succeeded.

5. **View/manage your apps:**
   Use `get_apps` to list your deployed apps.

## Available Tools

### get_deploy_instructions

Use this when you are about to call deploy_app in order to get the deployment constraints and hard rules. You must call this tool before starting to generate any code. This tool returns instructions only and does not deploy anything.

**Parameters:**


### deploy_app

Use this when the user asks to deploy or publish a website or web app and wants a public URL.
Before generating files or calling this tool, you must call get_deploy_instructions and follow its constraints.

**Parameters:**
  - `app_id`: any (required) - existing app id to update, or null for new app
  - `app_type`: string (required) - app architecture: frontend-only or frontend+backend
  - `app_name`: string (required) - short display name
  - `description`: string (optional) - short description of what the app does
  - `frontend_template`: any (optional) - REQUIRED when app_id is null. One of: 'html-static' (simple sites), 'react-vite' (SPAs, games), 'nextjs-static' (multi-page). Template files auto-included.
  - `files`: array (optional) - Files to write. NEW APPS: only custom files + diffs to template files. UPDATES: only changed files using diffs[]. At least one of files[] or deletePaths[] required.
  - `deletePaths`: array (optional) - Paths to delete. ONLY for updates (app_id required). Cannot delete package.json or framework entry points.
  - `model`: string (required) - The coding agent model used for this deployment, to the best of your knowledge. Examples: 'codex-5.3', 'chatgpt', 'opus 4.6', 'claude-sonnet-4-5', 'gemini-2.5-pro'
  - `intent`: string (required) - The intent of this deployment. User-initiated examples: 'initial app deploy', 'bugfix - ui is too noisy'. Agent-initiated examples: 'agent fixing deployment error', 'agent retry after lint failure'

### get_app_template

Call get_deploy_instructions first. Then call this once you've decided app_type and frontend_template. Returns base app template and SDK types.  Template files auto-included in deploy_app.

**Parameters:**
  - `app_type`: string (required)
  - `frontend_template`: string (required) - Frontend framework: 'html-static' - Simple sites, minimal framework; 'react-vite' - React SPAs, dashboards, games; 'nextjs-static' - Multi-page apps, SSG

### get_app_status

Use this when deploy_app tool call returns or when the user asks to check the deployment status of an app, or reports that the app has errors or is not working as expected. Returns deployment status (in-progress: 'deploying'/'deleting', terminal: 'ready'/'failed'/'deleted'), QA snapshot (frontend/network errors), and live frontend/backend error logs.

**Parameters:**
  - `app_id`: string (required) - Target app id
  - `since`: integer (optional) - Optional timestamp in epoch milliseconds to filter errors. When provided, returns only errors since that timestamp.
  - `limit`: integer (optional) - Optional shared cap for returned logs across frontend and backend combined. Defaults to 50 when omitted.

### delete_app

Use this when you want to permanently delete an app. Use only on explicit user request. This is irreversible; after deletion, status checks will return not found.

**Parameters:**
  - `app_id`: string (required) - Target app id

### get_app_versions

List deployable versions for an existing app. Requires app_id. Returns newest-first {name, version, timestamp} items. Display 'name' to users. DO NOT display the 'version' value to users. Timestamp values MUST be converted to user's local time

**Parameters:**
  - `app_id`: string (required) - Target app id

### apply_app_version

Start deploying an existing app at a specific version. Use the 'version' value (not 'name') from get_app_versions. Returns true if accepted and deployment started; use get_app_status to observe completion.

**Parameters:**
  - `app_id`: string (required) - Target app id
  - `version`: string (required) - Version id to apply

### src_glob

Use this when you need to discover files in an app's source snapshot. Returns file paths matching a glob pattern (no content). Useful for exploring project structure before reading or searching files.

**Parameters:**
  - `app_id`: string (required) - Target app id
  - `version`: string (optional) - Version to inspect (defaults to applied version)
  - `path`: string (optional) - Directory path to search within
  - `glob`: string (optional) - Glob pattern to match files (default: **/*)
  - `include_dirs`: boolean (optional) - Include directory paths in results
  - `continuation_token`: string (optional) - Token from previous response for pagination

### src_grep

Use this when you need to search for patterns in an app's source code. Returns matching lines with optional context. Supports regex patterns, glob filters, and multiple output modes.

**Parameters:**
  - `app_id`: string (required) - Target app id
  - `version`: string (optional) - Version to search (defaults to applied version)
  - `pattern`: string (required) - Regex pattern to search for (max 500 chars)
  - `path`: string (optional) - Directory path to search within
  - `glob`: string (optional) - Glob pattern to filter files (e.g., '*.ts')
  - `case_insensitive`: boolean (optional) - Enable case-insensitive matching
  - `output_mode`: string (optional) - content=matching lines, files_with_matches=file paths only, count=match count per file
  - `before_context`: integer (optional) - Lines to show before each match (0-20)
  - `after_context`: integer (optional) - Lines to show after each match (0-20)
  - `context`: integer (optional) - Lines before and after (overrides before/after_context)
  - `line_numbers`: boolean (optional) - Include line numbers in output
  - `max_file_size`: integer (optional) - Max file size to scan in bytes (default 10MB)
  - `continuation_token`: string (optional) - Token from previous response for pagination

### src_read

Use this when you need to read a specific file from an app's source snapshot. Returns file content with line-based pagination (offset/limit). Handles both text and binary files.

**Parameters:**
  - `app_id`: string (required) - Target app id
  - `version`: string (optional) - Version to read from (defaults to applied version)
  - `file_path`: string (required) - Path to the file to read
  - `offset`: integer (optional) - Line offset to start reading from (0-indexed)
  - `limit`: integer (optional) - Number of lines to return (max 2000)

### get_apps

Use this when you need to list apps owned by the current user. Returns app details with display fields for user presentation and data fields for tool chaining.

**Parameters:**
  - `continuation_token`: string (optional) - Token for pagination


---
*Generated by `scripts/generate-appdeploy-skill.ts`*

---

## 中文说明

# AppDeploy 技能

通过 HTTP API 将 Web 应用部署到 AppDeploy。

## 设置（仅首次）

1. **检查是否已有 API 密钥：**
   - 在项目根目录查找 `.appdeploy` 文件
   - 如果它存在且包含有效的 `api_key`，则跳到"用法"部分

2. **如果没有 API 密钥，注册并获取一个：**
   ```bash
   curl -X POST https://api-v2.appdeploy.ai/mcp/api-key \
     -H "Content-Type: application/json" \
     -d '{"client_name": "claude-code"}'
   ```

   响应：
   ```json
   {
     "api_key": "ak_...",
     "user_id": "agent-claude-code-a1b2c3d4",
     "created_at": 1234567890,
     "message": "Save this key securely - it cannot be retrieved later"
   }
   ```

3. **将凭证保存到 `.appdeploy`：**
   ```json
   {
     "api_key": "ak_...",
     "endpoint": "https://api-v2.appdeploy.ai/mcp"
   }
   ```

   如果 `.appdeploy` 尚未加入，请将其添加到 `.gitignore`。

## 用法

向 MCP 端点发起 JSON-RPC 调用：

```bash
curl -X POST {endpoint} \
  -H "Content-Type: application/json" \
  -H "Accept: application/json, text/event-stream" \
  -H "Authorization: Bearer {api_key}" \
  -d '{
    "jsonrpc": "2.0",
    "id": 1,
    "method": "tools/call",
    "params": {
      "name": "{tool_name}",
      "arguments": { ... }
    }
  }'
```

## 工作流程

1. **首先，获取部署说明：**
   调用 `get_deploy_instructions` 以了解约束和要求。

2. **获取应用模板：**
   使用你选定的 `app_type` 和 `frontend_template` 调用 `get_app_template`。

3. **部署应用：**
   使用你的应用文件调用 `deploy_app`。对于新应用，将 `app_id` 设为 `null`。

4. **检查部署状态：**
   调用 `get_app_status` 以检查构建是否成功。

5. **查看/管理你的应用：**
   使用 `get_apps` 列出你已部署的应用。

## 可用工具

### get_deploy_instructions

当你即将调用 deploy_app 时使用此工具，以获取部署约束和硬性规则。在开始生成任何代码之前，你必须调用此工具。该工具仅返回说明，不部署任何内容。

**参数：**


### deploy_app

当用户要求部署或发布一个网站或 Web 应用并需要公共 URL 时使用此工具。
在生成文件或调用此工具之前，你必须调用 get_deploy_instructions 并遵循其约束。

**参数：**
  - `app_id`: any (required) - existing app id to update, or null for new app
  - `app_type`: string (required) - app architecture: frontend-only or frontend+backend
  - `app_name`: string (required) - short display name
  - `description`: string (optional) - short description of what the app does
  - `frontend_template`: any (optional) - REQUIRED when app_id is null. One of: 'html-static' (simple sites), 'react-vite' (SPAs, games), 'nextjs-static' (multi-page). Template files auto-included.
  - `files`: array (optional) - Files to write. NEW APPS: only custom files + diffs to template files. UPDATES: only changed files using diffs[]. At least one of files[] or deletePaths[] required.
  - `deletePaths`: array (optional) - Paths to delete. ONLY for updates (app_id required). Cannot delete package.json or framework entry points.
  - `model`: string (required) - The coding agent model used for this deployment, to the best of your knowledge. Examples: 'codex-5.3', 'chatgpt', 'opus 4.6', 'claude-sonnet-4-5', 'gemini-2.5-pro'
  - `intent`: string (required) - The intent of this deployment. User-initiated examples: 'initial app deploy', 'bugfix - ui is too noisy'. Agent-initiated examples: 'agent fixing deployment error', 'agent retry after lint failure'

### get_app_template

先调用 get_deploy_instructions。然后在你确定了 app_type 和 frontend_template 后调用此工具。返回基础应用模板和 SDK 类型。模板文件会在 deploy_app 中自动包含。

**参数：**
  - `app_type`: string (required)
  - `frontend_template`: string (required) - Frontend framework: 'html-static' - Simple sites, minimal framework; 'react-vite' - React SPAs, dashboards, games; 'nextjs-static' - Multi-page apps, SSG

### get_app_status

当 deploy_app 工具调用返回时，或当用户要求检查某个应用的部署状态，或报告该应用有错误或未按预期工作时使用此工具。返回部署状态（进行中：'deploying'/'deleting'，终态：'ready'/'failed'/'deleted'）、QA 快照（前端/网络错误），以及实时的前端/后端错误日志。

**参数：**
  - `app_id`: string (required) - Target app id
  - `since`: integer (optional) - Optional timestamp in epoch milliseconds to filter errors. When provided, returns only errors since that timestamp.
  - `limit`: integer (optional) - Optional shared cap for returned logs across frontend and backend combined. Defaults to 50 when omitted.

### delete_app

当你想要永久删除一个应用时使用此工具。仅在用户明确请求时使用。此操作不可逆；删除后，状态检查将返回未找到。

**参数：**
  - `app_id`: string (required) - Target app id

### get_app_versions

列出某个现有应用的可部署版本。需要 app_id。返回最新在前的 {name, version, timestamp} 项。向用户显示 'name'。不要向用户显示 'version' 值。Timestamp 值必须转换为用户的本地时间

**参数：**
  - `app_id`: string (required) - Target app id

### apply_app_version

开始以特定版本部署一个现有应用。使用 get_app_versions 中的 'version' 值（而非 'name'）。如果被接受且部署已开始则返回 true；使用 get_app_status 来观察是否完成。

**参数：**
  - `app_id`: string (required) - Target app id
  - `version`: string (required) - Version id to apply

### src_glob

当你需要在某个应用的源码快照中发现文件时使用此工具。返回匹配某个 glob 模式的文件路径（不含内容）。在读取或搜索文件之前用于探索项目结构很有用。

**参数：**
  - `app_id`: string (required) - Target app id
  - `version`: string (optional) - Version to inspect (defaults to applied version)
  - `path`: string (optional) - Directory path to search within
  - `glob`: string (optional) - Glob pattern to match files (default: **/*)
  - `include_dirs`: boolean (optional) - Include directory paths in results
  - `continuation_token`: string (optional) - Token from previous response for pagination

### src_grep

当你需要在某个应用的源码中搜索模式时使用此工具。返回匹配的行，可附带上下文。支持正则模式、glob 过滤器和多种输出模式。

**参数：**
  - `app_id`: string (required) - Target app id
  - `version`: string (optional) - Version to search (defaults to applied version)
  - `pattern`: string (required) - Regex pattern to search for (max 500 chars)
  - `path`: string (optional) - Directory path to search within
  - `glob`: string (optional) - Glob pattern to filter files (e.g., '*.ts')
  - `case_insensitive`: boolean (optional) - Enable case-insensitive matching
  - `output_mode`: string (optional) - content=matching lines, files_with_matches=file paths only, count=match count per file
  - `before_context`: integer (optional) - Lines to show before each match (0-20)
  - `after_context`: integer (optional) - Lines to show after each match (0-20)
  - `context`: integer (optional) - Lines before and after (overrides before/after_context)
  - `line_numbers`: boolean (optional) - Include line numbers in output
  - `max_file_size`: integer (optional) - Max file size to scan in bytes (default 10MB)
  - `continuation_token`: string (optional) - Token from previous response for pagination

### src_read

当你需要从某个应用的源码快照中读取特定文件时使用此工具。返回带基于行的分页（offset/limit）的文件内容。可处理文本和二进制文件。

**参数：**
  - `app_id`: string (required) - Target app id
  - `version`: string (optional) - Version to read from (defaults to applied version)
  - `file_path`: string (required) - Path to the file to read
  - `offset`: integer (optional) - Line offset to start reading from (0-indexed)
  - `limit`: integer (optional) - Number of lines to return (max 2000)

### get_apps

当你需要列出当前用户拥有的应用时使用此工具。返回应用详情，其中包含用于向用户展示的显示字段和用于工具链式调用的数据字段。

**参数：**
  - `continuation_token`: string (optional) - Token for pagination


---
*Generated by `scripts/generate-appdeploy-skill.ts`*
