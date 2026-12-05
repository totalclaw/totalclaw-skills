---
name: taskline-ai
description: |
  通过 MyTaskline.com 进行人工智能驱动的自然语言任务管理。通过自动项目创建、人员分配、智能日期解析和优先级检测，将复杂的请求（例如“要求 Sarah 在周五之前以高优先级审查移动项目文档”）转换为完全结构化的任务。具有完整的意图识别、多实体解析以及与 MyTaskline.com 平台的无缝集成，可提高个人和团队的生产力。
description_en: >-
  AI-powered natural language task management via MyTaskline.com. Converts complex requests (e.g., "ask Sarah to review the mobile project doc by Friday with high priority") into fully structured tasks with automatic project creation, assignee assignment, smart date parsing, and priority detection. Features full intent recognition, multi-entity parsing, and seamless integration with the MyTaskline.com platform to boost personal and team productivity.
description_ar: >-
  إدارة مهام باللغة الطبيعية مدعومة بالذكاء الاصطناعي عبر MyTaskline.com. تحويل الطلبات المعقدة (مثل "اطلب من Sarah مراجعة مستند المشروع المحمول بأولوية عالية قبل الجمعة") إلى مهام منظمة بالكامل عبر إنشاء المشاريع التلقائي، وتعيين الأشخاص، والتحليل الذكي للتواريخ، واكتشاف الأولويات. تتميز بتعرف كامل على النوايا، وتحليل متعدد الكيانات، وتكامل سلس مع منصة MyTaskline.com لتعزيز إنتاجية الأفراد والفرق.
description_ms: >-
  Pengurusan tugasan bahasa semula jadi dipacu AI melalui MyTaskline.com. Tukar permintaan kompleks (contohnya "minta Sarah menyemak dokumen projek mudah alih sebelum Jumaat dengan keutamaan tinggi") kepada tugasan berstruktur penuh melalui penciptaan projek automatik, penugasan orang, penghuraian tarikh pintar dan pengesanan keutamaan. Dengan pengecaman niat penuh, penghuraian berbilang entiti dan integrasi lancar dengan platform MyTaskline.com untuk meningkatkan produktiviti individu dan pasukan.
description_vi: >-
  Quản lý tác vụ bằng ngôn ngữ tự nhiên do AI điều khiển thông qua MyTaskline.com. Chuyển đổi các yêu cầu phức tạp (ví dụ: "yêu cầu Sarah xem xét tài liệu dự án di động trước thứ Sáu với mức ưu tiên cao") thành các tác vụ có cấu trúc đầy đủ với tính năng tự động tạo dự án, phân công người, phân tích ngày thông minh và phát hiện mức ưu tiên. Với khả năng nhận diện ý định đầy đủ, phân giải đa thực thể và tích hợp liền mạch với nền tảng MyTaskline.com, nâng cao năng suất cá nhân và nhóm.

---

# 🤖 Taskline AI - Intelligent Task Management

**Transform natural language into structured task management through [MyTaskline.com](https://mytaskline.com)**

## 🌟 What is MyTaskline.com?

[**MyTaskline.com**](https://mytaskline.com) is a modern, powerful task management platform designed for individuals and teams. With this OpenClaw skill, you get **AI-powered natural language processing** that makes task management as easy as having a conversation.

**✨ Key Features:**
- 🎯 **Single-person focused** task management  
- 📊 **Advanced analytics** and reporting
- 🏗️ **Project organization** with automatic creation
- 👥 **People management** with role assignments
- 📱 **Modern web interface** at [mytaskline.com](https://mytaskline.com)
- 🤖 **AI integration** through this OpenClaw skill

## 🧠 AI Intelligence Features

### 🚀 **Advanced Natural Language Processing**

Transform complex requests into fully structured tasks:

```bash
# Complex multi-entity parsing
"Create high priority task for Mobile project: implement push notifications by next Friday and have Jennifer handle it with John and Mike as stakeholders"

# Smart date intelligence  
"Deploy the API updates to Production project by end of week"

# People assignment with context
"Ask Sarah to review the documentation by tomorrow - this is urgent"

# Auto project creation
"Add task for NewProductLaunch project: create landing page mockups"
```

### 🎯 **Intelligent Features**

- **📅 Smart Date Parsing**: "tomorrow", "next Monday", "end of week", "in 2 weeks"
- **🏗️ Project Intelligence**: Auto-detects and creates projects from context  
- **👥 People Management**: Identifies executors and stakeholders automatically
- **🔥 Priority Detection**: "urgent", "high", "medium", "low" → proper API values
- **🤖 Intent Recognition**: Automatically routes create/update/query requests
- **🧠 Context Awareness**: Parses complex sentences with multiple entities

### 📊 **Smart Analytics & Reporting**

```bash
# Get intelligent insights
"What tasks are overdue?"
"Show me my task summary" 
"What's in the Mobile project?"
"List my high priority tasks"
```

## 🎯 Single Command Interface

**One entry point handles everything through AI intent detection:**

```bash
# Task creation with full AI processing
python taskline.py "Add urgent task for Platform project: fix authentication bug by Friday"

# People assignment with smart routing  
python taskline.py "Ask David to handle the deployment by next Monday"

# Intelligent queries with context
python taskline.py "What tasks are overdue?"
python taskline.py "Show my productivity summary"

# Complex multi-entity requests
python taskline.py "Create high priority task for WebApp project: review security implementation by end of week and have Sarah lead it with Mike and John informed"
```

## 🚀 Architecture

### **AI-Powered Pipeline**
```
Natural Language → Intent Detection → Smart Routing → Enhanced Processing → MyTaskline.com API
```

### **Main Components**
- **🤖 `taskline.py`** - Main entry point with AI dispatcher
- **🧠 `scripts/taskline_ai.py`** - Intent detection and smart routing  
- **✨ `scripts/create_task_enhanced.py`** - Full AI-powered task creation
- **📊 `scripts/reports.py`** - Analytics and insights
- **📋 `scripts/list_tasks.py`** - Intelligent task queries
- **⚙️ `scripts/update_task.py`** - Smart status updates

## 🛠 Setup

### 1. **Get Your MyTaskline.com Account**
- Visit [**mytaskline.com**](https://mytaskline.com) and create your account
- Navigate to **Settings** to generate your API key
- Copy your personal API key for configuration

### 2. **Configure the Skill**
- Open `references/config.json`
- Replace `YOUR_TASKLINE_API_KEY_HERE` with your actual API key from mytaskline.com

### 3. **Start Using AI Task Management**
```bash
python taskline.py "Add task: test my AI task management system"
python taskline.py "What tasks do I have?"
```

## 💡 Usage Examples

### 🧠 **Smart Task Creation**
```bash
# Basic with AI enhancement
"Add task: fix the login bug"

# Multi-entity with full intelligence  
"Create high priority task for Mobile project: implement OAuth integration by next Friday"

# People assignment with context
"Ask Jennifer to review the API documentation by end of week - include David as stakeholder"

# Complex business scenarios
"Add urgent task for Q1Launch project: deploy marketing site by tomorrow and have Sarah handle frontend with Mike reviewing backend"
```

### 📊 **Intelligent Queries**
```bash
# Smart reporting
"What's overdue?"
"Show my task summary"
"What's in the Mobile project?" 

# Context-aware filtering
"List high priority tasks"
"Show tasks assigned to Jennifer"
"What did I complete this week?"
```

### ⚡ **Quick Updates**
```bash
# Natural status changes
"Mark the authentication task as done"
"Set the API task to in-progress"
"Update priority to urgent for login bug"
```

## 🌟 Why MyTaskline.com?

- **🎯 Purpose-Built**: Designed specifically for effective task management
- **🤖 AI-Ready**: Full API support for advanced integrations
- **📊 Analytics-First**: Built-in insights and productivity tracking
- **👥 Team-Friendly**: People management with role assignments
- **🏗️ Project-Organized**: Automatic project creation and management
- **🔒 Secure**: Personal API keys for protected access
- **📱 Modern UI**: Clean, fast web interface

## 🚀 Advanced Features

### **Multi-Entity Parsing**
The AI can handle complex requests with multiple components:
- **Projects**: Auto-detected and created if needed
- **People**: Executor and stakeholder assignment  
- **Dates**: Relative and business-aware parsing
- **Priorities**: Natural language priority detection
- **Context**: Smart title/description separation

### **Progressive Enhancement**
- **Fallback Support**: Works with basic or advanced API features
- **Auto-Upgrade**: Takes advantage of new MyTaskline.com features automatically
- **Error Handling**: Graceful handling of edge cases

### **Production Ready**
- **Tested at Scale**: Handles 40+ tasks, 20+ projects in production
- **Reliable API**: Built on the robust MyTaskline.com platform
- **Performance Optimized**: Efficient natural language processing

## 🎯 Perfect For

- **📋 Personal Productivity**: Individual task management with AI assistance
- **👥 Small Teams**: Collaborative task assignment and tracking  
- **🏗️ Project Management**: Auto-organizing tasks by project context
- **🤖 AI Enthusiasts**: Cutting-edge natural language processing
- **⚡ Power Users**: Advanced automation and intelligent routing

## 🔗 Resources

- **🌐 Platform**: [mytaskline.com](https://mytaskline.com)
- **⚙️ Settings**: [mytaskline.com/settings](https://mytaskline.com/settings) (API key generation)
- **📊 Dashboard**: Full web interface for visual task management
- **🔧 API Documentation**: Complete reference in `references/api_examples.md`

---

**🚀 Transform your task management with AI intelligence and the power of [MyTaskline.com](https://mytaskline.com)!**

---

## 中文说明

# 🤖 Taskline AI - 智能任务管理

**通过 [MyTaskline.com](https://mytaskline.com) 将自然语言转化为结构化的任务管理**

## 🌟 什么是 MyTaskline.com？

[**MyTaskline.com**](https://mytaskline.com) 是一个为个人和团队设计的现代化、强大的任务管理平台。借助这个 OpenClaw 技能，你将获得 **AI 驱动的自然语言处理**，让任务管理像对话一样简单。

**✨ 主要特性：**
- 🎯 **以单人为中心** 的任务管理  
- 📊 **高级分析** 与报告
- 🏗️ **项目组织**，支持自动创建
- 👥 **人员管理**，支持角色分配
- 📱 **现代化 Web 界面**，访问 [mytaskline.com](https://mytaskline.com)
- 🤖 通过此 OpenClaw 技能实现 **AI 集成**

## 🧠 AI 智能特性

### 🚀 **高级自然语言处理**

将复杂请求转化为完全结构化的任务：

```bash
# Complex multi-entity parsing
"Create high priority task for Mobile project: implement push notifications by next Friday and have Jennifer handle it with John and Mike as stakeholders"

# Smart date intelligence  
"Deploy the API updates to Production project by end of week"

# People assignment with context
"Ask Sarah to review the documentation by tomorrow - this is urgent"

# Auto project creation
"Add task for NewProductLaunch project: create landing page mockups"
```

### 🎯 **智能特性**

- **📅 智能日期解析**："tomorrow"、"next Monday"、"end of week"、"in 2 weeks"
- **🏗️ 项目智能**：根据上下文自动检测并创建项目  
- **👥 人员管理**：自动识别执行者和干系人
- **🔥 优先级检测**："urgent"、"high"、"medium"、"low" → 对应的 API 值
- **🤖 意图识别**：自动路由创建/更新/查询请求
- **🧠 上下文感知**：解析包含多个实体的复杂句子

### 📊 **智能分析与报告**

```bash
# Get intelligent insights
"What tasks are overdue?"
"Show me my task summary" 
"What's in the Mobile project?"
"List my high priority tasks"
```

## 🎯 单一命令接口

**一个入口点通过 AI 意图检测处理一切：**

```bash
# Task creation with full AI processing
python taskline.py "Add urgent task for Platform project: fix authentication bug by Friday"

# People assignment with smart routing  
python taskline.py "Ask David to handle the deployment by next Monday"

# Intelligent queries with context
python taskline.py "What tasks are overdue?"
python taskline.py "Show my productivity summary"

# Complex multi-entity requests
python taskline.py "Create high priority task for WebApp project: review security implementation by end of week and have Sarah lead it with Mike and John informed"
```

## 🚀 架构

### **AI 驱动的流水线**
```
Natural Language → Intent Detection → Smart Routing → Enhanced Processing → MyTaskline.com API
```

### **主要组件**
- **🤖 `taskline.py`** - 带 AI 调度器的主入口点
- **🧠 `scripts/taskline_ai.py`** - 意图检测和智能路由  
- **✨ `scripts/create_task_enhanced.py`** - 完整 AI 驱动的任务创建
- **📊 `scripts/reports.py`** - 分析与洞察
- **📋 `scripts/list_tasks.py`** - 智能任务查询
- **⚙️ `scripts/update_task.py`** - 智能状态更新

## 🛠 安装

### 1. **获取你的 MyTaskline.com 账户**
- 访问 [**mytaskline.com**](https://mytaskline.com) 并创建账户
- 进入 **Settings** 生成你的 API 密钥
- 复制你的个人 API 密钥以用于配置

### 2. **配置技能**
- 打开 `references/config.json`
- 将 `YOUR_TASKLINE_API_KEY_HERE` 替换为你从 mytaskline.com 获取的真实 API 密钥

### 3. **开始使用 AI 任务管理**
```bash
python taskline.py "Add task: test my AI task management system"
python taskline.py "What tasks do I have?"
```

## 💡 使用示例

### 🧠 **智能任务创建**
```bash
# Basic with AI enhancement
"Add task: fix the login bug"

# Multi-entity with full intelligence  
"Create high priority task for Mobile project: implement OAuth integration by next Friday"

# People assignment with context
"Ask Jennifer to review the API documentation by end of week - include David as stakeholder"

# Complex business scenarios
"Add urgent task for Q1Launch project: deploy marketing site by tomorrow and have Sarah handle frontend with Mike reviewing backend"
```

### 📊 **智能查询**
```bash
# Smart reporting
"What's overdue?"
"Show my task summary"
"What's in the Mobile project?" 

# Context-aware filtering
"List high priority tasks"
"Show tasks assigned to Jennifer"
"What did I complete this week?"
```

### ⚡ **快速更新**
```bash
# Natural status changes
"Mark the authentication task as done"
"Set the API task to in-progress"
"Update priority to urgent for login bug"
```

## 🌟 为什么选择 MyTaskline.com？

- **🎯 专为目标打造**：专门为高效任务管理而设计
- **🤖 AI 就绪**：完整 API 支持高级集成
- **📊 分析优先**：内置洞察和生产力追踪
- **👥 团队友好**：带角色分配的人员管理
- **🏗️ 项目化组织**：自动项目创建和管理
- **🔒 安全**：个人 API 密钥保护访问
- **📱 现代化 UI**：简洁、快速的 Web 界面

## 🚀 高级特性

### **多实体解析**
AI 可处理包含多个组成部分的复杂请求：
- **项目**：自动检测，必要时创建
- **人员**：执行者和干系人分配  
- **日期**：相对日期和业务感知解析
- **优先级**：自然语言优先级检测
- **上下文**：智能拆分标题/描述

### **渐进式增强**
- **回退支持**：兼容基础或高级 API 特性
- **自动升级**：自动利用 MyTaskline.com 的新特性
- **错误处理**：优雅处理边缘情况

### **生产就绪**
- **规模化测试**：在生产环境中处理 40+ 个任务、20+ 个项目
- **可靠 API**：构建于稳健的 MyTaskline.com 平台之上
- **性能优化**：高效的自然语言处理

## 🎯 适用于

- **📋 个人生产力**：借助 AI 辅助的个人任务管理
- **👥 小型团队**：协作式任务分配与追踪  
- **🏗️ 项目管理**：按项目上下文自动组织任务
- **🤖 AI 爱好者**：前沿的自然语言处理
- **⚡ 高级用户**：高级自动化与智能路由

## 🔗 资源

- **🌐 平台**：[mytaskline.com](https://mytaskline.com)
- **⚙️ 设置**：[mytaskline.com/settings](https://mytaskline.com/settings)（API 密钥生成）
- **📊 仪表板**：用于可视化任务管理的完整 Web 界面
- **🔧 API 文档**：完整参考见 `references/api_examples.md`

---

**🚀 借助 AI 智能与 [MyTaskline.com](https://mytaskline.com) 的力量，变革你的任务管理！**
