---
name: facebook
description: Facebook Graph API 工作流程的 OpenClaw 技能专注于使用直接 HTTPS 请求的页面发布、评论和页面管理。
description_en: "Facebook Graph API Workflow Cheng's OpenClaw Skill focuses on page publishing, commenting, and page management using direct HTTPS requests."
description_ar: "الرسم البياني لفيسبوك API سير العمل يركز Cheng OpenClaw مهارة على نشر الصفحة والتعليق عليها وإدارة الصفحة باستخدام طلبات HTTPS المباشرة."
description_ms: "API Aliran Kerja Facebook Graph OpenClaw Kemahiran memberi tumpuan kepada penyiaran halaman, ulasan dan pengurusan halaman menggunakan permintaan HTTPS langsung."
description_vi: "Facebook Graph API Quy trình trình OpenClaw Kỹ năng tập trung vào đăng bài, bình luận và quản lý trang bằng yêu cầu HTTPS trực tiếp."

---

# Facebook Graph API Skill (Advanced)

## Purpose
Provide a production-oriented guide for building Facebook Graph API workflows for Pages: publishing posts, managing comments, and operating Page content safely using direct HTTPS calls.

## Best fit
- You need Page posting and comment workflows.
- You want a professional command design and safe operational guidance.
- You prefer direct HTTP requests rather than SDKs.

## Not a fit
- You need advanced ads or marketing APIs.
- You must use complex browser-based OAuth flows.

## Quick orientation
- Read `references/graph-api-overview.md` for base URLs, versions, and request patterns.
- Read `references/page-posting.md` for Page publishing workflows and fields.
- Read `references/comments-moderation.md` for comment actions and moderation flows.
- Read `references/permissions-and-tokens.md` for access types and scope guidance.
- Read `references/webhooks.md` for subscriptions and verification steps.
- Read `references/http-request-templates.md` for concrete HTTP request payloads.

## Required inputs
- Facebook App ID and App Secret.
- Target Page ID(s).
- Token strategy: user token → Page access token.
- Required permissions and review status.

## Expected output
- A clear Page workflow plan, permissions checklist, and operational guardrails.

## Operational notes
- Use least-privilege permissions.
- Handle rate limits and retries.
- Log minimal identifiers only.

## Security notes
- Never log tokens or app secrets.
- Validate webhook signatures.
