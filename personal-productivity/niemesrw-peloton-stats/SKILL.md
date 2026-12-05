---
name: peloton-stats
description: |
  获取并报告 Peloton 骑行锻炼统计数据。当用户想要查看他们的 Peloton 锻炼数据、每周骑行统计数据、骑行历史或表现指标时使用。直接点击 Peloton API（无依赖性）来提取骑行锻炼的总骑行次数、持续时间、卡路里、输出/功率和教练数据。
description_en: "Fetch and report Peloton cycling workout stats. Use when the user wants to see their Peloton workout data, weekly cycling stats, ride history, or performance metrics. Hits the Peloton API directly (no dependencies) to extract total ride count, duration, calories, output/power, and instructor data for cycling workouts."
description_ar: "احصل على إحصاءات تمارين ركوب Peloton وأبلغ عنها. استخدمها عندما يريد المستخدم عرض بيانات تمارين Peloton أو إحصاءات الركوب الأسبوعية أو سجل الركوب أو مقاييس الأداء. استعلم مباشرة من Peloton API (بدون اعتماديات) لاستخراج إجمالي عدد جلسات الركوب والمدة والسعرات والخرج/القدرة وبيانات المدرب."
description_ms: "Dapatkan dan laporkan statistik senaman berbasikal Peloton. Gunakan apabila pengguna ingin melihat data senaman Peloton mereka, statistik berbasikal mingguan, sejarah berbasikal atau metrik prestasi. Klik terus API Peloton (tanpa kebergantungan) untuk mengekstrak jumlah bilangan berbasikal, tempoh, kalori, output/kuasa dan data jurulatih."
description_vi: "Lấy và báo cáo số liệu thống kê bài tập đạp xe Peloton. Dùng khi người dùng muốn xem dữ liệu bài tập Peloton, thống kê đạp xe hàng tuần, lịch sử đạp xe hoặc chỉ số hiệu suất. Nhấp trực tiếp vào Peloton API (không phụ thuộc) để trích xuất tổng số lần đạp xe, thời lượng, calo, công suất/đầu ra và dữ liệu huấn luyện viên."
user-invocable: true
metadata:
  openclaw:
    requires:
      env:
        - PELOTON_USERNAME
        - PELOTON_PASSWORD
      config:
        - ~/.openclaw/agents/main/agent/auth-profiles.json
    primaryEnv: PELOTON_USERNAME
    emoji: "🚴"
---

# Peloton Stats

Fetch weekly cycling stats directly from the Peloton API. Zero dependencies — uses only Python stdlib.

## Setup

Store your Peloton credentials securely using OpenClaw's credential manager:

```bash
openclaw config set auth.profiles.peloton:default.type api_key
openclaw config set auth.profiles.peloton:default.provider peloton
openclaw config set auth.profiles.peloton:default.username "your-email@example.com"
openclaw config set auth.profiles.peloton:default.password "your-password"
```

Or edit `~/.openclaw/agents/main/agent/auth-profiles.json` directly:

```json
{
  "profiles": {
    "peloton:default": {
      "type": "api_key",
      "provider": "peloton",
      "username": "your-email@example.com",
      "password": "your-password"
    }
  }
}
```

## Usage

### Weekly Report

```bash
python3 ~/.openclaw/skills/peloton-stats/scripts/fetch_stats.py
```

Outputs markdown with:
- Total rides this week
- Total duration, calories, output (kJ)
- Average power (watts), resistance (%), cadence (RPM)
- Recent rides table (date, class, instructor, metrics)

## Data Retrieved

| Metric | Description |
|--------|-------------|
| **Total Rides** | Number of cycling workouts in last 7 days |
| **Duration** | Total minutes ridden |
| **Calories** | Total calories burned |
| **Output** | Total energy in kilojoules (kJ) |
| **Avg Power** | Average watts across all rides |
| **Avg Resistance** | Average resistance % |
| **Avg Cadence** | Average RPM |

## Notes

- Only fetches **cycling** workouts (not running, strength, yoga, etc.)
- Looks back **7 days** from runtime
- Requires active Peloton subscription
- Uses the unofficial Peloton API at `api.onepeloton.com`
