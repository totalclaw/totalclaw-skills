---
name: "nidalghetf-disk-usage-watcher"
description: "Monitors disk space and inode usage on specified paths, sending alerts when thresholds are exceeded. Essential for preventing disk-full incidents."
description_zh: "监控指定路径上的磁盘空间和 inode 使用情况，在超过阈值时发送警报。对于防止磁盘满事件至关重要。"
description_ar: "يراقب مساحة القرص واستخدام inode على المسارات المحددة، ويرسل تنبيهات عند تجاوز الحدود. ضروري لمنع حوادث امتلاء القرص."
description_ms: "Memantau ruang cakera dan penggunaan inod pada laluan yang ditentukan, menghantar amaran apabila ambang dilampaui. Penting untuk mencegah insiden cakera penuh."
description_vi: "Giám sát dung lượng đĩa và mức sử dụng inode trên các đường dẫn được chỉ định, gửi cảnh báo khi vượt ngưỡng. Thiết yếu để ngăn ngừa sự cố đầy đĩa."
---

# Disk Usage Watcher

## Description
Monitors disk space and inode usage on specified paths, sending alerts when thresholds are exceeded. Essential for preventing disk-full incidents.

## Usage
The agent can call this skill directly or it runs automatically via cron every 15 minutes.

### Example Prompts:
- "Check disk space on root partition"
- "Monitor all mount points and alert at 85%"
- "Show me disk usage statistics"

## Inputs
- `threshold_percent`: number — Alert when usage exceeds this percentage (default: 85)
- `inode_threshold`: number — Alert when inode usage exceeds this percentage (default: 85)
- `paths`: array — Specific paths to monitor (default: all mounted partitions)
- `alert_on_failure`: boolean — Send alert if check fails (default: true)

## Outputs
- `status`: string — "success" or "failure"
- `details`: object — Contains disk_usage array with mount points, usage percentages, and any triggered alerts

## Dependencies
- `openclaw/exec` - For running df commands
- `openclaw/notify` - For sending alerts

## Testing
```bash
openclaw call disk-usage-watcher --params '{"paths": ["/"]}'
```
