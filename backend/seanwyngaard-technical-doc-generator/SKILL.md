---
name: technical-doc-generator
description: 从代码库生成专业技术文档 - API 文档、自述文件、架构图、变更日志和入门指南。在编写文档、创建 API 文档或交付文档项目时使用。
description_en: "Generate professional technical documentation from the code base - API documentation, readme files, architecture diagrams, changelogs and getting started guides. Use when writing documentation, creating API documentation, or delivering documentation projects."
description_ar: "أنشئ وثائق فنية احترافية من قاعدة التعليمات البرمجية - وثائق API وملفات التمهيدي ومخططات البنية وسجلات التغيير وأدلة البدء. يُستخدم عند كتابة الوثائق، أو إنشاء وثائق API، أو تسليم مشاريع التوثيق."
description_ms: "Jana dokumentasi teknikal profesional daripada pangkalan kod - dokumentasi API, fail README, gambar rajah seni bina, log perubahan dan panduan permulaan. Gunakan semasa menulis dokumentasi, mencipta dokumentasi API atau menyampaikan projek dokumentasi."
description_vi: "Tạo tài liệu kỹ thuật chuyên nghiệp từ cơ sở mã - tài liệu API, tệp README, sơ đồ kiến trúc, nhật ký thay đổi và hướng dẫn bắt đầu. Dùng khi viết tài liệu, tạo tài liệu API hoặc bàn giao dự án tài liệu."
argument-hint: "[path-or-repo] [doc-type]"
allowed-tools: Read, Write, Edit, Grep, Glob, Bash
---

# Technical Documentation Generator

Scan a codebase and generate client-deliverable technical documentation. Produces API docs, READMEs, architecture overviews, changelogs, and developer onboarding guides.

## How to Use

```
/technical-doc-generator ./src api-docs
/technical-doc-generator . full
/technical-doc-generator ./src readme
/technical-doc-generator . changelog
/technical-doc-generator ./src onboarding
```

- `$ARGUMENTS[0]` = Path to codebase (default: current directory)
- `$ARGUMENTS[1]` = Doc type: `api-docs`, `readme`, `architecture`, `changelog`, `onboarding`, `full` (all)

## Documentation Types

### `readme` — Project README

Scan the project and generate a comprehensive README:

```markdown
# Project Name

Brief description (1-2 sentences from package.json, pyproject.toml, or code analysis).

## Features
- [Auto-detected from code structure]

## Quick Start

### Prerequisites
[Detected from package.json, requirements.txt, go.mod, etc.]

### Installation
[Generated from detected package manager and config files]

### Configuration
[Detected from .env.example, config files, environment variables in code]

### Usage
[Basic usage examples from entry points, CLI args, or main functions]

## Project Structure
[Generated directory tree with descriptions]

## API Reference
[Brief overview with link to full docs if generated]

## Contributing
[Standard contributing section]

## License
[Detected from LICENSE file]
```

### `api-docs` — API Documentation

Scan for API endpoints and generate documentation:

1. **Detect the framework**: Express, FastAPI, Django, Flask, Rails, Spring, Gin, etc.
2. **Extract endpoints**: Routes, methods, parameters, request/response bodies
3. **Generate OpenAPI/Swagger spec** (YAML)
4. **Generate human-readable docs** (Markdown)

For each endpoint:
```markdown
### `POST /api/users`

Create a new user account.

**Authentication**: Required (Bearer token)

**Request Body**:
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| email | string | Yes | User's email address |
| name | string | Yes | Full name |
| role | string | No | User role (default: "member") |

**Example Request**:
```json
{
  "email": "user@example.com",
  "name": "Jane Doe",
  "role": "admin"
}
```

**Response** (`201 Created`):
```json
{
  "id": "usr_abc123",
  "email": "user@example.com",
  "name": "Jane Doe",
  "role": "admin",
  "created_at": "2026-02-13T10:00:00Z"
}
```

**Error Responses**:
| Status | Description |
|--------|-------------|
| 400 | Invalid request body |
| 409 | Email already exists |
| 401 | Missing or invalid auth token |
```

### `architecture` — Architecture Overview

Generate an architecture document with:

1. **System overview**: What the system does, high-level description
2. **Technology stack**: Languages, frameworks, databases, services detected
3. **Directory structure**: Annotated tree with purpose of each directory
4. **Component diagram**: Mermaid diagram showing major components and their relationships
5. **Data flow**: How data moves through the system
6. **Database schema**: If migrations or models are found, document the schema
7. **External dependencies**: Third-party services, APIs, databases
8. **Configuration**: Environment variables and their purposes

Mermaid diagram example:
```mermaid
graph TB
    Client[Client App] --> API[API Server]
    API --> Auth[Auth Service]
    API --> DB[(PostgreSQL)]
    API --> Cache[(Redis)]
    API --> Queue[Job Queue]
    Queue --> Worker[Background Worker]
    Worker --> DB
    Worker --> Email[Email Service]
```

### `changelog` — Changelog from Git History

Parse git log and generate a structured changelog:

```markdown
# Changelog

## [Unreleased]
### Added
- [Features from commits since last tag]

### Changed
- [Modifications]

### Fixed
- [Bug fixes]

## [1.2.0] - 2026-02-10
### Added
- ...
```

Rules:
- Group by semantic version tags (or by month if no tags)
- Categorize commits: Added, Changed, Fixed, Removed, Security, Deprecated
- Parse conventional commits if used (`feat:`, `fix:`, `chore:`, etc.)
- Skip merge commits and build/CI commits
- Link to PRs/issues if references found in commit messages

### `onboarding` — Developer Onboarding Guide

Generate a guide for new developers joining the project:

```markdown
# Developer Onboarding Guide

## Prerequisites
[Required software, versions, accounts]

## Getting Started
### 1. Clone and Setup
[Step-by-step with exact commands]

### 2. Environment Configuration
[All env vars explained with example values]

### 3. Run Locally
[Commands to start the dev server, run tests, etc.]

### 4. Verify Setup
[How to confirm everything is working]

## Codebase Tour
### Architecture Overview
[Brief system description with diagram]

### Key Directories
[What lives where and why]

### Important Files
[Config files, entry points, key modules]

## Development Workflow
### Branching Strategy
[Detected from git history or standard gitflow]

### Running Tests
[Test commands, test structure]

### Code Style
[Linting config, formatting tools detected]

### Making Changes
[Typical workflow: branch → code → test → PR]

## Common Tasks
### Add a new API endpoint
[Step-by-step based on existing patterns]

### Add a database migration
[Based on detected ORM/migration tool]

### Deploy
[If deployment config is detected]

## Troubleshooting
### Common Issues
[Based on README, issues, or common patterns]
```

### `full` — Complete Documentation Package

Generate ALL of the above, organized in a `docs/` directory:

```
docs/
  README.md              # Project README (also copy to project root if none exists)
  API.md                 # API documentation
  ARCHITECTURE.md        # Architecture overview
  CHANGELOG.md           # Changelog
  ONBOARDING.md          # Developer onboarding
  openapi.yaml           # OpenAPI spec (if API detected)
  diagrams/              # Mermaid source files
```

## Codebase Scanning Strategy

1. **Package files first**: `package.json`, `pyproject.toml`, `go.mod`, `Cargo.toml`, `Gemfile`, `pom.xml`
2. **Config files**: `.env.example`, `docker-compose.yml`, CI/CD configs
3. **Entry points**: `main.*`, `index.*`, `app.*`, `server.*`
4. **Route/endpoint files**: Files containing route definitions
5. **Models/schemas**: Database models, TypeScript interfaces, Pydantic models
6. **Test files**: To understand expected behavior
7. **Existing docs**: Any existing README, docs/, wiki content

Do NOT read every file. Be strategic — scan structure first, then dive into key files.

## Output

Save all generated docs to `output/docs/` (or `docs/` if specified). Present a summary of what was generated and suggest next steps for the client.

---

## 中文说明

# 技术文档生成器（Technical Documentation Generator）

扫描代码库并生成可交付给客户的技术文档。可生成 API 文档、README、架构概览、变更日志和开发者入门指南。

## 如何使用

```
/technical-doc-generator ./src api-docs
/technical-doc-generator . full
/technical-doc-generator ./src readme
/technical-doc-generator . changelog
/technical-doc-generator ./src onboarding
```

- `$ARGUMENTS[0]` = 代码库路径（默认：当前目录）
- `$ARGUMENTS[1]` = 文档类型：`api-docs`、`readme`、`architecture`、`changelog`、`onboarding`、`full`（全部）

## 文档类型

### `readme` —— 项目 README

扫描项目并生成一份完整的 README：

```markdown
# Project Name

Brief description (1-2 sentences from package.json, pyproject.toml, or code analysis).

## Features
- [Auto-detected from code structure]

## Quick Start

### Prerequisites
[Detected from package.json, requirements.txt, go.mod, etc.]

### Installation
[Generated from detected package manager and config files]

### Configuration
[Detected from .env.example, config files, environment variables in code]

### Usage
[Basic usage examples from entry points, CLI args, or main functions]

## Project Structure
[Generated directory tree with descriptions]

## API Reference
[Brief overview with link to full docs if generated]

## Contributing
[Standard contributing section]

## License
[Detected from LICENSE file]
```

### `api-docs` —— API 文档

扫描 API 端点并生成文档：

1. **检测框架**：Express、FastAPI、Django、Flask、Rails、Spring、Gin 等。
2. **提取端点**：路由、方法、参数、请求/响应体
3. **生成 OpenAPI/Swagger 规范**（YAML）
4. **生成人类可读的文档**（Markdown）

对于每个端点：
```markdown
### `POST /api/users`

Create a new user account.

**Authentication**: Required (Bearer token)

**Request Body**:
| Field | Type | Required | Description |
|-------|------|----------|-------------|
| email | string | Yes | User's email address |
| name | string | Yes | Full name |
| role | string | No | User role (default: "member") |

**Example Request**:
```json
{
  "email": "user@example.com",
  "name": "Jane Doe",
  "role": "admin"
}
```

**Response** (`201 Created`):
```json
{
  "id": "usr_abc123",
  "email": "user@example.com",
  "name": "Jane Doe",
  "role": "admin",
  "created_at": "2026-02-13T10:00:00Z"
}
```

**Error Responses**:
| Status | Description |
|--------|-------------|
| 400 | Invalid request body |
| 409 | Email already exists |
| 401 | Missing or invalid auth token |
```

### `architecture` —— 架构概览

生成一份架构文档，包含：

1. **系统概览**：系统的功能，高层级描述
2. **技术栈**：检测到的语言、框架、数据库、服务
3. **目录结构**：带注释的目录树，说明每个目录的用途
4. **组件图**：展示主要组件及其关系的 Mermaid 图
5. **数据流**：数据如何在系统中流动
6. **数据库 schema**：如果发现迁移或模型，记录其 schema
7. **外部依赖**：第三方服务、API、数据库
8. **配置**：环境变量及其用途

Mermaid 图示例：
```mermaid
graph TB
    Client[Client App] --> API[API Server]
    API --> Auth[Auth Service]
    API --> DB[(PostgreSQL)]
    API --> Cache[(Redis)]
    API --> Queue[Job Queue]
    Queue --> Worker[Background Worker]
    Worker --> DB
    Worker --> Email[Email Service]
```

### `changelog` —— 基于 Git 历史的变更日志

解析 git log 并生成结构化的变更日志：

```markdown
# Changelog

## [Unreleased]
### Added
- [Features from commits since last tag]

### Changed
- [Modifications]

### Fixed
- [Bug fixes]

## [1.2.0] - 2026-02-10
### Added
- ...
```

规则：
- 按语义化版本标签分组（若无标签则按月份分组）
- 对提交进行分类：Added、Changed、Fixed、Removed、Security、Deprecated
- 如果使用了约定式提交（conventional commits），则进行解析（`feat:`、`fix:`、`chore:` 等）
- 跳过合并提交和构建/CI 提交
- 如果在提交信息中找到引用，则链接到对应的 PR/issue

### `onboarding` —— 开发者入门指南

为加入项目的新开发者生成一份指南：

```markdown
# Developer Onboarding Guide

## Prerequisites
[Required software, versions, accounts]

## Getting Started
### 1. Clone and Setup
[Step-by-step with exact commands]

### 2. Environment Configuration
[All env vars explained with example values]

### 3. Run Locally
[Commands to start the dev server, run tests, etc.]

### 4. Verify Setup
[How to confirm everything is working]

## Codebase Tour
### Architecture Overview
[Brief system description with diagram]

### Key Directories
[What lives where and why]

### Important Files
[Config files, entry points, key modules]

## Development Workflow
### Branching Strategy
[Detected from git history or standard gitflow]

### Running Tests
[Test commands, test structure]

### Code Style
[Linting config, formatting tools detected]

### Making Changes
[Typical workflow: branch → code → test → PR]

## Common Tasks
### Add a new API endpoint
[Step-by-step based on existing patterns]

### Add a database migration
[Based on detected ORM/migration tool]

### Deploy
[If deployment config is detected]

## Troubleshooting
### Common Issues
[Based on README, issues, or common patterns]
```

### `full` —— 完整文档包

生成上述全部内容，并组织在 `docs/` 目录中：

```
docs/
  README.md              # Project README (also copy to project root if none exists)
  API.md                 # API documentation
  ARCHITECTURE.md        # Architecture overview
  CHANGELOG.md           # Changelog
  ONBOARDING.md          # Developer onboarding
  openapi.yaml           # OpenAPI spec (if API detected)
  diagrams/              # Mermaid source files
```

## 代码库扫描策略

1. **优先看包文件**：`package.json`、`pyproject.toml`、`go.mod`、`Cargo.toml`、`Gemfile`、`pom.xml`
2. **配置文件**：`.env.example`、`docker-compose.yml`、CI/CD 配置
3. **入口点**：`main.*`、`index.*`、`app.*`、`server.*`
4. **路由/端点文件**：包含路由定义的文件
5. **模型/schema**：数据库模型、TypeScript 接口、Pydantic 模型
6. **测试文件**：用于理解预期行为
7. **现有文档**：任何现有的 README、docs/、wiki 内容

不要读取每一个文件。要有策略 —— 先扫描结构，然后再深入关键文件。

## 输出

将所有生成的文档保存到 `output/docs/`（如果指定则保存到 `docs/`）。提供已生成内容的摘要，并为客户建议后续步骤。
