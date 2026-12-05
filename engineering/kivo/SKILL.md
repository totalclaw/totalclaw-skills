---
name: kivo
description: KIVO — 代理知识迭代引擎。人工智能代理的知识管理系统，提供知识提取、存储、搜索、冲突解决和迭代学习功能。在构建需要持久、不断发展的知识库的代理系统时使用。
description_en: "KIVO — Agent knowledge iteration engine. A knowledge management system for artificial intelligence agents that provides knowledge extraction, storage, search, conflict resolution and iterative learning functions. Use when building agent systems that require a persistent, evolving knowledge base."
description_ar: "KIVO — محرك تكرار معرفة الوكيل. نظام إدارة المعرفة لوكلاء الذكاء الاصطناعي الذي يوفر استخلاص المعرفة وتخزينها والبحث عنها وحل النزاعات ووظائف التعلم التكراري. يُستخدم عند بناء أنظمة الوكيل التي تتطلب قاعدة معرفية مستمرة ومتطورة."
description_ms: "KIVO — Enjin iterasi pengetahuan ejen. Sistem pengurusan pengetahuan untuk ejen AI yang menyediakan pengekstrakan pengetahuan, penyimpanan, carian, penyelesaian konflik dan pembelajaran iteratif. Gunakan semasa membina sistem ejen yang memerlukan pangkalan pengetahuan yang berterusan dan berkembang."
description_vi: "KIVO — Lặp lại tri thức đại lý Công cụ. Hệ thống quản lý tri thức cho đại lý AI, cung cấp các chức năng trích xuất, lưu trữ, tìm kiếm, giải quyết xung đột và học tập lặp lại. Dùng khi xây dựng hệ thống đại lý cần kho tri thức bền vững, không ngừng phát triển."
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
