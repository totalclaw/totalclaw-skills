---
name: "bluesbell-ai-act-risk-check"
description: "Quickly assesses a preliminary risk classification for an AI system based on the high-risk categories listed in Annex III of the EU AI Act (focusing on biometrics, critical infrastructure, education, employment, essential services, law enforcement, and justice)."
description_zh: "根据《欧盟人工智能法案》附件三列出的高风险类别（重点关注生物识别、关键基础设施、教育、就业、基本服务、执法和司法），快速评估AI系统的初步风险分类。"
description_ar: "تقييم سريع لتصنيف أولي لمخاطر نظام ذكاء اصطناعي استنادًا إلى فئات المخاطر العالية المدرجة في الملحق الثالث من قانون الذكاء الاصطناعي الأوروبي (مع التركيز على القياسات الحيوية والبنية التحتية الحيوية والتعليم والتوظيف والخدمات الأساسية وإنفاذ القانون والعدالة)."
description_ms: "Menilai secara pantas klasifikasi risiko awal untuk sistem AI berdasarkan kategori berisiko tinggi yang disenaraikan dalam Lampiran III EU AI Act (memberi tumpuan kepada biometrik, infrastruktur kritikal, pendidikan, pekerjaan, perkhidmatan penting, penguatkuasaan undang-undang dan keadilan)."
description_vi: "Đánh giá nhanh phân loại rủi ro sơ bộ cho một hệ thống AI dựa trên các danh mục rủi ro cao được liệt kê trong Phụ lục III của Đạo luật AI EU (tập trung vào sinh trắc học, cơ sở hạ tầng trọng yếu, giáo dục, việc làm, dịch vụ thiết yếu, thực thi pháp luật và tư pháp)."
---

# SKILL.md - AI Act Risk Check

## `ai-act-risk-check`

**Description:** Quickly assesses a preliminary risk classification for an AI system based on the high-risk categories listed in Annex III of the EU AI Act (focusing on biometrics, critical infrastructure, education, employment, essential services, law enforcement, and justice).

**Usage:**
\`\`\`bash
ai-act-risk-check "Our system is an AI algorithm that screens job applications based on predicted performance metrics."
\`\`\`

**Output:** A determination of HIGH-RISK or LOW-RISK, along with the relevant Annex III category (if high-risk).

**Dependencies:** None (uses pure shell and `oracle` via `exec` for inference).

**Execution Logic:** Passes the user's description to an LLM for classification against the hard-coded Annex III criteria.
