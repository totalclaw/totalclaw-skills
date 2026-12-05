---
name: cron-retry
description: 连接恢复时自动重试失败的 cron 作业。当 cron 作业由于网络错误而失败时使用，并且应在连接恢复后重试。与心跳集成以检测失败的作业并自动重新运行它们。
description_en: "Automatically retry failed cron jobs when the connection is restored. Used when the cron job fails due to a network error and should be retried after the connection is restored. Integrates with heartbeats to detect failed jobs and automatically rerun them."
description_ar: "إعادة محاولة مهام cron الفاشلة تلقائيًا عند استعادة الاتصال. يُستخدم عند فشل مهمة cron بسبب خطأ في الشبكة ويجب إعادة المحاولة بعد استعادة الاتصال. يتكامل مع نبضات القلب لاكتشاف المهام الفاشلة وإعادة تشغيلها تلقائيًا."
description_ms: "Cuba semula tugasan cron yang gagal secara automatik apabila sambungan pulih. Digunakan apabila tugasan cron gagal akibat ralat rangkaian dan patut dicuba semula selepas sambungan pulih. Bersepadu dengan denyutan jantung untuk mengesan tugasan gagal dan menjalankannya semula secara automatik."
description_vi: "Tự động thử lại các tác vụ cron thất bại khi kết nối được khôi phục. Dùng khi tác vụ cron thất bại do lỗi mạng và nên thử lại sau khi kết nối được khôi phục. Tích hợp với nhịp tim để phát hiện tác vụ thất bại và tự động chạy lại."

---

# Cron Retry Skill

Automatically detect and retry cron jobs that failed due to network/connection errors.

## Quick Start (Heartbeat Integration)

Add this to your `HEARTBEAT.md`:

```markdown
## Cron Recovery Check
Check for cron jobs with lastStatus: "error". If the error matches network patterns (connection error, sendMessage failed, fetch failed, ETIMEDOUT, ECONNREFUSED), retry the job using cron tool with action: "run" and the job ID. Report what was recovered.
```

That's it. On each heartbeat, failed network jobs get retried automatically.

## How It Works

1. On heartbeat, check all cron jobs via `cron list`
2. Filter for jobs where `lastStatus = "error"` and `enabled = true`
3. Check if `lastError` matches network-related patterns
4. Re-run eligible jobs via `cron run`
5. Report results

## Network Error Patterns (Retryable)

These errors indicate transient network issues worth retrying:

- `Network request.*failed`
- `Connection error`
- `ECONNREFUSED`
- `ETIMEDOUT`
- `ENOTFOUND`
- `sendMessage.*failed`
- `fetch failed`
- `socket hang up`

## What Gets Retried vs Skipped

**Retried:**
- Network timeouts
- Connection refused
- Message send failures
- DNS lookup failures

**Skipped (not retried):**
- Logic errors (bad config, missing data)
- Auth failures
- Disabled jobs
- Jobs that just ran successfully

## Manual Recovery Check

To check and retry failed jobs manually:

```bash
# List all jobs and their status
clawdbot cron list

# Find failed jobs
clawdbot cron list | jq '.jobs[] | select(.state.lastStatus == "error") | {name, error: .state.lastError}'

# Retry a specific job
clawdbot cron run --id <JOB_ID>
```

## Agent Implementation

When implementing the heartbeat check:

```
1. Call cron tool with action: "list"
2. For each job in response.jobs:
   - Skip if job.enabled !== true
   - Skip if job.state.lastStatus !== "error"
   - Check if job.state.lastError matches network patterns
   - If retryable: call cron tool with action: "run", jobId: job.id
3. Report: "Recovered X jobs" or "No failed jobs to recover"
```

## Example Scenario

1. **7:00 PM** — Evening briefing cron fires
2. **Network hiccup** — Telegram send fails
3. **Job marked** `lastStatus: "error"`, `lastError: "Network request for 'sendMessage' failed!"`
4. **7:15 PM** — Connection restored, heartbeat runs
5. **Skill detects** the failed job, sees it's a network error
6. **Retries** the job → briefing delivered
7. **Reports**: "Recovered 1 job: evening-wrap-briefing"

## Safety

- Only retries transient network errors
- Respects job enabled state
- Won't create retry loops (checks lastRunAtMs)
- Reports all recovery attempts
