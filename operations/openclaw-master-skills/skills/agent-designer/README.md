# Agent Designer - Multi-Agent System Architecture Toolkit

**Tier:** POWERFUL  
**Category:** Engineering  
**Tags:** AI agents, architecture, system design, orchestration, multi-agent systems

A comprehensive toolkit for designing, architecting, and evaluating multi-agent systems. Provides structured approaches to agent architecture patterns, tool design principles, communication strategies, and performance evaluation frameworks.

## Overview

The Agent Designer skill includes three core components:

1. **Agent Planner** (`agent_planner.py`) - Designs multi-agent system architectures
2. **Tool Schema Generator** (`tool_schema_generator.py`) - Creates structured tool schemas
3. **Agent Evaluator** (`agent_evaluator.py`) - Evaluates system performance and identifies optimizations

## Quick Start

### 1. Design a Multi-Agent Architecture

```bash
# Use sample requirements or create your own
python agent_planner.py assets/sample_system_requirements.json -o my_architecture

# This generates:
# - my_architecture.json (complete architecture)
# - my_architecture_diagram.mmd (Mermaid diagram)
# - my_architecture_roadmap.json (implementation plan)
```

### 2. Generate Tool Schemas

```bash
# Use sample tool descriptions or create your own
python tool_schema_generator.py assets/sample_tool_descriptions.json -o my_tools

# This generates:
# - my_tools.json (complete schemas)
# - my_tools_openai.json (OpenAI format)
# - my_tools_anthropic.json (Anthropic format)
# - my_tools_validation.json (validation rules)
# - my_tools_examples.json (usage examples)
```

### 3. Evaluate System Performance

```bash
# Use sample execution logs or your own
python agent_evaluator.py assets/sample_execution_logs.json -o evaluation

# This generates:
# - evaluation.json (complete report)
# - evaluation_summary.json (executive summary)
# - evaluation_recommendations.json (optimization suggestions)
# - evaluation_errors.json (error analysis)
```

## Detailed Usage

### Agent Planner

The Agent Planner designs multi-agent architectures based on system requirements.

#### Input Format

Create a JSON file with system requirements:

```json
{
  "goal": "Your system's primary objective",
  "description": "Detailed system description",
  "tasks": ["List", "of", "required", "tasks"],
  "constraints": {
    "max_response_time": 30000,
    "budget_per_task": 1.0,
    "quality_threshold": 0.9
  },
  "team_size": 6,
  "performance_requirements": {
    "high_throughput": true,
    "fault_tolerance": true,
    "low_latency": false
  },
  "safety_requirements": [
    "Input validation and sanitization",
    "Output content filtering"
  ]
}
```

#### Command Line Options

```bash
python agent_planner.py <input_file> [OPTIONS]

Options:
  -o, --output PREFIX    Output file prefix (default: agent_architecture)
  --format FORMAT        Output format: json, both (default: both)
```

#### Output Files

- **Architecture JSON**: Complete system design with agents, communication topology, and scaling strategy
- **Mermaid Diagram**: Visual representation of the agent architecture
- **Implementation Roadmap**: Phased implementation plan with timelines and risks

#### Architecture Patterns

The planner automatically selects from these patterns based on requirements:

- **Single Agent**: Simple, focused tasks (1 agent)
- **Supervisor**: Hierarchical delegation (2-8 agents)
- **Swarm**: Peer-to-peer collaboration (3-20 agents)
- **Hierarchical**: Multi-level management (5-50 agents)
- **Pipeline**: Sequential processing (3-15 agents)

### Tool Schema Generator

Generates structured tool schemas compatible with OpenAI and Anthropic formats.

#### Input Format

Create a JSON file with tool descriptions:

```json
{
  "tools": [
    {
      "name": "tool_name",
      "purpose": "What the tool does",
      "category": "Tool category (search, data, api, etc.)",
      "inputs": [
        {
          "name": "parameter_name",
          "type": "string",
          "description": "Parameter description",
          "required": true,
          "examples": ["example1", "example2"]
        }
      ],
      "outputs": [
        {
          "name": "result_field",
          "type": "object",
          "description": "Output description"
        }
      ],
      "error_conditions": ["List of possible errors"],
      "side_effects": ["List of side effects"],
      "idempotent": true,
      "rate_limits": {
        "requests_per_minute": 60
      }
    }
  ]
}
```

#### Command Line Options

```bash
python tool_schema_generator.py <input_file> [OPTIONS]

Options:
  -o, --output PREFIX    Output file prefix (default: tool_schemas)
  --format FORMAT        Output format: json, both (default: both)
  --validate             Validate generated schemas
```

#### Output Files

- **Complete Schemas**: All schemas with validation and examples
- **OpenAI Format**: Schemas compatible with OpenAI function calling
- **Anthropic Format**: Schemas compatible with Anthropic tool use
- **Validation Rules**: Input validation specifications
- **Usage Examples**: Example calls and responses

#### Schema Features

- **Input Validation**: Comprehensive parameter validation rules
- **Error Handling**: Structured error response formats
- **Rate Limiting**: Configurable rate limit specifications
- **Documentation**: Auto-generated usage examples
- **Security**: Built-in security considerations

### Agent Evaluator

Analyzes agent execution logs to identify performance issues and optimization opportunities.

#### Input Format

Create a JSON file with execution logs:

```json
{
  "execution_logs": [
    {
      "task_id": "unique_task_identifier",
      "agent_id": "agent_identifier", 
      "task_type": "task_category",
      "start_time": "2024-01-15T09:00:00Z",
      "end_time": "2024-01-15T09:02:34Z",
      "duration_ms": 154000,
      "status": "success",
      "actions": [
        {
          "type": "tool_call",
          "tool_name": "web_search",
          "duration_ms": 2300,
          "success": true
        }
      ],
      "results": {
        "summary": "Task results",
        "quality_score": 0.92
      },
      "tokens_used": {
        "input_tokens": 1250,
        "output_tokens": 2800,
        "total_tokens": 4050
      },
      "cost_usd": 0.081,
      "error_details": null,
      "tools_used": ["web_search"],
      "retry_count": 0
    }
  ]
}
```

#### Command Line Options

```bash
python agent_evaluator.py <input_file> [OPTIONS]

Options:
  -o, --output PREFIX    Output file prefix (default: evaluation_report)
  --format FORMAT        Output format: json, both (default: both)
  --detailed             Include detailed analysis in output
```

#### Output Files

- **Complete Report**: Comprehensive performance analysis
- **Executive Summary**: High-level metrics and health assessment
- **Optimization Recommendations**: Prioritized improvement suggestions
- **Error Analysis**: Detailed error patterns and solutions

#### Evaluation Metrics

**Performance Metrics**:
- Task success rate and completion times
- Token usage and cost efficiency
- Error rates and retry patterns
- Throughput and latency distributions

**System Health**:
- Overall health score (poor/fair/good/excellent)
- SLA compliance tracking
- Resource utilization analysis
- Trend identification

**Bottleneck Analysis**:
- Agent performance bottlenecks
- Tool usage inefficiencies  
- Communication overhead
- Resource constraints

## Architecture Patterns Guide

### When to Use Each Pattern

#### Single Agent
- **Best for**: Simple, focused tasks with clear boundaries
- **Team size**: 1 agent
- **Complexity**: Low
- **Examples**: Personal assistant, document summarizer, simple automation

#### Supervisor
- **Best for**: Hierarchical task decomposition with quality control
- **Team size**: 2-8 agents  
- **Complexity**: Medium
- **Examples**: Research coordinator with specialists, content review workflow

#### Swarm
- **Best for**: Distributed problem solving with high fault tolerance
- **Team size**: 3-20 agents
- **Complexity**: High
- **Examples**: Parallel data processing, distributed research, competitive analysis

#### Hierarchical  
- **Best for**: Large-scale operations with organizational structure
- **Team size**: 5-50 agents
- **Complexity**: Very High
- **Examples**: Enterprise workflows, complex business processes

#### Pipeline
- **Best for**: Sequential processing with specialized stages
- **Team size**: 3-15 agents
- **Complexity**: Medium
- **Examples**: Data ETL pipelines, content processing workflows

## Best Practices

### System Design

1. **Start Simple**: Begin with simpler patterns and evolve
2. **Clear Responsibilities**: Define distinct roles for each agent
3. **Robust Communication**: Design reliable message passing
4. **Error Handling**: Plan for failures and recovery
5. **Monitor Everything**: Implement comprehensive observability

### Tool Design

1. **Single Responsibility**: Each tool should have one clear purpose
2. **Input Validation**: Validate all inputs thoroughly
3. **Idempotency**: Design operations to be safely repeatable
4. **Error Recovery**: Provide clear error messages and recovery paths
5. **Documentation**: Include comprehensive usage examples

### Performance Optimization

1. **Measure First**: Use the evaluator to identify actual bottlenecks
2. **Optimize Bottlenecks**: Focus on highest-impact improvements
3. **Cache Strategically**: Cache expensive operations and results
4. **Parallel Processing**: Identify opportunities for parallelization
5. **Resource Management**: Monitor and optimize resource usage

## Sample Files

The `assets/` directory contains sample files to help you get started:

- **`sample_system_requirements.json`**: Example system requirements for a research platform
- **`sample_tool_descriptions.json`**: Example tool descriptions for common operations
- **`sample_execution_logs.json`**: Example execution logs from a running system

The `expected_outputs/` directory shows expected results from processing these samples.

## References

See the `references/` directory for detailed documentation:

- **`agent_architecture_patterns.md`**: Comprehensive catalog of architecture patterns
- **`tool_design_best_practices.md`**: Best practices for tool design and implementation
- **`evaluation_methodology.md`**: Detailed methodology for system evaluation

## Integration Examples

### With OpenAI

```python
import json
import openai

# Load generated OpenAI schemas
with open('my_tools_openai.json') as f:
    schemas = json.load(f)

# Use with OpenAI function calling
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Search for AI news"}],
    functions=schemas['functions']
)
```

### With Anthropic Claude

```python
import json
import anthropic

# Load generated Anthropic schemas
with open('my_tools_anthropic.json') as f:
    schemas = json.load(f)

# Use with Anthropic tool use
client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-3-opus-20240229",
    messages=[{"role": "user", "content": "Search for AI news"}],
    tools=schemas['tools']
)
```

## Troubleshooting

### Common Issues

**"No valid architecture pattern found"**
- Check that team_size is reasonable (1-50)
- Ensure tasks list is not empty
- Verify performance_requirements are valid

**"Tool schema validation failed"**
- Check that all required fields are present
- Ensure parameter types are valid
- Verify enum values are provided as arrays

**"Insufficient execution logs"**
- Ensure logs contain required fields (task_id, agent_id, status)
- Check that timestamps are in ISO 8601 format
- Verify token usage fields are numeric

### Performance Tips

1. **Large Systems**: For systems with >20 agents, consider breaking into subsystems
2. **Complex Tools**: Tools with >10 parameters may need simplification
3. **Log Volume**: For >1000 log entries, consider sampling for faster analysis

## Contributing

This skill is part of the claude-skills repository. To contribute:

1. Fork the repository
2. Create a feature branch
3. Make your changes
4. Add tests and documentation
5. Submit a pull request

## License

This project is licensed under the MIT License - see the main repository for details.

## Support

For issues and questions:
- Check the troubleshooting section above
- Review the reference documentation in `references/`
- Create an issue in the claude-skills repository

---

## 中文说明

# Agent Designer - 多智能体系统架构工具包

**层级：** POWERFUL  
**类别：** Engineering  
**标签：** AI agents, architecture, system design, orchestration, multi-agent systems

一套用于设计、架构和评估多智能体系统的综合工具包。提供针对智能体架构模式、工具设计原则、通信策略和性能评估框架的结构化方法。

## 概述

Agent Designer 技能包含三个核心组件：

1. **Agent Planner**（`agent_planner.py`）- 设计多智能体系统架构
2. **Tool Schema Generator**（`tool_schema_generator.py`）- 创建结构化工具 schema
3. **Agent Evaluator**（`agent_evaluator.py`）- 评估系统性能并识别优化点

## 快速开始

### 1. 设计多智能体架构

```bash
# Use sample requirements or create your own
python agent_planner.py assets/sample_system_requirements.json -o my_architecture

# This generates:
# - my_architecture.json (complete architecture)
# - my_architecture_diagram.mmd (Mermaid diagram)
# - my_architecture_roadmap.json (implementation plan)
```

### 2. 生成工具 Schema

```bash
# Use sample tool descriptions or create your own
python tool_schema_generator.py assets/sample_tool_descriptions.json -o my_tools

# This generates:
# - my_tools.json (complete schemas)
# - my_tools_openai.json (OpenAI format)
# - my_tools_anthropic.json (Anthropic format)
# - my_tools_validation.json (validation rules)
# - my_tools_examples.json (usage examples)
```

### 3. 评估系统性能

```bash
# Use sample execution logs or your own
python agent_evaluator.py assets/sample_execution_logs.json -o evaluation

# This generates:
# - evaluation.json (complete report)
# - evaluation_summary.json (executive summary)
# - evaluation_recommendations.json (optimization suggestions)
# - evaluation_errors.json (error analysis)
```

## 详细用法

### Agent Planner

Agent Planner 根据系统需求设计多智能体架构。

#### 输入格式

创建一个包含系统需求的 JSON 文件：

```json
{
  "goal": "Your system's primary objective",
  "description": "Detailed system description",
  "tasks": ["List", "of", "required", "tasks"],
  "constraints": {
    "max_response_time": 30000,
    "budget_per_task": 1.0,
    "quality_threshold": 0.9
  },
  "team_size": 6,
  "performance_requirements": {
    "high_throughput": true,
    "fault_tolerance": true,
    "low_latency": false
  },
  "safety_requirements": [
    "Input validation and sanitization",
    "Output content filtering"
  ]
}
```

#### 命令行选项

```bash
python agent_planner.py <input_file> [OPTIONS]

Options:
  -o, --output PREFIX    Output file prefix (default: agent_architecture)
  --format FORMAT        Output format: json, both (default: both)
```

#### 输出文件

- **架构 JSON**：完整的系统设计，包含智能体、通信拓扑和扩展策略
- **Mermaid 图**：智能体架构的可视化表示
- **实施路线图**：分阶段的实施计划，含时间线和风险

#### 架构模式

Planner 根据需求自动从以下模式中选择：

- **Single Agent**：简单、聚焦的任务（1 个智能体）
- **Supervisor**：层级化委派（2-8 个智能体）
- **Swarm**：点对点协作（3-20 个智能体）
- **Hierarchical**：多层级管理（5-50 个智能体）
- **Pipeline**：顺序处理（3-15 个智能体）

### Tool Schema Generator

生成与 OpenAI 和 Anthropic 格式兼容的结构化工具 schema。

#### 输入格式

创建一个包含工具描述的 JSON 文件：

```json
{
  "tools": [
    {
      "name": "tool_name",
      "purpose": "What the tool does",
      "category": "Tool category (search, data, api, etc.)",
      "inputs": [
        {
          "name": "parameter_name",
          "type": "string",
          "description": "Parameter description",
          "required": true,
          "examples": ["example1", "example2"]
        }
      ],
      "outputs": [
        {
          "name": "result_field",
          "type": "object",
          "description": "Output description"
        }
      ],
      "error_conditions": ["List of possible errors"],
      "side_effects": ["List of side effects"],
      "idempotent": true,
      "rate_limits": {
        "requests_per_minute": 60
      }
    }
  ]
}
```

#### 命令行选项

```bash
python tool_schema_generator.py <input_file> [OPTIONS]

Options:
  -o, --output PREFIX    Output file prefix (default: tool_schemas)
  --format FORMAT        Output format: json, both (default: both)
  --validate             Validate generated schemas
```

#### 输出文件

- **完整 Schema**：包含校验和示例的全部 schema
- **OpenAI 格式**：与 OpenAI function calling 兼容的 schema
- **Anthropic 格式**：与 Anthropic tool use 兼容的 schema
- **校验规则**：输入校验规范
- **使用示例**：示例调用与响应

#### Schema 特性

- **输入校验**：完善的参数校验规则
- **错误处理**：结构化的错误响应格式
- **速率限制**：可配置的速率限制规范
- **文档**：自动生成的使用示例
- **安全**：内置的安全考量

### Agent Evaluator

分析智能体执行日志，识别性能问题和优化机会。

#### 输入格式

创建一个包含执行日志的 JSON 文件：

```json
{
  "execution_logs": [
    {
      "task_id": "unique_task_identifier",
      "agent_id": "agent_identifier", 
      "task_type": "task_category",
      "start_time": "2024-01-15T09:00:00Z",
      "end_time": "2024-01-15T09:02:34Z",
      "duration_ms": 154000,
      "status": "success",
      "actions": [
        {
          "type": "tool_call",
          "tool_name": "web_search",
          "duration_ms": 2300,
          "success": true
        }
      ],
      "results": {
        "summary": "Task results",
        "quality_score": 0.92
      },
      "tokens_used": {
        "input_tokens": 1250,
        "output_tokens": 2800,
        "total_tokens": 4050
      },
      "cost_usd": 0.081,
      "error_details": null,
      "tools_used": ["web_search"],
      "retry_count": 0
    }
  ]
}
```

#### 命令行选项

```bash
python agent_evaluator.py <input_file> [OPTIONS]

Options:
  -o, --output PREFIX    Output file prefix (default: evaluation_report)
  --format FORMAT        Output format: json, both (default: both)
  --detailed             Include detailed analysis in output
```

#### 输出文件

- **完整报告**：全面的性能分析
- **执行摘要**：高层指标与健康评估
- **优化建议**：按优先级排列的改进建议
- **错误分析**：详细的错误模式与解决方案

#### 评估指标

**性能指标**：
- 任务成功率与完成时间
- Token 用量与成本效率
- 错误率与重试模式
- 吞吐量与延迟分布

**系统健康度**：
- 整体健康评分（poor/fair/good/excellent）
- SLA 合规追踪
- 资源利用率分析
- 趋势识别

**瓶颈分析**：
- 智能体性能瓶颈
- 工具使用低效
- 通信开销
- 资源约束

## 架构模式指南

### 何时使用各模式

#### Single Agent
- **最适合**：边界清晰的简单、聚焦任务
- **团队规模**：1 个智能体
- **复杂度**：低
- **示例**：个人助理、文档摘要、简单自动化

#### Supervisor
- **最适合**：带质量控制的层级化任务分解
- **团队规模**：2-8 个智能体
- **复杂度**：中
- **示例**：带专家的研究协调者、内容审核工作流

#### Swarm
- **最适合**：高容错的分布式问题求解
- **团队规模**：3-20 个智能体
- **复杂度**：高
- **示例**：并行数据处理、分布式研究、竞争分析

#### Hierarchical  
- **最适合**：具有组织结构的大规模运营
- **团队规模**：5-50 个智能体
- **复杂度**：非常高
- **示例**：企业工作流、复杂业务流程

#### Pipeline
- **最适合**：带专门阶段的顺序处理
- **团队规模**：3-15 个智能体
- **复杂度**：中
- **示例**：数据 ETL 管道、内容处理工作流

## 最佳实践

### 系统设计

1. **从简开始**：从较简单的模式起步并逐步演进
2. **职责清晰**：为每个智能体定义明确角色
3. **稳健通信**：设计可靠的消息传递
4. **错误处理**：为失败和恢复做好规划
5. **全面监控**：实现完善的可观测性

### 工具设计

1. **单一职责**：每个工具只应有一个明确目的
2. **输入校验**：彻底校验所有输入
3. **幂等性**：将操作设计为可安全重复
4. **错误恢复**：提供清晰的错误信息与恢复路径
5. **文档**：包含完善的使用示例

### 性能优化

1. **先测量**：用 evaluator 识别真实瓶颈
2. **优化瓶颈**：聚焦影响最大的改进
3. **策略性缓存**：缓存昂贵的操作和结果
4. **并行处理**：识别可并行化的机会
5. **资源管理**：监控并优化资源使用

## 示例文件

`assets/` 目录包含可帮助你上手的示例文件：

- **`sample_system_requirements.json`**：某研究平台的系统需求示例
- **`sample_tool_descriptions.json`**：常见操作的工具描述示例
- **`sample_execution_logs.json`**：运行中系统的执行日志示例

`expected_outputs/` 目录展示了处理这些示例的预期结果。

## 参考资料

详见 `references/` 目录中的文档：

- **`agent_architecture_patterns.md`**：架构模式的完整目录
- **`tool_design_best_practices.md`**：工具设计与实现的最佳实践
- **`evaluation_methodology.md`**：系统评估的详细方法论

## 集成示例

### 与 OpenAI 集成

```python
import json
import openai

# Load generated OpenAI schemas
with open('my_tools_openai.json') as f:
    schemas = json.load(f)

# Use with OpenAI function calling
response = openai.ChatCompletion.create(
    model="gpt-4",
    messages=[{"role": "user", "content": "Search for AI news"}],
    functions=schemas['functions']
)
```

### 与 Anthropic Claude 集成

```python
import json
import anthropic

# Load generated Anthropic schemas
with open('my_tools_anthropic.json') as f:
    schemas = json.load(f)

# Use with Anthropic tool use
client = anthropic.Anthropic()
response = client.messages.create(
    model="claude-3-opus-20240229",
    messages=[{"role": "user", "content": "Search for AI news"}],
    tools=schemas['tools']
)
```

## 故障排查

### 常见问题

**"No valid architecture pattern found"**
- 检查 team_size 是否合理（1-50）
- 确保 tasks 列表非空
- 验证 performance_requirements 是否有效

**"Tool schema validation failed"**
- 检查所有必填字段是否存在
- 确保参数类型有效
- 验证 enum 值是否以数组形式提供

**"Insufficient execution logs"**
- 确保日志包含必填字段（task_id、agent_id、status）
- 检查时间戳是否为 ISO 8601 格式
- 验证 token 用量字段是否为数值

### 性能建议

1. **大型系统**：对于超过 20 个智能体的系统，考虑拆分为子系统
2. **复杂工具**：参数超过 10 个的工具可能需要简化
3. **日志量**：对于超过 1000 条日志条目，考虑采样以加快分析

## 贡献

本技能是 claude-skills 仓库的一部分。如需贡献：

1. Fork 仓库
2. 创建特性分支
3. 进行修改
4. 添加测试和文档
5. 提交 pull request

## 许可证

本项目基于 MIT 许可证授权 - 详见主仓库。

## 支持

如有问题与疑问：
- 查看上方的故障排查章节
- 查阅 `references/` 中的参考文档
- 在 claude-skills 仓库中创建 issue