---
name: attendance-sheet
description: 根据员工工作信息生成 xlsx 格式的专业考勤表。非常适合人力资源、团队管理和日常出勤跟踪。
description_en: "Generate professional attendance sheets in xlsx format based on Employee work information. Ideal for HR, team management and daily attendance tracking."
description_ar: "قم بإنشاء أوراق حضور احترافية بتنسيق xlsx استنادًا إلى معلومات عمل الموظفين. مثالي للموارد البشرية وإدارة الفريق وتتبع الحضور اليومي."
description_ms: "Jana jadual kehadiran profesional dalam format xlsx berdasarkan maklumat kerja Pekerja. Sangat sesuai untuk sumber manusia, pengurusan pasukan dan penjejakan kehadiran harian."
description_vi: "Tạo bảng chấm công chuyên nghiệp định dạng xlsx dựa trên thông tin công việc Nhân viên. Rất phù hợp cho nhân sự, quản lý nhóm và theo dõi chuyên cần hàng ngày."
version: 1.0.0
---

# Attendance Sheet Generator

## Overview

Generate professional attendance sheets (考勤表) in xlsx format based on employee work information. Input employee names, dates, and attendance status (normal, late, absent, leave, etc.) to automatically create formatted Excel files ready for HR or management use.

## When to Use

Use this skill when:
- Creating monthly attendance reports
- Generating employee attendance sheets
- Converting raw attendance data to formatted Excel
- HR needs standardized attendance documentation

## Input Format

Provide the following information:

```
员工: 张三, 李四, 王五
日期范围: 2024-01-01 至 2024-01-31
考勤类型: 正常出勤, 迟到, 早退, 缺勤, 请假, 加班
```

Or structured format:
```json
{
  "employees": ["张三", "李四", "王五"],
  "start_date": "2024-01-01",
  "end_date": "2024-01-31",
  "attendance_types": ["正常出勤", "迟到", "早退", "缺勤", "请假", "加班"]
}
```

## Output

Generates an xlsx file with:
- Employee names in rows
- Dates in columns
- Attendance status cells with color coding
- Summary statistics (total days, late count, etc.)
- Professional formatting

## Usage Examples

**Example 1 - Monthly Report:**
```
Input: 员工列表 + 1月考勤数据
Output: 2024年1月考勤表.xlsx
```

**Example 2 - Simple Attendance:**
```
Input: 今天出勤人员: 张三, 李四
Output: 出勤记录_20240101.xlsx
```

**Example 3 - Full Month with Multiple Types:**
```
Input: 全体员工12月考勤数据（含迟到、请假）
Output: 2024年12月考勤统计表.xlsx
```

## Resources

### scripts/
- `generate_attendance.py` - Main Python script for generating attendance sheets
