---
name: internal-comms
description: 一组资源可帮助我使用我公司喜欢使用的格式编写各种内部通信。每当被要求撰写某种内部通信（状态报告、领导力更新、3P 更新、公司新闻通讯、常见问题解答、事件报告、项目更新等）时，Claude 都应该使用此技能。
description_en: "A set of resources that help me write a variety of internal communications in the format my company prefers to use. This Skill should be used whenever asked to write some kind of internal communication (status reports, leadership updates, 3P updates, company newsletters, FAQs, incident reports, project updates, etc.)."
description_ar: "مجموعة من الموارد التي تساعدني في كتابة مجموعة متنوعة من الاتصالات الداخلية بالتنسيق الذي تفضل شركتي استخدامه. يجب استخدام مهارة عندما يُطلب منك كتابة نوع ما من الاتصالات الداخلية (تقارير الحالة، تحديثات القيادة، تحديثات الأطراف الثالثة، النشرات الإخبارية للشركة، الأسئلة الشائعة، تقارير الحوادث، تحديثات المشروع، وما إلى ذلك)."
description_ms: "Satu set sumber untuk membantu saya menulis pelbagai komunikasi dalaman menggunakan format yang digemari syarikat saya. Setiap kali diminta menulis sejenis komunikasi dalaman (laporan status, kemas kini kepimpinan, kemas kini 3P, surat berita syarikat, Soalan Lazim, laporan insiden, kemas kini projek, dll.), Claude harus menggunakan Kemahiran ini."
description_vi: "Một bộ tài nguyên giúp tôi soạn thảo nhiều loại thông tin liên lạc nội bộ theo định dạng mà công ty tôi ưa dùng. Mỗi khi được yêu cầu viết một loại thông tin liên lạc nội bộ nào đó (báo cáo trạng thái, cập nhật lãnh đạo, cập nhật 3P, bản tin công ty, câu hỏi thường gặp, báo cáo sự cố, cập nhật dự án, v.v.), Claude nên dùng Kỹ năng này."
license: Complete terms in LICENSE.txt
---

## When to use this skill
To write internal communications, use this skill for:
- 3P updates (Progress, Plans, Problems)
- Company newsletters
- FAQ responses
- Status reports
- Leadership updates
- Project updates
- Incident reports

## How to use this skill

To write any internal communication:

1. **Identify the communication type** from the request
2. **Load the appropriate guideline file** from the `examples/` directory:
    - `examples/3p-updates.md` - For Progress/Plans/Problems team updates
    - `examples/company-newsletter.md` - For company-wide newsletters
    - `examples/faq-answers.md` - For answering frequently asked questions
    - `examples/general-comms.md` - For anything else that doesn't explicitly match one of the above
3. **Follow the specific instructions** in that file for formatting, tone, and content gathering

If the communication type doesn't match any existing guideline, ask for clarification or more context about the desired format.

## Keywords
3P updates, company newsletter, company comms, weekly update, faqs, common questions, updates, internal comms
