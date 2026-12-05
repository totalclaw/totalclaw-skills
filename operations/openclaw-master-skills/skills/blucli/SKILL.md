---
name: blucli
description: BluOS CLI (blu) for discovery, playback, grouping, and volume.
description_zh: "BluOS CLI（blu），用于发现、播放、分组和音量控制。"
description_ar: "واجهة سطر أوامر BluOS (blu) للاكتشاف والتشغيل والتجميع ومستوى الصوت."
description_ms: "CLI BluOS (blu) untuk penemuan, main balik, pengelompokan dan kelantangan."
description_vi: "CLI BluOS (blu) để khám phá, phát lại, nhóm và âm lượng."
homepage: https://blucli.sh
metadata: {"clawdbot":{"emoji":"🫐","requires":{"bins":["blu"]},"install":[{"id":"go","kind":"go","module":"github.com/steipete/blucli/cmd/blu@latest","bins":["blu"],"label":"Install blucli (go)"}]}}
---

# blucli (blu)

Use `blu` to control Bluesound/NAD players.

Quick start
- `blu devices` (pick target)
- `blu --device <id> status`
- `blu play|pause|stop`
- `blu volume set 15`

Target selection (in priority order)
- `--device <id|name|alias>`
- `BLU_DEVICE`
- config default (if set)

Common tasks
- Grouping: `blu group status|add|remove`
- TuneIn search/play: `blu tunein search "query"`, `blu tunein play "query"`

Prefer `--json` for scripts. Confirm the target device before changing playback.
