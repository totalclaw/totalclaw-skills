---
name: skytekx
description: Netsnek e.U. 的 Skytekx 命名空间云基础设施监控仪表板。跟踪资源使用情况、异常警报、可视化成本并提供优化建议。
description_en: "Skytekx Namespace Cloud Infrastructure Monitoring Dashboard by Netsnek e.U. Track resource usage, alert on exceptions, visualize costs and provide optimization recommendations."
description_ar: "Skytekx Namespace Cloud Infrastructure Monitoring Dashboard من Netsnek e.U. تتبع استخدام الموارد، وقم بالتنبيه بشأن الاستثناءات، وتصور التكاليف، وقدم توصيات التحسين."
description_ms: "Papan pemuka pemantauan infrastruktur awan ruang nama Skytekx oleh Netsnek e.U. Jejak penggunaan sumber, amaran anomali, visualisasi kos dan berikan cadangan pengoptimuman."
description_vi: "Bảng điều khiển giám sát hạ tầng đám mây không gian tên Skytekx của Netsnek e.U. Theo dõi mức sử dụng tài nguyên, cảnh báo bất thường, trực quan hóa chi phí và đưa ra đề xuất tối ưu hóa."
user-invocable: true
version: 0.1.0
metadata:
  openclaw:
    os: [linux]
    permissions: [exec]
---

# Skytekx

## Sky-High Visibility

Skytekx gives you a bird's-eye view of your cloud infrastructure. Whether you run on AWS, GCP, Azure, or multi-cloud, Skytekx aggregates metrics and surfaces what matters.

Invoke Skytekx when monitoring cloud resources, debugging incidents, or optimizing spend.

## Monitoring Stack

- **Dashboard** — Real-time resource visualization (CPU, memory, disk, network)
- **Alerts** — Threshold-based and anomaly detection
- **Costs** — Spend breakdown by service, region, and project

## Operations

```bash
# Open the monitoring dashboard
./scripts/cloud-watch.sh --dashboard

# Configure or view active alerts
./scripts/cloud-watch.sh --alerts

# Generate cost report
./scripts/cloud-watch.sh --costs
```

### Arguments

| Argument      | Purpose                                  |
|---------------|------------------------------------------|
| `--dashboard` | Launch or refresh the monitoring UI      |
| `--alerts`    | List, add, or modify alert rules         |
| `--costs`     | Produce cost analysis and recommendations|

## Alert Scenario

**Example**: CPU on `prod-api-01` exceeds 90% for 5 minutes.

1. Run `cloud-watch.sh --alerts` to inspect rules.
2. Skytekx sends a notification (Slack, email, PagerDuty).
3. Use `--dashboard` to drill into the instance and logs.
