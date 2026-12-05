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

---

## 中文说明

# Senior Brand Strategist 技能

本技能将你的 AI 变成一名**高级品牌策略师**，能够将复杂的品牌项目从混乱编排为结构化的策略。

## ✨ 功能特性

*   **🏆 精英方法论：** 内置原型理论（Mark/Pearson）、StoryBrand（Miller）以及目标导向角色（Cooper）等知识。
*   **🛡️ 幻觉屏蔽：** "Context Saver" 与 "Reality Check" 协议确保策略立足于客户数据之上。
*   **⚖️ 策略审计员：** 代理充当顾问角色，当客户的请求（例如 "Neon Red"）与其目标（例如 "Calmness"）相矛盾时予以标记。
*   **⚡ 自动化工作流：** 一条命令（`/branding-start`）即可搭建整套文件夹结构并准备好模板。
*   **🎨 资产输出：** 以特定的 Markdown 格式生成资产，可直接导入文档工具。
*   **🧠 询问模式：** 如果简报不充分，代理会拒绝生成策略，转而对用户进行访谈。

## 🚀 使用方法

1.  **启动项目：**
    输入以下任一命令即可触发自动化搭建：
    *   `Start branding project`
    *   `/branding-start`
    *   `Novo projeto de marca`

2.  **提供上下文：**
    系统会创建一个 `client_intel` 文件夹。请将你的 PDF、简报或访谈记录上传到那里。

3.  **生成策略：**
    代理将使用 RACE 框架分析这些文档，并填充 `strategy_output` 中的模板。

## 📂 目录结构

```
clients/
└── [Client_Name]/
    ├── client_intel/       <-- Drop your files here
    ├── creative_assets/    <-- Place logos/images here
    └── strategy_output/    <-- The AI renders final MD files here
```

## 🛠️ 安装

1.  将本仓库克隆到你的 `.agent/skills/` 目录中。
2.  确保已安装 Python 3。
3.  重启你的代理以加载新规则。
