---
name: arxiv-search-collector
description: |
  模型驱动的 arXiv 检索工作流程，用于使用手动语言参数构建论文集：初始化运行，为每个模型设计的查询获取元数据，让模型通过保留索引过滤每个查询的不相关项目，然后合并并删除重复数据到每个论文的元数据目录中。当查询规划和相关性过滤应由模型而不是基于规则的启发式完成时使用。
description_en: "Model-driven arXiv retrieval workflow for building paper collections with manual language parameters: initialize a run, fetch metadata for model-designed queries, have the model filter irrelevant items per query by keeping indices, then merge and deduplicate into a metadata directory per paper. Use when query planning and relevance filtering should be done by a model rather than rule-based heuristics."
description_ar: "سير عمل استرجاع arXiv مدفوع بالنموذج لبناء مجموعات أوراق باستخدام معاملات لغوية يدوية: تهيئة التشغيل، وجلب البيانات الوصفية للاستعلامات المصممة لكل نموذج، وترك النموذج يصفّي العناصر غير ذات الصلة لكل استعلام عبر فهارس محفوظة، ثم الدمج وإزالة التكرار في دليل بيانات وصفية لكل ورقة. يُستخدم عندما يجب أن يتولى النموذج تخطيط الاستعلامات وتصفية الصلة بدلًا من الاستدلالات القائمة على القواعد."
description_ms: "Aliran carian arXiv dipacu model untuk membina koleksi kertas menggunakan parameter bahasa manual: mulakan larian, dapatkan metadata bagi setiap pertanyaan reka bentuk model, biarkan model menapis item tidak relevan bagi setiap pertanyaan melalui pengekalan indeks, kemudian gabungkan dan hapuskan data pendua ke dalam direktori metadata setiap kertas. Gunakan apabila perancangan pertanyaan dan penapisan relevan perlu dilakukan oleh model dan bukan heuristik berasaskan peraturan."
description_vi: "Quy trình tìm kiếm arXiv do mô hình điều khiển, dùng để xây dựng tập bài báo với tham số ngôn ngữ thủ công: khởi tạo lượt chạy, lấy siêu dữ liệu cho từng truy vấn do mô hình thiết kế, để mô hình lọc các mục không liên quan của mỗi truy vấn bằng cách giữ chỉ mục, sau đó hợp nhất và loại bỏ dữ liệu trùng vào thư mục siêu dữ liệu của từng bài báo. Dùng khi việc lập kế hoạch truy vấn và lọc độ liên quan nên do mô hình thực hiện thay vì heuristic dựa trên quy tắc."

---

# ArXiv Search Collector

Use this skill when you want model-led query planning and model-led relevance filtering.

## Core Principle

Scripts are tools. The model performs the reasoning and decisions:

1. Expand the original topic into multiple focused queries.
2. Run one fetch command per query.
3. Read each query result list and decide keep indexes.
4. Merge kept items and dedupe with one script.

## Step 1: Initialize Run

```bash
python3 scripts/init_collection_run.py \
  --output-root /path/to/data \
  --topic "LLM applications in Lean 4 formalization" \
  --keywords "Lean 4,LLM,formalization" \
  --categories "cs.AI,cs.LO" \
  --target-range 5-10 \
  --lookback 30d \
  --language English
```

This creates a run directory with `task_meta.json`, `task_meta.md`, `query_results/`, and `query_selection/`.

## Language Parameter

- `--language` must be set manually for each collection run.
- Use the same language value across all collector scripts for consistency.
- If `--language` is non-English (for example `Chinese`), generated markdown files are written in that language:
  - `task_meta.md`
  - `query_results/<label>.md`
  - `<arxiv_id>/metadata.md`
  - `papers_index.md`

## Query Writing Requirements

Follow these rules before running per-query fetch:

1. Determine query count from final target range.
- Prefer `3` queries for small/medium targets (`2-5`, `5-10`).
- Prefer `4` queries for larger targets (`10-50` or above).
- Avoid writing too many low-quality queries.

2. Allocate target budget to each query, then oversample.
- Let `target_max` be the upper bound in target range.
- Compute `target_per_query = ceil(target_max / query_count)`.
- Fetch each query with `max_results = target_per_query * 2` (or `* 3` when recall is more important).
- Example: target `5-10`, query count `3` -> `target_per_query=4` -> each query fetches `8-12`.

3. Keep one original-theme query, then add normalized/synonym expansions.
- Query 1 keeps original topic wording.
- Remaining queries use normalized terms and close synonyms.
- Prefer concise noun phrases that match arXiv indexing behavior.

4. Use `OR` inside the same semantic group (synonyms), and `AND` across groups.
- Same-group synonyms should be connected with `OR` to increase recall.
  - Example group A (model terms): `LLM OR "large language model" OR AI`.
  - Example group B (Lean terms): `"Lean 4" OR Lean OR "formal language"`.
- Different semantic groups should be connected with `AND` to keep relevance.
  - Example: `(LLM-group) AND (Lean-group)`.
- Recommended pattern:
  - `(<domain terms with OR>) AND (<method/model terms with OR>) [AND <optional constraint terms>]`

### Query Examples (arXiv API-ready)

Theme A: `LLM applications in Lean 4 formalization`
- `all:"LLM applications in Lean 4 formalization"`
- `(all:"Lean 4" OR all:"Lean" OR all:"formal language") AND (all:"LLM" OR all:"large language model" OR all:"AI")`
- `(all:"Lean" OR all:"formalization") AND (all:"LLM" OR all:"large language model") AND all:"theorem proving"`
- `(all:"Lean" OR all:"proof assistant") AND (all:"AI" OR all:"LLM")`

Theme B: `agentic tool use for code generation`
- `all:"agentic tool use code generation"`
- `(all:"agentic" OR all:"autonomous agent") AND (all:"LLM" OR all:"large language model")`
- `(all:"tool use" OR all:"function calling") AND (all:"coding assistant" OR all:"code generation")`

Theme C: `multimodal reasoning with retrieval`
- `all:"multimodal reasoning retrieval"`
- `(all:"multimodal" OR all:"vision language") AND (all:"retrieval" OR all:"RAG")`
- `(all:"multimodal model" OR all:"vision language model") AND (all:"reasoning" OR all:"tool use")`

## Step 2: Fetch One Query at a Time

Model defines queries manually, for example:

- `all:"Lean 4"`
- `all:"LLM formalization"`
- `all:"AI formal verification"`

Recommended batch mode (safe defaults, serial execution):

```bash
python3 scripts/fetch_queries_batch.py \
  --run-dir /path/to/run-dir \
  --plan-json /path/to/query_plan.json
```

In batch mode, the script auto-applies:

- serial API calls
- `--min-interval-sec 5`
- `--retry-max 4`
- `--retry-base-sec 5`
- `--retry-max-sec 120`
- `--retry-jitter-sec 1`
- per-run rate-state file (`<run_dir>/.runtime/arxiv_api_state.json`) for throttling
- auto `max_results` from `target_range` and query count (default oversample `x2`, cap `60`)
- default language/categories from `task_meta.json`

Minimal `query_plan.json` only needs `label` and `query`.
See `references/query-plan-format.md`.
You normally do not need to set fetch-control args manually.

If you need one-by-one manual fetch, run each query:

```bash
python3 scripts/fetch_query_metadata.py \
  --run-dir /path/to/run-dir \
  --label lean4 \
  --query 'all:"Lean 4"' \
  --max-results 30 \
  --min-interval-sec 5 \
  --retry-max 4 \
  --language English
```

Output files:

- `query_results/<label>.json` (indexed full metadata list)
- `query_results/<label>.md` (human-readable preview)

Date range is applied directly in arXiv API `search_query` via `submittedDate:[... TO ...]`.
No second local date-filter pass is performed.

Rate-limit controls in `fetch_query_metadata.py`:

- `--min-interval-sec` (default `5.0`)
- `--retry-max` (default `4`)
- `--retry-base-sec` (default `5.0`)
- `--retry-max-sec` (default `120.0`)
- `--retry-jitter-sec` (default `1.0`)
- `--rate-state-path` (optional override; default is `<run_dir>/.runtime/arxiv_api_state.json`)
- `--force` to bypass cache and re-fetch

## Step 3: Model Filters Relevance

For each query list, the model reads indexed results and decides what to keep.

Use keep specs by index and/or arXiv ID when merging.
To explicitly drop one weak query in later iterations, set that label to an empty keep list in `selection-json`.

## Step 4: Merge and Dedupe

```bash
python3 scripts/merge_selected_papers.py \
  --run-dir /path/to/run-dir \
  --keep lean4:0,2,4 \
  --keep llm-formalization:1,3 \
  --language English
```

or with `selection-json`:

```json
{
  "lean4-round1": [0, 2, 4],
  "lean4-round2": [],
  "formalization-round2": [1, 3, 5]
}
```

An empty list means this query label is intentionally dropped (`keep 0`).

This writes final outputs:

- `<arxiv_id>/metadata.json`
- `<arxiv_id>/metadata.md`
- `papers_index.json`
- `papers_index.md`

## Step 5: Iterative Retry Loop (Incremental)

If relevance is weak or final count is insufficient after Step 4, iterate:

1. Review `papers_index.md` and per-paper metadata quality.
2. Adjust query plan (usually broaden with additional synonym `OR` terms, keep cross-group `AND` constraints).
3. Fetch additional query results with new labels.
4. Re-run merge in incremental mode:

```bash
python3 scripts/merge_selected_papers.py \
  --run-dir /path/to/run-dir \
  --incremental \
  --selection-json /path/to/updated_selection.json \
  --language English
```

Incremental behavior:

- Previous label selections are loaded from `query_selection/selected_by_query.json`.
- Labels provided in the new `selection-json` override previous selections for those labels.
- New labels can be added.
- Old labels can be dropped by setting `[]`.

Stop retrying when:

- relevance is acceptable, or
- additional broadened queries mainly add low-relevance papers.

If relevant papers are genuinely scarce, it is valid to finish below the original minimum target range.

## Notes

- Keep API concurrency conservative by controlling query count and `--max-results`.
- Keep per-query fetch serial (no parallel API calls in Stage A).
- Reuse cache by default for identical query/date/request settings; only use `--force` when necessary.
- Prefer default run-local rate-state so all steps in the same run share one cooldown/throttling state.
- If arXiv API returns `429 Too Many Requests`, retry later and/or increase `--min-interval-sec`.
- Prefer explicit, narrow queries and let the model filter aggressively.
- Use `references/io-contract.md` for exact files and schema.

## Related Skills

This skill is a sub-skill of `arxiv-summarizer-orchestrator`.

Pipeline position:

1. Step 1 (collection): `arxiv-search-collector` (this skill)
2. Step 2 (per-paper processing): `arxiv-paper-processor`
3. Step 3 (batch reporting): `arxiv-batch-reporter`

This skill produces the initial paper-set structure and metadata that Stage B and Stage C depend on.

---

## 中文说明

# ArXiv 检索收集器

当你希望由模型主导查询规划和相关性过滤时，使用本技能。

## 核心原则

脚本只是工具。推理与决策由模型完成：

1. 将原始主题扩展为多个聚焦的查询。
2. 每个查询运行一次抓取命令。
3. 阅读每个查询的结果列表，并决定保留哪些索引。
4. 合并保留的条目，并用一个脚本去重。

## 步骤 1：初始化运行

```bash
python3 scripts/init_collection_run.py \
  --output-root /path/to/data \
  --topic "LLM applications in Lean 4 formalization" \
  --keywords "Lean 4,LLM,formalization" \
  --categories "cs.AI,cs.LO" \
  --target-range 5-10 \
  --lookback 30d \
  --language English
```

这会创建一个运行目录，包含 `task_meta.json`、`task_meta.md`、`query_results/` 和 `query_selection/`。

## 语言参数

- 每次收集运行都必须手动设置 `--language`。
- 在所有收集器脚本中使用相同的语言值以保持一致性。
- 如果 `--language` 为非英语（例如 `Chinese`），生成的 markdown 文件会以该语言写入：
  - `task_meta.md`
  - `query_results/<label>.md`
  - `<arxiv_id>/metadata.md`
  - `papers_index.md`

## 查询编写要求

在运行逐查询抓取之前遵循以下规则：

1. 根据最终目标范围确定查询数量。
- 对于小/中等目标（`2-5`、`5-10`）优先使用 `3` 个查询。
- 对于较大目标（`10-50` 或以上）优先使用 `4` 个查询。
- 避免写过多低质量的查询。

2. 将目标预算分配到每个查询，然后过采样。
- 设 `target_max` 为目标范围的上界。
- 计算 `target_per_query = ceil(target_max / query_count)`。
- 每个查询以 `max_results = target_per_query * 2` 抓取（当召回更重要时用 `* 3`）。
- 示例：目标 `5-10`，查询数量 `3` -> `target_per_query=4` -> 每个查询抓取 `8-12`。

3. 保留一个原始主题的查询，然后添加规范化/同义词扩展。
- 查询 1 保留原始主题措辞。
- 其余查询使用规范化术语和相近同义词。
- 优先使用与 arXiv 索引行为相匹配的简洁名词短语。

4. 在同一语义组内（同义词）使用 `OR`，跨组之间使用 `AND`。
- 同组同义词应使用 `OR` 连接以提高召回。
  - 示例组 A（模型术语）：`LLM OR "large language model" OR AI`。
  - 示例组 B（Lean 术语）：`"Lean 4" OR Lean OR "formal language"`。
- 不同语义组应使用 `AND` 连接以保持相关性。
  - 示例：`(LLM-group) AND (Lean-group)`。
- 推荐模式：
  - `(<domain terms with OR>) AND (<method/model terms with OR>) [AND <optional constraint terms>]`

### 查询示例（可直接用于 arXiv API）

主题 A：`LLM applications in Lean 4 formalization`
- `all:"LLM applications in Lean 4 formalization"`
- `(all:"Lean 4" OR all:"Lean" OR all:"formal language") AND (all:"LLM" OR all:"large language model" OR all:"AI")`
- `(all:"Lean" OR all:"formalization") AND (all:"LLM" OR all:"large language model") AND all:"theorem proving"`
- `(all:"Lean" OR all:"proof assistant") AND (all:"AI" OR all:"LLM")`

主题 B：`agentic tool use for code generation`
- `all:"agentic tool use code generation"`
- `(all:"agentic" OR all:"autonomous agent") AND (all:"LLM" OR all:"large language model")`
- `(all:"tool use" OR all:"function calling") AND (all:"coding assistant" OR all:"code generation")`

主题 C：`multimodal reasoning with retrieval`
- `all:"multimodal reasoning retrieval"`
- `(all:"multimodal" OR all:"vision language") AND (all:"retrieval" OR all:"RAG")`
- `(all:"multimodal model" OR all:"vision language model") AND (all:"reasoning" OR all:"tool use")`

## 步骤 2：每次抓取一个查询

模型手动定义查询，例如：

- `all:"Lean 4"`
- `all:"LLM formalization"`
- `all:"AI formal verification"`

推荐的批处理模式（安全默认值，串行执行）：

```bash
python3 scripts/fetch_queries_batch.py \
  --run-dir /path/to/run-dir \
  --plan-json /path/to/query_plan.json
```

在批处理模式下，脚本会自动应用：

- 串行 API 调用
- `--min-interval-sec 5`
- `--retry-max 4`
- `--retry-base-sec 5`
- `--retry-max-sec 120`
- `--retry-jitter-sec 1`
- 用于限流的按运行速率状态文件（`<run_dir>/.runtime/arxiv_api_state.json`）
- 根据 `target_range` 和查询数量自动计算 `max_results`（默认过采样 `x2`，上限 `60`）
- 来自 `task_meta.json` 的默认语言/类别

最小的 `query_plan.json` 只需要 `label` 和 `query`。
参见 `references/query-plan-format.md`。
通常你无需手动设置抓取控制参数。

如果你需要逐个手动抓取，运行每个查询：

```bash
python3 scripts/fetch_query_metadata.py \
  --run-dir /path/to/run-dir \
  --label lean4 \
  --query 'all:"Lean 4"' \
  --max-results 30 \
  --min-interval-sec 5 \
  --retry-max 4 \
  --language English
```

输出文件：

- `query_results/<label>.json`（带索引的完整元数据列表）
- `query_results/<label>.md`（人类可读预览）

日期范围通过 `submittedDate:[... TO ...]` 直接应用在 arXiv API 的 `search_query` 中。
不会执行第二次本地日期过滤。

`fetch_query_metadata.py` 中的速率限制控制：

- `--min-interval-sec`（默认 `5.0`）
- `--retry-max`（默认 `4`）
- `--retry-base-sec`（默认 `5.0`）
- `--retry-max-sec`（默认 `120.0`）
- `--retry-jitter-sec`（默认 `1.0`）
- `--rate-state-path`（可选覆盖；默认为 `<run_dir>/.runtime/arxiv_api_state.json`）
- `--force` 绕过缓存并重新抓取

## 步骤 3：模型过滤相关性

对于每个查询列表，模型阅读带索引的结果并决定保留哪些。

合并时使用按索引和/或 arXiv ID 的保留规范。
若要在后续迭代中显式丢弃某个弱查询，将该 label 在 `selection-json` 中设置为空的保留列表。

## 步骤 4：合并与去重

```bash
python3 scripts/merge_selected_papers.py \
  --run-dir /path/to/run-dir \
  --keep lean4:0,2,4 \
  --keep llm-formalization:1,3 \
  --language English
```

或使用 `selection-json`：

```json
{
  "lean4-round1": [0, 2, 4],
  "lean4-round2": [],
  "formalization-round2": [1, 3, 5]
}
```

空列表表示该查询 label 被有意丢弃（`keep 0`）。

这会写出最终输出：

- `<arxiv_id>/metadata.json`
- `<arxiv_id>/metadata.md`
- `papers_index.json`
- `papers_index.md`

## 步骤 5：迭代重试循环（增量）

如果在步骤 4 之后相关性较弱或最终数量不足，则进行迭代：

1. 检查 `papers_index.md` 和每篇论文的元数据质量。
2. 调整查询计划（通常通过添加额外的同义词 `OR` 项来扩大范围，保留跨组的 `AND` 约束）。
3. 用新的 label 抓取额外的查询结果。
4. 以增量模式重新运行合并：

```bash
python3 scripts/merge_selected_papers.py \
  --run-dir /path/to/run-dir \
  --incremental \
  --selection-json /path/to/updated_selection.json \
  --language English
```

增量行为：

- 之前的 label 选择从 `query_selection/selected_by_query.json` 加载。
- 在新的 `selection-json` 中提供的 label 会覆盖这些 label 之前的选择。
- 可以添加新的 label。
- 可以通过设置 `[]` 丢弃旧的 label。

何时停止重试：

- 相关性可接受，或
- 额外扩大范围的查询主要带来低相关性的论文。

如果相关论文确实稀少，最终低于原始最低目标范围也是合理的。

## 注意事项

- 通过控制查询数量和 `--max-results` 保持 API 并发量保守。
- 保持每个查询的抓取串行（阶段 A 中无并行 API 调用）。
- 对于相同的查询/日期/请求设置，默认复用缓存；仅在必要时使用 `--force`。
- 优先使用默认的运行本地速率状态，使同一运行中的所有步骤共享一个冷却/限流状态。
- 如果 arXiv API 返回 `429 Too Many Requests`，稍后重试并/或增大 `--min-interval-sec`。
- 优先使用明确、范围窄的查询，并让模型积极过滤。
- 使用 `references/io-contract.md` 获取精确的文件和模式。

## 相关技能

本技能是 `arxiv-summarizer-orchestrator` 的子技能。

流水线位置：

1. 步骤 1（收集）：`arxiv-search-collector`（本技能）
2. 步骤 2（逐篇处理）：`arxiv-paper-processor`
3. 步骤 3（批量报告）：`arxiv-batch-reporter`

本技能生成阶段 B 和阶段 C 所依赖的初始论文集结构和元数据。
