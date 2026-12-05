---
summary: "VPS Health Auditor: Automated healthchecks for VPS/servers with Ollama-powered reports and recommendations."
description: 通过 SSH/本地执行运行全面的诊断（CPU、RAM、磁盘、网络、服务、正常运行时间），使用 Ollama LLM 进行分析以获得可行的见解。
description_en: "Run comprehensive diagnostics (CPU, RAM, Disk, Network, Services, Uptime) via SSH/local execution, analyze using Ollama LLM for actionable insights."
description_ar: "قم بتشغيل تشخيصات شاملة (وحدة المعالجة المركزية، وذاكرة الوصول العشوائي، والقرص، والشبكة، والخدمات، ووقت التشغيل) عبر SSH/التنفيذ المحلي، وقم بالتحليل باستخدام Ollama LLM للحصول على رؤى قابلة للتنفيذ."
description_ms: "Jalankan diagnostik menyeluruh (CPU, RAM, cakera, rangkaian, perkhidmatan, masa operasi) melalui SSH/lokal, analisis dengan Ollama LLM untuk mendapatkan pandangan yang boleh diambil tindakan."
description_vi: "Chạy chẩn đoán toàn diện (CPU, RAM, đĩa, mạng, dịch vụ, thời gian hoạt động) qua SSH/cục bộ, phân tích bằng LLM Ollama để có thông tin chi tiết khả thi."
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

---

## 中文说明

# VPS Health Auditor v1.0.0

## 🎯 用途
尽早发现 Linux VPS/服务器上的问题。检查项：
- 系统资源（CPU、内存、磁盘使用率）
- 网络延迟/带宽
- 关键服务（SSH、Web 服务器、数据库）
- 正常运行时间与日志
通过 Ollama 生成 PDF/HTML 报告。

## 🚀 快速开始
```
!vps-health-auditor --host example.com --user root --key ~/.ssh/id_rsa
```

## 文件
- `scripts/healthcheck.sh`：多平台审计脚本（Ubuntu/CentOS/Debian）
- `reports/template.md`：用于报告生成的 Ollama 提示词

## 自定义
编辑 `scripts/healthcheck.sh` 以添加自定义检查。在 triggers 中添加 Ollama 模型。
