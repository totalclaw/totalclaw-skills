---
name: task-sync
description: |
  双向同步 TickTick (Dida) 和 Google Tasks，包括列表/项目映射、任务内容同步、完成同步和智能列表导出（今天、未来 7 天、全部）。当用户要求设置 OAuth、运行或安排同步、修复不匹配/已删除/已完成的任务或解决由于截止日期处理导致的 Google 日历重复行为时使用。
description_en: "Two-way sync between TickTick (Dida) and Google Tasks, including list/project mapping, task content sync, completion sync, and smart list export (Today, Next 7 Days, All). Use when the user asks to set up OAuth, run or schedule a sync, fix mismatched/deleted/completed tasks, or resolve Google Calendar duplicate behavior caused by due date handling."
description_ar: "مزامنة ثنائية الاتجاه بين TickTick (Dida) وGoogle Tasks، بما في ذلك تعيين القوائم/المشاريع ومزامنة محتوى المهام ومزامنة الإكمال وتصدير القوائم الذكية (اليوم، الأيام السبعة القادمة، الكل). يُستخدم عندما يطلب المستخدم إعداد OAuth أو تشغيل المزامنة أو جدولتها أو إصلاح المهام غير المتطابقة/المحذوفة/المكتملة أو حل سلوك تكرار Google Calendar الناتج عن معالجة تواريخ الاستحقاق."
description_ms: "Segerak dua hala TickTick (Dida) dan Google Tasks, termasuk pemetaan senarai/projek, penyegerakan kandungan tugasan, penyegerakan selesai dan eksport senarai pintar (hari ini, 7 hari akan datang, semua). Gunakan apabila pengguna meminta Tetapan OAuth, menjalankan atau menjadualkan penyegerakan, membaiki tugasan tidak sepadan/dipadam/selesai atau menyelesaikan tingkah laku pendua Google Calendar akibat pengendalian tarikh akhir."
description_vi: "Đồng bộ hai chiều TickTick (Dida) và Google Tasks, bao gồm ánh xạ danh sách/dự án, đồng bộ nội dung tác vụ, đồng bộ hoàn thành và xuất danh sách thông minh (Hôm nay, 7 ngày tới, Tất cả). Dùng khi người dùng yêu cầu Cài đặt OAuth, chạy hoặc lên lịch đồng bộ, sửa các tác vụ không khớp/đã xóa/đã hoàn thành hoặc giải quyết hành vi trùng lặp trên Google Lịch do xử lý ngày đến hạn."

---

# Task Sync

Operate and troubleshoot bidirectional task sync between TickTick and Google Tasks.

## Run

```bash
python {baseDir}/sync.py
```

## Setup Checklist

1. Python 3.10+ with: `google-auth google-auth-oauthlib google-api-python-client requests`
2. Enable Google Tasks API and run:
   ```bash
   python {baseDir}/scripts/setup_google_tasks.py
   ```
3. Create TickTick developer app and run:
   ```bash
   python {baseDir}/scripts/setup_ticktick.py
   ```
4. Configure `{baseDir}/config.json` token and data paths.

## Expected Behavior

- Sync Google Task Lists `<->` TickTick Projects by same name.
- Sync task title, completion status, and notes/content bidirectionally.
- Map TickTick priority to Google title prefix: `[★]` high, `[!]` medium.
- Export TickTick smart lists (Today, Next 7 Days, All) to Google Tasks one-way.

## Due-Date Rule (Calendar Duplicates)

- Keep due dates only in the "All" smart list.
- For other synced lists, forward date to TickTick then clear Google due date.
- Treat this as the source-of-truth rule when debugging duplicate Calendar items.

## Automation

```bash
# Cron: every 10 minutes
*/10 * * * * /path/to/python {baseDir}/sync.py >> /path/to/sync.log 2>&1
```

Use OpenClaw cron if available.

## Troubleshooting Workflow

1. Re-run both OAuth setup scripts if auth errors appear.
2. Verify `config.json` paths point to existing token files.
3. Run `python {baseDir}/sync.py` and inspect `sync_log.json` and `sync_db.json`.
4. Check API wrappers:
   - `{baseDir}/utils/google_api.py`
   - `{baseDir}/utils/ticktick_api.py`
