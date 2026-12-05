---
name: pi-health
description: |
  树莓派健康监测器。检查 CPU 温度、节流状态、电压水平、内存/磁盘使用情况、风扇 RPM、超频检测和电源问题。在任何 Raspberry Pi（Pi 3/4/5、arm64/armhf）上监控 Pi 运行状况、诊断热节流、检查欠压或验证系统稳定性时使用。
description_en: "Raspberry Pi health monitor. Checks CPU temperature, throttling status, voltage levels, memory/disk usage, fan RPM, overclock detection, and power issues. Use when monitoring Pi health, diagnosing thermal throttling, checking undervoltage, or verifying system stability on any Raspberry Pi (Pi 3/4/5, arm64/armhf)."
description_ar: "مراقب صحة Raspberry Pi. يفحص درجة حرارة CPU وحالة الخنق ومستويات الجهد واستخدام الذاكرة/القرص وسرعة دوران المروحة وكشف رفع التردد ومشكلات الطاقة. يُستخدم لمراقبة صحة Pi على أي Raspberry Pi (Pi 3/4/5، arm64/armhf)، أو تشخيص الخنق الحراري، أو فحص انخفاض الجهد، أو التحقق من استقرار النظام."
description_ms: "Pemantau kesihatan Raspberry Pi. Semak suhu CPU, status throttling, tahap voltan, penggunaan memori/disk, RPM kipas, pengesanan overclock dan isu kuasa. Gunakan semasa memantau kesihatan Pi, mendiagnosis throttling haba, menyemak undervoltage atau mengesahkan kestabilan sistem pada mana-mana Raspberry Pi (Pi 3/4/5, arm64/armhf)."
description_vi: "Trình giám sát sức khỏe Raspberry Pi. Kiểm tra nhiệt độ CPU, trạng thái tiết lưu, mức điện áp, mức sử dụng bộ nhớ/đĩa, RPM quạt, phát hiện ép xung và các vấn đề nguồn điện. Dùng khi giám sát tình trạng hoạt động của Pi, chẩn đoán tiết lưu nhiệt, kiểm tra điện áp thấp hoặc xác minh độ ổn định của hệ thống trên bất kỳ Raspberry Pi nào (Pi 3/4/5, arm64/armhf)."

---

# Pi Health

Run the health check script:

```bash
bash scripts/health.sh
```

## What It Checks

| Check | Source | Warning | Critical |
|-------|--------|---------|----------|
| CPU Temperature | thermal_zone0 | >70°C | >80°C |
| Throttling | vcgencmd get_throttled | any flag set | under-voltage |
| Voltages | vcgencmd measure_volts | — | — |
| Memory | free -m | >75% | >90% |
| Disk | df / | >75% | >90% |
| CPU Frequency | cpufreq sysfs | — | — |
| Load Average | /proc/loadavg | >nCPU | >2×nCPU |
| Fan | hwmon sysfs | — | — |
| Overclock | config.txt | detected | — |
| Power | dmesg | — | under-voltage |

## Exit Codes

- `0` — Healthy (all checks passed)
- `1` — Warnings (non-critical issues)
- `2` — Critical (needs immediate attention)

## Requirements

- Raspberry Pi OS (Bookworm or later)
- `vcgencmd` (optional but recommended — comes with `libraspberrypi-bin`)
- `bc` (standard on Pi OS)
- No external dependencies or API keys
