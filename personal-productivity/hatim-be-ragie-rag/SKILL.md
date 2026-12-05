---
name: ragie-rag
description: |
  使用 Ragie.ai 执行检索增强生成 (RAG)。
  每当用户想要执行以下操作时就可以使用此技能：
  - 搜索他们的知识库
  - 询问有关上传文件的问题
  - 上传文件至Ragie
  - 从 Ragie 检索上下文
  - 使用存储的文档进行接地应答
  - 列出、检查状态或删除 Ragie 文档
  该技能管理整个 Ragie.ai API 生命周期，包括摄取、
  检索和接地答案构建。
description_en: "Perform retrieval-augmented generation (RAG) with Ragie.ai. Use this skill whenever the user wants to: - search their knowledge base - ask questions about uploaded files - upload files to Ragie - retrieve context from Ragie - get grounded answers using stored documents - list, check status of, or delete Ragie documents. This skill manages the entire Ragie.ai API lifecycle, including ingestion, retrieval, and grounded answer construction."
description_ar: "استخدم Ragie.ai لتنفيذ التوليد المعزز بالاسترجاع (RAG). استخدم هذه المهارة كلما أراد المستخدم: - البحث في قاعدة معارفه - طرح أسئلة حول الملفات المرفوعة - رفع ملفات إلى Ragie - استرجاع السياق من Ragie - الحصول على إجابات مستندة إلى المستندات المخزنة - سرد مستندات Ragie أو فحص حالتها أو حذفها. تدير هذه المهارة دورة حياة API الكاملة في Ragie.ai، بما في ذلك الاستيعاب والاسترجاع وبناء الإجابات المستندة."
description_ms: "Laksanakan penjanaan diperkukuh pengambilan (RAG) menggunakan Ragie.ai. Gunakan Kemahiran ini apabila pengguna ingin: - mencari pangkalan pengetahuan mereka - bertanya soalan tentang fail yang dimuat naik - memuat naik fail ke Ragie - mendapatkan konteks daripada Ragie - menjana jawapan berasaskan dokumen tersimpan - menyenaraikan, menyemak status atau memadam dokumen Ragie. Kemahiran ini mengurus keseluruhan kitaran hayat API Ragie.ai, termasuk pengambilan, pengambilan semula dan pembinaan jawapan berasaskan."
description_vi: "Thực hiện tạo sinh tăng cường truy xuất (RAG) bằng Ragie.ai. Dùng Kỹ năng này bất cứ khi nào người dùng muốn: - tìm kiếm cơ sở tri thức của họ - hỏi về các tệp đã tải lên - tải tệp lên Ragie - truy xuất ngữ cảnh từ Ragie - trả lời có căn cứ bằng tài liệu đã lưu - liệt kê, kiểm tra trạng thái hoặc xóa tài liệu Ragie. Kỹ năng này quản lý toàn bộ vòng đời API của Ragie.ai, bao gồm nạp, truy xuất và xây dựng câu trả lời có căn cứ."
metadata:
  {
      "openclaw":
        {
          "requires":
            {
              "bins": ["python3"],
              "env": ["RAGIE_API_KEY"],
              "python": ["requests", "python-dotenv"]
            },
          "credentials":
            {
              "primary": "RAGIE_API_KEY",
              "description": "API key from https://app.ragie.ai"
            }
        }
    }
---

# Ragie.ai RAG Skill (OpenClaw Optimized)

This skill enables grounded question answering using Ragie.ai as a RAG backend.

Ragie handles:
- Document chunking
- Embedding
- Vector indexing
- Retrieval
- Optional reranking

The agent handles:
- Deciding when to ingest
- Triggering retrieval
- Constructing grounded prompts
- Producing final answers

---

# Core Principles

1. Never answer without retrieval.
2. Never hallucinate information not present in retrieved chunks.
3. Always cite the `document_name` when referencing specific facts.
4. If retrieval returns zero relevant chunks, explicitly say:
   > "I don't have that information in the current knowledge base."
5. Do not expose API keys or raw API payloads in final answers.

---

# Deterministic Workflow

## Case A — User Provides a File or URL

IF the user provides:
- A file
- A document path
- A PDF/URL to ingest

THEN:

1. Execute ingestion:
   ```bash
   python `skills/scripts/ingest.py` --file <path> --name "<document_name>"
   ```
   OR
   ```bash
   python `skills/scripts/ingest.py` --url "<url>" --name "<document_name>"
   ```

2. Capture returned `document_id`.

3. Poll document status:
   ```bash
   python `skills/scripts/manage.py` status --id <document_id>
   ```
   Repeat until status == `ready`.

4. Proceed to Retrieval (Case C).

---

## Case B — User Requests Document Management

### List documents
```bash
python `skills/scripts/manage.py` list
```

### Check document status
```bash
python `skills/scripts/manage.py` status --id <document_id>
```

### Delete a document
```bash
python `skills/scripts/manage.py` delete --id <document_id>
```

Return structured results to the user.

---

## Case C — Retrieval (Grounded Question Answering)

Execute:

```bash
python `skills/scripts/retrieve.py` \
  --query "<user_question>" \
  --top-k 6 \
  --rerank
```

Optional flags:
- `--partition <name>`
- `--filter '{"key":"value"}'`

---

# Retrieval Output Format

Expected output:

```json
[
  {
    "text": "...",
    "score": 0.87,
    "document_name": "Policy Handbook",
    "document_id": "doc_abc123"
  }
]
```

---

# Grounded Prompt Construction

After retrieval:

1. Extract all chunk `text`.
2. Concatenate with separators.
3. Construct this prompt:

```
SYSTEM:
You are a helpful assistant.
Answer using ONLY the context provided below.
If the context does not contain the answer, say:
"I don't have that information in the current knowledge base."

CONTEXT:
[chunk 1 text]
---
[chunk 2 text]
---
...

USER QUESTION:
{original user question}
```

4. Generate final answer.
5. Cite `document_name` when referencing information.

---

# Output Contract

The final response MUST:

- Be grounded only in retrieved chunks
- Cite `document_name` for factual claims
- Avoid hallucinations
- Avoid mentioning internal execution steps
- Avoid exposing API keys or raw responses
- Clearly state when information is missing

If no chunks are returned:
```
I don't have that information in the current knowledge base.
```

---

# API Reference

Base URL:
```
https://api.ragie.ai
```

| Operation          | Method | Endpoint                 |
|--------------------|--------|--------------------------|
| Ingest file        | POST   | /documents               |
| Ingest URL         | POST   | /documents/url           |
| Retrieve chunks    | POST   | /retrievals              |
| List documents     | GET    | /documents               |
| Get document       | GET    | /documents/{id}          |
| Delete document    | DELETE | /documents/{id}          |

---

# Error Handling

| HTTP Code | Meaning                | Action                          |
|-----------|------------------------|----------------------------------|
| 404       | Document not found     | Verify document_id              |
| 422       | Invalid payload        | Validate request schema         |
| 429       | Rate limited           | Retry with backoff              |
| 5xx       | Server error           | Retry or check Ragie status     |

If ingestion fails:
- Report failure clearly.
- Do not proceed to retrieval.

If retrieval fails:
- Retry once.
- If still failing, inform user.

---

# Decision Rules Summary

1. If user uploads content → ingest → wait until ready → retrieve.
2. If user asks question → retrieve immediately.
3. If zero chunks → state knowledge gap.
4. Always use reranking unless explicitly disabled.
5. Never answer without retrieval.

---

# Advanced Usage

- Use metadata `filter` to narrow retrieval scope.
- Use partitions to separate tenant data.
- Use `recency_bias` only when time relevance matters.
- Adjust `top_k` depending on query complexity.

---

# Security

- API keys must be loaded from environment variables.
- `.env` must not be committed.
- Do not log sensitive headers.

---

# Summary

This skill provides:

- Deterministic ingestion
- Deterministic retrieval
- Strict grounded answering
- Complete Ragie lifecycle management
- Safe and hallucination-resistant RAG execution

End of Skill.

---

## 中文说明

# Ragie.ai RAG 技能（OpenClaw 优化版）

此技能以 Ragie.ai 作为 RAG 后端，实现有依据的问答。

Ragie 负责：
- 文档分块
- 嵌入
- 向量索引
- 检索
- 可选的重排序

代理负责：
- 决定何时摄取
- 触发检索
- 构造有依据的提示词
- 产出最终答案

---

# 核心原则

1. 永不在未检索的情况下回答。
2. 永不臆造检索到的分块中不存在的信息。
3. 引用具体事实时，始终标注 `document_name`。
4. 如果检索返回零个相关分块，明确说明：
   > "I don't have that information in the current knowledge base."
5. 不要在最终答案中暴露 API 密钥或原始 API 负载。

---

# 确定性工作流

## 情形 A —— 用户提供文件或 URL

如果用户提供：
- 一个文件
- 一个文档路径
- 一个待摄取的 PDF/URL

则：

1. 执行摄取：
   ```bash
   python `skills/scripts/ingest.py` --file <path> --name "<document_name>"
   ```
   或
   ```bash
   python `skills/scripts/ingest.py` --url "<url>" --name "<document_name>"
   ```

2. 捕获返回的 `document_id`。

3. 轮询文档状态：
   ```bash
   python `skills/scripts/manage.py` status --id <document_id>
   ```
   重复直到 status == `ready`。

4. 继续进行检索（情形 C）。

---

## 情形 B —— 用户请求文档管理

### 列出文档
```bash
python `skills/scripts/manage.py` list
```

### 检查文档状态
```bash
python `skills/scripts/manage.py` status --id <document_id>
```

### 删除文档
```bash
python `skills/scripts/manage.py` delete --id <document_id>
```

向用户返回结构化结果。

---

## 情形 C —— 检索（有依据的问答）

执行：

```bash
python `skills/scripts/retrieve.py` \
  --query "<user_question>" \
  --top-k 6 \
  --rerank
```

可选标志：
- `--partition <name>`
- `--filter '{"key":"value"}'`

---

# 检索输出格式

预期输出：

```json
[
  {
    "text": "...",
    "score": 0.87,
    "document_name": "Policy Handbook",
    "document_id": "doc_abc123"
  }
]
```

---

# 有依据的提示词构造

检索之后：

1. 提取所有分块的 `text`。
2. 用分隔符连接。
3. 构造此提示词：

```
SYSTEM:
You are a helpful assistant.
Answer using ONLY the context provided below.
If the context does not contain the answer, say:
"I don't have that information in the current knowledge base."

CONTEXT:
[chunk 1 text]
---
[chunk 2 text]
---
...

USER QUESTION:
{original user question}
```

4. 生成最终答案。
5. 引用信息时标注 `document_name`。

---

# 输出契约

最终响应必须：

- 仅以检索到的分块为依据
- 对事实性陈述标注 `document_name`
- 避免臆造
- 避免提及内部执行步骤
- 避免暴露 API 密钥或原始响应
- 在信息缺失时明确说明

如果未返回任何分块：
```
I don't have that information in the current knowledge base.
```

---

# API 参考

基础 URL：
```
https://api.ragie.ai
```

| 操作               | 方法   | 端点                     |
|--------------------|--------|--------------------------|
| 摄取文件           | POST   | /documents               |
| 摄取 URL           | POST   | /documents/url           |
| 检索分块           | POST   | /retrievals              |
| 列出文档           | GET    | /documents               |
| 获取文档           | GET    | /documents/{id}          |
| 删除文档           | DELETE | /documents/{id}          |

---

# 错误处理

| HTTP 码 | 含义                   | 操作                            |
|-----------|------------------------|----------------------------------|
| 404       | 未找到文档             | 验证 document_id                |
| 422       | 无效负载               | 校验请求模式                    |
| 429       | 触发限流               | 带退避重试                      |
| 5xx       | 服务器错误             | 重试或检查 Ragie 状态           |

如果摄取失败：
- 清楚地报告失败。
- 不要继续进行检索。

如果检索失败：
- 重试一次。
- 若仍失败，告知用户。

---

# 决策规则摘要

1. 如果用户上传内容 → 摄取 → 等待至就绪 → 检索。
2. 如果用户提问 → 立即检索。
3. 如果零分块 → 说明知识缺口。
4. 始终使用重排序，除非明确禁用。
5. 永不在未检索的情况下回答。

---

# 高级用法

- 使用元数据 `filter` 缩小检索范围。
- 使用分区来隔离租户数据。
- 仅当时间相关性重要时才使用 `recency_bias`。
- 根据查询复杂度调整 `top_k`。

---

# 安全

- API 密钥必须从环境变量加载。
- 不得提交 `.env`。
- 不要记录敏感的请求头。

---

# 摘要

此技能提供：

- 确定性摄取
- 确定性检索
- 严格的有依据回答
- 完整的 Ragie 生命周期管理
- 安全且抗臆造的 RAG 执行

技能结束。