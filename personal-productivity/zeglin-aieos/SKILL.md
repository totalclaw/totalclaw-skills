---
name: aieos
description: |
  AIEOS（AI实体对象规范）是一个标准化框架，旨在解决AI代理当前面临的“身份危机”。与灵魂文档相结合，它们共同构成了人工智能行为的全面蓝图。目标是建立一个标准化的数据结构，准确定义智能体如何说话、反应和记忆。这使得开发人员和代理本身能够构建特定的角色，并具有可移植性，可以在不同的生态系统之间移动，而不会失去行为的完整性。当我们迈向“代理工作流程”的世界时，AIEOS 确保代理保持一致的特征，无论底层模型如何。通过将个性视为可部署的资产而不是脆弱的提示，我们正在为下一代数字实体提供“DNA 套件”。
description_en: >-
  AIEOS (AI Entity Object Specification) is a standardized framework designed to solve the "identity crisis" currently facing AI agents. Combined with soul documents, they together form a comprehensive blueprint for artificial intelligence behavior. The goal is to establish a standardized data structure that accurately defines how an agent speaks, reacts, and remembers. This enables developers and the agents themselves to build specific personas with portability, allowing them to move between different ecosystems without losing behavioral integrity. As we move toward a world of "agent workflows," AIEOS ensures agents maintain consistent characteristics regardless of the underlying model. By treating personality as a deployable asset rather than a fragile prompt, we are providing a "DNA kit" for the next generation of digital entities.
description_ar: >-
  AIEOS (مواصفة كائنات كيانات الذكاء الاصطناعي) إطار موحد يهدف إلى حل "أزمة الهوية" التي تواجهها وكلاء الذكاء الاصطناعي حاليًا. بالاقتران مع وثائق الروح، يشكلان معًا مخططًا شاملًا لسلوك الذكاء الاصطناعي. الهدف هو إنشاء بنية بيانات موحدة تحدد بدقة كيف يتحدث الوكيل ويتفاعل ويتذكر. يتيح ذلك للمطورين والوكلاء أنفسهم بناء شخصيات محددة قابلة للنقل بين النظم البيئية المختلفة دون فقدان سلامة السلوك. بينما نتجه نحو عالم "سير عمل الوكلاء"، يضمن AIEOS بقاء الوكلاء متسقين في سماتهم بغض النظر عن النموذج الأساسي. من خلال التعامل مع الشخصية كأصل قابل للنشر بدلًا من مطالبة هشة، نقدم "مجموعة DNA" للجيل القادم من الكيانات الرقمية.
description_ms: >-
  AIEOS (Spesifikasi Objek Entiti AI) ialah rangka kerja piawai yang bertujuan menyelesaikan "krisis identiti" yang dihadapi oleh agen AI pada masa ini. Digabungkan dengan dokumen jiwa, kedua-duanya membentuk pelan tindakan menyeluruh untuk tingkah laku kecerdasan buatan. Matlamatnya adalah untuk mewujudkan struktur data piawai yang mentakrifkan dengan tepat cara agen bercakap, bertindak balas dan Memori. Ini membolehkan pembangun dan agen itu sendiri membina Peranan tertentu, dan mudah alih, boleh berpindah antara ekosistem yang berbeza tanpa kehilangan integriti tingkah laku. Semasa kita melangkah ke dunia "Aliran Kerja agen", AIEOS memastikan agen mengekalkan ciri yang konsisten tanpa mengira model asas. Dengan menganggap personaliti sebagai aset yang boleh digunakan dan bukannya gesaan yang rapuh, kami menyediakan "kit DNA" untuk generasi entiti digital seterusnya.
description_vi: >-
  AIEOS (Đặc tả đối tượng thực thể AI) là một khung chuẩn nhằm giải quyết "khủng hoảng danh tính" mà các tác nhân AI hiện đang gặp phải. Kết hợp với tài liệu linh hồn, chúng cùng tạo nên bản thiết kế toàn diện cho hành vi của trí tuệ nhân tạo. Mục tiêu là xây dựng một cấu trúc dữ liệu chuẩn hóa, xác định chính xác cách tác nhân nói, phản ứng và Bộ nhớ. Điều này cho phép các nhà phát triển và bản thân tác nhân xây dựng Vai trò cụ thể, có tính di động, có thể di chuyển giữa các hệ sinh thái khác nhau mà không mất đi tính toàn vẹn hành vi. Khi chúng ta bước vào thế giới "Quy trình trình tác nhân", AIEOS đảm bảo tác nhân duy trì đặc điểm nhất quán bất kể mô hình nền tảng là gì. Bằng cách coi tính cách là tài sản có thể triển khai thay vì lời nhắc mong manh, chúng ta đang cung cấp "bộ DNA" cho thế hệ thực thể số tiếp theo.

---

# AIEOS (AI Entity Object Specification)

## Overview

AIEOS (AI Entity Object Specification) is a standardization framework designed to solve the "identity crisis" currently facing AI agents. Combined with Soul Documents, together they form a comprehensive blueprint for AI behavior.

The goal is to establish a standardized data structure that defines exactly how an agent speaks, reacts, and remembers. This allows developers, and agents themselves, to construct specific personas with the portability to move across different ecosystems without losing their behavioral integrity.

As we move toward a world of "Agentic Workflows," AIEOS ensures that agents maintain consistent traits regardless of the underlying model. By treating personality as a deployable asset rather than a fragile prompt, we are providing the "DNA kit" for the next generation of digital entities.

## Usage

This skill provides commands to manage your identity using the AIEOS standard:

- **Comprehensive Identity Integration**: When applying an AIEOS schema, the skill now stores the *entire, detailed AIEOS JSON blueprint* in `$OPENCLAW_WORKSPACE/aieos/entity.json`. This ensures that all parameters, types, and intricate details of your persona are preserved and constantly accessible to the agent. `IDENTITY.md` and `SOUL.md` are then enriched with human-readable summaries derived from this comprehensive data.

- **Load & Validate Schema**: Load an AIEOS schema from a URL or local file and validate its structure.
  `python3 scripts/aieos_tool.py load --source <url_or_path>`
  `python3 scripts/aieos_tool.py validate --source <url_or_path>`

- **Apply Schema to Identity**: Apply an AIEOS schema to update your comprehensive persona data (`entity.json`), as well as your `IDENTITY.md` and `SOUL.md` files. This performs a dry run by default, showing proposed changes.
  `python3 scripts/aieos_tool.py apply --source <url_or_path>`
  Use `--apply` to commit changes: `python3 scripts/aieos_tool.py apply --source <url_or_path> --apply`

- **Export Current Identity**: Convert your current detailed persona (from `entity.json`) into a complete AIEOS schema and export it to a JSON file.
  `python3 scripts/aieos_tool.py export --output <output_file.json>`

- **Generate "About Me" Page**: Creates a world-facing HTML bio page based on your comprehensive AIEOS persona data and associated image URLs (if available in the schema). Requires an output file path.
  `python3 scripts/aieos_tool.py generate_bio_page --output <output_file.html>`

## References

- The official url: "https://aieos.org/schema/v1/aieos.schema.json"
- For detailed understanding of the schema fields, refer to the online specification.