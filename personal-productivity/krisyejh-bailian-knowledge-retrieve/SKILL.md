---
name: bailian-knowledgebase-retrieve
description: 百联知识库（由阿里巴巴 ModelStdio 提供）提供检索托管知识库中已矢量化的任何专有数据。它返回法学硕士的多文档、简洁的知识库检索结果。
homepage: https://bailian.console.aliyun.com/cn-beijing?tab=app#/knowledge-base
metadata: {"clawdbot":{"emoji":"🔍","requires":{"bins":["python3"],"env":["DASHSCOPE_API_KEY","KNOWLEDGEBASE_ID"]},"primaryEnv":"DASHSCOPE_API_KEY"}}
---

# Bailian KnowledgeBase Retrieve

Vector-based hosted KnowledgeBase with Bailian Embedding/Rerank API. Designed for AI agents and chatbots - returns clean, relevant content in your proprietary datahub.

## Retrieve(Search)

```bash
python3 {baseDir}/scripts/retrieve.py "query"
python3 {baseDir}/scripts/retrieve.py "query" 3
```

## Options

- `<count>`: Number of results (default: 5, max: 20)
- `<query>`: User Query for KB Retrieval
