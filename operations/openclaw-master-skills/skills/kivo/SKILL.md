---
name: kivo
description: "KIVO — Agent Knowledge Iteration Engine. A knowledge management system for AI agents that provides knowledge extraction, storage, search, conflict resolution, and iterative learning capabilities. Use when building agent systems that need persistent, evolving knowledge bases."
description_zh: "KIVO——智能体知识迭代引擎。一个面向 AI 智能体的知识管理系统，提供知识提取、存储、搜索、冲突解决和迭代学习能力。适用于构建需要持久、可演进知识库的智能体系统。"
description_ar: "KIVO — محرك تكرار معرفة الوكلاء. نظام لإدارة المعرفة لوكلاء الذكاء الاصطناعي يوفر استخراج المعرفة وتخزينها والبحث فيها وحل التعارضات وقدرات التعلم التكراري. استخدمه عند بناء أنظمة وكلاء تحتاج إلى قواعد معرفة دائمة ومتطورة."
description_ms: "KIVO — Enjin Iterasi Pengetahuan Ejen. Sistem pengurusan pengetahuan untuk ejen AI yang menyediakan keupayaan pengekstrakan pengetahuan, penyimpanan, carian, penyelesaian konflik dan pembelajaran berulang. Gunakan apabila membina sistem ejen yang memerlukan pangkalan pengetahuan berterusan dan berkembang."
description_vi: "KIVO — Công cụ lặp lại tri thức cho agent. Hệ thống quản lý tri thức cho AI agent cung cấp khả năng trích xuất, lưu trữ, tìm kiếm, giải quyết xung đột và học lặp lại tri thức. Dùng khi xây dựng hệ thống agent cần cơ sở tri thức lâu dài, luôn phát triển."
license: MIT
---

# KIVO — Agent Knowledge Iteration Engine

Agent 知识平台。覆盖知识提取、存储、检索、迭代、调研、图谱、工作台全生命周期。

## Features

- Knowledge extraction and storage (SQLite-backed)
- Semantic and keyword search
- Conflict detection and resolution
- Knowledge distribution and subscription
- Multi-agent authentication and permissions
- Bootstrap initialization and health checks
- Document gate for doc-code consistency

## Quick Start

```bash
npm install @self-evolving-harness/kivo
```

```typescript
import { KnowledgeStore, ExtractionPipeline } from '@self-evolving-harness/kivo';

const store = new KnowledgeStore({ dbPath: './knowledge.db' });
const pipeline = new ExtractionPipeline({ store });
await pipeline.extract(document);
```

## CLI

```bash
npx kivo init        # Initialize knowledge base
npx kivo health      # Health check
npx kivo capabilities # Show capabilities
```
