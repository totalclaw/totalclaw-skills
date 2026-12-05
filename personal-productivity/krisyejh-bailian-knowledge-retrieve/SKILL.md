---
name: bailian-knowledgebase-retrieve
description: 百联知识库（由阿里巴巴 ModelStdio 提供）提供检索托管知识库中已矢量化的任何专有数据。它返回法学硕士的多文档、简洁的知识库检索结果。
description_en: "Bailian Knowledge Base (provided by Alibaba ModelStdio) provides retrieval of any proprietary data that has been vectorized in the hosted knowledge base. It returns multi-document, concise knowledge base search results for LL.M."
description_ar: "توفر قاعدة معارف Bailian (المقدمة من Alibaba ModelStdio) إمكانية استرجاع أي بيانات خاصة تم توجيهها في قاعدة المعرفة المستضافة. يقوم بإرجاع نتائج بحث موجزة ومتعددة المستندات في قاعدة المعرفة لـ LL.M."
description_ms: "Pangkalan pengetahuan Bailian (disediakan oleh Alibaba ModelStdio) menyediakan carian mana-mana data proprietari yang telah divektorkan dalam pangkalan pengetahuan terurus. Ia mengembalikan hasil carian pangkalan pengetahuan berbilang dokumen yang ringkas untuk LLM."
description_vi: "Cơ sở tri thức Bailian (do Alibaba ModelStdio cung cấp) cung cấp khả năng truy xuất mọi dữ liệu độc quyền đã được vector hóa trong cơ sở tri thức được lưu trữ. Nó trả về kết quả truy xuất cơ sở tri thức đa tài liệu, súc tích cho LLM."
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
