---
name: "waqas-orcalo-agenticcreed-signup-lead"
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
