---
name: recruiter-assistant
description: 专业的招聘流程助手。根据动态要求和人工智能熟练程度评估简历，提供关键的优缺点分析，并执行深圳特定的市场薪资基准（Boss直聘2026标准）。用于：(1) 严格的候选人筛选，(2) 关键技术评估，(3) 符合市场的薪资评估。
description_en: "Professional recruitment process assistant. Evaluate resumes based on dynamic requirements and AI proficiency, provide key strengths and weaknesses analysis, and implement Shenzhen-specific market salary benchmarks (Boss Direct Recruitment 2026 Standards). Used for: (1) rigorous candidate screening, (2) critical skills assessment, (3) market-aligned salary evaluation."
description_ar: "مساعد عملية التوظيف المهنية. قم بتقييم السير الذاتية بناءً على المتطلبات الديناميكية وكفاءة الذكاء الاصطناعي، وتوفير تحليل نقاط القوة والضعف الرئيسية، وتنفيذ معايير الرواتب الخاصة بالسوق في Shenzhen (معايير Boss Direct Recruitment 2026). يُستخدم في: (1) الفحص الدقيق للمرشحين، (2) تقييم المهارات المهمة، (3) تقييم الرواتب المتوافق مع السوق."
description_ms: "Pembantu proses pengambilan profesional. Menilai resume berdasarkan keperluan dinamik dan kemahiran AI, memberikan analisis kekuatan dan kelemahan utama, serta melaksanakan penanda aras gaji pasaran khusus Shenzhen (standard Boss Zhipin 2026). Digunakan untuk: (1) penyaringan calon yang ketat, (2) penilaian teknikal utama, (3) penilaian gaji yang sepadan dengan pasaran."
description_vi: "Trợ lý quy trình tuyển dụng chuyên nghiệp. Đánh giá sơ yếu lý lịch dựa trên yêu cầu động và mức độ thành thạo AI, cung cấp phân tích điểm mạnh và điểm yếu chính, và triển khai chuẩn lương thị trường đặc thù Thâm Quyến (Tiêu chuẩn Boss Direct Recruitment 2026). Dùng cho: (1) sàng lọc ứng viên nghiêm ngặt, (2) đánh giá kỹ năng quan trọng, (3) đánh giá lương phù hợp thị trường."

---

# Recruiter Assistant 🦞

This skill implements a high-bar recruitment workflow for technical hiring, specifically optimized for the Shenzhen market.

## Workflows

### 1. Rigorous Resume Screening
Evaluate a candidate with a critical lens.
- **Single**: `node scripts/screen_resume.js <path_to_resume> --lang <language> --yoe <years_of_experience>`
- **Batch**: `node scripts/batch_screen.js <folder_path> --threshold <score> --lang <language> --yoe <years_of_experience>`
- **Output Requirements**:
    1. **Strict Scoring**: Adheres to the 0-100 rubric in `references/hiring-criteria.md`. **High standards for "Senior" roles (must show architectural impact and expert AI usage).**
    2. **Detailed Analysis**: Explicitly lists at least 3-4 hard technical strengths and significant weaknesses/gaps.
    3. **Separate Reporting**: Each candidate evaluation must be saved/written to its own document.
    4. **Salary Benchmark**: Compares the candidate's expected salary against Shenzhen market rates (Boss Zhipin 2026).
    5. **HR Notification**: High-scoring candidates (>= threshold) should be summarized and sent to HR via the `message` tool.

### 2. AI Proficiency Evaluation
Mandatory check for AI tool usage (Cursor, Copilot, LLM APIs). Lack of AI usage is considered a significant productivity gap.

### 3. Interview Preparation & Summary
- **Questions**: `node scripts/generate_questions.js <input_json>` (Focuses on the identified "Cons").
- **Summarization**: `node scripts/summarize_interview.js <notes_file>` (Uses the template in `assets/report-template.md`).

## Market Benchmark (Shenzhen 2026)
Refer to [references/hiring-criteria.md](references/hiring-criteria.md) for the latest salary data and scoring rubrics.

## Core Principles
- **Critical Lens**: Do not give high scores easily. High seniority requires evidence of architectural impact.
- **Data-Driven**: Benchmarks must align with the current Shenzhen tech market.
- **AI-Forward**: Efficiency through AI is a core requirement for a modern senior engineer.
