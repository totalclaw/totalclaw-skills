---
name: agentic-paper-digest-skill
description: 使用 Agentic Paper Digest 获取并总结最近的 arXiv 和 Hugging Face 论文。当用户想要论文摘要、最近论文的 JSON feed 或运行 arXiv/HF 管道时使用。
description_en: "Use Agentic Paper Digest to obtain and summarize recent arXiv and Hugging Face papers. Used when the user wants paper summaries, a JSON feed of recent papers, or running an arXiv/HF pipeline."
description_ar: "استخدم Agentic Paper Digest للحصول على وتلخيص أوراق arXiv وHugging Face الحديثة. يُستخدم عندما يريد المستخدم ملخصات ورقية، أو خلاصة JSON للأبحاث الحديثة، أو تشغيل خط أنابيب arXiv/HF."
description_ms: "Gunakan Agentic Paper Digest untuk mendapatkan dan meringkaskan kertas arXiv dan Hugging Face terkini. Gunakan apabila pengguna mahukan ringkasan kertas, suapan JSON kertas terkini atau menjalankan saluran arXiv/HF."
description_vi: "Sử dụng Agentic Paper Digest để lấy và tóm tắt các bài báo arXiv và Hugging Face gần đây. Sử dụng khi người dùng muốn tóm tắt bài báo, nguồn cấp JSON của bài báo gần đây hoặc chạy pipeline arXiv/HF."
homepage: https://github.com/matanle51/agentic_paper_digest
compatibility: Requires Python 3, network access, and either git or curl/wget for bootstrap. LLM access via OPENAI_API_KEY or LITELLM_API_KEY (OpenAI-compatible).
metadata: {"clawdbot":{"requires":{"anyBins":["python3","python"]}}}
---

# Agentic Paper Digest

## When to use
- Fetch a recent paper digest from arXiv and Hugging Face.
- Produce JSON output for downstream agents.
- Run a local API server when a polling workflow is needed.

## Prereqs
- Python 3 and network access.
- LLM access via `OPENAI_API_KEY` or an OpenAI-compatible provider via `LITELLM_API_BASE` + `LITELLM_API_KEY`.
- `git` is optional for bootstrap; otherwise `curl`/`wget` (or Python) is used to download the repo.

## Get the code and install
- Preferred: run the bootstrap helper script. It uses git when available or falls back to a zip download.

```bash
bash "{baseDir}/scripts/bootstrap.sh"
```

- Override the clone location by setting `PROJECT_DIR`.

```bash
PROJECT_DIR="$HOME/agentic_paper_digest" bash "{baseDir}/scripts/bootstrap.sh"
```

## Run (CLI preferred)

```bash
bash "{baseDir}/scripts/run_cli.sh"
```

- Pass through CLI flags as needed.

```bash
bash "{baseDir}/scripts/run_cli.sh" --window-hours 24 --sources arxiv,hf
```

## Run (API optional)

```bash
bash "{baseDir}/scripts/run_api.sh"
```

- Trigger runs and read results.

```bash
curl -X POST http://127.0.0.1:8000/api/run
curl http://127.0.0.1:8000/api/status
curl http://127.0.0.1:8000/api/papers
```

- Stop the API server if needed.

```bash
bash "{baseDir}/scripts/stop_api.sh"
```

## Outputs
- CLI `--json` prints `run_id`, `seen`, `kept`, `window_start`, and `window_end`.
- Data store: `data/papers.sqlite3` (under `PROJECT_DIR`).
- API: `POST /api/run`, `GET /api/status`, `GET /api/papers`, `GET/POST /api/topics`, `GET/POST /api/settings`.

## Configuration
Config files live in `PROJECT_DIR/config`. Environment variables can be set in the shell or via a `.env` file. The wrappers here auto-load `.env` from `PROJECT_DIR` (override with `ENV_FILE=/path/to/.env`).

**Environment (.env or exported vars)**
- `OPENAI_API_KEY`: required for OpenAI models (litellm reads this).
- `LITELLM_API_BASE`, `LITELLM_API_KEY`: use an OpenAI-compatible proxy/provider.
- `LITELLM_MODEL_RELEVANCE`, `LITELLM_MODEL_SUMMARY`: models for relevance and summarization (summary defaults to relevance model if unset).
- `LITELLM_TEMPERATURE_RELEVANCE`, `LITELLM_TEMPERATURE_SUMMARY`: lower for more deterministic output.
- `LITELLM_MAX_RETRIES`: retry count for LLM calls.
- `LITELLM_DROP_PARAMS=1`: drop unsupported params to avoid provider errors.
- `WINDOW_HOURS`, `APP_TZ`: recency window and timezone.
- `ARXIV_CATEGORIES`: comma-separated categories (default includes `cs.CL,cs.AI,cs.LG,stat.ML,cs.CR`).
- `ARXIV_API_BASE`, `HF_API_BASE`: override source endpoints if needed.
- `ARXIV_MAX_RESULTS`, `ARXIV_PAGE_SIZE`: arXiv paging limits.
- `MAX_CANDIDATES_PER_SOURCE`: cap candidates per source before LLM filtering.
- `FETCH_TIMEOUT_S`, `REQUEST_TIMEOUT_S`: source fetch and per-request timeouts.
- `ENABLE_PDF_TEXT=1`: include first-page PDF text in summaries; requires `PyMuPDF` (`pip install pymupdf`).
- `DATA_DIR`: location for `papers.sqlite3`.
- `CORS_ORIGINS`: comma-separated origins allowed by the API server (UI use).
- Path overrides: `TOPICS_PATH`, `SETTINGS_PATH`, `AFFILIATION_BOOSTS_PATH`.

**Config files**
- `config/topics.json`: list of topics with `id`, `label`, `description`, `max_per_topic`, and `keywords`. The relevance classifier must output topic IDs exactly as defined here. `max_per_topic` also caps results in `GET /api/papers` when `apply_topic_caps=1`.
- `config/settings.json`: overrides fetch limits (`arxiv_max_results`, `arxiv_page_size`, `fetch_timeout_s`, `max_candidates_per_source`). Updated via `POST /api/settings`.
- `config/affiliations.json`: list of `{pattern, weight}` boosts applied by substring match over affiliations. Weights add up and are capped at 1.0. Invalid JSON disables boosts, so keep the file strict JSON (no trailing commas).

## Mandatory workflow (follow step-by-step)
1. **Read existing configuration**:
   - Load `config/topics.json`, `config/settings.json`, and `config/affiliations.json` (if present).
   - Note current topic IDs, caps, and fetch limits before asking the user to change them.
2. **Map user intent to configuration (ask only what’s needed)**:
   - **Topics of interest** → update `config/topics.json` (`topics[].id/label/description/keywords`, `max_per_topic`).  
     Show current defaults and ask whether to keep or change them.
   - **Time window (hours)** → set `WINDOW_HOURS` (or pass `--window-hours` to CLI) **only if the user cares**; otherwise keep defaults.
   - **Search scope** → set `ARXIV_CATEGORIES`, `ARXIV_MAX_RESULTS`, `ARXIV_PAGE_SIZE`, `MAX_CANDIDATES_PER_SOURCE`.  
     Ask whether to keep defaults and show the current values.
   - **Model/provider** → set `OPENAI_API_KEY` *or* `LITELLM_API_KEY` (+ `LITELLM_API_BASE` if proxy), and set `LITELLM_MODEL_RELEVANCE`/`LITELLM_MODEL_SUMMARY`.
   - **API UI access** → set `CORS_ORIGINS` only if the user explicitly wants the UI on a different origin.
   - **Do NOT ask by default**: timezone, quality vs cost, timeouts, PDF text, affiliation biasing, sources list. Use defaults unless the user requests changes.
3. **Confirm workspace path**: Ask where to clone/run. Default to `PROJECT_DIR="$HOME/agentic_paper_digest"` if the user doesn’t care. Never hardcode `/Users/...` paths.
4. **Bootstrap the repo**: Run the bootstrap script (unless the repo already exists and the user says to skip).
5. **Create or verify `.env`**:
   - If `.env` is missing, create it from `.env.example` (in the repo), then ask the user to fill keys and any requested preferences.
   - Ensure at least one of `OPENAI_API_KEY` or `LITELLM_API_KEY` is set before running.
6. **Apply config changes**:
   - Edit JSON files directly (or use `POST /api/topics` and `POST /api/settings` if running the API).
7. **Run the pipeline**:
   - Prefer `scripts/run_cli.sh` for one-off JSON output.
   - Use `scripts/run_api.sh` only if the user explicitly asks for UI/API access or polling.
8. **Report results**:
   - Summarize run stats (`seen`, `kept`, window).
   - If results are sparse, suggest increasing `WINDOW_HOURS`, `ARXIV_MAX_RESULTS`, or broadening topics.

## Getting good results
- Keep topics focused and mutually exclusive so the classifier can choose the right IDs.
- Use a stronger model for summaries than for relevance if quality matters.
- Increase `WINDOW_HOURS` or `ARXIV_MAX_RESULTS` when results are sparse, or lower them if results are too noisy.
- Tune `ARXIV_CATEGORIES` to your research domains.
- Enable PDF text (`ENABLE_PDF_TEXT=1`) when abstracts are too thin.
- Use modest affiliation weights to bias ranking without swamping relevance.

## Troubleshooting
- Port 8000 busy: run `bash "{baseDir}/scripts/stop_api.sh"` or pass `--port` to the API command.
- Empty results: increase `WINDOW_HOURS` or verify the API key in `.env`.
- Missing API key errors: export `OPENAI_API_KEY` or `LITELLM_API_KEY` in the shell before running.

---

## 中文说明

# Agentic Paper Digest

## 何时使用
- 从 arXiv 和 Hugging Face 获取最近的论文摘要。
- 为下游代理生成 JSON 输出。
- 当需要轮询工作流时，运行一个本地 API 服务器。

## 前置条件
- Python 3 和网络访问。
- 通过 `OPENAI_API_KEY` 获得 LLM 访问，或通过 `LITELLM_API_BASE` + `LITELLM_API_KEY` 使用兼容 OpenAI 的提供商。
- `git` 用于引导是可选的；否则将使用 `curl`/`wget`（或 Python）来下载该仓库。

## 获取代码并安装
- 推荐：运行引导辅助脚本。它在可用时使用 git，否则回退到 zip 下载。

```bash
bash "{baseDir}/scripts/bootstrap.sh"
```

- 通过设置 `PROJECT_DIR` 来覆盖克隆位置。

```bash
PROJECT_DIR="$HOME/agentic_paper_digest" bash "{baseDir}/scripts/bootstrap.sh"
```

## 运行（推荐 CLI）

```bash
bash "{baseDir}/scripts/run_cli.sh"
```

- 按需传递 CLI 标志。

```bash
bash "{baseDir}/scripts/run_cli.sh" --window-hours 24 --sources arxiv,hf
```

## 运行（可选 API）

```bash
bash "{baseDir}/scripts/run_api.sh"
```

- 触发运行并读取结果。

```bash
curl -X POST http://127.0.0.1:8000/api/run
curl http://127.0.0.1:8000/api/status
curl http://127.0.0.1:8000/api/papers
```

- 必要时停止 API 服务器。

```bash
bash "{baseDir}/scripts/stop_api.sh"
```

## 输出
- CLI `--json` 打印 `run_id`、`seen`、`kept`、`window_start` 和 `window_end`。
- 数据存储：`data/papers.sqlite3`（位于 `PROJECT_DIR` 下）。
- API：`POST /api/run`、`GET /api/status`、`GET /api/papers`、`GET/POST /api/topics`、`GET/POST /api/settings`。

## 配置
配置文件位于 `PROJECT_DIR/config`。环境变量可以在 shell 中设置，或通过 `.env` 文件设置。这里的封装脚本会自动从 `PROJECT_DIR` 加载 `.env`（用 `ENV_FILE=/path/to/.env` 覆盖）。

**环境变量（.env 或导出的变量）**
- `OPENAI_API_KEY`：OpenAI 模型必需（litellm 会读取它）。
- `LITELLM_API_BASE`、`LITELLM_API_KEY`：使用兼容 OpenAI 的代理/提供商。
- `LITELLM_MODEL_RELEVANCE`、`LITELLM_MODEL_SUMMARY`：用于相关性判定和摘要的模型（若未设置，摘要默认使用相关性模型）。
- `LITELLM_TEMPERATURE_RELEVANCE`、`LITELLM_TEMPERATURE_SUMMARY`：调低可获得更确定的输出。
- `LITELLM_MAX_RETRIES`：LLM 调用的重试次数。
- `LITELLM_DROP_PARAMS=1`：丢弃不受支持的参数以避免提供商报错。
- `WINDOW_HOURS`、`APP_TZ`：时效窗口和时区。
- `ARXIV_CATEGORIES`：逗号分隔的类别（默认包含 `cs.CL,cs.AI,cs.LG,stat.ML,cs.CR`）。
- `ARXIV_API_BASE`、`HF_API_BASE`：必要时覆盖来源端点。
- `ARXIV_MAX_RESULTS`、`ARXIV_PAGE_SIZE`：arXiv 分页限制。
- `MAX_CANDIDATES_PER_SOURCE`：在 LLM 过滤前，每个来源的候选项上限。
- `FETCH_TIMEOUT_S`、`REQUEST_TIMEOUT_S`：来源抓取和单次请求的超时。
- `ENABLE_PDF_TEXT=1`：在摘要中包含 PDF 首页文本；需要 `PyMuPDF`（`pip install pymupdf`）。
- `DATA_DIR`：`papers.sqlite3` 的存放位置。
- `CORS_ORIGINS`：逗号分隔的、API 服务器允许的来源（供 UI 使用）。
- 路径覆盖：`TOPICS_PATH`、`SETTINGS_PATH`、`AFFILIATION_BOOSTS_PATH`。

**配置文件**
- `config/topics.json`：主题列表，含 `id`、`label`、`description`、`max_per_topic` 和 `keywords`。相关性分类器必须严格输出这里定义的主题 ID。当 `apply_topic_caps=1` 时，`max_per_topic` 也会在 `GET /api/papers` 中限制结果数量。
- `config/settings.json`：覆盖抓取限制（`arxiv_max_results`、`arxiv_page_size`、`fetch_timeout_s`、`max_candidates_per_source`）。通过 `POST /api/settings` 更新。
- `config/affiliations.json`：`{pattern, weight}` 加权列表，按对机构名的子串匹配应用。权重会累加并被限制在 1.0 以内。无效的 JSON 会禁用加权，因此请保持该文件为严格的 JSON（无尾随逗号）。

## 必须遵循的工作流程（逐步执行）
1. **读取现有配置**：
   - 加载 `config/topics.json`、`config/settings.json` 和 `config/affiliations.json`（如果存在）。
   - 在请用户修改之前，记录当前的主题 ID、上限和抓取限制。
2. **将用户意图映射到配置（只询问必要的内容）**：
   - **感兴趣的主题** → 更新 `config/topics.json`（`topics[].id/label/description/keywords`、`max_per_topic`）。  
     展示当前默认值，并询问保留还是更改。
   - **时间窗口（小时）** → 设置 `WINDOW_HOURS`（或向 CLI 传入 `--window-hours`），**仅当用户在意时**；否则保留默认值。
   - **搜索范围** → 设置 `ARXIV_CATEGORIES`、`ARXIV_MAX_RESULTS`、`ARXIV_PAGE_SIZE`、`MAX_CANDIDATES_PER_SOURCE`。  
     询问是否保留默认值，并展示当前值。
   - **模型/提供商** → 设置 `OPENAI_API_KEY` *或* `LITELLM_API_KEY`（如使用代理则加 `LITELLM_API_BASE`），并设置 `LITELLM_MODEL_RELEVANCE`/`LITELLM_MODEL_SUMMARY`。
   - **API UI 访问** → 仅当用户明确希望将 UI 放在不同来源上时，才设置 `CORS_ORIGINS`。
   - **默认不要询问**：时区、质量 vs 成本、超时、PDF 文本、机构偏置、来源列表。除非用户要求更改，否则使用默认值。
3. **确认工作区路径**：询问在何处克隆/运行。如果用户不在意，默认使用 `PROJECT_DIR="$HOME/agentic_paper_digest"`。绝不硬编码 `/Users/...` 路径。
4. **引导该仓库**：运行引导脚本（除非仓库已存在且用户表示跳过）。
5. **创建或验证 `.env`**：
   - 如果 `.env` 缺失，从 `.env.example`（在仓库中）创建它，然后请用户填写密钥和任何所需偏好。
   - 在运行前确保至少设置了 `OPENAI_API_KEY` 或 `LITELLM_API_KEY` 之一。
6. **应用配置更改**：
   - 直接编辑 JSON 文件（或在运行 API 时使用 `POST /api/topics` 和 `POST /api/settings`）。
7. **运行管道**：
   - 对于一次性的 JSON 输出，优先使用 `scripts/run_cli.sh`。
   - 仅当用户明确要求 UI/API 访问或轮询时，才使用 `scripts/run_api.sh`。
8. **报告结果**：
   - 汇总运行统计（`seen`、`kept`、窗口）。
   - 如果结果稀少，建议增大 `WINDOW_HOURS`、`ARXIV_MAX_RESULTS` 或拓宽主题。

## 获得良好结果
- 保持主题聚焦且互斥，以便分类器能选择正确的 ID。
- 如果在意质量，摘要可使用比相关性判定更强的模型。
- 结果稀少时增大 `WINDOW_HOURS` 或 `ARXIV_MAX_RESULTS`，结果太杂时则调低它们。
- 将 `ARXIV_CATEGORIES` 调整为你的研究领域。
- 当摘要太单薄时启用 PDF 文本（`ENABLE_PDF_TEXT=1`）。
- 使用适度的机构权重来对排序进行偏置，而不至于淹没相关性。

## 故障排查
- 8000 端口被占用：运行 `bash "{baseDir}/scripts/stop_api.sh"`，或向 API 命令传入 `--port`。
- 结果为空：增大 `WINDOW_HOURS` 或核对 `.env` 中的 API 密钥。
- 缺少 API 密钥的报错：在运行前于 shell 中导出 `OPENAI_API_KEY` 或 `LITELLM_API_KEY`。
