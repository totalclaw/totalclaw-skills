---
name: agenticflow-skills
description: 使用 AgenticFlow 构建 AI 工作流程、代理和劳动力系统的综合指南。在设计具有各种节点类型的工作流、配置单个代理或编排劳动力协作模式时使用。
description_en: "A comprehensive guide to building AI process, agent, and workforce systems using AgenticFlow. Use when designing Workflow with various node types, configuring a single agent, or orchestrating workforce collaboration patterns."
description_ar: "دليل شامل لبناء أنظمة عمليات الذكاء الاصطناعي والوكلاء والقوى العاملة باستخدام AgenticFlow. يُستخدم عند تصميم سير العمل بأنواع العقد المختلفة، أو تكوين وكيل واحد، أو تنسيق أنماط تعاون القوى العاملة."
description_ms: "Panduan komprehensif untuk membina aliran AI, ejen dan sistem tenaga kerja menggunakan AgenticFlow. Gunakan semasa mereka bentuk Aliran Kerja dengan pelbagai jenis nod, mengkonfigurasi ejen individu atau mengatur corak kerjasama tenaga kerja."
description_vi: "Hướng dẫn toàn diện để xây dựng quy trình AI, tác nhân và hệ thống lực lượng lao động bằng AgenticFlow. Sử dụng khi thiết kế quy trình với nhiều loại nút khác nhau, cấu hình một tác nhân hoặc điều phối các mẫu cộng tác lực lượng lao động."
license: MIT
---

# AgenticFlow Skills

AgenticFlow is a platform for building AI-powered automation workflows, intelligent agents, and workforce systems.

## Quick Navigation

| Topic | When to Use | Reference |
|-------|-------------|-----------|
| **Workflow** | Building automation flows with nodes | [workflow/overview.md](./reference/workflow/overview.md) |
| **Agent** | Creating single intelligent agents | [reference/agent/overview.md](./reference/agent/overview.md) |
| **Workforce** | Orchestrating multiple agents | [reference/workforce/overview.md](./reference/workforce/overview.md) |

---

## Workflow

Workflows are linear automation pipelines composed of sequential nodes. Each node performs a specific action.

| Guide | Description |
|-------|-------------|
| [overview.md](./reference/workflow/overview.md) | Core concepts, schemas, execution model |
| [how-to-build.md](./reference/workflow/how-to-build.md) | Step-by-step build guide |
| [how-to-run.md](./reference/workflow/how-to-run.md) | Execute workflows and handle results |
| [node-types.md](./reference/workflow/node-types.md) | Node type schemas and discovery |
| [connections.md](./reference/workflow/connections.md) | Connection providers and setup |

### Node Types Overview

| Category | Example Node Types | Purpose |
|----------|-------------------|---------|
| **AI/LLM** | `claude_ask`, `openai_chat`, `gemini` | AI model calls, text generation |
| **Image Generation** | `generate_image`, `dall_e` | Create images from prompts |
| **Data Processing** | `json_parse`, `text_transform` | Transform and manipulate data |
| **Integrations** | `slack_send`, `gmail`, `notion` | Connect to 300+ external services (MCPs) |
| **API Calls** | `http_request`, `webhook` | HTTP requests and webhooks |
| **File Operations** | `file_upload`, `pdf_parse` | Upload, download, process files |

> **Note**: Workflows in AgenticFlow are **linear and sequential** - nodes execute top to bottom with no branching or loops.

---

## Agent

An Agent is an AI entity with specific capabilities, tools, and a defined persona.

**To learn about agent configuration, load:** [reference/agent/overview.md](./reference/agent/overview.md)

---

## Workforce

Workforce systems coordinate multiple agents to solve complex tasks collaboratively.

**To understand orchestration patterns, load:** [reference/workforce/overview.md](./reference/workforce/overview.md)

### Common Patterns

- **Supervisor** - One agent delegates to specialists
- **Swarm** - Agents self-organize dynamically
- **Pipeline** - Sequential agent handoffs
- **Debate** - Agents discuss to reach consensus

---

## Glossary

For terminology and definitions, see [reference/glossary.md](./reference/glossary.md).
