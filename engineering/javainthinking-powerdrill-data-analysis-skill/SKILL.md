---
name: powerdrill-data-analysis
description: |
  当用户想要使用 Powerdrill 分析、探索、可视化或查询数据时，应该使用此技能。涵盖列出、创建和删除数据集；上传本地文件作为数据源；创建分析会话；运行自然语言数据分析查询；并检索图表、表格和见解。触发诸如“分析我的数据”、“查询我的数据集”、“上传此文件进行分析”、“列出我的数据集”、“创建数据集”、“可视化销售趋势”、“继续我之前的分析”、“删除此数据集”或任何提及 Powerdrill 的数据探索任务等请求。
description_en: >-
  This skill should be used when the user wants to analyze, explore, visualize, or query data with Powerdrill. Covers listing, creating, and deleting datasets; uploading local files as data sources; creating analysis sessions; running natural language data analysis queries; and retrieving charts, tables, and insights. Triggers on requests such as "analyze my data", "query my dataset", "upload this file for analysis", "list my datasets", "create a dataset", "visualize sales trends", "continue my previous analysis", "delete this dataset", or any data exploration task mentioning Powerdrill.
description_ar: >-
  يجب استخدام هذه المهارة عندما يريد المستخدم تحليل البيانات أو استكشافها أو تصورها أو الاستعلام عنها باستخدام Powerdrill. تغطي إدراج مجموعات البيانات وإنشاءها وحذفها؛ رفع الملفات المحلية كمصادر بيانات؛ إنشاء جلسات تحليل؛ تشغيل استعلامات تحليل البيانات باللغة الطبيعية؛ واسترداد المخططات والجداول والرؤى. تُفعَّل عند طلبات مثل "حلّل بياناتي" أو "استعلم عن مجموعة بياناتي" أو "ارفع هذا الملف للتحليل" أو "اعرض مجموعات بياناتي" أو "أنشئ مجموعة بيانات" أو "تصوّر اتجاهات المبيعات" أو "تابع تحليلي السابق" أو "احذف مجموعة البيانات هذه" أو أي مهمة استكشاف بيانات تذكر Powerdrill.
description_ms: >-
  Apabila pengguna ingin menganalisis, meneroka, menggambarkan atau membuat pertanyaan data menggunakan Powerdrill, gunakan Kemahiran ini. Merangkumi penyenaraian, penciptaan dan pemadaman set data; memuat naik fail tempatan sebagai sumber data; mencipta Sesi analisis; menjalankan pertanyaan analisis data bahasa semula jadi; dan mendapatkan semula carta, jadual dan pandangan. Mencetuskan permintaan seperti "analisis data saya", "pertanyaan set data saya", "muat naik fail ini untuk analisis", "senaraikan set data saya", "cipta set data", "gambarkan trend jualan", "teruskan analisis saya sebelum ini", "padam set data ini" atau mana-mana tugasan penerokaan data yang menyebut Powerdrill.
description_vi: >-
  Khi người dùng muốn sử dụng Powerdrill để phân tích, khám phá, trực quan hóa hoặc truy vấn dữ liệu, nên sử dụng Kỹ năng này. Bao gồm liệt kê, tạo và xóa tập dữ liệu; tải tệp cục bộ làm nguồn dữ liệu; tạo Phiên phân tích; chạy truy vấn phân tích dữ liệu ngôn ngữ tự nhiên; và truy xuất biểu đồ, bảng và thông tin chi tiết. Kích hoạt các yêu cầu như "phân tích dữ liệu của tôi", "truy vấn tập dữ liệu của tôi", "tải tệp này để phân tích", "liệt kê tập dữ liệu của tôi", "tạo tập dữ liệu", "trực quan hóa xu hướng bán hàng", "tiếp tục phân tích trước đó của tôi", "xóa tập dữ liệu này" hoặc bất kỳ nhiệm vụ khám phá dữ liệu nào đề cập đến Powerdrill.
license: MIT
compatibility: claude
metadata:
  audience: human
  workflow: powerdrill
---

# Powerdrill Data Analysis Skill

Analyze data using the Powerdrill API via the Python client at `scripts/powerdrill_client.py`. All operations use the Powerdrill REST API v2 (`https://ai.data.cloud/api`).

## Prerequisites & Setup

Before using any Powerdrill functions, the user must have:

1. **A Powerdrill Teamspace** - Created by following: https://www.youtube.com/watch?v=I-0yGD9HeDw
2. **API Credentials** - Obtained by following: https://www.youtube.com/watch?v=qs-GsUgjb1g

Set these environment variables before running any script:

```bash
export POWERDRILL_USER_ID="your_user_id"
export POWERDRILL_PROJECT_API_KEY="your_project_api_key"
```

The only Python dependency is `requests`. Install with: `pip install requests`

If a call fails with an authentication error, verify the two environment variables are set and the API key is valid.

## How to Use

Import the client module and call functions directly. All functions read credentials from the environment automatically.

```python
import sys
sys.path.insert(0, "/absolute/path/to/scripts")  # adjust to actual location
from powerdrill_client import *
```

Or run via CLI:

```bash
python scripts/powerdrill_client.py <command> [args]
```

## Available Functions

### Datasets

#### `list_datasets(page_number=1, page_size=10, search=None) -> dict`
List datasets in the user's account. Typically the first step in any workflow.

```python
result = list_datasets(search="sales")
for ds in result["data"]["records"]:
    print(ds["id"], ds["name"])
```

#### `create_dataset(name, description="") -> dict`
Create a new empty dataset. Returns `{"data": {"id": "dset-..."}}`.

```python
ds = create_dataset("Q4 Sales Data", "Quarterly sales analysis")
dataset_id = ds["data"]["id"]
```

#### `get_dataset_overview(dataset_id) -> dict`
Get dataset summary, exploration questions, and keywords. Use after data sources are synced.

```python
overview = get_dataset_overview(dataset_id)
print(overview["data"]["summary"])
for q in overview["data"]["exploration_questions"]:
    print(f"  - {q}")
```

#### `get_dataset_status(dataset_id) -> dict`
Check how many data sources are synced/syncing/invalid.

```python
status = get_dataset_status(dataset_id)
# status["data"] = {"synched_count": 3, "synching_count": 0, "invalid_count": 0}
```

#### `delete_dataset(dataset_id) -> dict`
Permanently delete a dataset and all its data sources. **Irreversible** - always confirm with the user first.

### Data Sources

#### `list_data_sources(dataset_id, page_number=1, page_size=10, status=None) -> dict`
List files within a dataset. Filter by status: `synched`, `synching`, `invalid`.

```python
sources = list_data_sources(dataset_id, status="synched")
```

#### `create_data_source(dataset_id, name, *, url=None, file_object_key=None) -> dict`
Create a data source from a public URL or an uploaded file key. Provide exactly one of `url` or `file_object_key`.

```python
# From public URL
ds = create_data_source(dataset_id, "report.pdf", url="https://example.com/report.pdf")

# From uploaded file (see upload_local_file)
ds = create_data_source(dataset_id, "data.csv", file_object_key=key)
```

#### `upload_local_file(file_path) -> str`
Upload a local file via multipart upload. Returns `file_object_key` for use with `create_data_source()`.

Supported formats: `.csv`, `.tsv`, `.md`, `.mdx`, `.json`, `.txt`, `.pdf`, `.pptx`, `.docx`, `.xls`, `.xlsx`

#### `upload_and_create_data_source(dataset_id, file_path) -> dict`
Convenience function: uploads a local file then creates the data source in one call.

```python
result = upload_and_create_data_source(dataset_id, "/path/to/sales.csv")
datasource_id = result["data"]["id"]
```

#### `wait_for_dataset_sync(dataset_id, max_attempts=30, delay_seconds=3.0) -> dict`
Poll until all data sources in the dataset are synced. Raises `RuntimeError` on timeout or if invalid sources are detected.

```python
upload_and_create_data_source(dataset_id, "data.csv")
wait_for_dataset_sync(dataset_id)  # blocks until synced
```

### Sessions

#### `create_session(name, output_language="AUTO", job_mode="AUTO", max_contextual_job_history=10) -> dict`
Create an analysis session. Required before running jobs.

```python
session = create_session("Sales Analysis Session")
session_id = session["data"]["id"]
```

#### `list_sessions(page_number=1, page_size=10, search=None) -> dict`
List existing sessions. Use to find a previous session for resumption.

#### `delete_session(session_id) -> dict`
Delete a session. Use during cleanup after analysis is complete.

### Jobs (Data Analysis)

#### `create_job(session_id, question, dataset_id=None, datasource_ids=None, stream=False, output_language="AUTO", job_mode="AUTO") -> dict`
Run a natural-language analysis query. This is the core analysis function.

**Non-streaming** (default): returns full response with all blocks.

```python
result = create_job(session_id, "What are the top 5 products by revenue?", dataset_id=dataset_id)
for block in result["data"]["blocks"]:
    if block["type"] == "MESSAGE":
        print(block["content"])
    elif block["type"] == "TABLE":
        print(f"Table: {block['content']['url']}")
    elif block["type"] == "IMAGE":
        print(f"Chart: {block['content']['url']}")
```

**Streaming**: returns parsed result with accumulated text and separate blocks.

```python
result = create_job(session_id, "Summarize trends", dataset_id=dataset_id, stream=True)
print(result["text"])        # accumulated MESSAGE text
for b in result["blocks"]:   # TABLE, IMAGE, etc.
    print(b["type"], b["content"])
```

**Response block types:**
- `MESSAGE` - Analytical text
- `CODE` - Code snippets (Markdown)
- `TABLE` - `{name, url, expires_at}` - download before expiration
- `IMAGE` - `{name, url, expires_at}` - download before expiration
- `SOURCES` - Citation references
- `QUESTIONS` - Suggested follow-up questions
- `CHART_INFO` - Chart configuration and data

### Cleanup

#### `cleanup(session_id=None, dataset_id=None) -> None`
Delete session and/or dataset after analysis. Always call this when done.

```python
cleanup(session_id=session_id, dataset_id=dataset_id)
```

#### `cleanup_session(session_id) -> None` / `cleanup_dataset(dataset_id) -> None`
Delete individual resources. Errors are logged but not raised.

## Recommended Workflows

### Full analysis workflow (upload, analyze, cleanup)

```python
from powerdrill_client import *

# 1. Create dataset and upload data
ds = create_dataset("My Analysis")
dataset_id = ds["data"]["id"]

upload_and_create_data_source(dataset_id, "/path/to/data.csv")
wait_for_dataset_sync(dataset_id)

# 2. Create session and run analysis
session = create_session("Analysis Session")
session_id = session["data"]["id"]

result = create_job(session_id, "What are the key trends?", dataset_id=dataset_id)
for block in result["data"]["blocks"]:
    if block["type"] == "MESSAGE":
        print(block["content"])

# 3. Ask follow-up questions (same session for context)
result = create_job(session_id, "Break this down by region", dataset_id=dataset_id)

# 4. Cleanup when done
cleanup(session_id=session_id, dataset_id=dataset_id)
```

### Analyze existing dataset

```python
from powerdrill_client import *

# 1. Find the dataset
datasets = list_datasets(search="sales")
dataset_id = datasets["data"]["records"][0]["id"]

# 2. Explore it
overview = get_dataset_overview(dataset_id)
print(overview["data"]["summary"])

# 3. Create session and analyze
session = create_session("Quick Analysis")
session_id = session["data"]["id"]

result = create_job(session_id, overview["data"]["exploration_questions"][0], dataset_id=dataset_id)

# 4. Cleanup session when done (keep dataset)
cleanup_session(session_id)
```

### CLI usage

```bash
# List datasets
python scripts/powerdrill_client.py list-datasets --search "sales"

# Create dataset + upload file
python scripts/powerdrill_client.py create-dataset "Test Data"
python scripts/powerdrill_client.py upload-file dset-xxx /path/to/file.csv
python scripts/powerdrill_client.py wait-sync dset-xxx

# Create session and run a job
python scripts/powerdrill_client.py create-session "My Session"
python scripts/powerdrill_client.py create-job SESSION_ID "Summarize the data" --dataset-id dset-xxx

# Cleanup
python scripts/powerdrill_client.py cleanup --session-id SESSION_ID --dataset-id dset-xxx
```

## Error Handling

- **Authentication errors:** Verify `POWERDRILL_USER_ID` and `POWERDRILL_PROJECT_API_KEY`. Direct the user to the setup videos above.
- **Dataset not found:** Re-run `list_datasets()` to verify the ID. The dataset may have been deleted.
- **Job execution failure:** Ensure the dataset has at least one synced data source (`wait_for_dataset_sync()`). Retry with a rephrased question.
- **Upload timeout:** `wait_for_dataset_sync()` polls up to 30 attempts (90s). Use `get_dataset_status()` to check manually.
- **Invalid data sources:** Check file format is supported. Re-upload with correct file type.
- **Rate limiting:** Wait before retrying. Space out rapid sequential API calls.

## Important Notes

- Always create a session before running analysis jobs
- Always call `cleanup()` to delete sessions and datasets after analysis is complete
- Sessions maintain conversational context - reuse the same session for related follow-up questions
- TABLE and IMAGE URLs in job responses expire - download or present results promptly
- Call `wait_for_dataset_sync()` after uploading files, before running analysis
- Dataset and session names are limited to 128 characters
- Supported file formats: `.csv`, `.tsv`, `.md`, `.mdx`, `.json`, `.txt`, `.pdf`, `.pptx`, `.docx`, `.xls`, `.xlsx`

---

## 中文说明

# Powerdrill 数据分析技能

通过位于 `scripts/powerdrill_client.py` 的 Python 客户端使用 Powerdrill API 分析数据。所有操作均使用 Powerdrill REST API v2（`https://ai.data.cloud/api`）。

## 前置条件与设置

在使用任何 Powerdrill 功能之前，用户必须具备：

1. **一个 Powerdrill Teamspace** —— 按照以下步骤创建：https://www.youtube.com/watch?v=I-0yGD9HeDw
2. **API 凭证** —— 按照以下步骤获取：https://www.youtube.com/watch?v=qs-GsUgjb1g

在运行任何脚本前设置以下环境变量：

```bash
export POWERDRILL_USER_ID="your_user_id"
export POWERDRILL_PROJECT_API_KEY="your_project_api_key"
```

唯一的 Python 依赖项是 `requests`。安装命令：`pip install requests`

如果调用因身份验证错误而失败，请确认这两个环境变量已设置且 API 密钥有效。

## 使用方法

导入客户端模块并直接调用函数。所有函数都会自动从环境中读取凭证。

```python
import sys
sys.path.insert(0, "/absolute/path/to/scripts")  # adjust to actual location
from powerdrill_client import *
```

或通过 CLI 运行：

```bash
python scripts/powerdrill_client.py <command> [args]
```

## 可用函数

### 数据集（Datasets）

#### `list_datasets(page_number=1, page_size=10, search=None) -> dict`
列出用户账户中的数据集。通常是任何工作流的第一步。

```python
result = list_datasets(search="sales")
for ds in result["data"]["records"]:
    print(ds["id"], ds["name"])
```

#### `create_dataset(name, description="") -> dict`
创建一个新的空数据集。返回 `{"data": {"id": "dset-..."}}`。

```python
ds = create_dataset("Q4 Sales Data", "Quarterly sales analysis")
dataset_id = ds["data"]["id"]
```

#### `get_dataset_overview(dataset_id) -> dict`
获取数据集摘要、探索性问题和关键词。在数据源同步完成后使用。

```python
overview = get_dataset_overview(dataset_id)
print(overview["data"]["summary"])
for q in overview["data"]["exploration_questions"]:
    print(f"  - {q}")
```

#### `get_dataset_status(dataset_id) -> dict`
检查有多少数据源已同步 / 正在同步 / 无效。

```python
status = get_dataset_status(dataset_id)
# status["data"] = {"synched_count": 3, "synching_count": 0, "invalid_count": 0}
```

#### `delete_dataset(dataset_id) -> dict`
永久删除一个数据集及其所有数据源。**不可逆** —— 务必先与用户确认。

### 数据源（Data Sources）

#### `list_data_sources(dataset_id, page_number=1, page_size=10, status=None) -> dict`
列出数据集内的文件。可按状态筛选：`synched`、`synching`、`invalid`。

```python
sources = list_data_sources(dataset_id, status="synched")
```

#### `create_data_source(dataset_id, name, *, url=None, file_object_key=None) -> dict`
从公开 URL 或已上传的文件 key 创建数据源。`url` 和 `file_object_key` 必须且只能提供其中一个。

```python
# From public URL
ds = create_data_source(dataset_id, "report.pdf", url="https://example.com/report.pdf")

# From uploaded file (see upload_local_file)
ds = create_data_source(dataset_id, "data.csv", file_object_key=key)
```

#### `upload_local_file(file_path) -> str`
通过分片上传（multipart upload）上传本地文件。返回供 `create_data_source()` 使用的 `file_object_key`。

支持的格式：`.csv`、`.tsv`、`.md`、`.mdx`、`.json`、`.txt`、`.pdf`、`.pptx`、`.docx`、`.xls`、`.xlsx`

#### `upload_and_create_data_source(dataset_id, file_path) -> dict`
便捷函数：在一次调用中上传本地文件并随即创建数据源。

```python
result = upload_and_create_data_source(dataset_id, "/path/to/sales.csv")
datasource_id = result["data"]["id"]
```

#### `wait_for_dataset_sync(dataset_id, max_attempts=30, delay_seconds=3.0) -> dict`
轮询直到数据集中所有数据源都已同步。超时或检测到无效数据源时抛出 `RuntimeError`。

```python
upload_and_create_data_source(dataset_id, "data.csv")
wait_for_dataset_sync(dataset_id)  # blocks until synced
```

### 会话（Sessions）

#### `create_session(name, output_language="AUTO", job_mode="AUTO", max_contextual_job_history=10) -> dict`
创建一个分析会话。运行任务（job）前必须先创建。

```python
session = create_session("Sales Analysis Session")
session_id = session["data"]["id"]
```

#### `list_sessions(page_number=1, page_size=10, search=None) -> dict`
列出现有会话。用于查找之前的会话以便继续。

#### `delete_session(session_id) -> dict`
删除一个会话。在分析完成后的清理阶段使用。

### 任务（Jobs，数据分析）

#### `create_job(session_id, question, dataset_id=None, datasource_ids=None, stream=False, output_language="AUTO", job_mode="AUTO") -> dict`
运行一个自然语言分析查询。这是核心的分析函数。

**非流式**（默认）：返回包含所有区块的完整响应。

```python
result = create_job(session_id, "What are the top 5 products by revenue?", dataset_id=dataset_id)
for block in result["data"]["blocks"]:
    if block["type"] == "MESSAGE":
        print(block["content"])
    elif block["type"] == "TABLE":
        print(f"Table: {block['content']['url']}")
    elif block["type"] == "IMAGE":
        print(f"Chart: {block['content']['url']}")
```

**流式**：返回解析后的结果，包含累积的文本和独立的区块。

```python
result = create_job(session_id, "Summarize trends", dataset_id=dataset_id, stream=True)
print(result["text"])        # accumulated MESSAGE text
for b in result["blocks"]:   # TABLE, IMAGE, etc.
    print(b["type"], b["content"])
```

**响应区块类型：**
- `MESSAGE` —— 分析性文本
- `CODE` —— 代码片段（Markdown）
- `TABLE` —— `{name, url, expires_at}` —— 在过期前下载
- `IMAGE` —— `{name, url, expires_at}` —— 在过期前下载
- `SOURCES` —— 引用参考
- `QUESTIONS` —— 建议的后续问题
- `CHART_INFO` —— 图表配置和数据

### 清理（Cleanup）

#### `cleanup(session_id=None, dataset_id=None) -> None`
在分析后删除会话和/或数据集。完成后务必调用此函数。

```python
cleanup(session_id=session_id, dataset_id=dataset_id)
```

#### `cleanup_session(session_id) -> None` / `cleanup_dataset(dataset_id) -> None`
删除单个资源。错误会被记录但不会抛出。

## 推荐工作流

### 完整分析工作流（上传、分析、清理）

```python
from powerdrill_client import *

# 1. Create dataset and upload data
ds = create_dataset("My Analysis")
dataset_id = ds["data"]["id"]

upload_and_create_data_source(dataset_id, "/path/to/data.csv")
wait_for_dataset_sync(dataset_id)

# 2. Create session and run analysis
session = create_session("Analysis Session")
session_id = session["data"]["id"]

result = create_job(session_id, "What are the key trends?", dataset_id=dataset_id)
for block in result["data"]["blocks"]:
    if block["type"] == "MESSAGE":
        print(block["content"])

# 3. Ask follow-up questions (same session for context)
result = create_job(session_id, "Break this down by region", dataset_id=dataset_id)

# 4. Cleanup when done
cleanup(session_id=session_id, dataset_id=dataset_id)
```

### 分析现有数据集

```python
from powerdrill_client import *

# 1. Find the dataset
datasets = list_datasets(search="sales")
dataset_id = datasets["data"]["records"][0]["id"]

# 2. Explore it
overview = get_dataset_overview(dataset_id)
print(overview["data"]["summary"])

# 3. Create session and analyze
session = create_session("Quick Analysis")
session_id = session["data"]["id"]

result = create_job(session_id, overview["data"]["exploration_questions"][0], dataset_id=dataset_id)

# 4. Cleanup session when done (keep dataset)
cleanup_session(session_id)
```

### CLI 用法

```bash
# List datasets
python scripts/powerdrill_client.py list-datasets --search "sales"

# Create dataset + upload file
python scripts/powerdrill_client.py create-dataset "Test Data"
python scripts/powerdrill_client.py upload-file dset-xxx /path/to/file.csv
python scripts/powerdrill_client.py wait-sync dset-xxx

# Create session and run a job
python scripts/powerdrill_client.py create-session "My Session"
python scripts/powerdrill_client.py create-job SESSION_ID "Summarize the data" --dataset-id dset-xxx

# Cleanup
python scripts/powerdrill_client.py cleanup --session-id SESSION_ID --dataset-id dset-xxx
```

## 错误处理

- **身份验证错误：** 检查 `POWERDRILL_USER_ID` 和 `POWERDRILL_PROJECT_API_KEY`。引导用户观看上方的设置视频。
- **找不到数据集：** 重新运行 `list_datasets()` 以核对 ID。数据集可能已被删除。
- **任务执行失败：** 确保数据集至少有一个已同步的数据源（`wait_for_dataset_sync()`）。重新表述问题后重试。
- **上传超时：** `wait_for_dataset_sync()` 最多轮询 30 次（90 秒）。使用 `get_dataset_status()` 手动检查。
- **无效的数据源：** 检查文件格式是否受支持。使用正确的文件类型重新上传。
- **速率限制：** 重试前请等待。将密集的连续 API 调用分散开。

## 重要说明

- 运行分析任务前务必先创建会话
- 分析完成后务必调用 `cleanup()` 删除会话和数据集
- 会话会保持对话上下文 —— 对相关的后续问题复用同一会话
- 任务响应中的 TABLE 和 IMAGE URL 会过期 —— 请及时下载或呈现结果
- 上传文件后、运行分析前，调用 `wait_for_dataset_sync()`
- 数据集和会话名称限制为 128 个字符
- 支持的文件格式：`.csv`、`.tsv`、`.md`、`.mdx`、`.json`、`.txt`、`.pdf`、`.pptx`、`.docx`、`.xls`、`.xlsx`
