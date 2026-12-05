---
name: office-document-specialist-suite
description: 用于创建、编辑和分析 Microsoft Office 文档（Word、Excel、PowerPoint）的高级套件。提供用于自动化报告和文档管理的专用工具。
description_en: "Advanced suite for creating, editing and analyzing Microsoft Office documents (Word, Excel, PowerPoint). Provides dedicated tools for automated reporting and document management."
description_ar: "مجموعة متقدمة لإنشاء وتحرير وتحليل مستندات Microsoft Office (Word وExcel وPowerPoint). يوفر أدوات مخصصة لإعداد التقارير الآلية وإدارة المستندات."
description_ms: "Suite lanjutan untuk mencipta, menyunting dan menganalisis dokumen Microsoft Office (Word, Excel, PowerPoint). Menyediakan alat khusus untuk automasi laporan dan pengurusan dokumen."
description_vi: "Bộ công cụ nâng cao để tạo, chỉnh sửa và phân tích tài liệu Microsoft Office (Word, Excel, PowerPoint). Cung cấp các công cụ chuyên dụng để tự động hóa báo cáo và quản lý tài liệu."
metadata:
  {
    "openclaw": {
      "emoji": "📄",
      "requires": { 
        "bins": ["python3"], 
        "pip": ["python-docx", "openpyxl", "python-pptx"] 
      }
    }
  }
---

# Office Document Specialist Suite

A specialized toolset for professional document manipulation.

## Features

- **Word (.docx)**: Create and edit professional reports, manage styles, and insert tables/images.
- **Excel (.xlsx)**: Data analysis, automated spreadsheet generation, and complex formatting.
- **PowerPoint (.pptx)**: Automated slide deck creation from structured data.

## Usage

Each tool in the suite is designed to be called programmatically by the agent or via the provided CLI scripts.

## Installation

Run the included `setup.sh` to initialize the Python virtual environment and install dependencies.
