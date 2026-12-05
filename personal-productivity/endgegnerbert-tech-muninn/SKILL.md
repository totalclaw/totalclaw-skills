---
name: muninn
version: 2.3.7
homepage: https://www.muninn.space
description: |
  适用于 AI 代理的通用上下文协议 (CXP)。 v2.3.7 包括最新的高性能 CXP 引擎（编译于 2026 年 2 月 13 日），修复了内存失忆症、macOS 二进制支持和 pfeilschnell 索引。由@Blackknight1dev 创建。
description_en: "Universal Context Protocol (CXP) for AI agents. v2.3.7 includes the latest high-performance CXP engine (compiled on February 13, 2026), fixing memory amnesia, macOS binary support, and pfeilschnell indexing. Created by @Blackknight1dev."
description_ar: "بروتوكول السياق العام (CXP) لوكلاء الذكاء الاصطناعي. يتضمن الإصدار v2.3.7 أحدث محرك CXP عالي الأداء (مُجمَّع في 13 فبراير 2026)، مع إصلاح فقدان الذاكرة، ودعم macOS الثنائي، وفهرسة pfeilschnell. أنشأه @Blackknight1dev."
description_ms: "Protokol Konteks Universal (CXP) untuk ejen AI. v2.3.7 termasuk Enjin CXP berprestasi tinggi terkini (dikompil pada 13 Februari 2026), membetulkan amnesia memori, sokongan binari macOS dan pengindeksan pfeilschnell. Dicipta oleh @Blackknight1dev."
description_vi: "Giao thức ngữ cảnh phổ quát (CXP) cho AI agent. v2.3.7 bao gồm Công cụ CXP hiệu suất cao mới nhất (biên dịch ngày 13 tháng 2 năm 2026), khắc phục chứng mất trí nhớ bộ nhớ, hỗ trợ nhị phân macOS và chỉ mục pfeilschnell. Được tạo bởi @Blackknight1dev."
metadata: {"clawdbot":{"emoji":"🐦⬛","requires":{"bins":["node"]},"install":[{"id":"npm","kind":"node","package":"muninn-core","version":"2.3.7","bins":["muninn-core"],"label":"Install Muninn Core"}]}}
---

# Muninn - The Universal Memory Layer

Muninn is an advanced per-project memory system designed for AI agents. It uses the **Context Exchange Protocol (CXP)** to provide high-performance, token-efficient context management.

## 🛡️ Security & Privacy (Local-First)

Muninn is designed with a **Privacy-First** philosophy. 
- **Local Storage**: All project indexes and memories are stored **exclusively on the host machine** within the `.muninn/` folder (per project) or `~/.muninn/` (for global settings).
- **No Data Exfiltration**: Muninn **does not transmit** any code, context, or memories to third-party servers or remote APIs. All processing (semantic search, indexing, and context injection) happens locally using the high-performance Rust-based CXP engine.
- **Transparent Control**: Memories are stored as standard Markdown files. You can inspect, edit, or delete them at any time.

## ⚙️ Integration

Muninn operates as an MCP (Model Context Protocol) server. 

### 🚀 The Muninn Protocol (ENFORCED)

As an agent, you MUST follow the "Brain-First" workflow to remain efficient and accurate. The MCP server ensures project safety by validating context before allowing sensitive tool operations.

1.  **Orient Yourself (`brain_check`)**: Call this at the start of every session or when switching projects. It loads the local project index and identifies key files and patterns.
2.  **Search Before You Code (`search_context`)**: Never assume you know the codebase. Use local semantic search to find existing patterns or prior decisions.
3.  **Learn as You Go (`add_memory`)**: Every significant fix, architectural decision, or user preference should be saved locally as a memory.

## 🛠 Tool Reference (MCP)

- **`init_project`**: Initialize a local Muninn Brain in a project directory.
- **`brain_check`**: MANDATORY orientation step. Loads local context and patterns.
- **`add_memory`**: Persist facts and decisions to the local `.muninn/memories` folder.
- **`search_context`**: Query the local project index semantically.
- **`reindex_context`**: Rebuild the local semantic index.
- **`health_check`**: Verify the status of the local Muninn system.

---

## 🦞 Pro-Tip for Agents
Muninn surgically retrieves only what's needed. Instead of reading large files, use `search_context` to find the exact lines that matter. This significantly reduces context window overhead and token costs while keeping your work strictly local and secure.
