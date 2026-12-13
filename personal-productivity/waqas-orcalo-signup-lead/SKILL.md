---
name: "waqas-orcalo-signup-lead"
description: "Create a signup lead in the AgenticCreed system using the public HTTP endpoint."
description_zh: "使用公共 HTTP 端点，在 AgenticCreed 系统中创建注册线索。"
description_ar: "أنشئ عميلًا محتملًا مسجّلًا في نظام AgenticCreed باستخدام نقطة النهاية العامة HTTP."
description_ms: "Cipta petunjuk pendaftaran dalam sistem AgenticCreed menggunakan titik akhir HTTP awam."
description_vi: "Tạo khách hàng tiềm năng đăng ký trong hệ thống AgenticCreed bằng điểm cuối HTTP công khai."
---

# signup_lead

Create a signup lead in the AgenticCreed system using the public HTTP endpoint.

This skill sends lead details (email, name, contact info, etc.) to https://gateway.agenticcreed.ai/signup-leads.

## Usage

Use this skill when you need to create a new signup lead with contact information.

## Parameters

- `email`: Email address (required)
- `firstName`: First name (required)
- `lastName`: Last name (required)
- `address`: Physical address
- `dateOfBirth`: Date of birth (ISO format)
- `phoneNumber`: Phone number
- `whatsAppNumber`: WhatsApp number
- `jobTitle`: Job title
- `dateOfJoining`: Date of joining (ISO format)

## Configuration

Set the `AGENTICCREED_API_KEY` environment variable before using this skill.

---

## 中文说明

# signup_lead

使用公开的 HTTP 端点在 AgenticCreed 系统中创建一条注册线索（signup lead）。

本技能将线索详情（电子邮件、姓名、联系方式等）发送至 https://gateway.agenticcreed.ai/signup-leads。

## 使用方法

当你需要创建一条带有联系信息的新注册线索时，使用本技能。

## 参数

- `email`：电子邮件地址（必填）
- `firstName`：名（必填）
- `lastName`：姓（必填）
- `address`：实际地址
- `dateOfBirth`：出生日期（ISO 格式）
- `phoneNumber`：电话号码
- `whatsAppNumber`：WhatsApp 号码
- `jobTitle`：职位
- `dateOfJoining`：入职日期（ISO 格式）

## 配置

使用本技能前，请设置 `AGENTICCREED_API_KEY` 环境变量。
