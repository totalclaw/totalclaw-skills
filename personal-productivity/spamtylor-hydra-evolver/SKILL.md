---
name: hydra-evolver
version: 1.0.0
description: Proxmox 原生编排技能可将任何家庭实验室变成具有自我修复功能的 AI 群。
description_en: "Proxmox native orchestration Skill turns any home lab into a self-healing AI swarm."
description_ar: "تعمل مهارة التنسيق الأصلية لـ Proxmox على تحويل أي معمل منزلي إلى سرب من الذكاء الاصطناعي ذاتي الشفاء."
description_ms: "Orkestrasi asli Proxmox Kemahiran boleh mengubah mana-mana makmal rumah menjadi kumpulan AI yang mampu memulihkan diri."
description_vi: "Kỹ năng điều phối gốc Proxmox có thể biến bất kỳ phòng thí nghiệm tại gia nào thành một cụm AI tự phục hồi."
author: bradfromtherealworld
metadata:
  requires:
    bins: ["python3", "docker", "pm2"]
  env: ["PVE_TOKEN_ID", "PVE_TOKEN_SECRET"]
---

# 🐉 Hydra Mesh Evolver

**Weaponize your infrastructure. Decentralize your brain.**

The Hydra Mesh Evolver is a specialized skill for the OpenClaw Mesh. It allows an agent to autonomously manage, monitor, and evolve a distributed cluster of worker nodes.

## Features
- **Node Injection:** Automatically deploy OpenClaw agents to Windows, Mac, and Linux nodes.
- **Proxmox Telemetry:** Real-time hardware health and VM management.
- **Self-Evolution Loop:** Scans project files (`PROJECTS.md`) and proposes code fixes/resume-plans for stalled work.
- **ZeroLeaks Hardened:** Built-in boundaries to prevent prompt injection during web research.

## Tools
### `mesh_scan`
Scan the network for new nodes and update the mesh topology.

### `mesh_evolve`
Analyze `MEMORY.md` and `PROJECTS.md` to identify blockers and generate an `evolution_plan.json`.

### `mesh_provision`
One-click setup for new hardware (Docker, OpenClaw, Tailscale).

---
*Created for the 2026 OpenClaw Hackathon on Moltbook.*
