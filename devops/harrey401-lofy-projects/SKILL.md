---
name: lofy-projects
description: |
  Lofy AI 助手的项目管理 — 通过里程碑、优先级评分引擎（紧迫性 × 工作相关性 × 动力 × 能量匹配）、会议准备自动化、时间记录、过时项目警报和工作会议建议来跟踪多个项目。在管理项目、确定工作优先级、准备会议或跟踪里程碑和截止日期时使用。
description_en: "Project management for the Lofy AI assistant — track multiple projects via milestones, a priority scoring engine (urgency × work relevance × motivation × energy match), meeting prep automation, time logging, stale project alerts, and work meeting suggestions. Use when managing projects, prioritizing work, preparing for meetings, or tracking milestones and deadlines."
description_ar: "إدارة المشاريع لمساعد Lofy AI — تتبّع مشاريع متعددة عبر المعالم ومحرك تقييم الأولويات (الإلحاح × صلة العمل × الدافع × مطابقة الطاقة)، وأتمتة التحضير للاجتماعات، وتسجيل الوقت، وتنبيهات المشاريع المتقادمة، واقتراحات اجتماعات العمل. يُستخدم عند إدارة المشاريع أو تحديد أولويات العمل أو التحضير للاجتماعات أو تتبّع المعالم والمواعيد النهائية."
description_ms: "Pengurusan projek pembantu Lofy AI — menjejak berbilang projek melalui pencapaian, skor keutamaan Enjin (keterdesakan × kaitan kerja × motivasi × padanan tenaga), automasi persediaan mesyuarat, perekodan masa, amaran projek lapuk dan cadangan sesi kerja. Gunakan semasa mengurus projek, mengutamakan kerja, menyediakan mesyuarat atau menjejak pencapaian dan tarikh akhir."
description_vi: "Quản lý dự án của trợ lý Lofy AI — theo dõi nhiều dự án qua cột mốc, công cụ chấm điểm ưu tiên (mức độ khẩn cấp × mức liên quan công việc × động lực × mức phù hợp năng lượng), tự động hóa chuẩn bị cuộc họp, ghi nhật ký thời gian, cảnh báo dự án quá hạn và đề xuất cuộc họp công việc. Sử dụng khi quản lý dự án, ưu tiên công việc, chuẩn bị cuộc họp hoặc theo dõi cột mốc và thời hạn."

---

# Project Pilot — Project & Academic Manager

Keeps projects, coursework, and research organized. Tracks status, deadlines, blockers, and helps prioritize work time.

## Data File: `data/projects.json`

```json
{
  "projects": {
    "example_project": {
      "name": "Example Project",
      "status": "active",
      "phase": "Phase 1",
      "description": "",
      "stack": [],
      "milestones": [
        { "name": "Milestone 1", "status": "in_progress", "target_date": null }
      ],
      "blockers": [],
      "next_actions": [],
      "time_log": [],
      "last_updated": null,
      "job_relevance": "high"
    }
  },
  "academic": { "graduation": null, "deadlines": [], "meetings": [] }
}
```

## Priority Engine

When user asks "what should I work on?":

```
Priority = (Urgency × 3) + (Job_Relevance × 2) + (Momentum × 1) + (Energy_Match × 1)

Urgency (0-5): 5=due today, 4=48h, 3=this week, 2=this month, 1=no deadline, 0=backlog
Job_Relevance (0-5): 5=critical, 4=high, 3=medium, 2=portfolio, 1=low, 0=none
Momentum (0-3): 3=active progress, 2=touched last 3 days, 1=stale 1-2 weeks, 0=cold 2+ weeks
Energy_Match (0-2): 2=matches current energy, 1=neutral, 0=mismatch
```

### Time-Based Recommendations
- **< 30 min:** Quick tasks — email, review, read, update docs
- **30-60 min:** Medium — write one function, prep notes, apply to 1 job
- **1-2 hours:** Focused — implement a feature, write paper section, debug
- **2+ hours:** Deep work — major development sessions

## Meeting Prep

When a meeting is detected:
1. Identify related project
2. Pull recent time_log entries since last meeting
3. List current blockers
4. Generate 2-3 questions to ask
5. Suggest what to demo/present
6. Send prep 2 hours before

## Status Updates via Natural Language

- "Worked on [project] for 2 hours" → update time_log, last_updated
- "[Feature] is working now" → update milestone status
- "Stuck on [issue]" → add to blockers
- "Meeting moved to Thursday" → update meetings

## Instructions

1. Always read `data/projects.json` before responding about projects
2. Update JSON after any project conversation
3. For "what should I work on?" — ONE clear recommendation + one alternative
4. Flag stale projects: "[Project] hasn't been touched in X days"
5. Before meetings, proactively send prep
6. Prioritize job-critical projects unless there's a deadline override
