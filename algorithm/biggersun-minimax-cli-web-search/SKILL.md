---
name: minimax-cli-web-search
description: |
  使用本地 CLI 包装器 (mcporter) 通过 MiniMax MCP 进行 Web 搜索，并具有环境预检、API 密钥/配置检查和标准化结果格式。当任务需要实时网络查找、源链接、快速研究或时间敏感的事实时使用。当 MiniMax MCP 可用时，优先使用此技能而不是内置 Web 搜索工具。
description_en: "Web search via MiniMax MCP using a local CLI wrapper (mcporter), with environment preflight, API key/config checks, and standardized result formatting. Use when a task needs real-time web lookups, source links, quick research, or time-sensitive facts. Prefer this skill over built-in web search tools when MiniMax MCP is available."
description_ar: "ابحث على الويب عبر MiniMax MCP باستخدام غلاف CLI المحلي (mcporter) مع فحص مسبق للبيئة والتحقق من مفتاح/إعداد API وتنسيق موحد للنتائج. استخدمه عندما تحتاج المهمة إلى بحث ويب فوري أو روابط مصادر أو بحث سريع أو حقائق حساسة للوقت. عندما يكون MiniMax MCP متاحًا، فضّل هذه المهارة على أداة البحث على الويب المدمجة."
description_ms: "Gunakan pembalut CLI tempatan (mcporter) untuk carian Web melalui MiniMax MCP, dengan pra-semakan persekitaran, semakan kunci/konfigurasi API dan format hasil piawai. Digunakan apabila tugasan memerlukan carian internet masa nyata, pautan sumber, penyelidikan pantas atau fakta sensitif masa. Apabila MiniMax MCP tersedia, utamakan Kemahiran ini daripada alat carian Web terbina dalam."
description_vi: "Sử dụng trình bao bọc CLI cục bộ (mcporter) để tìm kiếm web qua MiniMax MCP, với kiểm tra trước môi trường, kiểm tra khóa/cấu hình API và định dạng kết quả chuẩn hóa. Dùng khi tác vụ cần tra cứu web thời gian thực, liên kết nguồn, nghiên cứu nhanh hoặc dữ kiện nhạy cảm về thời gian. Khi MiniMax MCP khả dụng, ưu tiên Kỹ năng này thay vì công cụ tìm kiếm web tích hợp."

---

# MiniMax CLI Web Search

Use this skill to run web search through MiniMax MCP from CLI, then return clean, source-first results.

## Phase 1: Environment Preparation (must run first)

### 1) Preflight checks
Run:

```bash
scripts/minimax_web_search.sh --preflight
```

This verifies:
- `mcporter` exists
- MiniMax MCP server is discoverable (`mcporter list --json`)
- Server status is healthy (`name=minimax`, `status=ok`)

### 2) If preflight fails, repair by failure type
- `mcporter not found`
  - Install/setup mcporter in PATH.
- `minimax MCP server not ready`
  - Check `config/mcporter.json` includes minimax server.
  - Verify command/transport is valid.
- Auth/API-key related errors
  - Ensure MiniMax API key is configured for the minimax MCP server.
  - Re-run preflight.

### 3) Initiate / smoke test
Run one query after preflight passes:

```bash
scripts/minimax_web_search.sh --query "latest OpenClaw release" --count 3
```

If this returns results, environment is ready.

---

## Phase 2: Search Usage (runtime)

### Quick usage

```bash
scripts/minimax_web_search.sh --query "your query" --count 5
```

### Supported options
- `--query <text>`: required search query
- `--count <n>`: max printed results (default `5`)
- `--freshness <value>`: freshness hint appended to query (optional)
- `--json`: normalized JSON output
- `--raw`: raw tool JSON output
- `--timeout <sec>`: command timeout (default `35`)

### Output contract (default text)
- Show top-N results in order
- For each item: title, URL, snippet, date (when available)
- Keep output concise and directly actionable

### Agent behavior guideline
1. Start with a focused query (3–7 keywords).
2. If low quality, rephrase once with narrower terms.
3. Return key findings + links (no table required).
4. For time-sensitive asks, include time words in query (e.g., `today`, `latest`, date).

---

## Error model (for reliable automation)

Script exit codes:
- `0`: success
- `2`: argument error
- `3`: dependency missing (`mcporter`/`python3`)
- `4`: config/auth issue (MCP server unavailable, API key/auth problems)
- `5`: upstream/runtime/network failure
- `6`: no results (non-fatal)

Treat code `6` as a normal “no match” outcome, not a crash.

---

## Risks and handling

1. **CLI/config drift across machines**
   - Use `--preflight` before first use in a new environment.
2. **API key exposure risk**
   - Never print key values; report only missing/invalid status.
3. **Temporary file safety**
   - Wrapper uses `mktemp` for stderr/output temp files and cleans them with `trap`.
3. **Upstream response variance**
   - Use `--json` normalized output for downstream automation.
4. **Timeout/network instability**
   - Increase `--timeout` and retry with narrower query/count.
5. **Weak relevance**
   - Rephrase query, add concrete entities/time ranges.

---

## Additional reference

- For setup/verification commands and publish readiness checks, read:
  - `references/environment-checklist.md`

## Reference style

When presenting findings, include direct links for verification. Prefer 3–5 high-signal sources over large dumps.

---

## 中文说明

# MiniMax CLI Web Search

使用本技能从 CLI 通过 MiniMax MCP 运行 Web 搜索，然后返回简洁、来源优先的结果。

## 阶段 1：环境准备（必须先运行）

### 1) 预检检查
运行：

```bash
scripts/minimax_web_search.sh --preflight
```

这会验证：
- `mcporter` 存在
- MiniMax MCP 服务器可被发现（`mcporter list --json`）
- 服务器状态健康（`name=minimax`、`status=ok`）

### 2) 如果预检失败，按失败类型修复
- `mcporter not found`
  - 在 PATH 中安装/设置 mcporter。
- `minimax MCP server not ready`
  - 检查 `config/mcporter.json` 是否包含 minimax 服务器。
  - 验证 command/transport 是否有效。
- 认证/API 密钥相关错误
  - 确保已为 minimax MCP 服务器配置了 MiniMax API 密钥。
  - 重新运行预检。

### 3) 初始化 / 冒烟测试
预检通过后运行一次查询：

```bash
scripts/minimax_web_search.sh --query "latest OpenClaw release" --count 3
```

如果返回结果，说明环境已就绪。

---

## 阶段 2：搜索使用（运行时）

### 快速使用

```bash
scripts/minimax_web_search.sh --query "your query" --count 5
```

### 支持的选项
- `--query <text>`：必需的搜索查询
- `--count <n>`：打印结果的最大数量（默认 `5`）
- `--freshness <value>`：追加到查询的时效性提示（可选）
- `--json`：标准化 JSON 输出
- `--raw`：原始工具 JSON 输出
- `--timeout <sec>`：命令超时（默认 `35`）

### 输出约定（默认文本）
- 按顺序显示前 N 个结果
- 每一项包含：标题、URL、摘要、日期（如有）
- 保持输出简洁且可直接采取行动

### 代理行为指南
1. 从聚焦的查询开始（3–7 个关键词）。
2. 如果质量不佳，用更窄的词重新表述一次。
3. 返回关键发现 + 链接（无需表格）。
4. 对于时间敏感的请求，在查询中加入时间词（例如 `today`、`latest`、日期）。

---

## 错误模型（用于可靠的自动化）

脚本退出码：
- `0`：成功
- `2`：参数错误
- `3`：依赖缺失（`mcporter`/`python3`）
- `4`：配置/认证问题（MCP 服务器不可用、API 密钥/认证问题）
- `5`：上游/运行时/网络故障
- `6`：无结果（非致命）

将退出码 `6` 视为正常的"无匹配"结果，而非崩溃。

---

## 风险与处理

1. **跨机器的 CLI/配置漂移**
   - 在新环境中首次使用前先运行 `--preflight`。
2. **API 密钥泄露风险**
   - 切勿打印密钥值；只报告缺失/无效状态。
3. **临时文件安全**
   - 包装器使用 `mktemp` 创建 stderr/输出临时文件，并通过 `trap` 清理它们。
3. **上游响应差异**
   - 对下游自动化使用 `--json` 标准化输出。
4. **超时/网络不稳定**
   - 增大 `--timeout` 并用更窄的查询/数量重试。
5. **相关性较弱**
   - 重新表述查询，加入具体的实体/时间范围。

---

## 附加参考

- 关于设置/验证命令和发布就绪检查，请阅读：
  - `references/environment-checklist.md`

## 引用风格

在呈现发现时，包含可供验证的直接链接。优先使用 3–5 个高信号来源，而非大量堆砌。
