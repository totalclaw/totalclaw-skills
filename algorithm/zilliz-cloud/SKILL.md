---
name: "zilliz-cloud"
version: "0.3.0"
description: 通过 zilliz-cli 管理 Zilliz Cloud 集群和 Milvus 矢量数据库 — 集群操作、集合、矢量搜索、RBAC、备份、导入等。
description_en: "Manage Zilliz Cloud Cluster and Milvus vector databases via zilliz-cli — Cluster operations, collections, vector searches, RBAC, backups, imports, and more."
description_ar: "إدارة قواعد بيانات Zilliz Cloud العنقود وMilvus Vector عبر عمليات zilliz-cli — العنقود، والمجموعات، وعمليات البحث عن المتجهات، وRBAC، والنسخ الاحتياطية، والواردات، والمزيد."
description_ms: "Urus Zilliz Cloud Kluster dan pangkalan data vektor Milvus melalui zilliz-cli — Kluster operasi, koleksi, carian vektor, RBAC, sandaran, import dan lain-lain."
description_vi: "Quản lý Zilliz Cloud Cụm và cơ sở dữ liệu vector Milvus qua zilliz-cli — thao tác Cụm, bộ sưu tập, tìm kiếm vector, RBAC, sao lưu, nhập, v.v."
tags: ["zilliz", "milvus", "vector-database", "semantic-search", "rag", "cloud", "database"]
metadata:
  openclaw:
    emoji: "\U0001F50D"
    homepage: "https://github.com/zilliztech/zilliz-plugin"
    primaryEnv: "ZILLIZ_API_KEY"
    requires:
      env:
        - ZILLIZ_API_KEY
      bins:
        - python3
        - zilliz
      os:
        - darwin
        - linux
    install:
      - kind: uv
        package: zilliz-cli
        bins:
          - zilliz
---

# Zilliz Cloud CLI Skill

Your Zilliz Cloud console in the terminal. This skill enables you to operate the `zilliz-cli`, bringing the full power of [Zilliz Cloud](https://zilliz.com/) — cluster management, collection operations, vector search, RBAC, backups, and more — through natural language.

## When to Use

Use this skill when the user wants to:
- Manage Zilliz Cloud clusters (create, delete, suspend, resume, modify)
- Work with Milvus collections (create, describe, load, release, drop)
- Perform vector operations (search, query, insert, upsert, delete)
- Manage indexes, databases, partitions
- Set up users, roles, and access control (RBAC)
- Create and manage backups or backup policies
- Import bulk data from cloud storage
- Check billing, usage, or invoices
- Monitor cluster and collection status

## Capabilities Overview

| Area | What You Can Do |
|------|----------------|
| **Clusters** | Create, delete, suspend, resume, modify |
| **Collections** | Create with custom schema, load, release, rename, drop |
| **Vectors** | Search, query, insert, upsert, delete |
| **Indexes** | Create, list, describe, drop |
| **Databases** | Create, list, describe, drop |
| **Users & Roles** | RBAC setup, privilege management |
| **Backups** | Create, restore, export, policy management |
| **Import** | Bulk data import from cloud storage |
| **Partitions** | Create, load, release, manage |
| **Monitoring** | Cluster status, collection stats |
| **Billing** | Usage, invoices, payment methods |
| **Projects** | Project and region management |

## Requirements

- Python 3.10+
- A [Zilliz Cloud](https://cloud.zilliz.com/) account (or local Milvus instance)

---

# Setup & Authentication

## Prerequisites

Before running any zilliz-cli command, verify the following in order:

1. **CLI installed and up to date?** Run `python3 -m pip install --upgrade zilliz-cli` to ensure the latest version is installed.
2. **Logged in?** Run `zilliz auth status`. If not logged in, guide through login (see below).
3. **Context set?** (Only for data-plane operations) Run `zilliz context current`. If no context, guide through context setup.

## Install / Upgrade CLI

```bash
python3 -m pip install --upgrade zilliz-cli
```

Verify installation:

```bash
zilliz --version
```

## Authentication

**IMPORTANT:** Login commands (`zilliz login`, `zilliz configure`) require an interactive terminal and CANNOT run inside the AI agent. Always instruct the user to run these in their own terminal.

Check if already logged in:

```bash
zilliz auth status
```

If not logged in, tell the user to open their own terminal and run one of the following:

**Option 1: Browser-based login (OAuth) — full feature access**

```
zilliz login
```

- Opens a browser for authentication
- Retrieves user info, organization data, and API keys
- Use `--no-browser` in headless environments (displays a URL to visit manually)

**Option 2a: API Key via login command**

```
zilliz login --api-key
```

**Option 2b: API Key via configure (legacy)**

```
zilliz configure
```

- Prompts for an API key (found in Zilliz Cloud console under API Keys)
- Limitations compared to OAuth login:
  - Organization switching not available
  - On Serverless clusters: database management, user/role management may be restricted
  - Some control-plane operations may require OAuth login

**Option 3: Environment variable**

User can add to their shell profile (`.zshrc` / `.bashrc`):

```
export ZILLIZ_API_KEY=<your-api-key>
```

After the user completes authentication, verify by running:

```bash
zilliz auth status
```

## Configure Subcommands

```bash
zilliz configure              # Interactive API key setup
zilliz configure list          # Show all config values
zilliz configure set <key> <value>  # Set a config value
zilliz configure get <key>     # Get a config value
zilliz configure clear         # Clear all credentials
```

## Switch Organization

These commands require an interactive terminal. Instruct the user to run in their own terminal:

```
# Interactive selection
zilliz auth switch

# Direct switch by org ID
zilliz auth switch <org-id>
```

## Logout

```bash
zilliz logout
```

## Set Cluster Context

Data-plane commands (collection, vector, index, etc.) require an active cluster context.

```bash
# Set by cluster ID (endpoint auto-resolved)
zilliz context set --cluster-id <cluster-id>

# Set with explicit endpoint
zilliz context set --cluster-id <cluster-id> --endpoint <url>

# Change database (default: "default")
zilliz context set --database <db-name>
```

## View Current Context

```bash
zilliz context current
```

## Output Format

All zilliz-cli commands support `--output json` for structured, machine-readable output:

```bash
zilliz cluster list --output json
zilliz collection describe --name <name> --output json
```

Available formats: `json`, `table`, `text`. Default is `text`.

## Cluster Type Differences

| Feature | Free | Serverless | Dedicated |
|---|---|---|---|
| Collection CRUD | Yes | Yes | Yes |
| Vector search/query | Yes | Yes | Yes |
| Database create/drop | No | No | Yes |
| User/role management | No | Limited | Yes |
| Backup management | No | Yes | Yes |
| Cluster modify | No | No | Yes |

---

# Quickstart Command

Guide the user through the complete Zilliz Cloud CLI setup:

1. **Check Python** — `python3 --version` (need 3.10+)
2. **Install CLI** — `python3 -m pip install --upgrade zilliz-cli` then `zilliz --version`
3. **Authenticate** — `zilliz auth status`; if not logged in, instruct user to run `zilliz login` in their own terminal
4. **List clusters** — `zilliz cluster list`; if none, offer to create one
5. **Set context** — `zilliz context set --cluster-id <id>`
6. **Verify** — `zilliz context current` and `zilliz collection list`

---

# Cluster Management

## List Clusters

```bash
zilliz cluster list
zilliz cluster list --page-size 10 --page 1
zilliz cluster list --all
```

## Describe a Cluster

```bash
zilliz cluster describe --cluster-id <cluster-id>
```

## Create a Cluster

```bash
# Serverless (default)
zilliz cluster create --type serverless --name <name> --project-id <project-id> --region <region-id>

# Free tier
zilliz cluster create --type free --name <name> --project-id <project-id> --region <region-id>

# Dedicated
zilliz cluster create --type dedicated \
  --name <name> \
  --project-id <project-id> \
  --region <region-id> \
  --cu-type <cu-type> \
  --cu-size <cu-size>
```

To find available project IDs, cloud providers, and regions:

```bash
zilliz project list
zilliz cluster providers
zilliz cluster regions
zilliz cluster regions --cloud-id <cloud-id>
```

## Delete / Suspend / Resume a Cluster

```bash
zilliz cluster delete --cluster-id <cluster-id>
zilliz cluster suspend --cluster-id <cluster-id>
zilliz cluster resume --cluster-id <cluster-id>
```

## Modify a Cluster

```bash
zilliz cluster modify --cluster-id <cluster-id> --cu-size <new-size>
zilliz cluster modify --cluster-id <cluster-id> --replica <count>
zilliz cluster modify --cluster-id <cluster-id> --body '{"cuSize": 2, "replica": 2}'
```

### Cluster Guidance

- Before creating a cluster, help the user choose a region by running `zilliz cluster providers` and `zilliz cluster regions`.
- Cluster creation is **asynchronous**. After `cluster create`, poll with `zilliz cluster describe` until status becomes `RUNNING`.
- Before deleting a cluster, always confirm with the user — this is irreversible.
- After creating a cluster, suggest setting context with `zilliz context set --cluster-id <id>`.

---

# Collection Management

All collection commands accept an optional `--database <db-name>` flag.

## List / Describe Collections

```bash
zilliz collection list
zilliz collection list --database <db-name>
zilliz collection describe --name <collection-name>
```

## Create a Collection

Quick create with auto schema:

```bash
zilliz collection create --name <name> --dimension <dim>
# Optional: --metric-type COSINE|L2|IP --id-type Int64|VarChar --auto-id true|false
```

Advanced create with custom schema:

```bash
zilliz collection create --name <name> --body '{
  "schema": {
    "fields": [
      {"fieldName": "id", "dataType": "Int64", "isPrimary": true},
      {"fieldName": "vector", "dataType": "FloatVector", "elementTypeParams": {"dim": "768"}},
      {"fieldName": "text", "dataType": "VarChar", "elementTypeParams": {"max_length": "1024"}}
    ]
  }
}'
```

## Drop / Rename / Check Existence

```bash
zilliz collection drop --name <collection-name>
zilliz collection rename --name <old-name> --new-name <new-name>
zilliz collection rename --name <old-name> --new-name <new-name> --new-database <db-name>
zilliz collection has --name <collection-name>
```

## Load / Release / Stats

```bash
zilliz collection load --name <collection-name>
zilliz collection release --name <collection-name>
zilliz collection get-stats --name <collection-name>
zilliz collection get-load-state --name <collection-name>
zilliz collection flush --name <collection-name>
zilliz collection compact --name <collection-name>
```

## Collection Aliases

```bash
zilliz alias create --collection <collection-name> --alias <alias-name>
zilliz alias list --database <db-name>
zilliz alias list --database <db-name> --collection <collection-name>
zilliz alias describe --alias <alias-name>
zilliz alias alter --collection <new-collection-name> --alias <alias-name>
zilliz alias drop --alias <alias-name>
```

### Collection Guidance

- Ask about use case to recommend dimension, metric type, and schema.
- Before dropping a collection, confirm with the user — this deletes all data.
- A collection must be loaded before search or query.
- Use `describe` to inspect schema before vector operations.

---

# Vector Operations

All vector commands accept an optional `--database <db-name>` flag. Target collection must exist and be loaded.

## Vector Search

```bash
zilliz vector search \
  --collection <collection-name> \
  --data '[[0.1, 0.2, 0.3, ...]]' \
  --limit 10
# Optional:
#   --filter 'age > 20 and status == "active"'
#   --output-fields '["field1", "field2"]'
#   --anns-field <vector-field-name>
```

## Hybrid Search

```bash
zilliz vector hybrid-search \
  --collection <collection-name> \
  --search '[
    {"data": [[0.1, 0.2, ...]], "annsField": "dense_vector", "limit": 10},
    {"data": [["search text"]], "annsField": "sparse_vector", "limit": 10}
  ]' \
  --rerank '{"strategy": "rrf", "params": {"k": 60}}' \
  --limit 10
# Optional: --output-fields '["field1", "field2"]'
```

## Query (Filter-Based Retrieval)

```bash
zilliz vector query \
  --collection <collection-name> \
  --filter 'id in [1, 2, 3]' \
  --limit 10
# Optional: --output-fields '["field1", "field2"]'
```

## Get by ID

```bash
zilliz vector get \
  --collection <collection-name> \
  --id '[1, 2, 3]'
# Optional: --output-fields '["field1", "field2"]'
```

## Insert / Upsert Vectors

```bash
zilliz vector insert \
  --collection <collection-name> \
  --data '[
    {"id": 1, "vector": [0.1, 0.2, ...], "text": "hello"},
    {"id": 2, "vector": [0.3, 0.4, ...], "text": "world"}
  ]'

zilliz vector upsert \
  --collection <collection-name> \
  --data '[{"id": 1, "vector": [0.1, ...], "text": "updated"}]'
# Optional: --partition <partition-name>
```

For large datasets, read from file:

```bash
zilliz vector insert --collection <name> --data "$(cat data.json)"
```

## Delete Vectors

```bash
zilliz vector delete \
  --collection <collection-name> \
  --filter 'id in [1, 2, 3]'
# Optional: --partition <partition-name>
```

## Filter Expression Syntax

| Expression | Example |
|---|---|
| Comparison | `age > 20` |
| Equality | `status == "active"` |
| IN list | `id in [1, 2, 3]` |
| AND/OR | `age > 20 and status == "active"` |
| String match | `text like "hello%"` |
| Array contains | `tags array_contains "ml"` |

### Vector Guidance

- Before searching, inspect schema with `zilliz collection describe` for field names and dimensions.
- The `--data` value must match the collection's vector dimension exactly.
- For text-to-vector search, the user needs an embedding model to convert text to vectors first.
- For large insert operations, suggest writing data to a JSON file first.

---

# Index Management

All index commands accept an optional `--database <db-name>` flag.

## Create an Index

```bash
zilliz index create --collection <collection-name> --body '{
  "indexParams": [
    {
      "fieldName": "vector",
      "indexName": "vector_index",
      "metricType": "COSINE",
      "indexType": "AUTOINDEX"
    }
  ]
}'
```

Common index types: `AUTOINDEX` (recommended), `IVF_FLAT`, `IVF_SQ8`, `HNSW`.
Common metric types: `COSINE`, `L2`, `IP`.

## List / Describe / Drop Indexes

```bash
zilliz index list --collection <collection-name>
zilliz index describe --collection <collection-name> --index-name <index-name>
zilliz index drop --collection <collection-name> --index-name <index-name>
```

### Index Guidance

- On Zilliz Cloud, `AUTOINDEX` is recommended for most use cases.
- An index is required before loading a collection for search.
- After creating an index, remind the user to load the collection.

---

# Database Management

## Commands

```bash
zilliz database list
zilliz database create --name <db-name>
zilliz database create --name <db-name> --body '{"properties": {}}'
zilliz database describe --name <db-name>
zilliz database drop --name <db-name>
```

### Database Guidance

- Database create, describe, and drop are only available on **Dedicated** clusters. `database list` works on all cluster types.
- Every cluster has a "default" database.
- Before dropping a database, confirm with the user — all collections in it will be deleted.
- After creating a database, suggest switching context: `zilliz context set --database <db-name>`.

---

# Partition Management

## Commands

```bash
zilliz partition list --collection <collection-name>
zilliz partition create --collection <collection-name> --partition <partition-name>
zilliz partition has --collection <collection-name> --partition <partition-name>
zilliz partition get-stats --collection <collection-name> --partition <partition-name>
zilliz partition load --collection <collection-name> --names '["partition1", "partition2"]'
zilliz partition release --collection <collection-name> --names '["partition1", "partition2"]'
zilliz partition drop --collection <collection-name> --partition <partition-name>
```

### Partition Guidance

- Every collection has a default `_default` partition.
- A partition must be loaded before it can be searched.
- Before dropping a partition, confirm with the user.

---

# User & Role Management (RBAC)

Only available on **Dedicated** clusters.

## Users

```bash
zilliz user list
zilliz user create --user <username> --password <password>
zilliz user describe --user <username>
zilliz user update-password --user <username> --password <old-password> --new-password <new-password>
zilliz user grant-role --user <username> --role <role-name>
zilliz user revoke-role --user <username> --role <role-name>
zilliz user drop --user <username>
```

## Roles

```bash
zilliz role list
zilliz role create --role <role-name>
zilliz role describe --role <role-name>
zilliz role grant-privilege \
  --role <role-name> \
  --object-type <Collection|Global|Database> \
  --object-name <name-or-*> \
  --privilege <privilege-name>
zilliz role revoke-privilege \
  --role <role-name> \
  --object-type <Collection|Global|Database> \
  --object-name <name-or-*> \
  --privilege <privilege-name>
zilliz role drop --role <role-name>
```

Common privileges:
- Collection: `Search`, `Query`, `Insert`, `Delete`, `CreateIndex`, `DropCollection`
- Global: `CreateCollection`, `All`
- Database: `ListCollections`

### RBAC Guidance

- Built-in roles: `admin` (full access), `public` (no privileges by default).
- Suggested workflow: create role → grant privileges → create user → assign role.
- Use `*` as object-name to grant privilege on all objects of that type.

---

# Backup Management

No cluster context required — backup operations use `--cluster-id` directly.

## Create a Backup

```bash
# Full cluster backup
zilliz backup create --cluster-id in01-xxxxxxxxxxxx

# Collection-level backup
zilliz backup create --cluster-id in01-xxxxxxxxxxxx --database default --collection my_col
```

## List / Describe / Delete Backups

```bash
zilliz backup list
zilliz backup list --cluster-id <cluster-id>
zilliz backup list --creation-method manual   # or: auto
zilliz backup list --backup-type CLUSTER      # or: COLLECTION
zilliz backup describe --cluster-id <cluster-id> --backup-id <backup-id>
zilliz backup delete --cluster-id <cluster-id> --backup-id <backup-id>
```

## Export a Backup

```bash
zilliz backup export \
  --cluster-id <cluster-id> \
  --backup-id <backup-id> \
  --integration-id <integration-id> \
  --directory <path>
```

## Restore to a New Cluster

```bash
zilliz backup restore-cluster \
  --cluster-id <source-cluster-id> \
  --backup-id <backup-id> \
  --project-id <project-id> \
  --name <new-cluster-name> \
  --cu-size <size> \
  --collection-status LOADED
```

## Restore Specific Collections

```bash
zilliz backup restore-collection \
  --cluster-id <source-cluster-id> \
  --backup-id <backup-id> \
  --dest-cluster-id <destination-cluster-id> \
  --body '{"collections": [{"source": "col1", "target": "col1_restored"}]}'
```

## Backup Policy

```bash
zilliz backup describe-policy --cluster-id <cluster-id>

# Enable daily backup
zilliz backup update-policy --cluster-id in01-xxxx --auto-backup true --frequency daily --start-time 02:00 --retention-days 7

# Enable backup on Mon/Wed/Fri
zilliz backup update-policy --cluster-id in01-xxxx --auto-backup true --frequency 1,3,5 --start-time 03:00-05:00 --retention-days 14

# Disable auto-backup
zilliz backup update-policy --cluster-id in01-xxxx --auto-backup false
```

### Backup Guidance

- Before deleting a backup, confirm with the user — this is irreversible.
- Explain difference: cluster restore = new cluster, collection restore = into existing cluster.
- Suggest backup policies for production clusters.

---

# Data Import

Target collection must exist on the target cluster.

## Commands

```bash
# Start import job
zilliz import start \
  --cluster-id <cluster-id> \
  --collection <collection-name> \
  --body '{
    "files": [["s3://bucket/path/to/file.parquet"]],
    "options": {}
  }'

# List import jobs
zilliz import list --cluster-id <cluster-id>
zilliz import list --cluster-id <cluster-id> --database <db-name>

# Check import status
zilliz import status --cluster-id <cluster-id> --job-id <job-id>
```

Supported file formats: Parquet, JSON, CSV.

### Import Guidance

- Import jobs run asynchronously — use `import status` to track progress.
- Data files must be accessible from Zilliz Cloud (e.g., S3, GCS with integration configured).
- Collection schema must match the data file structure.

---

# Billing

Requires OAuth login (not API Key mode).

## Commands

```bash
# Usage
zilliz billing usage --last 7d
zilliz billing usage --month this
zilliz billing usage --month last
zilliz billing usage --month 2026-01
zilliz billing usage --start 2026-01-01 --end 2026-01-31

# Invoices
zilliz billing invoices
zilliz billing invoices --all
zilliz billing invoices --invoice-id inv-xxxxxxxxxxxx

# Bind credit card (instruct user to run in their own terminal)
zilliz billing bind-card --card-number <number> --exp-month <1-12> --exp-year <year> --cvc <code>
```

### Billing Guidance

- The `bind-card` command handles sensitive card data — always instruct the user to run it in their own terminal.

---

# Project & Region Management

## Projects

```bash
zilliz project list
zilliz project describe --project-id <project-id>
zilliz project create --name <project-name> --plan <Free|Serverless|Standard|Enterprise>
zilliz project upgrade --project-id <project-id> --plan <Serverless|Standard|Enterprise>
```

## Volumes

```bash
zilliz volume create --project-id <project-id> --region <region-id> --name <volume-name>
zilliz volume list --project-id <project-id>
zilliz volume delete --name <volume-name>
```

---

# Monitoring & Status

## Status Overview Workflow

When the user asks for status, gather and present:

1. `zilliz context current --output json`
2. `zilliz cluster describe --cluster-id <id> --output json`
3. `zilliz database list --output json`
4. `zilliz collection list --output json`
5. For each collection: `zilliz collection get-stats --name <name> --output json` and `zilliz collection get-load-state --name <name> --output json`

Present as:

**Cluster:** \<name\> (\<cluster-id\>)
**Status:** RUNNING | **Region:** \<region\> | **Plan:** \<plan\>
**Database:** \<current-db\>

**Collections:**

| Collection | Rows | Load State |
|---|---|---|
| my_collection | 10,000 | Loaded |

---

# General Guidance

- Always check prerequisites (CLI installed, logged in, context set) before executing commands.
- NEVER run `zilliz login`, `zilliz configure`, or `zilliz auth switch` inside the AI agent — they require interactive input.
- NEVER ask the user to paste API keys into the chat — guide them to configure credentials in their own terminal.
- Before any destructive operation (delete cluster, drop collection, drop database, delete backup), always confirm with the user.
- Use `--output json` when parsing results programmatically, then format into readable summaries.
- When a command fails with permissions error, check the cluster type first.
- When a command fails unexpectedly, consider whether the cluster type or auth mode may be the cause.

---

## 中文说明

# Zilliz Cloud CLI Skill

在终端中管理 Zilliz Cloud 控制台。本 Skill 让你能够操作 `zilliz-cli`，通过自然语言发挥 [Zilliz Cloud](https://zilliz.com/) 的全部能力——集群管理、集合操作、向量搜索、RBAC、备份等。

## 何时使用

当用户需要进行以下操作时使用本 Skill：
- 管理 Zilliz Cloud 集群（创建、删除、挂起、恢复、修改）
- 操作 Milvus 集合（创建、查看、加载、释放、删除）
- 执行向量操作（搜索、查询、插入、upsert、删除）
- 管理索引、数据库、分区
- 设置用户、角色和访问控制（RBAC）
- 创建和管理备份或备份策略
- 从云存储批量导入数据
- 查看账单、用量或发票
- 监控集群和集合状态

## 能力概览

| 领域 | 可以做什么 |
|------|----------------|
| **集群** | 创建、删除、挂起、恢复、修改 |
| **集合** | 使用自定义 schema 创建、加载、释放、重命名、删除 |
| **向量** | 搜索、查询、插入、upsert、删除 |
| **索引** | 创建、列出、查看、删除 |
| **数据库** | 创建、列出、查看、删除 |
| **用户与角色** | RBAC 配置、权限管理 |
| **备份** | 创建、恢复、导出、策略管理 |
| **导入** | 从云存储批量导入数据 |
| **分区** | 创建、加载、释放、管理 |
| **监控** | 集群状态、集合统计 |
| **账单** | 用量、发票、支付方式 |
| **项目** | 项目和区域管理 |

## 环境要求

- Python 3.10+
- 一个 [Zilliz Cloud](https://cloud.zilliz.com/) 账号（或本地 Milvus 实例）

---

# 设置与认证

## 前置条件

在运行任何 zilliz-cli 命令之前，按顺序验证以下各项：

1. **CLI 已安装且为最新版？** 运行 `python3 -m pip install --upgrade zilliz-cli` 以确保安装了最新版本。
2. **是否已登录？** 运行 `zilliz auth status`。如果未登录，引导用户完成登录（见下文）。
3. **是否已设置上下文？**（仅数据面操作需要）运行 `zilliz context current`。如果没有上下文，引导用户完成上下文设置。

## 安装 / 升级 CLI

```bash
python3 -m pip install --upgrade zilliz-cli
```

验证安装：

```bash
zilliz --version
```

## 认证

**重要：** 登录命令（`zilliz login`、`zilliz configure`）需要交互式终端，无法在 AI 代理中运行。务必指导用户在他们自己的终端中运行这些命令。

检查是否已登录：

```bash
zilliz auth status
```

如果未登录，告知用户打开他们自己的终端并运行以下命令之一：

**选项 1：基于浏览器的登录（OAuth）——完整功能访问**

```
zilliz login
```

- 打开浏览器进行认证
- 获取用户信息、组织数据和 API 密钥
- 在无界面环境中使用 `--no-browser`（会显示一个需手动访问的 URL）

**选项 2a：通过 login 命令使用 API Key**

```
zilliz login --api-key
```

**选项 2b：通过 configure 使用 API Key（旧版）**

```
zilliz configure
```

- 提示输入 API 密钥（可在 Zilliz Cloud 控制台的 API Keys 中找到）
- 相比 OAuth 登录的限制：
  - 无法切换组织
  - 在 Serverless 集群上：数据库管理、用户/角色管理可能受限
  - 某些控制面操作可能需要 OAuth 登录

**选项 3：环境变量**

用户可将以下内容添加到 shell 配置文件（`.zshrc` / `.bashrc`）：

```
export ZILLIZ_API_KEY=<your-api-key>
```

用户完成认证后，运行以下命令进行验证：

```bash
zilliz auth status
```

## Configure 子命令

```bash
zilliz configure              # 交互式 API 密钥设置
zilliz configure list          # 显示所有配置值
zilliz configure set <key> <value>  # 设置某个配置值
zilliz configure get <key>     # 获取某个配置值
zilliz configure clear         # 清除所有凭据
```

## 切换组织

这些命令需要交互式终端。指导用户在他们自己的终端中运行：

```
# 交互式选择
zilliz auth switch

# 通过 org ID 直接切换
zilliz auth switch <org-id>
```

## 登出

```bash
zilliz logout
```

## 设置集群上下文

数据面命令（collection、vector、index 等）需要一个活跃的集群上下文。

```bash
# 通过集群 ID 设置（自动解析 endpoint）
zilliz context set --cluster-id <cluster-id>

# 设置时显式指定 endpoint
zilliz context set --cluster-id <cluster-id> --endpoint <url>

# 切换数据库（默认："default"）
zilliz context set --database <db-name>
```

## 查看当前上下文

```bash
zilliz context current
```

## 输出格式

所有 zilliz-cli 命令均支持 `--output json` 以获得结构化、机器可读的输出：

```bash
zilliz cluster list --output json
zilliz collection describe --name <name> --output json
```

可用格式：`json`、`table`、`text`。默认为 `text`。

## 集群类型差异

| 功能 | Free | Serverless | Dedicated |
|---|---|---|---|
| 集合 CRUD | 是 | 是 | 是 |
| 向量搜索/查询 | 是 | 是 | 是 |
| 数据库 创建/删除 | 否 | 否 | 是 |
| 用户/角色管理 | 否 | 受限 | 是 |
| 备份管理 | 否 | 是 | 是 |
| 集群修改 | 否 | 否 | 是 |

---

# 快速开始命令

引导用户完成完整的 Zilliz Cloud CLI 设置：

1. **检查 Python** —— `python3 --version`（需要 3.10+）
2. **安装 CLI** —— `python3 -m pip install --upgrade zilliz-cli`，然后 `zilliz --version`
3. **认证** —— `zilliz auth status`；如果未登录，指导用户在自己的终端中运行 `zilliz login`
4. **列出集群** —— `zilliz cluster list`；如果没有，提议创建一个
5. **设置上下文** —— `zilliz context set --cluster-id <id>`
6. **验证** —— `zilliz context current` 和 `zilliz collection list`

---

# 集群管理

## 列出集群

```bash
zilliz cluster list
zilliz cluster list --page-size 10 --page 1
zilliz cluster list --all
```

## 查看集群详情

```bash
zilliz cluster describe --cluster-id <cluster-id>
```

## 创建集群

```bash
# Serverless（默认）
zilliz cluster create --type serverless --name <name> --project-id <project-id> --region <region-id>

# Free 套餐
zilliz cluster create --type free --name <name> --project-id <project-id> --region <region-id>

# Dedicated
zilliz cluster create --type dedicated \
  --name <name> \
  --project-id <project-id> \
  --region <region-id> \
  --cu-type <cu-type> \
  --cu-size <cu-size>
```

查找可用的 project ID、云服务商和区域：

```bash
zilliz project list
zilliz cluster providers
zilliz cluster regions
zilliz cluster regions --cloud-id <cloud-id>
```

## 删除 / 挂起 / 恢复集群

```bash
zilliz cluster delete --cluster-id <cluster-id>
zilliz cluster suspend --cluster-id <cluster-id>
zilliz cluster resume --cluster-id <cluster-id>
```

## 修改集群

```bash
zilliz cluster modify --cluster-id <cluster-id> --cu-size <new-size>
zilliz cluster modify --cluster-id <cluster-id> --replica <count>
zilliz cluster modify --cluster-id <cluster-id> --body '{"cuSize": 2, "replica": 2}'
```

### 集群指引

- 在创建集群之前，运行 `zilliz cluster providers` 和 `zilliz cluster regions` 帮助用户选择区域。
- 集群创建是**异步**的。执行 `cluster create` 后，使用 `zilliz cluster describe` 轮询，直到状态变为 `RUNNING`。
- 删除集群之前，始终与用户确认——此操作不可逆。
- 创建集群后，建议使用 `zilliz context set --cluster-id <id>` 设置上下文。

---

# 集合管理

所有集合命令均接受可选的 `--database <db-name>` 标志。

## 列出 / 查看集合

```bash
zilliz collection list
zilliz collection list --database <db-name>
zilliz collection describe --name <collection-name>
```

## 创建集合

使用自动 schema 快速创建：

```bash
zilliz collection create --name <name> --dimension <dim>
# 可选：--metric-type COSINE|L2|IP --id-type Int64|VarChar --auto-id true|false
```

使用自定义 schema 进行高级创建：

```bash
zilliz collection create --name <name> --body '{
  "schema": {
    "fields": [
      {"fieldName": "id", "dataType": "Int64", "isPrimary": true},
      {"fieldName": "vector", "dataType": "FloatVector", "elementTypeParams": {"dim": "768"}},
      {"fieldName": "text", "dataType": "VarChar", "elementTypeParams": {"max_length": "1024"}}
    ]
  }
}'
```

## 删除 / 重命名 / 检查是否存在

```bash
zilliz collection drop --name <collection-name>
zilliz collection rename --name <old-name> --new-name <new-name>
zilliz collection rename --name <old-name> --new-name <new-name> --new-database <db-name>
zilliz collection has --name <collection-name>
```

## 加载 / 释放 / 统计

```bash
zilliz collection load --name <collection-name>
zilliz collection release --name <collection-name>
zilliz collection get-stats --name <collection-name>
zilliz collection get-load-state --name <collection-name>
zilliz collection flush --name <collection-name>
zilliz collection compact --name <collection-name>
```

## 集合别名

```bash
zilliz alias create --collection <collection-name> --alias <alias-name>
zilliz alias list --database <db-name>
zilliz alias list --database <db-name> --collection <collection-name>
zilliz alias describe --alias <alias-name>
zilliz alias alter --collection <new-collection-name> --alias <alias-name>
zilliz alias drop --alias <alias-name>
```

### 集合指引

- 询问用例，以推荐维度、度量类型和 schema。
- 删除集合之前，与用户确认——这将删除所有数据。
- 集合必须先加载才能进行搜索或查询。
- 在向量操作之前，使用 `describe` 检查 schema。

---

# 向量操作

所有向量命令均接受可选的 `--database <db-name>` 标志。目标集合必须存在且已加载。

## 向量搜索

```bash
zilliz vector search \
  --collection <collection-name> \
  --data '[[0.1, 0.2, 0.3, ...]]' \
  --limit 10
# 可选：
#   --filter 'age > 20 and status == "active"'
#   --output-fields '["field1", "field2"]'
#   --anns-field <vector-field-name>
```

## 混合搜索

```bash
zilliz vector hybrid-search \
  --collection <collection-name> \
  --search '[
    {"data": [[0.1, 0.2, ...]], "annsField": "dense_vector", "limit": 10},
    {"data": [["search text"]], "annsField": "sparse_vector", "limit": 10}
  ]' \
  --rerank '{"strategy": "rrf", "params": {"k": 60}}' \
  --limit 10
# 可选：--output-fields '["field1", "field2"]'
```

## 查询（基于过滤条件的检索）

```bash
zilliz vector query \
  --collection <collection-name> \
  --filter 'id in [1, 2, 3]' \
  --limit 10
# 可选：--output-fields '["field1", "field2"]'
```

## 按 ID 获取

```bash
zilliz vector get \
  --collection <collection-name> \
  --id '[1, 2, 3]'
# 可选：--output-fields '["field1", "field2"]'
```

## 插入 / Upsert 向量

```bash
zilliz vector insert \
  --collection <collection-name> \
  --data '[
    {"id": 1, "vector": [0.1, 0.2, ...], "text": "hello"},
    {"id": 2, "vector": [0.3, 0.4, ...], "text": "world"}
  ]'

zilliz vector upsert \
  --collection <collection-name> \
  --data '[{"id": 1, "vector": [0.1, ...], "text": "updated"}]'
# 可选：--partition <partition-name>
```

对于大型数据集，从文件读取：

```bash
zilliz vector insert --collection <name> --data "$(cat data.json)"
```

## 删除向量

```bash
zilliz vector delete \
  --collection <collection-name> \
  --filter 'id in [1, 2, 3]'
# 可选：--partition <partition-name>
```

## 过滤表达式语法

| 表达式 | 示例 |
|---|---|
| 比较 | `age > 20` |
| 相等 | `status == "active"` |
| IN 列表 | `id in [1, 2, 3]` |
| AND/OR | `age > 20 and status == "active"` |
| 字符串匹配 | `text like "hello%"` |
| 数组包含 | `tags array_contains "ml"` |

### 向量指引

- 搜索之前，使用 `zilliz collection describe` 检查 schema，确认字段名和维度。
- `--data` 的值必须与集合的向量维度完全一致。
- 对于文本到向量的搜索，用户需要先用嵌入模型将文本转换为向量。
- 对于大型插入操作，建议先将数据写入 JSON 文件。

---

# 索引管理

所有索引命令均接受可选的 `--database <db-name>` 标志。

## 创建索引

```bash
zilliz index create --collection <collection-name> --body '{
  "indexParams": [
    {
      "fieldName": "vector",
      "indexName": "vector_index",
      "metricType": "COSINE",
      "indexType": "AUTOINDEX"
    }
  ]
}'
```

常见索引类型：`AUTOINDEX`（推荐）、`IVF_FLAT`、`IVF_SQ8`、`HNSW`。
常见度量类型：`COSINE`、`L2`、`IP`。

## 列出 / 查看 / 删除索引

```bash
zilliz index list --collection <collection-name>
zilliz index describe --collection <collection-name> --index-name <index-name>
zilliz index drop --collection <collection-name> --index-name <index-name>
```

### 索引指引

- 在 Zilliz Cloud 上，大多数用例推荐使用 `AUTOINDEX`。
- 加载集合进行搜索之前，必须先有索引。
- 创建索引后，提醒用户加载集合。

---

# 数据库管理

## 命令

```bash
zilliz database list
zilliz database create --name <db-name>
zilliz database create --name <db-name> --body '{"properties": {}}'
zilliz database describe --name <db-name>
zilliz database drop --name <db-name>
```

### 数据库指引

- 数据库的创建、查看和删除仅在 **Dedicated** 集群上可用。`database list` 在所有集群类型上都有效。
- 每个集群都有一个 "default" 数据库。
- 删除数据库之前，与用户确认——其中所有集合都将被删除。
- 创建数据库后，建议切换上下文：`zilliz context set --database <db-name>`。

---

# 分区管理

## 命令

```bash
zilliz partition list --collection <collection-name>
zilliz partition create --collection <collection-name> --partition <partition-name>
zilliz partition has --collection <collection-name> --partition <partition-name>
zilliz partition get-stats --collection <collection-name> --partition <partition-name>
zilliz partition load --collection <collection-name> --names '["partition1", "partition2"]'
zilliz partition release --collection <collection-name> --names '["partition1", "partition2"]'
zilliz partition drop --collection <collection-name> --partition <partition-name>
```

### 分区指引

- 每个集合都有一个默认的 `_default` 分区。
- 分区必须先加载才能被搜索。
- 删除分区之前，与用户确认。

---

# 用户与角色管理（RBAC）

仅在 **Dedicated** 集群上可用。

## 用户

```bash
zilliz user list
zilliz user create --user <username> --password <password>
zilliz user describe --user <username>
zilliz user update-password --user <username> --password <old-password> --new-password <new-password>
zilliz user grant-role --user <username> --role <role-name>
zilliz user revoke-role --user <username> --role <role-name>
zilliz user drop --user <username>
```

## 角色

```bash
zilliz role list
zilliz role create --role <role-name>
zilliz role describe --role <role-name>
zilliz role grant-privilege \
  --role <role-name> \
  --object-type <Collection|Global|Database> \
  --object-name <name-or-*> \
  --privilege <privilege-name>
zilliz role revoke-privilege \
  --role <role-name> \
  --object-type <Collection|Global|Database> \
  --object-name <name-or-*> \
  --privilege <privilege-name>
zilliz role drop --role <role-name>
```

常见权限：
- Collection：`Search`、`Query`、`Insert`、`Delete`、`CreateIndex`、`DropCollection`
- Global：`CreateCollection`、`All`
- Database：`ListCollections`

### RBAC 指引

- 内置角色：`admin`（完全访问）、`public`（默认无权限）。
- 建议的工作流：创建角色 → 授予权限 → 创建用户 → 分配角色。
- 使用 `*` 作为 object-name，可对该类型的所有对象授予权限。

---

# 备份管理

无需集群上下文——备份操作直接使用 `--cluster-id`。

## 创建备份

```bash
# 整个集群的备份
zilliz backup create --cluster-id in01-xxxxxxxxxxxx

# 集合级别的备份
zilliz backup create --cluster-id in01-xxxxxxxxxxxx --database default --collection my_col
```

## 列出 / 查看 / 删除备份

```bash
zilliz backup list
zilliz backup list --cluster-id <cluster-id>
zilliz backup list --creation-method manual   # 或：auto
zilliz backup list --backup-type CLUSTER      # 或：COLLECTION
zilliz backup describe --cluster-id <cluster-id> --backup-id <backup-id>
zilliz backup delete --cluster-id <cluster-id> --backup-id <backup-id>
```

## 导出备份

```bash
zilliz backup export \
  --cluster-id <cluster-id> \
  --backup-id <backup-id> \
  --integration-id <integration-id> \
  --directory <path>
```

## 恢复到新集群

```bash
zilliz backup restore-cluster \
  --cluster-id <source-cluster-id> \
  --backup-id <backup-id> \
  --project-id <project-id> \
  --name <new-cluster-name> \
  --cu-size <size> \
  --collection-status LOADED
```

## 恢复特定集合

```bash
zilliz backup restore-collection \
  --cluster-id <source-cluster-id> \
  --backup-id <backup-id> \
  --dest-cluster-id <destination-cluster-id> \
  --body '{"collections": [{"source": "col1", "target": "col1_restored"}]}'
```

## 备份策略

```bash
zilliz backup describe-policy --cluster-id <cluster-id>

# 启用每日备份
zilliz backup update-policy --cluster-id in01-xxxx --auto-backup true --frequency daily --start-time 02:00 --retention-days 7

# 在周一/周三/周五启用备份
zilliz backup update-policy --cluster-id in01-xxxx --auto-backup true --frequency 1,3,5 --start-time 03:00-05:00 --retention-days 14

# 禁用自动备份
zilliz backup update-policy --cluster-id in01-xxxx --auto-backup false
```

### 备份指引

- 删除备份之前，与用户确认——此操作不可逆。
- 解释区别：集群恢复 = 新集群，集合恢复 = 恢复到现有集群。
- 为生产集群建议设置备份策略。

---

# 数据导入

目标集合必须已存在于目标集群上。

## 命令

```bash
# 启动导入任务
zilliz import start \
  --cluster-id <cluster-id> \
  --collection <collection-name> \
  --body '{
    "files": [["s3://bucket/path/to/file.parquet"]],
    "options": {}
  }'

# 列出导入任务
zilliz import list --cluster-id <cluster-id>
zilliz import list --cluster-id <cluster-id> --database <db-name>

# 检查导入状态
zilliz import status --cluster-id <cluster-id> --job-id <job-id>
```

支持的文件格式：Parquet、JSON、CSV。

### 导入指引

- 导入任务异步运行——使用 `import status` 跟踪进度。
- 数据文件必须能从 Zilliz Cloud 访问（例如，已配置集成的 S3、GCS）。
- 集合 schema 必须与数据文件结构匹配。

---

# 账单

需要 OAuth 登录（非 API Key 模式）。

## 命令

```bash
# 用量
zilliz billing usage --last 7d
zilliz billing usage --month this
zilliz billing usage --month last
zilliz billing usage --month 2026-01
zilliz billing usage --start 2026-01-01 --end 2026-01-31

# 发票
zilliz billing invoices
zilliz billing invoices --all
zilliz billing invoices --invoice-id inv-xxxxxxxxxxxx

# 绑定信用卡（指导用户在自己的终端中运行）
zilliz billing bind-card --card-number <number> --exp-month <1-12> --exp-year <year> --cvc <code>
```

### 账单指引

- `bind-card` 命令处理敏感的卡片数据——务必指导用户在自己的终端中运行。

---

# 项目与区域管理

## 项目

```bash
zilliz project list
zilliz project describe --project-id <project-id>
zilliz project create --name <project-name> --plan <Free|Serverless|Standard|Enterprise>
zilliz project upgrade --project-id <project-id> --plan <Serverless|Standard|Enterprise>
```

## 卷（Volumes）

```bash
zilliz volume create --project-id <project-id> --region <region-id> --name <volume-name>
zilliz volume list --project-id <project-id>
zilliz volume delete --name <volume-name>
```

---

# 监控与状态

## 状态概览工作流

当用户询问状态时，收集并呈现：

1. `zilliz context current --output json`
2. `zilliz cluster describe --cluster-id <id> --output json`
3. `zilliz database list --output json`
4. `zilliz collection list --output json`
5. 对每个集合：`zilliz collection get-stats --name <name> --output json` 和 `zilliz collection get-load-state --name <name> --output json`

呈现为：

**Cluster:** \<name\> (\<cluster-id\>)
**Status:** RUNNING | **Region:** \<region\> | **Plan:** \<plan\>
**Database:** \<current-db\>

**Collections:**

| Collection | Rows | Load State |
|---|---|---|
| my_collection | 10,000 | Loaded |

---

# 通用指引

- 在执行命令前，始终检查前置条件（CLI 已安装、已登录、已设置上下文）。
- 切勿在 AI 代理内运行 `zilliz login`、`zilliz configure` 或 `zilliz auth switch`——它们需要交互式输入。
- 切勿要求用户将 API 密钥粘贴到聊天中——引导他们在自己的终端中配置凭据。
- 在任何破坏性操作（删除集群、删除集合、删除数据库、删除备份）之前，始终与用户确认。
- 以编程方式解析结果时使用 `--output json`，然后格式化为可读的摘要。
- 当命令因权限错误失败时，先检查集群类型。
- 当命令意外失败时，考虑是否可能是集群类型或认证模式导致的。
