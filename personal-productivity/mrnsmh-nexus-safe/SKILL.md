---
name: "mrnsmh-nexus-safe"
description: "Autonomous local System Reliability Agent for OpenClaw."
description_zh: "面向 TotalClaw 的自主本地系统可靠性代理。"
description_ar: "وكيل موثوقية نظام محلي مستقل لـ TotalClaw."
description_ms: "Ejen Kebolehpercayaan Sistem Tempatan Autonomi untuk TotalClaw."
description_vi: "Tác nhân Độ tin cậy Hệ thống cục bộ tự động cho TotalClaw."
---

# Skill: Nexus-Safe (V1.3.0)

Autonomous local System Reliability Agent for OpenClaw.

## 🛡️ Privacy & Security Policy
- **Runtime Privacy**: Strictly 100% local. No metrics, logs, or system data ever leave your server. No outbound network calls are performed by the script.
- **Setup Notice**: An internet connection is required **only during initial setup** to install the `psutil` dependency via `pip`.
- **Safe-by-default**: Recovery actions are locked until explicitly enabled.

## 📋 Capabilities
- **/nexus-safe status** : Real-time system health (CPU, RAM, Disk, Load).
- **/nexus-safe logs <service>** : Diagnostic log retrieval (Docker/PM2).
- **/nexus-safe recover <service>** : Policy-controlled service restart.

## ⚙️ Logic & Enforcement
- **Allowlist Required**: Restarts only work for services in `NEXUS_SAFE_ALLOWED_DOCKER/PM2`.
- **Logs-First Policy**: The tool blocks recovery if logs haven't been reviewed within the last 5 minutes.
- **Rate Limiting**: Sliding window protection (Max 3 restarts per hour).

## 🚀 Installation
1. `pip install psutil`
2. Ensure `docker` and `pm2` are installed and in your PATH.

---

## 中文说明

# Skill: Nexus-Safe (V1.3.0)

为 OpenClaw 提供的自主本地系统可靠性代理。

## 🛡️ 隐私与安全策略
- **运行时隐私**：严格 100% 本地。任何指标、日志或系统数据都不会离开你的服务器。脚本不执行任何出站网络调用。
- **设置提示**：**仅在初始设置期间**需要互联网连接，以通过 `pip` 安装 `psutil` 依赖。
- **默认安全**：恢复操作在明确启用之前处于锁定状态。

## 📋 功能
- **/nexus-safe status**：实时系统健康状况（CPU、RAM、磁盘、负载）。
- **/nexus-safe logs <service>**：诊断日志检索（Docker/PM2）。
- **/nexus-safe recover <service>**：受策略控制的服务重启。

## ⚙️ 逻辑与强制执行
- **需要允许列表**：重启仅对 `NEXUS_SAFE_ALLOWED_DOCKER/PM2` 中的服务有效。
- **日志优先策略**：如果在最近 5 分钟内未审查日志，工具将阻止恢复。
- **速率限制**：滑动窗口保护（每小时最多 3 次重启）。

## 🚀 安装
1. `pip install psutil`
2. 确保 `docker` 和 `pm2` 已安装并在你的 PATH 中。
