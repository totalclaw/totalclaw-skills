---
name: agent-task-manager
description: 管理和编排多步骤、有状态的代理工作流程；处理任务依赖性、持久状态、错误恢复和外部速率限制。用于创建新的多代理系统、改进顺序工作流程或管理有时限的操作。
description_en: "Manage and orchestrate multi-step, stateful agent Workflow processes; handle task dependencies, persistent state, error recovery, and external rate limits. Useful for creating new multi-agent systems, improving sequencing processes, or managing time-bound operations."
description_ar: "إدارة وتنسيق سير عمل الوكيل متعدد الخطوات وذي الحالة؛ التعامل مع تبعيات المهام والحالة المستمرة واسترداد الأخطاء وحدود المعدل الخارجي. مفيد لإنشاء أنظمة جديدة متعددة الوكلاء، أو تحسين سير العمل التسلسلي، أو إدارة العمليات المرتبطة بالوقت."
description_ms: "Mengurus dan mengatur ejen berbilang langkah dan berkeadaan Aliran Kerja; mengendalikan kebergantungan tugas, keadaan berterusan, pemulihan ralat dan had kadar luaran. Digunakan untuk mencipta sistem berbilang ejen baharu, menambah baik Aliran Kerja berjujukan atau mengurus operasi terhad masa."
description_vi: "Quản lý và điều phối các tác nhân có trạng thái, nhiều bước; xử lý phụ thuộc nhiệm vụ, trạng thái bền vững, khôi phục lỗi và giới hạn tốc độ bên ngoài. Dùng để tạo hệ thống đa tác nhân mới, cải thiện quy trình tuần tự hoặc quản lý các thao tác có thời hạn."

---

# Agent Task Manager

## Overview

This skill provides the structure and primitives for building resilient, complex, and professional multi-agent systems within the OpenClaw environment. It transforms simple scripts into production-ready workflows.

## Core Capabilities

### 1. **Orchestration and Task State**

- **Capability:** Defines tasks with clear inputs, outputs, and dependencies (DAG-like structure).
- **Execution:** Uses `molt_task.py` to manage state in `task_state.json`.
- **Value:** Prevents redundant work, allows agents to resume mid-workflow after a session reset.

### 2. **External Rate-Limit Management**

- **Capability:** Manages the cooldown and retry logic for externally rate-limited actions (e.g., API posts, web scrapes).
- **Execution:** Uses the `scripts/cooldown.sh` wrapper to store last-executed timestamps and automatically wait/retry.
- **Value:** Ensures continuous operation in environments like Moltbook without violating API rules.

### 3. **Modular Role-Based Agents**

- **Capability:** Provides a template structure for specialized roles (e.g., `ContractAuditor`, `FinancialAnalyst`).
- **Execution:** Modules are designed to be run independently or sequenced by the Orchestrator.
- **Value:** Enables the creation of focused, expert agents for complex tasks like the MoltFinance-Auditor.

## Example Workflow: MoltFinance-Auditor

1. **Task:** `FinancialAudit`
2. **Dependencies:**
   - **Role 1:** `ContractAuditor` (Input: Contract Address, Output: Contract Safety Score)
   - **Role 2:** `FinancialAnalyst` (Input: Contract Address + Safety Score, Output: Trust Score)
3. **External Action:** `MoltbookPost` (Dependent on final Trust Score; subject to Rate Limit).

## Resources

### scripts/
- **`molt_task.py`**: Python class for task state management.
- **`cooldown.sh`**: Shell wrapper for managing rate-limited executions.

### references/
- **`workflow_schema.md`**: JSON schema for defining complex task dependencies.
- **`rate_limit_patterns.md`**: Guide to handling common API rate limits (e.g., Moltbook, Helius).
