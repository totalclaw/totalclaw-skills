---
name: "agent-designer"
description: "Agent Designer - 多智能体系统架构"
description_en: "Agent Designer - multi-agent system architecture"
description_ar: "Agent Designer - هندسة أنظمة متعددة الوكلاء"
description_ms: "Agent Designer - seni bina sistem berbilang ejen"
description_vi: "Agent Designer - Kiến trúc hệ thống đa tác nhân"
---

# Agent Designer - Multi-Agent System Architecture

**Tier:** POWERFUL  
**Category:** Engineering  
**Tags:** AI agents, architecture, system design, orchestration, multi-agent systems

## Overview

Agent Designer is a comprehensive toolkit for designing, architecting, and evaluating multi-agent systems. It provides structured approaches to agent architecture patterns, tool design principles, communication strategies, and performance evaluation frameworks for building robust, scalable AI agent systems.

## Core Capabilities

### 1. Agent Architecture Patterns

#### Single Agent Pattern
- **Use Case:** Simple, focused tasks with clear boundaries
- **Pros:** Minimal complexity, easy debugging, predictable behavior
- **Cons:** Limited scalability, single point of failure
- **Implementation:** Direct user-agent interaction with comprehensive tool access

#### Supervisor Pattern
- **Use Case:** Hierarchical task decomposition with centralized control
- **Architecture:** One supervisor agent coordinating multiple specialist agents
- **Pros:** Clear command structure, centralized decision making
- **Cons:** Supervisor bottleneck, complex coordination logic
- **Implementation:** Supervisor receives tasks, delegates to specialists, aggregates results

#### Swarm Pattern
- **Use Case:** Distributed problem solving with peer-to-peer collaboration
- **Architecture:** Multiple autonomous agents with shared objectives
- **Pros:** High parallelism, fault tolerance, emergent intelligence
- **Cons:** Complex coordination, potential conflicts, harder to predict
- **Implementation:** Agent discovery, consensus mechanisms, distributed task allocation

#### Hierarchical Pattern
- **Use Case:** Complex systems with multiple organizational layers
- **Architecture:** Tree structure with managers and workers at different levels
- **Pros:** Natural organizational mapping, clear responsibilities
- **Cons:** Communication overhead, potential bottlenecks at each level
- **Implementation:** Multi-level delegation with feedback loops

#### Pipeline Pattern
- **Use Case:** Sequential processing with specialized stages
- **Architecture:** Agents arranged in processing pipeline
- **Pros:** Clear data flow, specialized optimization per stage
- **Cons:** Sequential bottlenecks, rigid processing order
- **Implementation:** Message queues between stages, state handoffs

### 2. Agent Role Definition

#### Role Specification Framework
- **Identity:** Name, purpose statement, core competencies
- **Responsibilities:** Primary tasks, decision boundaries, success criteria
- **Capabilities:** Required tools, knowledge domains, processing limits
- **Interfaces:** Input/output formats, communication protocols
- **Constraints:** Security boundaries, resource limits, operational guidelines

#### Common Agent Archetypes

**Coordinator Agent**
- Orchestrates multi-agent workflows
- Makes high-level decisions and resource allocation
- Monitors system health and performance
- Handles escalations and conflict resolution

**Specialist Agent**
- Deep expertise in specific domain (code, data, research)
- Optimized tools and knowledge for specialized tasks
- High-quality output within narrow scope
- Clear handoff protocols for out-of-scope requests

**Interface Agent**
- Handles external interactions (users, APIs, systems)
- Protocol translation and format conversion
- Authentication and authorization management
- User experience optimization

**Monitor Agent**
- System health monitoring and alerting
- Performance metrics collection and analysis
- Anomaly detection and reporting
- Compliance and audit trail maintenance

### 3. Tool Design Principles

#### Schema Design
- **Input Validation:** Strong typing, required vs optional parameters
- **Output Consistency:** Standardized response formats, error handling
- **Documentation:** Clear descriptions, usage examples, edge cases
- **Versioning:** Backward compatibility, migration paths

#### Error Handling Patterns
- **Graceful Degradation:** Partial functionality when dependencies fail
- **Retry Logic:** Exponential backoff, circuit breakers, max attempts
- **Error Propagation:** Structured error responses, error classification
- **Recovery Strategies:** Fallback methods, alternative approaches

#### Idempotency Requirements
- **Safe Operations:** Read operations with no side effects
- **Idempotent Writes:** Same operation can be safely repeated
- **State Management:** Version tracking, conflict resolution
- **Atomicity:** All-or-nothing operation completion

### 4. Communication Patterns

#### Message Passing
- **Asynchronous Messaging:** Decoupled agents, message queues
- **Message Format:** Structured payloads with metadata
- **Delivery Guarantees:** At-least-once, exactly-once semantics
- **Routing:** Direct messaging, publish-subscribe, broadcast

#### Shared State
- **State Stores:** Centralized data repositories
- **Consistency Models:** Strong, eventual, weak consistency
- **Access Patterns:** Read-heavy, write-heavy, mixed workloads
- **Conflict Resolution:** Last-writer-wins, merge strategies

#### Event-Driven Architecture
- **Event Sourcing:** Immutable event logs, state reconstruction
- **Event Types:** Domain events, system events, integration events
- **Event Processing:** Real-time, batch, stream processing
- **Event Schema:** Versioned event formats, backward compatibility

### 5. Guardrails and Safety

#### Input Validation
- **Schema Enforcement:** Required fields, type checking, format validation
- **Content Filtering:** Harmful content detection, PII scrubbing
- **Rate Limiting:** Request throttling, resource quotas
- **Authentication:** Identity verification, authorization checks

#### Output Filtering
- **Content Moderation:** Harmful content removal, quality checks
- **Consistency Validation:** Logic checks, constraint verification
- **Formatting:** Standardized output formats, clean presentation
- **Audit Logging:** Decision trails, compliance records

#### Human-in-the-Loop
- **Approval Workflows:** Critical decision checkpoints
- **Escalation Triggers:** Confidence thresholds, risk assessment
- **Override Mechanisms:** Human judgment precedence
- **Feedback Loops:** Human corrections improve system behavior

### 6. Evaluation Frameworks

#### Task Completion Metrics
- **Success Rate:** Percentage of tasks completed successfully
- **Partial Completion:** Progress measurement for complex tasks
- **Task Classification:** Success criteria by task type
- **Failure Analysis:** Root cause identification and categorization

#### Quality Assessment
- **Output Quality:** Accuracy, relevance, completeness measures
- **Consistency:** Response variability across similar inputs
- **Coherence:** Logical flow and internal consistency
- **User Satisfaction:** Feedback scores, usage patterns

#### Cost Analysis
- **Token Usage:** Input/output token consumption per task
- **API Costs:** External service usage and charges
- **Compute Resources:** CPU, memory, storage utilization
- **Time-to-Value:** Cost per successful task completion

#### Latency Distribution
- **Response Time:** End-to-end task completion time
- **Processing Stages:** Bottleneck identification per stage
- **Queue Times:** Wait times in processing pipelines
- **Resource Contention:** Impact of concurrent operations

### 7. Orchestration Strategies

#### Centralized Orchestration
- **Workflow Engine:** Central coordinator manages all agents
- **State Management:** Centralized workflow state tracking
- **Decision Logic:** Complex routing and branching rules
- **Monitoring:** Comprehensive visibility into all operations

#### Decentralized Orchestration
- **Peer-to-Peer:** Agents coordinate directly with each other
- **Service Discovery:** Dynamic agent registration and lookup
- **Consensus Protocols:** Distributed decision making
- **Fault Tolerance:** No single point of failure

#### Hybrid Approaches
- **Domain Boundaries:** Centralized within domains, federated across
- **Hierarchical Coordination:** Multiple orchestration levels
- **Context-Dependent:** Strategy selection based on task type
- **Load Balancing:** Distribute coordination responsibility

### 8. Memory Patterns

#### Short-Term Memory
- **Context Windows:** Working memory for current tasks
- **Session State:** Temporary data for ongoing interactions
- **Cache Management:** Performance optimization strategies
- **Memory Pressure:** Handling capacity constraints

#### Long-Term Memory
- **Persistent Storage:** Durable data across sessions
- **Knowledge Base:** Accumulated domain knowledge
- **Experience Replay:** Learning from past interactions
- **Memory Consolidation:** Transferring from short to long-term

#### Shared Memory
- **Collaborative Knowledge:** Shared learning across agents
- **Synchronization:** Consistency maintenance strategies
- **Access Control:** Permission-based memory access
- **Memory Partitioning:** Isolation between agent groups

### 9. Scaling Considerations

#### Horizontal Scaling
- **Agent Replication:** Multiple instances of same agent type
- **Load Distribution:** Request routing across agent instances
- **Resource Pooling:** Shared compute and storage resources
- **Geographic Distribution:** Multi-region deployments

#### Vertical Scaling
- **Capability Enhancement:** More powerful individual agents
- **Tool Expansion:** Broader tool access per agent
- **Context Expansion:** Larger working memory capacity
- **Processing Power:** Higher throughput per agent

#### Performance Optimization
- **Caching Strategies:** Response caching, tool result caching
- **Parallel Processing:** Concurrent task execution
- **Resource Optimization:** Efficient resource utilization
- **Bottleneck Elimination:** Systematic performance tuning

### 10. Failure Handling

#### Retry Mechanisms
- **Exponential Backoff:** Increasing delays between retries
- **Jitter:** Random delay variation to prevent thundering herd
- **Maximum Attempts:** Bounded retry behavior
- **Retry Conditions:** Transient vs permanent failure classification

#### Fallback Strategies
- **Graceful Degradation:** Reduced functionality when systems fail
- **Alternative Approaches:** Different methods for same goals
- **Default Responses:** Safe fallback behaviors
- **User Communication:** Clear failure messaging

#### Circuit Breakers
- **Failure Detection:** Monitoring failure rates and response times
- **State Management:** Open, closed, half-open circuit states
- **Recovery Testing:** Gradual return to normal operation
- **Cascading Failure Prevention:** Protecting upstream systems

## Implementation Guidelines

### Architecture Decision Process
1. **Requirements Analysis:** Understand system goals, constraints, scale
2. **Pattern Selection:** Choose appropriate architecture pattern
3. **Agent Design:** Define roles, responsibilities, interfaces
4. **Tool Architecture:** Design tool schemas and error handling
5. **Communication Design:** Select message patterns and protocols
6. **Safety Implementation:** Build guardrails and validation
7. **Evaluation Planning:** Define success metrics and monitoring
8. **Deployment Strategy:** Plan scaling and failure handling

### Quality Assurance
- **Testing Strategy:** Unit, integration, and system testing approaches
- **Monitoring:** Real-time system health and performance tracking
- **Documentation:** Architecture documentation and runbooks
- **Security Review:** Threat modeling and security assessments

### Continuous Improvement
- **Performance Monitoring:** Ongoing system performance analysis
- **User Feedback:** Incorporating user experience improvements
- **A/B Testing:** Controlled experiments for system improvements
- **Knowledge Base Updates:** Continuous learning and adaptation

This skill provides the foundation for designing robust, scalable multi-agent systems that can handle complex tasks while maintaining safety, reliability, and performance at scale.

---

## 中文说明

# Agent Designer - 多智能体系统架构

**层级：** POWERFUL  
**类别：** Engineering  
**标签：** AI agents, architecture, system design, orchestration, multi-agent systems

## 概述

Agent Designer 是一套用于设计、架构和评估多智能体系统的综合工具包。它提供针对智能体架构模式、工具设计原则、通信策略和性能评估框架的结构化方法，以构建稳健、可扩展的 AI 智能体系统。

## 核心能力

### 1. 智能体架构模式

#### Single Agent 模式
- **使用场景：** 边界清晰的简单、聚焦任务
- **优点：** 复杂度最低、易于调试、行为可预测
- **缺点：** 可扩展性受限、单点故障
- **实现：** 直接的用户-智能体交互，配备完善的工具访问

#### Supervisor 模式
- **使用场景：** 带集中控制的层级化任务分解
- **架构：** 一个监督智能体协调多个专家智能体
- **优点：** 命令结构清晰、决策集中
- **缺点：** 监督者瓶颈、协调逻辑复杂
- **实现：** 监督者接收任务、委派给专家、聚合结果

#### Swarm 模式
- **使用场景：** 带点对点协作的分布式问题求解
- **架构：** 多个具有共享目标的自治智能体
- **优点：** 高并行度、容错性、涌现智能
- **缺点：** 协调复杂、潜在冲突、更难预测
- **实现：** 智能体发现、共识机制、分布式任务分配

#### Hierarchical 模式
- **使用场景：** 具有多个组织层级的复杂系统
- **架构：** 不同层级有管理者和工作者的树形结构
- **优点：** 自然的组织映射、职责清晰
- **缺点：** 通信开销、每层潜在瓶颈
- **实现：** 带反馈回路的多层级委派

#### Pipeline 模式
- **使用场景：** 带专门阶段的顺序处理
- **架构：** 智能体排列成处理管道
- **优点：** 数据流清晰、每阶段专门优化
- **缺点：** 顺序瓶颈、处理顺序僵化
- **实现：** 阶段间的消息队列、状态交接

### 2. 智能体角色定义

#### 角色规范框架
- **身份：** 名称、目的陈述、核心能力
- **职责：** 主要任务、决策边界、成功标准
- **能力：** 所需工具、知识领域、处理上限
- **接口：** 输入/输出格式、通信协议
- **约束：** 安全边界、资源限制、操作准则

#### 常见智能体原型

**Coordinator Agent（协调者）**
- 编排多智能体工作流
- 做出高层决策和资源分配
- 监控系统健康度和性能
- 处理升级和冲突解决

**Specialist Agent（专家）**
- 在特定领域（代码、数据、研究）有深厚专长
- 为专门任务优化的工具和知识
- 在狭窄范围内提供高质量输出
- 对超出范围请求的清晰交接协议

**Interface Agent（接口）**
- 处理外部交互（用户、API、系统）
- 协议转换和格式转换
- 认证和授权管理
- 用户体验优化

**Monitor Agent（监控）**
- 系统健康监控和告警
- 性能指标收集和分析
- 异常检测和报告
- 合规和审计追踪维护

### 3. 工具设计原则

#### Schema 设计
- **输入校验：** 强类型、必填与可选参数
- **输出一致性：** 标准化的响应格式、错误处理
- **文档：** 清晰描述、使用示例、边界情况
- **版本管理：** 向后兼容、迁移路径

#### 错误处理模式
- **优雅降级：** 依赖失败时提供部分功能
- **重试逻辑：** 指数退避、熔断器、最大尝试次数
- **错误传播：** 结构化错误响应、错误分类
- **恢复策略：** 回退方法、替代方案

#### 幂等性要求
- **安全操作：** 无副作用的读操作
- **幂等写入：** 同一操作可安全重复
- **状态管理：** 版本追踪、冲突解决
- **原子性：** 全有或全无的操作完成

### 4. 通信模式

#### 消息传递
- **异步消息：** 解耦的智能体、消息队列
- **消息格式：** 带元数据的结构化载荷
- **投递保证：** 至少一次、恰好一次语义
- **路由：** 直接消息、发布-订阅、广播

#### 共享状态
- **状态存储：** 集中式数据仓库
- **一致性模型：** 强、最终、弱一致性
- **访问模式：** 读密集、写密集、混合负载
- **冲突解决：** 后写者获胜、合并策略

#### 事件驱动架构
- **事件溯源：** 不可变事件日志、状态重建
- **事件类型：** 领域事件、系统事件、集成事件
- **事件处理：** 实时、批处理、流处理
- **事件 Schema：** 带版本的事件格式、向后兼容

### 5. 护栏与安全

#### 输入校验
- **Schema 强制：** 必填字段、类型检查、格式校验
- **内容过滤：** 有害内容检测、PII 清洗
- **速率限制：** 请求节流、资源配额
- **认证：** 身份验证、授权检查

#### 输出过滤
- **内容审核：** 移除有害内容、质量检查
- **一致性校验：** 逻辑检查、约束验证
- **格式化：** 标准化输出格式、整洁呈现
- **审计日志：** 决策记录、合规记录

#### 人机协同（Human-in-the-Loop）
- **审批工作流：** 关键决策检查点
- **升级触发：** 置信度阈值、风险评估
- **覆写机制：** 人类判断优先
- **反馈回路：** 人类修正改进系统行为

### 6. 评估框架

#### 任务完成指标
- **成功率：** 成功完成任务的百分比
- **部分完成：** 复杂任务的进度衡量
- **任务分类：** 按任务类型的成功标准
- **失败分析：** 根因识别和分类

#### 质量评估
- **输出质量：** 准确性、相关性、完整性衡量
- **一致性：** 相似输入下的响应变异性
- **连贯性：** 逻辑流畅与内部一致
- **用户满意度：** 反馈评分、使用模式

#### 成本分析
- **Token 用量：** 每任务的输入/输出 token 消耗
- **API 成本：** 外部服务使用与费用
- **计算资源：** CPU、内存、存储利用率
- **价值实现时间：** 每次成功任务完成的成本

#### 延迟分布
- **响应时间：** 端到端任务完成时间
- **处理阶段：** 每阶段的瓶颈识别
- **排队时间：** 处理管道中的等待时间
- **资源争用：** 并发操作的影响

### 7. 编排策略

#### 集中式编排
- **工作流引擎：** 中央协调者管理所有智能体
- **状态管理：** 集中式工作流状态追踪
- **决策逻辑：** 复杂的路由与分支规则
- **监控：** 对所有操作的全面可见性

#### 去中心化编排
- **点对点：** 智能体之间直接协调
- **服务发现：** 动态智能体注册与查找
- **共识协议：** 分布式决策
- **容错：** 无单点故障

#### 混合方式
- **领域边界：** 领域内集中、跨领域联邦
- **层级协调：** 多个编排层级
- **上下文相关：** 基于任务类型选择策略
- **负载均衡：** 分散协调职责

### 8. 记忆模式

#### 短期记忆
- **上下文窗口：** 当前任务的工作记忆
- **会话状态：** 进行中交互的临时数据
- **缓存管理：** 性能优化策略
- **内存压力：** 处理容量约束

#### 长期记忆
- **持久化存储：** 跨会话的持久数据
- **知识库：** 累积的领域知识
- **经验回放：** 从过往交互中学习
- **记忆巩固：** 从短期转移到长期

#### 共享记忆
- **协作知识：** 跨智能体的共享学习
- **同步：** 一致性维护策略
- **访问控制：** 基于权限的记忆访问
- **记忆分区：** 智能体组之间的隔离

### 9. 扩展考量

#### 水平扩展
- **智能体复制：** 同类型智能体的多个实例
- **负载分发：** 跨智能体实例的请求路由
- **资源池化：** 共享的计算与存储资源
- **地理分布：** 多区域部署

#### 垂直扩展
- **能力增强：** 更强大的单个智能体
- **工具扩充：** 每个智能体更广的工具访问
- **上下文扩充：** 更大的工作记忆容量
- **处理能力：** 每个智能体更高的吞吐量

#### 性能优化
- **缓存策略：** 响应缓存、工具结果缓存
- **并行处理：** 并发任务执行
- **资源优化：** 高效的资源利用
- **瓶颈消除：** 系统性的性能调优

### 10. 故障处理

#### 重试机制
- **指数退避：** 重试之间逐渐增加延迟
- **抖动（Jitter）：** 随机延迟变化以防止惊群效应
- **最大尝试次数：** 有界的重试行为
- **重试条件：** 瞬时与永久故障分类

#### 回退策略
- **优雅降级：** 系统故障时降低功能
- **替代方案：** 实现相同目标的不同方法
- **默认响应：** 安全的回退行为
- **用户沟通：** 清晰的故障提示

#### 熔断器
- **故障检测：** 监控故障率和响应时间
- **状态管理：** 打开、关闭、半开熔断状态
- **恢复测试：** 逐步回归正常运行
- **级联故障防护：** 保护上游系统

## 实现指南

### 架构决策流程
1. **需求分析：** 理解系统目标、约束、规模
2. **模式选择：** 选择合适的架构模式
3. **智能体设计：** 定义角色、职责、接口
4. **工具架构：** 设计工具 schema 和错误处理
5. **通信设计：** 选择消息模式和协议
6. **安全实现：** 构建护栏和校验
7. **评估规划：** 定义成功指标和监控
8. **部署策略：** 规划扩展和故障处理

### 质量保证
- **测试策略：** 单元、集成和系统测试方法
- **监控：** 实时的系统健康与性能追踪
- **文档：** 架构文档和运维手册
- **安全审查：** 威胁建模和安全评估

### 持续改进
- **性能监控：** 持续的系统性能分析
- **用户反馈：** 纳入用户体验改进
- **A/B 测试：** 用于系统改进的受控实验
- **知识库更新：** 持续学习和适应

本技能为设计稳健、可扩展的多智能体系统奠定基础，使其能够处理复杂任务，同时在规模化时保持安全性、可靠性和性能。