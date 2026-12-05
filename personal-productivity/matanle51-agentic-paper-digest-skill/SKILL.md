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
1. **You first MUST open and read the configuration from the github repo: https://github.com/matanle51/agentic_paper_digest you downloaded**:
   - Load `config/topics.json`, `config/settings.json`, and `config/affiliations.json` (if present).
   - Note current topic IDs, caps, and fetch limits before asking the user to change them.
2. **ASK THE USER TO PROVIDE IT'S PREFERENCES ABOUT THE FOLLOWING (HELP THE USER)**:
   - **Topics of interest** → update `config/topics.json` (`topics[].id/label/description/keywords`, `max_per_topic`).  
     Show current defaults and ask whether to keep or change them.
   - **Time window (hours)** → set `WINDOW_HOURS` (or pass `--window-hours` to CLI) **only if the user cares**; otherwise keep default to 24h.
   - ASK THE USER TO FILL THE FOLLOWING PARAMETERS (explain the user why are their intent): `ARXIV_CATEGORIES`, `ARXIV_MAX_RESULTS`, `ARXIV_PAGE_SIZE`, `MAX_CANDIDATES_PER_SOURCE`.  
     Ask whether to keep defaults and show the current values.
   - **Model/provider** → set `OPENAI_API_KEY` *or* `LITELLM_API_KEY` (+ `LITELLM_API_BASE` if proxy), and set `LITELLM_MODEL_RELEVANCE`/`LITELLM_MODEL_SUMMARY`.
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
   - If results are sparse, suggest increasing `WINDOW_HOURS`, `ARXIV_MAX_RESULTS`, or broadening topics.

## Getting good results
- Help the user define and keep topics focused and mutually exclusive so the classifier can choose the right IDs.
- Use a stronger model for summaries than for relevance if quality matters.
- If using openAI's model, defualy to gpt-5-mini for good tradeoff.
- Increase `WINDOW_HOURS` or `ARXIV_MAX_RESULTS` when results are sparse, or lower them if results are too noisy.
- Tune `ARXIV_CATEGORIES` to your research domains.
- Enable PDF text (`ENABLE_PDF_TEXT=1`) when abstracts are too thin.
- Use modest affiliation weights to bias ranking without swamping relevance.
- BE PROACTIVE AND HELP THE USER TUNE THE SKILL FOR GOOD RESULTS!

## Troubleshooting
- Port 8000 busy: run `bash "{baseDir}/scripts/stop_api.sh"` or pass `--port` to the API command.
- Empty results: increase `WINDOW_HOURS` or verify the API key in `.env`.
- Missing API key errors: export `OPENAI_API_KEY` or `LITELLM_API_KEY` in the shell before running.

---

## 中文说明

# Agentic Paper Digest

## 何时使用
- 从 arXiv 和 Hugging Face 获取最近论文的摘要。
- 为下游代理生成 JSON 输出。
- 当需要轮询工作流时，运行一个本地 API 服务器。

## 前提条件
- Python 3 和网络访问。
- 通过 `OPENAI_API_KEY` 获得 LLM 访问，或通过 `LITELLM_API_BASE` + `LITELLM_API_KEY` 使用兼容 OpenAI 的提供商。
- `git` 对引导（bootstrap）是可选的；否则会使用 `curl`/`wget`（或 Python）来下载仓库。

## 获取代码并安装
- 推荐：运行引导辅助脚本。它在可用时使用 git，否则回退为 zip 下载。

```bash
bash "{baseDir}/scripts/bootstrap.sh"
```

- 通过设置 `PROJECT_DIR` 覆盖克隆位置。

```bash
PROJECT_DIR="$HOME/agentic_paper_digest" bash "{baseDir}/scripts/bootstrap.sh"
```

## 运行（推荐使用 CLI）

```bash
bash "{baseDir}/scripts/run_cli.sh"
```

- 根据需要透传 CLI 参数。

```bash
bash "{baseDir}/scripts/run_cli.sh" --window-hours 24 --sources arxiv,hf
```

## 运行（API 可选）

```bash
bash "{baseDir}/scripts/run_api.sh"
```

- 触发运行并读取结果。

```bash
curl -X POST http://127.0.0.1:8000/api/run
curl http://127.0.0.1:8000/api/status
curl http://127.0.0.1:8000/api/papers
```

- 如有需要，停止 API 服务器。

```bash
bash "{baseDir}/scripts/stop_api.sh"
```

## 输出
- CLI `--json` 会打印 `run_id`、`seen`、`kept`、`window_start` 和 `window_end`。
- 数据存储：`data/papers.sqlite3`（位于 `PROJECT_DIR` 下）。
- API：`POST /api/run`、`GET /api/status`、`GET /api/papers`、`GET/POST /api/topics`、`GET/POST /api/settings`。

## 配置
配置文件位于 `PROJECT_DIR/config`。环境变量可在 shell 中设置，或通过 `.env` 文件设置。这里的包装脚本会自动从 `PROJECT_DIR` 加载 `.env`（用 `ENV_FILE=/path/to/.env` 覆盖）。

**环境变量（.env 或导出的变量）**
- `OPENAI_API_KEY`：OpenAI 模型所必需（litellm 会读取此变量）。
- `LITELLM_API_BASE`、`LITELLM_API_KEY`：使用兼容 OpenAI 的代理/提供商。
- `LITELLM_MODEL_RELEVANCE`、`LITELLM_MODEL_SUMMARY`：用于相关性判断和摘要的模型（若未设置，summary 默认采用 relevance 的模型）。
- `LITELLM_TEMPERATURE_RELEVANCE`、`LITELLM_TEMPERATURE_SUMMARY`：调低以获得更确定性的输出。
- `LITELLM_MAX_RETRIES`：LLM 调用的重试次数。
- `LITELLM_DROP_PARAMS=1`：丢弃不受支持的参数以避免提供商错误。
- `WINDOW_HOURS`、`APP_TZ`：时效窗口和时区。
- `ARXIV_CATEGORIES`：逗号分隔的类别（默认包含 `cs.CL,cs.AI,cs.LG,stat.ML,cs.CR`）。
- `ARXIV_API_BASE`、`HF_API_BASE`：如有需要，覆盖来源端点。
- `ARXIV_MAX_RESULTS`、`ARXIV_PAGE_SIZE`：arXiv 分页限制。
- `MAX_CANDIDATES_PER_SOURCE`：在 LLM 过滤前每个来源的候选数上限。
- `FETCH_TIMEOUT_S`、`REQUEST_TIMEOUT_S`：来源抓取和单次请求的超时时间。
- `ENABLE_PDF_TEXT=1`：在摘要中包含 PDF 首页文本；需要 `PyMuPDF`（`pip install pymupdf`）。
- `DATA_DIR`：`papers.sqlite3` 的存放位置。
- `CORS_ORIGINS`：API 服务器允许的逗号分隔来源（供 UI 使用）。
- 路径覆盖：`TOPICS_PATH`、`SETTINGS_PATH`、`AFFILIATION_BOOSTS_PATH`。

**配置文件**
- `config/topics.json`：含 `id`、`label`、`description`、`max_per_topic` 和 `keywords` 的话题列表。相关性分类器必须严格按照此处定义输出话题 ID。当 `apply_topic_caps=1` 时，`max_per_topic` 也会在 `GET /api/papers` 中限制结果数量。
- `config/settings.json`：覆盖抓取限制（`arxiv_max_results`、`arxiv_page_size`、`fetch_timeout_s`、`max_candidates_per_source`）。通过 `POST /api/settings` 更新。
- `config/affiliations.json`：`{pattern, weight}` 加权列表，通过对所属机构（affiliations）进行子串匹配来应用。权重会累加并以 1.0 为上限。无效的 JSON 会禁用加权，因此请保持该文件为严格 JSON（无尾随逗号）。

## 强制工作流（请逐步遵循）
1. **你首先必须打开并读取你所下载的 github 仓库 https://github.com/matanle51/agentic_paper_digest 中的配置**：
   - 加载 `config/topics.json`、`config/settings.json` 和 `config/affiliations.json`（如果存在）。
   - 在请用户更改之前，先记录当前的话题 ID、上限和抓取限制。
2. **请用户提供以下方面的偏好（帮助用户）**：
   - **感兴趣的话题** → 更新 `config/topics.json`（`topics[].id/label/description/keywords`、`max_per_topic`）。  
     展示当前默认值，并询问是保留还是更改。
   - **时间窗口（小时）** → **仅在用户在意时**设置 `WINDOW_HOURS`（或向 CLI 传入 `--window-hours`）；否则保持默认的 24 小时。
   - 请用户填写以下参数（向用户解释其意图）：`ARXIV_CATEGORIES`、`ARXIV_MAX_RESULTS`、`ARXIV_PAGE_SIZE`、`MAX_CANDIDATES_PER_SOURCE`。  
     询问是否保留默认值，并展示当前的值。
   - **模型/提供商** → 设置 `OPENAI_API_KEY` *或* `LITELLM_API_KEY`（如使用代理则加上 `LITELLM_API_BASE`），并设置 `LITELLM_MODEL_RELEVANCE`/`LITELLM_MODEL_SUMMARY`。
   - **默认不要询问**：时区、质量与成本的取舍、超时、PDF 文本、所属机构加权、来源列表。除非用户要求更改，否则使用默认值。
3. **确认工作区路径**：询问在何处克隆/运行。如果用户不在意，默认为 `PROJECT_DIR="$HOME/agentic_paper_digest"`。切勿硬编码 `/Users/...` 路径。
4. **引导仓库**：运行引导脚本（除非仓库已存在且用户表示跳过）。
5. **创建或验证 `.env`**：
   - 如果缺少 `.env`，从（仓库中的）`.env.example` 创建它，然后请用户填写密钥和任何所需的偏好。
   - 在运行前确保 `OPENAI_API_KEY` 或 `LITELLM_API_KEY` 中至少有一个已设置。
6. **应用配置更改**：
   - 直接编辑 JSON 文件（或在运行 API 时使用 `POST /api/topics` 和 `POST /api/settings`）。
7. **运行管道**：
   - 对于一次性的 JSON 输出，优先使用 `scripts/run_cli.sh`。
   - 仅当用户明确要求 UI/API 访问或轮询时，才使用 `scripts/run_api.sh`。
8. **报告结果**：
   - 如果结果稀少，建议增大 `WINDOW_HOURS`、`ARXIV_MAX_RESULTS`，或扩展话题范围。

## 获得良好结果
- 帮助用户定义并保持话题聚焦且相互排斥，以便分类器能选择正确的 ID。
- 如果质量很重要，可对摘要使用比相关性判断更强的模型。
- 如果使用 OpenAI 的模型，默认使用 gpt-5-mini 以取得良好的权衡。
- 当结果稀少时增大 `WINDOW_HOURS` 或 `ARXIV_MAX_RESULTS`，若结果过于嘈杂则将其调低。
- 根据你的研究领域调整 `ARXIV_CATEGORIES`。
- 当摘要内容过于单薄时启用 PDF 文本（`ENABLE_PDF_TEXT=1`）。
- 使用适度的所属机构权重，以在不淹没相关性的情况下影响排名。
- 积极主动，帮助用户调优本技能以获得良好结果！

## 故障排查
- 端口 8000 被占用：运行 `bash "{baseDir}/scripts/stop_api.sh"`，或向 API 命令传入 `--port`。
- 结果为空：增大 `WINDOW_HOURS`，或核实 `.env` 中的 API 密钥。
- 缺少 API 密钥错误：运行前在 shell 中导出 `OPENAI_API_KEY` 或 `LITELLM_API_KEY`。
