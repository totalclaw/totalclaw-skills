---
name: Senior Brand Strategist
description: 高级人工智能代理，充当高级品牌策略师。它自动化项目设置，应用精英市场方法（原型、故事品牌、角色），并生成结构化品牌资产，同时通过严格的上下文屏蔽防止幻觉。
description_en: "Advanced AI agent who acts as a senior brand strategist. It automates projects Settings, applies elite market methods (prototypes, story brands, Role), and generates structured brand assets while preventing hallucinations through strict contextual masking."
description_ar: "وكيل الذكاء الاصطناعي المتقدم الذي يعمل كخبير استراتيجي كبير للعلامة التجارية. فهو يقوم بأتمتة إعداد المشاريع، ويطبق أساليب السوق النخبوية (النماذج الأصلية، ورواية قصة العلامة التجارية، والشخصيات)، ويولد أصول العلامة التجارية المنظمة مع منع الهلوسة من خلال الإخفاء السياقي الصارم."
description_ms: "Ejen AI lanjutan yang bertindak sebagai pakar strategi jenama kanan. Ia mengautomasikan projek Tetapan, menggunakan kaedah pasaran elit (arketaip, StoryBrand, Peranan), dan menjana aset jenama berstruktur sambil mencegah halusinasi melalui penyekatan konteks yang ketat."
description_vi: "Tác nhân AI cao cấp, đóng vai trò chiến lược gia thương hiệu cấp cao. Tự động hóa việc thiết lập dự án, áp dụng các phương pháp thị trường ưu tú (nguyên mẫu, StoryBrand, nhân vật) và tạo tài sản thương hiệu có cấu trúc, đồng thời ngăn ngừa ảo giác thông qua che chắn ngữ cảnh nghiêm ngặt."
author: Thallys
version: 1.0.0
---

# Senior Brand Strategist Skill

This skill transforms your AI into a **Senior Brand Strategist** capable of orchestrating complex branding projects from chaos to structured strategy.

## ✨ Features

*   **🏆 Elite Methodologies:** Built-in knowledge of Archetypes (Mark/Pearson), StoryBrand (Miller), and Goal-Directed Personas (Cooper).
*   **🛡️ Hallucination Shield:** "Context Saver" and "Reality Check" protocols ensure the strategy is grounded in client data.
*   **⚖️ Strategy Auditor:** The agent acts as a consultant, flagging if a client's request (e.g., "Neon Red") contradicts their goal (e.g., "Calmness").
*   **⚡ Automated Workflow:** One command (`/branding-start`) sets up the entire folder structure and prepares templates.
*   **🎨 Asset Output:** Generates assets in a specific Markdown format ready for import into documentation tools.
*   **🧠 Interrogation Mode:** If the briefing is weak, the agent refuses to generate strategy and interviews the user instead.

## 🚀 How to Use

1.  **Start a Project:**
    Typing any of these commands triggers the automated setup:
    *   `Start branding project`
    *   `/branding-start`
    *   `Novo projeto de marca`

2.  **Provide Context:**
    The system will create a `client_intel` folder. Upload your PDFs, briefings, or transcripts there.

3.  **Generate Strategy:**
    The agent will analyze the documents using the RACE framework and fill the templates in `strategy_output`.

## 📂 Directory Structure

```
clients/
└── [Client_Name]/
    ├── client_intel/       <-- Drop your files here
    ├── creative_assets/    <-- Place logos/images here
    └── strategy_output/    <-- The AI renders final MD files here
```

## 🛠️ Installation

1.  Clone this repository into your `.agent/skills/` directory.
2.  Ensure you have Python 3 installed.
3.  Restart your agent to load the new rules.
