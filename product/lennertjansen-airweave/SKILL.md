---
name: airweave
description: |
  跨用户应用程序的 AI 代理的上下文检索层。从 Airweave 集合中搜索和检索上下文。 Airweave 索引并同步来自用户应用程序的数据，以实现 AI 代理的最佳上下文检索。支持语义、关键字和代理搜索。当用户在连接的应用程序（Slack、GitHub、Notion、Jira、Confluence、Google Drive、Salesforce、Linear、SharePoint、Stripe 等）中询问其数据、需要从其工作区查找文档或信息、希望根据其公司数据获得答案或需要您检查应用程序数据的上下文以完成任务时使用。
description_en: "Context retrieval layer for AI agents across user applications. Search and retrieve context from Airweave collections. Airweave indexes and syncs data from user applications for optimal context retrieval by AI agents. Supports semantic, keyword, and agentic search. Use when the user asks about their data in connected applications (Slack, GitHub, Notion, Jira, Confluence, Google Drive, Salesforce, Linear, SharePoint, Stripe, etc.), needs to find documents or information from their workspace, wants answers based on their company data, or needs you to check application data context to complete a task."
description_ar: "طبقة استرجاع السياق لوكلاء الذكاء الاصطناعي عبر تطبيقات المستخدمين. ابحث عن السياق واسترجعه من مجموعات Airweave. تفهرس Airweave بيانات تطبيقات المستخدمين وتزامنها لتحقيق أفضل استرجاع للسياق لوكلاء الذكاء الاصطناعي. تدعم البحث الدلالي والكلمات المفتاحية والبحث الوكيلي. يُستخدم عندما يسأل المستخدم عن بياناته في التطبيقات المتصلة (Slack و GitHub وNotion وJira وConfluence وGoogle Drive وSalesforce وLinear وSharePoint وStripe وغيرها)، أو يحتاج إلى العثور على مستندات أو معلومات من مساحة عمله، أو يريد إجابات مبنية على بيانات شركته، أو يحتاج منك إلى فحص سياق بيانات التطبيقات لإنجاز مهمة."
description_ms: "Lapisan pengambilan konteks untuk agen AI merentas aplikasi pengguna. Cari dan ambil konteks daripada koleksi Airweave. Airweave mengindeks dan menyegerakkan data daripada aplikasi pengguna untuk pengambilan konteks optimum agen AI. Menyokong carian semantik, kata kunci dan agen. Gunakan apabila pengguna bertanya tentang data mereka dalam aplikasi yang disambungkan (Slack, GitHub, Notion, Jira, Confluence, Google Drive, Salesforce, Linear, SharePoint, Stripe, dll.), perlu mencari dokumen atau maklumat daripada Ruang Kerja mereka, mahukan jawapan berdasarkan data syarikat mereka atau memerlukan anda menyemak konteks data aplikasi untuk menyelesaikan tugas."
description_vi: "Lớp truy xuất ngữ cảnh cho tác nhân AI xuyên ứng dụng người dùng. Tìm kiếm và truy xuất ngữ cảnh từ bộ sưu tập Airweave. Airweave lập chỉ mục và đồng bộ dữ liệu từ ứng dụng người dùng để truy xuất ngữ cảnh tối ưu cho tác nhân AI. Hỗ trợ tìm kiếm ngữ nghĩa, từ khóa và tác nhân. Dùng khi người dùng hỏi về dữ liệu của họ trong các ứng dụng được kết nối (Slack, GitHub, Notion, Jira, Confluence, Google Drive, Salesforce, Linear, SharePoint, Stripe, v.v.), cần tìm tài liệu hoặc thông tin từ Không gian làm việc của họ, muốn câu trả lời dựa trên dữ liệu công ty hoặc cần bạn kiểm tra ngữ cảnh dữ liệu ứng dụng để hoàn thành nhiệm vụ."
metadata: {"clawdbot":{"requires":{"bins":["python3"],"env":["AIRWEAVE_API_KEY","AIRWEAVE_COLLECTION_ID"]},"primaryEnv":"AIRWEAVE_API_KEY"}}
---

# Airweave Search

Search and retrieve context from Airweave collections using the search script at `{baseDir}/scripts/search.py`.

## When to Search

**Search when the user:**
- Asks about data in their connected apps ("What did we discuss in Slack about...")
- Needs to find documents, messages, issues, or records
- Asks factual questions about their workspace ("Who is responsible for...", "What's our policy on...")
- References specific tools by name ("in Notion", "on GitHub", "in Jira")
- Needs recent information you don't have in your training
- Needs you to check app data for context ("check our Notion docs", "look at the Jira ticket")

**Don't search when:**
- User asks general knowledge questions (use your training)
- User already provided all needed context in the conversation
- The question is about Airweave itself, not data within it

## Query Formulation

Turn user intent into effective search queries:

| User Says | Search Query |
|-----------|--------------|
| "What did Sarah say about the launch?" | "Sarah product launch" |
| "Find the API documentation" | "API documentation" |
| "Any bugs reported this week?" | "bug report issues" |
| "What's our refund policy?" | "refund policy customer" |

**Tips:**
- Use natural language — Airweave uses semantic search
- Include context — "pricing feedback" beats just "pricing"
- Be specific but not too narrow
- Skip filler words like "please find", "can you search for"

## Running a Search

Execute the search script:

```bash
python3 {baseDir}/scripts/search.py "your search query"
```

**Optional parameters:**
- `--limit N` — Max results (default: 20)
- `--temporal N` — Temporal relevance 0-1 (default: 0, use 0.7+ for "recent", "latest")
- `--strategy TYPE` — Retrieval strategy: hybrid, semantic, keyword (default: hybrid)
- `--raw` — Return raw results instead of AI-generated answer
- `--expand` — Enable query expansion for broader results
- `--rerank / --no-rerank` — Toggle LLM reranking (default: on)

**Examples:**

```bash
# Basic search
python3 {baseDir}/scripts/search.py "customer feedback pricing"

# Recent conversations
python3 {baseDir}/scripts/search.py "product launch updates" --temporal 0.8

# Find specific document
python3 {baseDir}/scripts/search.py "API authentication docs" --strategy keyword

# Get raw results for exploration
python3 {baseDir}/scripts/search.py "project status" --limit 30 --raw

# Broad search with query expansion
python3 {baseDir}/scripts/search.py "onboarding" --expand
```

## Handling Results

**Interpreting scores:**
- 0.85+ → Highly relevant, use confidently
- 0.70-0.85 → Likely relevant, use with context
- 0.50-0.70 → Possibly relevant, mention uncertainty
- Below 0.50 → Weak match, consider rephrasing

**Presenting to users:**
1. Lead with the answer — don't start with "I found 5 results"
2. Cite sources — mention where info came from ("According to your Slack conversation...")
3. Synthesize — combine relevant parts into a coherent response
4. Acknowledge gaps — if results don't fully answer, say so

## Handling No Results

If search returns nothing useful:
1. Broaden the query — remove specific terms
2. Try different phrasing — use synonyms
3. Increase limit — fetch more results
4. Ask for clarification — user might have more context

## Parameter Reference

See [PARAMETERS.md](references/PARAMETERS.md) for detailed parameter guidance.

## Examples

See [EXAMPLES.md](references/EXAMPLES.md) for complete search scenarios.
