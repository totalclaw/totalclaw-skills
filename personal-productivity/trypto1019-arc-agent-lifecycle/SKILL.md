---
name: agent-lifecycle
description: 管理自主代理的生命周期及其技能。跨代理环境的版本配置、计划升级、跟踪停用以及维护更改历史记录。
description_en: "Manage the life cycle of autonomous agents and their Skill. Version configuration, schedule upgrades, track decommissioning, and maintain change history across agent environments."
description_ar: "إدارة دورة حياة الوكلاء المستقلين ومهارة. تكوين الإصدار وجدولة الترقيات وتتبع إيقاف التشغيل والحفاظ على سجل التغيير عبر بيئات الوكيل."
description_ms: "Mengurus kitaran hayat ejen autonomi dan Kemahiran mereka. Konfigurasi versi merentas persekitaran ejen, peningkatan berjadual, penjejakan penyahaktifan dan penyelenggaraan sejarah perubahan."
description_vi: "Quản lý vòng đời của tác nhân tự trị và Kỹ năng của nó. Cấu hình phiên bản, lập kế hoạch nâng cấp, theo dõi ngừng sử dụng và duy trì lịch sử thay đổi trên các môi trường tác nhân."
user-invocable: true
metadata: {"openclaw": {"emoji": "🔄", "os": ["darwin", "linux"], "requires": {"bins": ["python3"]}}}
---

# Agent Lifecycle Manager

Track your agent's evolution from deployment to retirement. Version configurations, plan skill upgrades, and maintain a complete change history.

## Why This Exists

Agents evolve constantly — new skills installed, old ones retired, configurations changed, models swapped. Without lifecycle tracking, you cannot answer: "What was my agent running last Tuesday?" or "What changed when things broke?"

## Commands

### Snapshot current agent state
```bash
python3 {baseDir}/scripts/lifecycle.py snapshot --name "pre-upgrade"
```

### Compare two snapshots
```bash
python3 {baseDir}/scripts/lifecycle.py diff --from "pre-upgrade" --to "post-upgrade"
```

### List all snapshots
```bash
python3 {baseDir}/scripts/lifecycle.py list
```

### Rollback to a snapshot
```bash
python3 {baseDir}/scripts/lifecycle.py rollback --to "pre-upgrade" --dry-run
```

### Track a skill retirement
```bash
python3 {baseDir}/scripts/lifecycle.py retire --skill old-skill --reason "Replaced by new-skill v2"
```

### View change history
```bash
python3 {baseDir}/scripts/lifecycle.py history --limit 20
```

## What It Tracks

- **Installed skills**: Name, version, install date, last used
- **Configuration state**: Environment vars, model assignments, feature flags
- **Change events**: Installs, updates, removals, config changes
- **Retirement log**: Why skills were removed, what replaced them
- **Snapshots**: Point-in-time captures of full agent state

## Data Storage

Lifecycle data is stored in `~/.openclaw/lifecycle/` as JSON files.
