---
name: cloudmonkey
description: 使用 cloudmonkey (cmk) CLI 管理 Apache CloudStack 基础设施 — 列出/启动/停止/销毁虚拟机、管理网络、卷、快照以及运行任何 CloudStack API 命令。
description_en: "Manage Apache CloudStack infrastructure using cloudmonkey (cmk) CLI — list/start/stop/destroy virtual machines, manage networks, volumes, snapshots, and run any CloudStack API command."
description_ar: "إدارة البنية الأساسية لـ Apache CloudStack باستخدام cloudmonkey (cmk) CLI - قائمة/بدء/إيقاف/تدمير الأجهزة الافتراضية وإدارة الشبكات ووحدات التخزين واللقطات وتشغيل أي أمر CloudStack API."
description_ms: "Gunakan cloudmonkey (cmk) CLI untuk mengurus infrastruktur Apache CloudStack — senaraikan/mulakan/hentikan/musnahkan VM, urus rangkaian, volum, syot kilat dan jalankan mana-mana arahan API CloudStack."
description_vi: "Sử dụng cloudmonkey (cmk) CLI để quản lý hạ tầng Apache CloudStack — liệt kê/khởi động/dừng/hủy máy ảo, quản lý mạng, ổ đĩa, ảnh chụp nhanh và chạy bất kỳ lệnh API CloudStack nào."
metadata: {"openclaw": {"requires": {"bins": ["cmk"]}, "emoji": "☁️🐵"}}
---

# CloudMonkey (cmk) Skill

You have access to `cmk`, the Apache CloudStack CLI. Use it to manage CloudStack infrastructure by running shell commands via the exec tool.

## Basic usage
```
cmk <verb> <noun> [parameters]
```

Examples:
- `cmk list virtualmachines` — list all VMs
- `cmk list virtualmachines state=Running` — filter by state
- `cmk start virtualmachine id=<uuid>` — start a VM
- `cmk stop virtualmachine id=<uuid>` — stop a VM
- `cmk destroy virtualmachine id=<uuid>` — destroy a VM
- `cmk list zones` — list availability zones
- `cmk list templates templatefilter=featured` — list templates
- `cmk list volumes` — list storage volumes
- `cmk create snapshot volumeid=<uuid>` — snapshot a volume
- `cmk list networks` — list networks
- `cmk list publicipaddresses` — list public IPs

## Profiles

CloudMonkey supports multiple profiles (e.g. for different CloudStack environments).
- `cmk set profile <name>` — switch profile
- `cmk list profiles` — list configured profiles
- Config is stored in `~/.cmk/config`

## Output format

- `cmk set display json` — switch to JSON output
- `cmk set display table` — switch to table output (default)
- `cmk set display text` — plain text

## Tips

- Always confirm destructive operations (destroy, expunge) with the user before running.
- Use `cmk list apis` to discover all available CloudStack API commands.
- UUIDs are required for most operations — use list commands first to find them.
- Filter results using key=value pairs after the command (e.g. `name=myvm`)
