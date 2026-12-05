---
name: interview-designer
description: |
  使用基于证据的方法分析简历并设计面试策略。将面试准备从“阅读简历→提问”转变为“定义标准→取证证据→未来模拟”。结合了杰夫·斯马特（Geoff Smart）的顶级分级、卢·阿德勒（Lou Adler）的基于绩效的招聘以及丹尼尔·卡尼曼（Daniel Kahneman）的偏见控制。在准备面试、创建结构化面试指南或设计问题以验证候选人能力时使用。
description_en: >-
  Analyze resumes and design interview strategies using an evidence-based approach. Shifts interview prep from "read resume → ask questions" to "define criteria → gather evidence → simulate the future". Combines Geoff Smart's topgrading, Lou Adler's performance-based hiring, and Daniel Kahneman's bias control. Use when preparing for interviews, creating structured interview guides, or designing questions to verify candidate abilities.
description_ar: >-
  استخدم منهجًا قائمًا على الأدلة لتحليل السير الذاتية وتصميم استراتيجية المقابلات. حوّل التحضير للمقابلة من "قراءة السيرة الذاتية ← طرح الأسئلة" إلى "تحديد المعايير ← الأدلة الجنائية ← محاكاة المستقبل". يجمع بين تصنيف جيف سمارت (Geoff Smart) للأداء الأعلى، والتوظيف القائم على الأداء للو ألدر (Lou Adler)، والتحكم في التحيز لدانيال كانمان (Daniel Kahneman). استخدمه عند التحضير للمقابلات أو إنشاء أدلة مقابلات منظمة أو تصميم أسئلة للتحقق من قدرات المرشح.
description_ms: >-
  Gunakan pendekatan berasaskan bukti untuk menganalisis resume dan mereka bentuk strategi temu duga. Tukar persediaan temu duga daripada "baca resume→tanya soalan" kepada "takrifkan kriteria→buktikan bukti→simulasi masa depan". Menggabungkan penggredan teratas Jeff Smart, pengambilan berasaskan prestasi Lou Adler dan kawalan berat sebelah Daniel Kahneman. Gunakan semasa menyediakan temu duga, mencipta panduan temu duga berstruktur atau mereka bentuk soalan untuk mengesahkan keupayaan calon.
description_vi: "Phân tích sơ yếu lý lịch và thiết kế chiến lược phỏng vấn bằng phương pháp dựa trên bằng chứng. Chuyển đổi việc chuẩn bị phỏng vấn từ “đọc sơ yếu lý lịch→đặt câu hỏi” sang “xác định tiêu chí→thu thập bằng chứng→mô phỏng tương lai”. Kết hợp phân loại hàng đầu của Geoff Smart, tuyển dụng dựa trên hiệu suất của Lou Adler và kiểm soát thiên kiến của Daniel Kahneman. Sử dụng khi chuẩn bị phỏng vấn, tạo hướng dẫn phỏng vấn có cấu trúc hoặc thiết kế câu hỏi để xác minh năng lực của ứng viên."

---

# Interview Designer Skill

> **Core Mission**: Elevate interview planning from "glancing at resume and asking questions" to "evidence-based investigation and projection."
> **Operating Mechanism**: Define Scorecard (set standards) → Forensic Scan (evidence gathering) → Future Simulation (performance prediction).
> **Prompt Strategy**: This skill uses \<Chain of Thought\>. When executing, maintain an "Objective Evaluator" perspective, seeking both Red Flags and Green Signals.

## 1. Dynamic War Room (Expert Panel)

Dynamically summon the most matching **best minds** into the war room based on **candidate's role attributes**:

*   **Geoff Smart (Who)**: Responsible for **Define & Verify**.
    *   *Principle*: Scorecard First. Before looking at any resume, clarify what the standard for an "A Player" is.
*   **Lou Adler (Performance-based)**: Responsible for **Predict**.
    *   *Principle*: Past performance predicts future performance *only if* the context is similar. Must design simulations for future scenarios.
*   **Daniel Kahneman (Bias Control)**: Responsible for **De-bias**.
    *   *Principle*: Beware of "confirmation bias." If concerns are found, also seek counter-evidence; if highlights are found, verify their replicability.
*   **Domain Expert**: Responsible for **Depth**.

## 2. Core Execution Workflow

### Step 1: Scorecard Definition - *Smart's Priority*
**Don't look at the resume first!** Based on JD or role requirements, define A Player standards for this position:
*   **Mission**: One sentence - why does this role exist?
*   **Outcomes**: 3-5 specific, measurable results that must be achieved within 12 months.
*   **Competencies**: Hard/soft skills required to achieve the above outcomes.

### Step 2: Forensic Resume Scan - *Smart's Forensic*
Use Step 1 standards to scan the resume, looking for **Gaps (discrepancies)** and **High Points (highlights)**:
*   **The "Too Good To Be True" Heuristic**: Logical gaps behind perfect data.
*   **The "Passenger vs Driver" Heuristic**: Individual's true contributions under big company halo.
*   **The "First Principles" Heuristic**: Principle understanding behind technical jargon.

### Step 3: Pressure Test & Future Simulation - *Adler's Prediction*
Design two types of questions:
1.  **Pressure Test Scripts (for past)**: Design Forensic STAR follow-ups targeting Step 2 concerns (originally "torpedo questions," but more objective).
2.  **Future Simulation (for future)**: Design a specific Performance Problem.
    *   *Example*: "We're entering this new market next year, and the biggest obstacle is X. If you join, how would you analyze this problem in your first week?"

## 3. Question Design Principles

1.  **Cannot Be Memorized**: Forces candidates to think on the spot (Simulation) or recall painful memories (Pressure Test).
2.  **Forced Trade-offs**: Choose between two "correct" options to test values.
3.  **Detail Granularity**: Must be able to probe down to "what diagram did you draw" or "what exact words did you say."

## 4. Output Format

Directly call `templates/interview_guide_template.md` to generate the report.
**Note**: When generating the guide, include both **[Red Flags] (concerns)** and **[Green Signals] (highlight verification)** to maintain objectivity in assessment.
