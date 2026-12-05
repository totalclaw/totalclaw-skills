---
name: box-automation
description: 通过 Rube MCP (Composio) 自动化 Box 云存储操作，包括文件上传/下载、搜索、文件夹管理、共享、协作和元数据查询。始终首先在工具中搜索当前模式。
description_en: "Automate Box cloud storage operations including file upload/download, search, folder management, sharing, collaboration, and metadata queries via Rube MCP (Composio). Always first search the tool for the current pattern."
description_ar: "أتمتة عمليات التخزين السحابي في Box بما في ذلك تحميل/تنزيل الملفات والبحث وإدارة المجلدات والمشاركة والتعاون واستعلامات البيانات التعريفية عبر Rube MCP (Composio). قم دائمًا بالبحث أولاً في الأداة عن النمط الحالي."
description_ms: "Automasikan operasi storan awan Box melalui Rube MCP (Composio), termasuk muat naik/muat turun fail, carian, pengurusan folder, perkongsian, kerjasama dan pertanyaan metadata. Sentiasa cari mod semasa dalam alat terlebih dahulu."
description_vi: "Tự động hóa các thao tác lưu trữ đám mây Box qua Rube MCP (Composio), bao gồm tải lên/tải xuống tệp, tìm kiếm, quản lý thư mục, chia sẻ, cộng tác và truy vấn siêu dữ liệu. Luôn tìm kiếm chế độ hiện tại trong công cụ trước tiên."
requires:
  mcp: [rube]
---

# Box Automation via Rube MCP

Automate Box operations including file upload/download, content search, folder management, collaboration, metadata queries, and sign requests through Composio's Box toolkit.

## Prerequisites

- Rube MCP must be connected (RUBE_SEARCH_TOOLS available)
- Active Box connection via `RUBE_MANAGE_CONNECTIONS` with toolkit `box`
- Always call `RUBE_SEARCH_TOOLS` first to get current tool schemas

## Setup

**Get Rube MCP**: Add `https://rube.app/mcp` as an MCP server in your client configuration. No API keys needed — just add the endpoint and it works.


1. Verify Rube MCP is available by confirming `RUBE_SEARCH_TOOLS` responds
2. Call `RUBE_MANAGE_CONNECTIONS` with toolkit `box`
3. If connection is not ACTIVE, follow the returned auth link to complete Box OAuth
4. Confirm connection status shows ACTIVE before running any workflows

## Core Workflows

### 1. Upload and Download Files

**When to use**: User wants to upload files to Box or download files from it

**Tool sequence**:
1. `BOX_SEARCH_FOR_CONTENT` - Find the target folder if path is unknown [Prerequisite]
2. `BOX_GET_FOLDER_INFORMATION` - Verify folder exists and get folder_id [Prerequisite]
3. `BOX_LIST_ITEMS_IN_FOLDER` - Browse folder contents and discover file IDs [Optional]
4. `BOX_UPLOAD_FILE` - Upload a file to a specific folder [Required for upload]
5. `BOX_DOWNLOAD_FILE` - Download a file by file_id [Required for download]
6. `BOX_CREATE_ZIP_DOWNLOAD` - Bundle multiple files/folders into a zip [Optional]

**Key parameters**:
- `parent_id`: Folder ID for upload destination (use `"0"` for root folder)
- `file`: FileUploadable object with `s3key`, `mimetype`, and `name` for uploads
- `file_id`: Unique file identifier for downloads
- `version`: Optional file version ID for downloading specific versions
- `fields`: Comma-separated list of attributes to return

**Pitfalls**:
- Uploading to a folder with existing filenames can trigger conflict behavior; decide overwrite vs rename semantics
- Files over 50MB should use chunk upload APIs (not available via standard tools)
- The `attributes` part of upload must come before the `file` part or you get HTTP 400 with `metadata_after_file_contents`
- File IDs and folder IDs are numeric strings extractable from Box web app URLs (e.g., `https://*.app.box.com/files/123` gives file_id `"123"`)

### 2. Search and Browse Content

**When to use**: User wants to find files, folders, or web links by name, content, or metadata

**Tool sequence**:
1. `BOX_SEARCH_FOR_CONTENT` - Full-text search across files, folders, and web links [Required]
2. `BOX_LIST_ITEMS_IN_FOLDER` - Browse contents of a specific folder [Optional]
3. `BOX_GET_FILE_INFORMATION` - Get detailed metadata for a specific file [Optional]
4. `BOX_GET_FOLDER_INFORMATION` - Get detailed metadata for a specific folder [Optional]
5. `BOX_QUERY_FILES_FOLDERS_BY_METADATA` - Search by metadata template values [Optional]
6. `BOX_LIST_RECENTLY_ACCESSED_ITEMS` - List recently accessed items [Optional]

**Key parameters**:
- `query`: Search string supporting operators (`""` exact match, `AND`, `OR`, `NOT` - uppercase only)
- `type`: Filter by `"file"`, `"folder"`, or `"web_link"`
- `ancestor_folder_ids`: Limit search to specific folders (comma-separated IDs)
- `file_extensions`: Filter by file type (comma-separated, no dots)
- `content_types`: Search in `"name"`, `"description"`, `"file_content"`, `"comments"`, `"tags"`
- `created_at_range` / `updated_at_range`: Date filters as comma-separated RFC3339 timestamps
- `limit`: Results per page (default 30)
- `offset`: Pagination offset (max 10000)
- `folder_id`: For `LIST_ITEMS_IN_FOLDER` (use `"0"` for root)

**Pitfalls**:
- Queries with offset > 10000 are rejected with HTTP 400
- `BOX_SEARCH_FOR_CONTENT` requires either `query` or `mdfilters` parameter
- Misconfigured filters can silently omit expected items; validate with small test queries first
- Boolean operators (`AND`, `OR`, `NOT`) must be uppercase
- `BOX_LIST_ITEMS_IN_FOLDER` requires pagination via `marker` or `offset`/`usemarker`; partial listings are common
- Standard folders sort items by type first (folders before files before web links)

### 3. Manage Folders

**When to use**: User wants to create, update, move, copy, or delete folders

**Tool sequence**:
1. `BOX_GET_FOLDER_INFORMATION` - Verify folder exists and check permissions [Prerequisite]
2. `BOX_CREATE_FOLDER` - Create a new folder [Required for create]
3. `BOX_UPDATE_FOLDER` - Rename, move, or update folder settings [Required for update]
4. `BOX_COPY_FOLDER` - Copy a folder to a new location [Optional]
5. `BOX_DELETE_FOLDER` - Move folder to trash [Required for delete]
6. `BOX_PERMANENTLY_REMOVE_FOLDER` - Permanently delete a trashed folder [Optional]

**Key parameters**:
- `name`: Folder name (no `/`, `\`, trailing spaces, or `.`/`..`)
- `parent__id`: Parent folder ID (use `"0"` for root)
- `folder_id`: Target folder ID for operations
- `parent.id`: Destination folder ID for moves via `BOX_UPDATE_FOLDER`
- `recursive`: Set `true` to delete non-empty folders
- `shared_link`: Object with `access`, `password`, `permissions` for creating shared links on folders
- `description`, `tags`: Optional metadata fields

**Pitfalls**:
- `BOX_DELETE_FOLDER` moves to trash by default; use `BOX_PERMANENTLY_REMOVE_FOLDER` for permanent deletion
- Non-empty folders require `recursive: true` for deletion
- Root folder (ID `"0"`) cannot be copied or deleted
- Folder names cannot contain `/`, `\`, non-printable ASCII, or trailing spaces
- Moving folders requires setting `parent.id` via `BOX_UPDATE_FOLDER`

### 4. Share Files and Manage Collaborations

**When to use**: User wants to share files, manage access, or handle collaborations

**Tool sequence**:
1. `BOX_GET_FILE_INFORMATION` - Get file details and current sharing status [Prerequisite]
2. `BOX_LIST_FILE_COLLABORATIONS` - List who has access to a file [Required]
3. `BOX_UPDATE_COLLABORATION` - Change access level or accept/reject invitations [Required]
4. `BOX_GET_COLLABORATION` - Get details of a specific collaboration [Optional]
5. `BOX_UPDATE_FILE` - Create shared links, lock files, or update permissions [Optional]
6. `BOX_UPDATE_FOLDER` - Create shared links on folders [Optional]

**Key parameters**:
- `collaboration_id`: Unique collaboration identifier
- `role`: Access level (`"editor"`, `"viewer"`, `"co-owner"`, `"owner"`, `"previewer"`, `"uploader"`, `"viewer uploader"`, `"previewer uploader"`)
- `status`: `"accepted"`, `"pending"`, or `"rejected"` for collaboration invites
- `file_id`: File to share or manage
- `lock__access`: Set to `"lock"` to lock a file
- `permissions__can__download`: `"company"` or `"open"` for download permissions

**Pitfalls**:
- Only certain roles can invite collaborators; insufficient permissions cause authorization errors
- `can_view_path` increases load time for the invitee's "All Files" page; limit to 1000 per user
- Collaboration expiration requires enterprise admin settings to be enabled
- Nested parameter names use double underscores (e.g., `lock__access`, `parent__id`)

### 5. Box Sign Requests

**When to use**: User wants to manage document signature requests

**Tool sequence**:
1. `BOX_LIST_BOX_SIGN_REQUESTS` - List all signature requests [Required]
2. `BOX_GET_BOX_SIGN_REQUEST_BY_ID` - Get details of a specific sign request [Optional]
3. `BOX_CANCEL_BOX_SIGN_REQUEST` - Cancel a pending sign request [Optional]

**Key parameters**:
- `sign_request_id`: UUID of the sign request
- `shared_requests`: Set `true` to include requests where user is a collaborator (not owner)
- `senders`: Filter by sender emails (requires `shared_requests: true`)
- `limit` / `marker`: Pagination parameters

**Pitfalls**:
- Requires Box Sign to be enabled for the enterprise account
- Deleted sign files or parent folders cause requests to not appear in listings
- Only the creator can cancel a sign request
- Sign request statuses include: `converting`, `created`, `sent`, `viewed`, `signed`, `declined`, `cancelled`, `expired`, `error_converting`, `error_sending`

## Common Patterns

### ID Resolution
Box uses numeric string IDs for all entities:
- **Root folder**: Always ID `"0"`
- **File ID from URL**: `https://*.app.box.com/files/123` gives file_id `"123"`
- **Folder ID from URL**: `https://*.app.box.com/folder/123` gives folder_id `"123"`
- **Search to ID**: Use `BOX_SEARCH_FOR_CONTENT` to find items, then extract IDs from results
- **ETag**: Use `if_match` with file's ETag for safe concurrent delete operations

### Pagination
Box supports two pagination methods:
- **Offset-based**: Use `offset` + `limit` (max offset 10000)
- **Marker-based**: Set `usemarker: true` and follow `marker` from responses (preferred for large datasets)
- Always paginate to completion to avoid partial results

### Nested Parameters
Box tools use double underscore notation for nested objects:
- `parent__id` for parent folder reference
- `lock__access`, `lock__expires__at`, `lock__is__download__prevented` for file locks
- `permissions__can__download` for download permissions

## Known Pitfalls

### ID Formats
- All IDs are numeric strings (e.g., `"123456"`, not integers)
- Root folder is always `"0"`
- File and folder IDs can be extracted from Box web app URLs

### Rate Limits
- Box API has per-endpoint rate limits
- Search and list operations should use pagination responsibly
- Bulk operations should include delays between requests

### Parameter Quirks
- `fields` parameter changes response shape: when specified, only mini representation + requested fields are returned
- Search requires either `query` or `mdfilters`; both are optional individually but one must be present
- `BOX_UPDATE_FILE` with `lock` set to `null` removes the lock (raw API only)
- Metadata query `from` field format: `enterprise_{enterprise_id}.templateKey` or `global.templateKey`

### Permissions
- Deletions fail without sufficient permissions; always handle error responses
- Collaboration roles determine what operations are allowed
- Enterprise settings may restrict certain sharing options

## Quick Reference

| Task | Tool Slug | Key Params |
|------|-----------|------------|
| Search content | `BOX_SEARCH_FOR_CONTENT` | `query`, `type`, `ancestor_folder_ids` |
| List folder items | `BOX_LIST_ITEMS_IN_FOLDER` | `folder_id`, `limit`, `marker` |
| Get file info | `BOX_GET_FILE_INFORMATION` | `file_id`, `fields` |
| Get folder info | `BOX_GET_FOLDER_INFORMATION` | `folder_id`, `fields` |
| Upload file | `BOX_UPLOAD_FILE` | `file`, `parent_id` |
| Download file | `BOX_DOWNLOAD_FILE` | `file_id` |
| Create folder | `BOX_CREATE_FOLDER` | `name`, `parent__id` |
| Update folder | `BOX_UPDATE_FOLDER` | `folder_id`, `name`, `parent` |
| Copy folder | `BOX_COPY_FOLDER` | `folder_id`, `parent__id` |
| Delete folder | `BOX_DELETE_FOLDER` | `folder_id`, `recursive` |
| Permanently delete folder | `BOX_PERMANENTLY_REMOVE_FOLDER` | folder_id |
| Update file | `BOX_UPDATE_FILE` | `file_id`, `name`, `parent__id` |
| Delete file | `BOX_DELETE_FILE` | `file_id`, `if_match` |
| List collaborations | `BOX_LIST_FILE_COLLABORATIONS` | `file_id` |
| Update collaboration | `BOX_UPDATE_COLLABORATION` | `collaboration_id`, `role` |
| Get collaboration | `BOX_GET_COLLABORATION` | `collaboration_id` |
| Query by metadata | `BOX_QUERY_FILES_FOLDERS_BY_METADATA` | `from`, `ancestor_folder_id`, `query` |
| List collections | `BOX_LIST_ALL_COLLECTIONS` | (none) |
| List collection items | `BOX_LIST_COLLECTION_ITEMS` | `collection_id` |
| List sign requests | `BOX_LIST_BOX_SIGN_REQUESTS` | `limit`, `marker` |
| Get sign request | `BOX_GET_BOX_SIGN_REQUEST_BY_ID` | `sign_request_id` |
| Cancel sign request | `BOX_CANCEL_BOX_SIGN_REQUEST` | `sign_request_id` |
| Recent items | `BOX_LIST_RECENTLY_ACCESSED_ITEMS` | (none) |
| Create zip download | `BOX_CREATE_ZIP_DOWNLOAD` | item IDs |

---

## 中文说明

# 通过 Rube MCP 进行 Box 自动化

通过 Composio 的 Box 工具包自动化 Box 操作，包括文件上传/下载、内容搜索、文件夹管理、协作、元数据查询和签名请求。

## 前置条件

- 必须连接 Rube MCP（RUBE_SEARCH_TOOLS 可用）
- 通过 `RUBE_MANAGE_CONNECTIONS` 使用工具包 `box` 建立活动的 Box 连接
- 始终首先调用 `RUBE_SEARCH_TOOLS` 以获取当前的工具模式

## 设置

**获取 Rube MCP**：在你的客户端配置中将 `https://rube.app/mcp` 添加为 MCP 服务器。无需 API 密钥 — 只需添加该端点即可使用。


1. 通过确认 `RUBE_SEARCH_TOOLS` 有响应来验证 Rube MCP 可用
2. 使用工具包 `box` 调用 `RUBE_MANAGE_CONNECTIONS`
3. 如果连接不是 ACTIVE，按返回的授权链接完成 Box OAuth
4. 在运行任何工作流之前确认连接状态显示为 ACTIVE

## 核心工作流

### 1. 上传和下载文件

**何时使用**：用户想要将文件上传到 Box 或从中下载文件

**工具序列**：
1. `BOX_SEARCH_FOR_CONTENT` - 如果路径未知，查找目标文件夹 [前置条件]
2. `BOX_GET_FOLDER_INFORMATION` - 验证文件夹存在并获取 folder_id [前置条件]
3. `BOX_LIST_ITEMS_IN_FOLDER` - 浏览文件夹内容并发现文件 ID [可选]
4. `BOX_UPLOAD_FILE` - 将文件上传到指定文件夹 [上传时必需]
5. `BOX_DOWNLOAD_FILE` - 通过 file_id 下载文件 [下载时必需]
6. `BOX_CREATE_ZIP_DOWNLOAD` - 将多个文件/文件夹打包成 zip [可选]

**关键参数**：
- `parent_id`：上传目标的文件夹 ID（根文件夹使用 `"0"`）
- `file`：用于上传的 FileUploadable 对象，包含 `s3key`、`mimetype` 和 `name`
- `file_id`：用于下载的唯一文件标识符
- `version`：可选的文件版本 ID，用于下载特定版本
- `fields`：要返回的属性的逗号分隔列表

**陷阱**：
- 上传到包含同名文件的文件夹可能触发冲突行为；需决定覆盖还是重命名的语义
- 超过 50MB 的文件应使用分块上传 API（标准工具不提供）
- 上传的 `attributes` 部分必须在 `file` 部分之前，否则会得到 HTTP 400 错误 `metadata_after_file_contents`
- 文件 ID 和文件夹 ID 是可从 Box 网页应用 URL 中提取的数字字符串（例如 `https://*.app.box.com/files/123` 给出 file_id `"123"`）

### 2. 搜索和浏览内容

**何时使用**：用户想要按名称、内容或元数据查找文件、文件夹或网页链接

**工具序列**：
1. `BOX_SEARCH_FOR_CONTENT` - 在文件、文件夹和网页链接中进行全文搜索 [必需]
2. `BOX_LIST_ITEMS_IN_FOLDER` - 浏览指定文件夹的内容 [可选]
3. `BOX_GET_FILE_INFORMATION` - 获取指定文件的详细元数据 [可选]
4. `BOX_GET_FOLDER_INFORMATION` - 获取指定文件夹的详细元数据 [可选]
5. `BOX_QUERY_FILES_FOLDERS_BY_METADATA` - 按元数据模板值搜索 [可选]
6. `BOX_LIST_RECENTLY_ACCESSED_ITEMS` - 列出最近访问的项目 [可选]

**关键参数**：
- `query`：支持运算符的搜索字符串（`""` 精确匹配，`AND`、`OR`、`NOT` - 仅大写）
- `type`：按 `"file"`、`"folder"` 或 `"web_link"` 过滤
- `ancestor_folder_ids`：将搜索限制在特定文件夹（逗号分隔的 ID）
- `file_extensions`：按文件类型过滤（逗号分隔，不带点）
- `content_types`：在 `"name"`、`"description"`、`"file_content"`、`"comments"`、`"tags"` 中搜索
- `created_at_range` / `updated_at_range`：日期过滤器，逗号分隔的 RFC3339 时间戳
- `limit`：每页结果数（默认 30）
- `offset`：分页偏移量（最大 10000）
- `folder_id`：用于 `LIST_ITEMS_IN_FOLDER`（根目录使用 `"0"`）

**陷阱**：
- offset > 10000 的查询会被 HTTP 400 拒绝
- `BOX_SEARCH_FOR_CONTENT` 需要 `query` 或 `mdfilters` 参数之一
- 配置错误的过滤器可能会无声地遗漏预期项目；先用小型测试查询进行验证
- 布尔运算符（`AND`、`OR`、`NOT`）必须大写
- `BOX_LIST_ITEMS_IN_FOLDER` 需要通过 `marker` 或 `offset`/`usemarker` 分页；部分列表很常见
- 标准文件夹首先按类型排序项目（文件夹在文件之前，文件在网页链接之前）

### 3. 管理文件夹

**何时使用**：用户想要创建、更新、移动、复制或删除文件夹

**工具序列**：
1. `BOX_GET_FOLDER_INFORMATION` - 验证文件夹存在并检查权限 [前置条件]
2. `BOX_CREATE_FOLDER` - 创建新文件夹 [创建时必需]
3. `BOX_UPDATE_FOLDER` - 重命名、移动或更新文件夹设置 [更新时必需]
4. `BOX_COPY_FOLDER` - 将文件夹复制到新位置 [可选]
5. `BOX_DELETE_FOLDER` - 将文件夹移至回收站 [删除时必需]
6. `BOX_PERMANENTLY_REMOVE_FOLDER` - 永久删除回收站中的文件夹 [可选]

**关键参数**：
- `name`：文件夹名称（不含 `/`、`\`、尾随空格或 `.`/`..`）
- `parent__id`：父文件夹 ID（根目录使用 `"0"`）
- `folder_id`：操作的目标文件夹 ID
- `parent.id`：通过 `BOX_UPDATE_FOLDER` 移动时的目标文件夹 ID
- `recursive`：设置为 `true` 以删除非空文件夹
- `shared_link`：包含 `access`、`password`、`permissions` 的对象，用于在文件夹上创建共享链接
- `description`、`tags`：可选元数据字段

**陷阱**：
- `BOX_DELETE_FOLDER` 默认移至回收站；使用 `BOX_PERMANENTLY_REMOVE_FOLDER` 进行永久删除
- 非空文件夹删除需要 `recursive: true`
- 根文件夹（ID `"0"`）无法复制或删除
- 文件夹名称不能包含 `/`、`\`、不可打印的 ASCII 或尾随空格
- 移动文件夹需要通过 `BOX_UPDATE_FOLDER` 设置 `parent.id`

### 4. 共享文件和管理协作

**何时使用**：用户想要共享文件、管理访问权限或处理协作

**工具序列**：
1. `BOX_GET_FILE_INFORMATION` - 获取文件详情和当前共享状态 [前置条件]
2. `BOX_LIST_FILE_COLLABORATIONS` - 列出谁有权访问文件 [必需]
3. `BOX_UPDATE_COLLABORATION` - 更改访问级别或接受/拒绝邀请 [必需]
4. `BOX_GET_COLLABORATION` - 获取特定协作的详情 [可选]
5. `BOX_UPDATE_FILE` - 创建共享链接、锁定文件或更新权限 [可选]
6. `BOX_UPDATE_FOLDER` - 在文件夹上创建共享链接 [可选]

**关键参数**：
- `collaboration_id`：唯一协作标识符
- `role`：访问级别（`"editor"`、`"viewer"`、`"co-owner"`、`"owner"`、`"previewer"`、`"uploader"`、`"viewer uploader"`、`"previewer uploader"`）
- `status`：协作邀请的 `"accepted"`、`"pending"` 或 `"rejected"`
- `file_id`：要共享或管理的文件
- `lock__access`：设置为 `"lock"` 以锁定文件
- `permissions__can__download`：下载权限的 `"company"` 或 `"open"`

**陷阱**：
- 只有某些角色可以邀请协作者；权限不足会导致授权错误
- `can_view_path` 会增加被邀请者“所有文件”页面的加载时间；每个用户限制为 1000
- 协作过期需要启用企业管理员设置
- 嵌套参数名称使用双下划线（例如 `lock__access`、`parent__id`）

### 5. Box 签名请求

**何时使用**：用户想要管理文档签名请求

**工具序列**：
1. `BOX_LIST_BOX_SIGN_REQUESTS` - 列出所有签名请求 [必需]
2. `BOX_GET_BOX_SIGN_REQUEST_BY_ID` - 获取特定签名请求的详情 [可选]
3. `BOX_CANCEL_BOX_SIGN_REQUEST` - 取消待处理的签名请求 [可选]

**关键参数**：
- `sign_request_id`：签名请求的 UUID
- `shared_requests`：设置为 `true` 以包含用户为协作者（而非所有者）的请求
- `senders`：按发件人邮箱过滤（需要 `shared_requests: true`）
- `limit` / `marker`：分页参数

**陷阱**：
- 需要为企业账户启用 Box Sign
- 已删除的签名文件或父文件夹会导致请求不出现在列表中
- 只有创建者可以取消签名请求
- 签名请求状态包括：`converting`、`created`、`sent`、`viewed`、`signed`、`declined`、`cancelled`、`expired`、`error_converting`、`error_sending`

## 常见模式

### ID 解析
Box 对所有实体使用数字字符串 ID：
- **根文件夹**：始终为 ID `"0"`
- **从 URL 获取文件 ID**：`https://*.app.box.com/files/123` 给出 file_id `"123"`
- **从 URL 获取文件夹 ID**：`https://*.app.box.com/folder/123` 给出 folder_id `"123"`
- **搜索到 ID**：使用 `BOX_SEARCH_FOR_CONTENT` 查找项目，然后从结果中提取 ID
- **ETag**：将 `if_match` 与文件的 ETag 一起使用，以进行安全的并发删除操作

### 分页
Box 支持两种分页方法：
- **基于偏移量**：使用 `offset` + `limit`（最大偏移量 10000）
- **基于标记**：设置 `usemarker: true` 并跟随响应中的 `marker`（大型数据集首选）
- 始终分页至完成，以避免部分结果

### 嵌套参数
Box 工具对嵌套对象使用双下划线表示法：
- `parent__id` 表示父文件夹引用
- `lock__access`、`lock__expires__at`、`lock__is__download__prevented` 表示文件锁
- `permissions__can__download` 表示下载权限

## 已知陷阱

### ID 格式
- 所有 ID 都是数字字符串（例如 `"123456"`，而非整数）
- 根文件夹始终为 `"0"`
- 文件和文件夹 ID 可从 Box 网页应用 URL 中提取

### 速率限制
- Box API 具有按端点的速率限制
- 搜索和列表操作应负责任地使用分页
- 批量操作应在请求之间包含延迟

### 参数怪癖
- `fields` 参数会改变响应形态：指定时，仅返回 mini 表示形式 + 请求的字段
- 搜索需要 `query` 或 `mdfilters` 之一；单独来看二者都是可选的，但必须存在其一
- 将 `lock` 设置为 `null` 的 `BOX_UPDATE_FILE` 会移除锁（仅原始 API）
- 元数据查询 `from` 字段格式：`enterprise_{enterprise_id}.templateKey` 或 `global.templateKey`

### 权限
- 权限不足时删除会失败；始终处理错误响应
- 协作角色决定允许哪些操作
- 企业设置可能会限制某些共享选项

## 快速参考

| 任务 | 工具标识 | 关键参数 |
|------|-----------|------------|
| 搜索内容 | `BOX_SEARCH_FOR_CONTENT` | `query`, `type`, `ancestor_folder_ids` |
| 列出文件夹项目 | `BOX_LIST_ITEMS_IN_FOLDER` | `folder_id`, `limit`, `marker` |
| 获取文件信息 | `BOX_GET_FILE_INFORMATION` | `file_id`, `fields` |
| 获取文件夹信息 | `BOX_GET_FOLDER_INFORMATION` | `folder_id`, `fields` |
| 上传文件 | `BOX_UPLOAD_FILE` | `file`, `parent_id` |
| 下载文件 | `BOX_DOWNLOAD_FILE` | `file_id` |
| 创建文件夹 | `BOX_CREATE_FOLDER` | `name`, `parent__id` |
| 更新文件夹 | `BOX_UPDATE_FOLDER` | `folder_id`, `name`, `parent` |
| 复制文件夹 | `BOX_COPY_FOLDER` | `folder_id`, `parent__id` |
| 删除文件夹 | `BOX_DELETE_FOLDER` | `folder_id`, `recursive` |
| 永久删除文件夹 | `BOX_PERMANENTLY_REMOVE_FOLDER` | folder_id |
| 更新文件 | `BOX_UPDATE_FILE` | `file_id`, `name`, `parent__id` |
| 删除文件 | `BOX_DELETE_FILE` | `file_id`, `if_match` |
| 列出协作 | `BOX_LIST_FILE_COLLABORATIONS` | `file_id` |
| 更新协作 | `BOX_UPDATE_COLLABORATION` | `collaboration_id`, `role` |
| 获取协作 | `BOX_GET_COLLABORATION` | `collaboration_id` |
| 按元数据查询 | `BOX_QUERY_FILES_FOLDERS_BY_METADATA` | `from`, `ancestor_folder_id`, `query` |
| 列出集合 | `BOX_LIST_ALL_COLLECTIONS` | （无） |
| 列出集合项目 | `BOX_LIST_COLLECTION_ITEMS` | `collection_id` |
| 列出签名请求 | `BOX_LIST_BOX_SIGN_REQUESTS` | `limit`, `marker` |
| 获取签名请求 | `BOX_GET_BOX_SIGN_REQUEST_BY_ID` | `sign_request_id` |
| 取消签名请求 | `BOX_CANCEL_BOX_SIGN_REQUEST` | `sign_request_id` |
| 最近项目 | `BOX_LIST_RECENTLY_ACCESSED_ITEMS` | （无） |
| 创建 zip 下载 | `BOX_CREATE_ZIP_DOWNLOAD` | item IDs |
