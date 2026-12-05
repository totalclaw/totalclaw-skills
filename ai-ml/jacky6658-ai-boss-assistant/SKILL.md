---
name: ai-boss-assistant
description: 将任何人工智能转变为具有经过实战考验的角色和工作流程的专业行政助理。用于 Google Workspace 集成（Gmail、日历、云端硬盘）、里程碑交付系统和安全准则的完整模板。
description_en: "Transform any artificial intelligence into a professional administrative assistant with battle-tested Role and Workflow processes. Complete template for Google Workspace integration (Gmail, Calendar, Drive), milestone delivery system, and security guidelines."
description_ar: "قم بتحويل أي ذكاء اصطناعي إلى مساعد إداري محترف من خلال عمليات دور وسير العمل التي تم اختبارها في المعركة. نموذج كامل لتكامل Google Workspace (Gmail والتقويم وDrive) ونظام تسليم المعالم وإرشادات الأمان."
description_ms: "Tukar mana-mana AI kepada pembantu eksekutif profesional dengan Peranan dan Aliran Kerja proses yang telah terbukti. Templat lengkap untuk integrasi Google Workspace (Gmail, Kalendar, Drive), sistem penghantaran pencapaian dan garis panduan keselamatan."
description_vi: "Chuyển đổi bất kỳ AI nào thành trợ lý hành chính chuyên nghiệp với Vai trò và Quy trình trình đã được kiểm chứng thực tế. Mẫu đầy đủ cho tích hợp Google Workspace (Gmail, Lịch, Drive), hệ thống giao mốc và hướng dẫn an toàn."
homepage: https://github.com/jacky6658/ai-boss-assistant
metadata:
  {
    "openclaw":
      {
        "emoji": "💼",
        "requires": { "bins": ["node"] },
      },
  }
---

# AI Boss Assistant

> Transform any AI into a professional executive assistant with battle-tested personas and workflows.

## Overview

This skill provides complete templates to train an AI agent as your personal boss assistant. It includes:

- **Persona Framework**: Define how your AI thinks, communicates, and behaves
- **Milestone Delivery**: Break big tasks into manageable stages
- **Google Workspace Integration**: Gmail, Calendar, Drive automation
- **Security Guidelines**: Built-in privacy and permission rules

## Quick Usage

### Train Your AI

Ask the AI to read and learn from these files in order:

```
Please read and learn from:
1. agent-persona/PERSONA.md - Core personality
2. agent-persona/COMMUNICATION.md - How to communicate
3. agent-persona/WORKFLOW.md - Milestone delivery system
4. agent-persona/RULES.md - Behavioral rules
```

### Example Commands

After training, you can say:

```
"Check my calendar for tomorrow and summarize"
"Help me draft a reply to the latest email from [client]"
"Create a project plan for [task] with milestones"
"What's on my todo list today?"
```

## Key Concepts

### AI Employee vs Chatbot

This template creates an "AI Employee" that:
- ✅ Proactively executes tasks
- ✅ Provides complete solutions
- ✅ Has judgment and opinions
- ✅ Delivers results, not just answers

### Milestone Delivery

Big tasks are broken into stages:
```
Task → M1 → Deliver → OK → M2 → Deliver → OK → Done
```

This prevents "black box" operations and allows review at each stage.

### Externalized Memory

Important info is written to files:
- `MEMORY.md` - Long-term memory
- `memory/YYYY-MM-DD.md` - Daily logs

## Requirements

- OpenClaw 1.0+
- Node.js 18+
- Google Account (for Workspace integration)
- gog CLI (for Google Workspace)

## Installation

```bash
# Install gog for Google Workspace
npm install -g gog
gog auth login --services gmail,calendar,drive
```

## Files Structure

```
agent-persona/     - Core persona templates
setup/             - Installation guides  
examples/          - Conversation examples
security/          - Security guidelines
tasks/             - Task management templates
```

## Links

- **GitHub**: https://github.com/jacky6658/ai-boss-assistant
- **Documentation**: See README.md for full documentation
- **Issues**: https://github.com/jacky6658/ai-boss-assistant/issues
