# Deeplake Agent Skills

Agent skills for working with [Deeplake](https://deeplake.ai), the GPU database.

## Installation

```bash
npx skills add activeloopai/deeplake-skills
```

## Available Skills

| Skill                | Description                                                                                                                                         |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| **deeplake-managed** | SDK for ingesting data into Deeplake managed tables (Python & Node.js/TypeScript). Use when users want to store, ingest, or query data in Deeplake. |

## Usage

Once installed, the skill is automatically available. The agent will use it when it detects tasks related to Deeplake data ingestion, querying, or management.

Example prompts:
- "Ingest these video files into Deeplake"
- "Create a Deeplake table with embeddings"
- "Query my Deeplake dataset for similar vectors"
- "Set up a PyTorch DataLoader from my Deeplake table"
- "Ingest COCO detection data into Deeplake using Node.js"

## Skill Structure

```
skills/
  deeplake-managed/
    SKILL.md        # Main agent instructions (Python + Node.js)
    reference.md    # pg_deeplake SQL reference (vector search, BM25, hybrid search)
    examples.md     # End-to-end workflow examples (Python + Node.js)
    formats.md      # Custom format classes for ingestion (Python + Node.js)
```

## License

MIT

---

## 中文说明

# Deeplake Agent Skills

用于配合 [Deeplake](https://deeplake.ai)（GPU 数据库）工作的 Agent 技能。

## 安装

```bash
npx skills add activeloopai/deeplake-skills
```

## 可用技能

| 技能                 | 描述                                                                                                                                                |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------- |
| **deeplake-managed** | 用于将数据摄取到 Deeplake 托管表的 SDK（Python 与 Node.js/TypeScript）。当用户希望在 Deeplake 中存储、摄取或查询数据时使用。 |

## 用法

安装后，该技能会自动可用。当代理检测到与 Deeplake 数据摄取、查询或管理相关的任务时，便会使用它。

示例提示词：
- “将这些视频文件摄取到 Deeplake 中”
- “创建一个带有 embeddings 的 Deeplake 表”
- “在我的 Deeplake 数据集中查询相似向量”
- “从我的 Deeplake 表设置一个 PyTorch DataLoader”
- “使用 Node.js 将 COCO 检测数据摄取到 Deeplake 中”

## 技能结构

```
skills/
  deeplake-managed/
    SKILL.md        # Main agent instructions (Python + Node.js)
    reference.md    # pg_deeplake SQL reference (vector search, BM25, hybrid search)
    examples.md     # End-to-end workflow examples (Python + Node.js)
    formats.md      # Custom format classes for ingestion (Python + Node.js)
```

## 许可证

MIT
