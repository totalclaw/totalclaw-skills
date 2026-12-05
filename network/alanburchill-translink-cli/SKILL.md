---
name: translink-cli
description: "使用本地 translink_* 命令或插件斜杠命令查询、排除故障并解释 Translink SEQ GTFS 静态 + 实时数据。用于计划查找、停靠点/路线/行程连接、车辆/行程实时检查、警报、模式漂移审查、PK/FK 推理和分页过滤。"
description_en: "Query, troubleshoot, and interpret Translink SEQ GTFS static + live data using native translink_* commands or plugin slash commands. Used for plan lookup, stop/route/trip connections, vehicle/trip live inspection, alerts, pattern drift review, PK/FK inference and pagination filtering."
description_ar: "الاستعلام عن بيانات Translink SEQ GTFS الثابتة + المباشرة واستكشاف الأخطاء وإصلاحها وتفسيرها باستخدام أوامر translink_* الأصلية أو أوامر الشرطة المائلة للمكونات الإضافية. يستخدم للبحث عن الخطة، واتصالات التوقف/المسار/الرحلة، والفحص المباشر للمركبة/الرحلة، والتنبيهات، ومراجعة انحراف النمط، واستدلال PK/FK وتصفية الصفحات."
description_ms: "Gunakan arahan translink_* tempatan atau arahan slash pemalam untuk menyoal, menyelesaikan masalah dan menerangkan data statik + masa nyata Translink SEQ GTFS. Untuk carian jadual, sambungan hentian/laluan/perjalanan, semakan masa nyata kenderaan/perjalanan, amaran, semakan hanyutan mod, penaakulan PK/FK dan penapisan berhalaman."
description_vi: "Sử dụng lệnh translink_* cục bộ hoặc lệnh gạch chéo của plugin để truy vấn, khắc phục sự cố và giải thích dữ liệu tĩnh + thời gian thực Translink SEQ GTFS. Dùng cho tra cứu lịch trình, kết nối điểm dừng/tuyến/hành trình, kiểm tra thời gian thực xe/hành trình, cảnh báo, rà soát lệch mẫu, suy luận PK/FK và lọc phân trang."

---

# Translink CLI Skill

Use when working with Translink data in this environment.

## Prerequisite

This skill requires the Translink CLI scripts to be installed and available in PATH.

- CLI repo: `https://github.com/alanburchill/traslink-cli-scripts`
- Expected commands: `translink_*` (or equivalent wrappers that expose the same command names)

If the CLI is not installed, stop and ask the user to install it first.

## Command surfaces

- Shell CLI: `translink_*`
- Plugin slash commands: `/translink_*` and `/translink <command> [args...]`

## Core workflow

1. Refresh or validate cache/schema with `translink_schedule_refresh` when freshness is uncertain.
2. Query with shared parameters (`--where`, `--contains`, `--in`, `--page`, `--per-page`, etc.).
3. On strict field errors, use fuzzy suggestions in the JSON error payload to auto-correct.
4. Use PK/FK references for joins across routes/trips/stops/stop_times/calendar/shapes.
5. For authoritative current schema, read generated schema docs first.

## Shared parameter contract

All commands support:
- `--where field=value` (repeatable)
- `--contains field=text` (repeatable)
- `--in field=v1,v2,...` (repeatable)
- `--fields a,b,c`
- `--sort field`
- `--order asc|desc`
- `--page N`
- `--per-page N` (default 20)
- `--format table|json|csv`
- `--count-only`

Realtime extras:
- `--expand` (include nested JSON fields)
- `--raw` (include full raw entity JSON)
- `--time epoch|iso`

Schedule extras:
- `--refresh`
- `--schema`

## Runtime behavior

- Static cache: `~/.openclaw/cache/translink/`
- TTL: 24h
- Daily refresh cron (example): 5:00 AM local time (`translink:schedule-refresh`)
- Refresh lock prevents concurrent extract races.
- Schema is header-driven and auto-adapts to added columns.

## Read these references as needed

- `references/commands.md` — command/param/error contract
- `references/usage.md` — examples
- `references/relationships.md` — PK/FK joins
- `references/schema-generated.md` — auto-generated live schema (authoritative)
- `references/column-meanings.md` — GTFS field semantics
