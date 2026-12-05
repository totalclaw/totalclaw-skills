---
name: FACEPALM
displayName: FACEPALM
description: 交叉检查 OpenClaw 控制台日志与聊天历史记录（最近 5 分钟）并使用 Codex 5.3 来解决问题。可以手动调用或与其他技能集成的独立故障排除工具。
description_en: "Cross-check the OpenClaw console log with the chat history (last 5 minutes) and use Codex 5.3 to resolve the issue. Standalone troubleshooting tool that can be invoked manually or integrated with other Skill."
description_ar: "قم بمراجعة سجل وحدة التحكم OpenClaw مع سجل الدردشة (آخر 5 دقائق) واستخدم Codex 5.3 لحل المشكلة. أداة مستقلة لاستكشاف الأخطاء وإصلاحها يمكن استدعاؤها يدويًا أو دمجها مع أجهزة مهارة الأخرى."
description_ms: "Semak silang log konsol OpenClaw dan sejarah sembang (5 minit terakhir) dan gunakan Codex 5.3 untuk menyelesaikan masalah. Alat penyelesaian masalah bebas yang boleh dipanggil secara manual atau disepadukan dengan Kemahiran lain."
description_vi: "Kiểm tra chéo nhật ký bảng điều khiển OpenClaw và lịch sử trò chuyện (5 phút gần nhất) và dùng Codex 5.3 để giải quyết vấn đề. Công cụ khắc phục sự cố độc lập có thể gọi thủ công hoặc tích hợp với các Kỹ năng khác."
version: 1.0.0
---

# FACEPALM

## Description

Crosscheck OpenClaw console logs with chat history (last 5 mins) and use Codex 5.3 to troubleshoot issues. Standalone troubleshooting tool that can be invoked manually or integrated with other skills.

# FACEPALM

**Crosscheck console logs with chat history to troubleshoot issues intelligently.**

FACEPALM analyzes OpenClaw console logs (`gateway.log`) and chat history from the last 5 minutes, then uses Codex 5.3 to diagnose and troubleshoot issues. It's automatically invoked by Agent Swarm when troubleshooting loops are detected.


## Usage

- **Automatic:** Invoked by Agent Swarm when a troubleshooting loop is detected (repeated errors, failed attempts)
- **Manual:** Run directly when you need intelligent troubleshooting analysis

```bash
python3 workspace/skills/FACEPALM/scripts/facepalm.py [--minutes N] [--json]
```


## Features

- Reads `gateway.log` from the last 5 minutes
- Extracts chat history from active session transcripts
- Crosschecks console errors with chat context
- Uses Codex 5.3 (`openrouter/openai/gpt-5.3-codex`) for intelligent troubleshooting
- Returns actionable diagnosis and fixes


## Requirements

- OpenClaw with `gateway.log` and session transcripts
- OpenRouter API key configured (for Codex 5.3 access)
- `openclaw` CLI on PATH (for invoking Codex via `openclaw agent`)


## Links

- **GitHub:** https://github.com/RuneweaverStudios/FACEPALM
- **ClawHub:** Update base URL when new instance is live. Current: https://clawhub.ai/skills/FACEPALM (when published)
- **Related:** [Agent Swarm](https://clawhub.ai/skills/agent-swarm) - Automatically invokes FACEPALM
