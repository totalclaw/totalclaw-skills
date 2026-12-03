---
summary: "VPS Health Auditor: Automated healthchecks for VPS/servers with Ollama-powered reports and recommendations."
description: 通过 SSH/本地执行运行全面的诊断（CPU、RAM、磁盘、网络、服务、正常运行时间），使用 Ollama LLM 进行分析以获得可行的见解。
triggers:
  - "audit my VPS"
  - "check VPS health"
  - "server health report"
  - "VPS auditor"
read_when:
  - "\"VPS health\" in message"
  - "\"server check\" in message"
---

# VPS Health Auditor v1.0.0

## 🎯 Purpose
Detect issues on Linux VPS/servers early. Checks:
- System resources (CPU, mem, disk usage)
- Network latency/bandwidth
- Key services (SSH, web server, DB)
- Uptime & logs
Generates PDF/HTML report via Ollama.

## 🚀 Quick Start
```
!vps-health-auditor --host example.com --user root --key ~/.ssh/id_rsa
```

## Files
- `scripts/healthcheck.sh`: Multi-platform audit script (Ubuntu/CentOS/Debian)
- `reports/template.md`: Ollama prompt for report gen

## Customization
Edit `scripts/healthcheck.sh` for custom checks. Add Ollama model in triggers.
