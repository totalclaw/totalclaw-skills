---
name: aws-agentcore-langgraph
description: |
  在 AWS Bedrock AgentCore 上部署生产 LangGraph 代理。用于 (1) 具有协调器和专业代理模式的多代理系统，(2) 构建具有持久跨会话内存的有状态代理，(3) 通过 AgentCore Gateway（MCP、Lambda、API）连接外部工具，(4) 管理跨分布式代理的共享上下文，或 (5) 通过具有生产可观察性和扩展能力的 CLI 部署复杂的代理生态系统。
description_en: "Deploy production LangGraph agents on AWS Bedrock AgentCore. Use for (1) multi-agent systems with orchestrator and specialist agent patterns, (2) building stateful agents with persistent cross-session memory, (3) connecting external tools via AgentCore Gateway (MCP, Lambda, API), (4) managing shared context across distributed agents, or (5) deploying complex agent ecosystems with production observability and scaling via CLI."
description_ar: "انشر وكلاء LangGraph للإنتاج على AWS Bedrock AgentCore. استخدمه لـ (1) أنظمة متعددة الوكلاء بنمط منسق ووكلاء متخصصين، (2) بناء وكلاء ذوي حالة بذاكرة دائمة عبر الجلسات، (3) ربط أدوات خارجية عبر AgentCore Gateway (MCP، Lambda، API)، (4) إدارة سياق مشترك عبر وكلاء موزعين، أو (5) نشر منظومات وكلاء معقدة عبر CLI بقابلية مراقبة إنتاجية وقابلية توسع."
description_ms: "Gunakan ejen LangGraph pengeluaran pada AWS Bedrock AgentCore. Untuk (1) sistem berbilang ejen dengan corak penyelaras dan ejen pakar, (2) membina ejen berkeadaan dengan memori merentas Sesi yang berterusan, (3) menyambung alat luaran melalui AgentCore Gateway (MCP, Lambda, API), (4) mengurus konteks dikongsi merentas ejen teragih, atau (5) menggunakan ekosistem ejen kompleks melalui CLI dengan kebolehcerapan dan penskalaan pengeluaran."
description_vi: "Triển khai tác nhân LangGraph sản xuất trên AWS Bedrock AgentCore. Dùng cho (1) hệ thống đa tác nhân với mẫu điều phối viên và tác nhân chuyên biệt, (2) xây dựng tác nhân có trạng thái với bộ nhớ xuyên Phiên bền vững, (3) kết nối công cụ bên ngoài qua AgentCore Gateway (MCP, Lambda, API), (4) quản lý ngữ cảnh chia sẻ giữa các tác nhân phân tán, hoặc (5) triển khai hệ sinh thái tác nhân phức tạp qua CLI với khả năng quan sát và mở rộng sản xuất."

---

# AWS AgentCore + LangGraph

Multi-agent systems on AWS Bedrock AgentCore with LangGraph orchestration. Source: https://github.com/aws/bedrock-agentcore-starter-toolkit

## Install
```bash
pip install bedrock-agentcore bedrock-agentcore-starter-toolkit langgraph
uv tool install bedrock-agentcore-starter-toolkit  # installs agentcore CLI
```

## Quick Start
```python
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition  # routing + tool execution
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from typing import Annotated
from typing_extensions import TypedDict

class State(TypedDict):
    messages: Annotated[list, add_messages]

builder = StateGraph(State)
builder.add_node("agent", agent_node)
builder.add_node("tools", ToolNode(tools))  # prebuilt tool executor
builder.add_conditional_edges("agent", tools_condition)  # routes to tools or END
builder.add_edge(START, "agent")
graph = builder.compile()

app = BedrockAgentCoreApp()  # Wraps as HTTP service on port 8080 (/invocations, /ping)
@app.entrypoint
def invoke(payload, context):
    result = graph.invoke({"messages": [("user", payload.get("prompt", ""))]})
    return {"result": result["messages"][-1].content}
app.run()
```

## CLI Commands
| Command | Purpose |
|---------|---------|
| `agentcore configure -e agent.py --region us-east-1` | Setup |
| `agentcore configure -e agent.py --region us-east-1 --name my_agent --non-interactive` | Scripted setup |
| `agentcore launch --deployment-type container` | Deploy (container mode) |
| `agentcore launch --disable-memory` | Deploy without memory subsystem |
| `agentcore dev` | Hot-reload local dev server |
| `agentcore invoke '{"prompt": "Hello"}'` | Test |
| `agentcore destroy` | Cleanup |

## Core Patterns

### Multi-Agent Orchestration
- Orchestrator delegates to specialists (customer service, e-commerce, healthcare, financial, etc.)
- Specialists: inline functions or separate deployed agents; all share `session_id` for context

### Memory (STM/LTM)
```python
from bedrock_agentcore.memory import MemoryClient
memory = MemoryClient()
memory.create_event(session_id, actor_id, event_type, payload)  # Store
events = memory.list_events(session_id)  # Retrieve (returns list)
```
- **STM**: Turn-by-turn within session | **LTM**: Facts/decisions across sessions/agents
- ~10s eventual consistency after writes

### Gateway Tools
```bash
python -m bedrock_agentcore.gateway.deploy --stack-name my-agents --region us-east-1
```
```python
from bedrock_agentcore.gateway import GatewayToolClient
gateway = GatewayToolClient()
result = gateway.call("tool_name", param1=value1, param2=value2)
```
- Transport: Fallback Mock (local), Local MCP servers, Production Gateway (Lambda/REST/MCP)
- Auto-configures `BEDROCK_AGENTCORE_GATEWAY_URL` after deploy

## Decision Tree
```
Multiple agents coordinating? → Orchestrator + specialists pattern
Persistent cross-session memory? → AgentCore Memory (not LangGraph checkpoints)
External APIs/Lambda? → AgentCore Gateway
Single agent, simple? → Quick Start above
Complex multi-step logic? → StateGraph + tools_condition + ToolNode
```

## Key Concepts
- **AgentCore Runtime**: HTTP service on port 8080 (handles `/invocations`, `/ping`)
- **AgentCore Memory**: Managed cross-session/cross-agent memory
- **LangGraph Routing**: `tools_condition` for agent→tool routing, `ToolNode` for execution
- **AgentCore Gateway**: Transforms APIs/Lambda into MCP tools with auth

## Naming Rules
- Start with letter, only letters/numbers/underscores, 1-48 chars: `my_agent` not `my-agent`

## Troubleshooting
| Issue | Fix |
|-------|-----|
| `on-demand throughput isn't supported` | Use `us.anthropic.claude-*` inference profiles |
| `Model use case details not submitted` | Fill Anthropic form in Bedrock Console |
| `Invalid agent name` | Use underscores not hyphens |
| Memory empty after write | Wait ~10s (eventual consistency) |
| Container not reading .env | Set ENV in Dockerfile, not .env |
| Memory not working after deploy | Check logs for "Memory enabled/disabled" |
| `list_events` returns empty | Check actor_id/session_id match; `event['payload']` is a list |
| Gateway "Unknown tool" | Lambda must strip `___` prefix from `bedrockAgentCoreToolName` |
| Platform mismatch warning | Normal - CodeBuild handles ARM64 cross-platform builds |

## References
- [agentcore-cli.md](references/agentcore-cli.md) - CLI commands, deployment, lifecycle
- [agentcore-runtime.md](references/agentcore-runtime.md) - Streaming, async, observability
- [agentcore-memory.md](references/agentcore-memory.md) - STM/LTM patterns, API reference
- [agentcore-gateway.md](references/agentcore-gateway.md) - Tool integration, MCP, Lambda
- [langgraph-patterns.md](references/langgraph-patterns.md) - StateGraph design, routing
- [reference-architecture-advertising-agents-use-case.pdf](references/reference-architecture-advertising-agents-use-case.pdf) - Example multi-agent architecture

---

## 中文说明

# AWS AgentCore + LangGraph

在 AWS Bedrock AgentCore 上结合 LangGraph 编排的多代理系统。来源：https://github.com/aws/bedrock-agentcore-starter-toolkit

## 安装
```bash
pip install bedrock-agentcore bedrock-agentcore-starter-toolkit langgraph
uv tool install bedrock-agentcore-starter-toolkit  # installs agentcore CLI
```

## 快速开始
```python
from langgraph.graph import StateGraph, START
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode, tools_condition  # routing + tool execution
from bedrock_agentcore.runtime import BedrockAgentCoreApp
from typing import Annotated
from typing_extensions import TypedDict

class State(TypedDict):
    messages: Annotated[list, add_messages]

builder = StateGraph(State)
builder.add_node("agent", agent_node)
builder.add_node("tools", ToolNode(tools))  # prebuilt tool executor
builder.add_conditional_edges("agent", tools_condition)  # routes to tools or END
builder.add_edge(START, "agent")
graph = builder.compile()

app = BedrockAgentCoreApp()  # Wraps as HTTP service on port 8080 (/invocations, /ping)
@app.entrypoint
def invoke(payload, context):
    result = graph.invoke({"messages": [("user", payload.get("prompt", ""))]})
    return {"result": result["messages"][-1].content}
app.run()
```

## CLI 命令
| 命令 | 用途 |
|---------|---------|
| `agentcore configure -e agent.py --region us-east-1` | 设置 |
| `agentcore configure -e agent.py --region us-east-1 --name my_agent --non-interactive` | 脚本化设置 |
| `agentcore launch --deployment-type container` | 部署（容器模式） |
| `agentcore launch --disable-memory` | 不带内存子系统部署 |
| `agentcore dev` | 热重载本地开发服务器 |
| `agentcore invoke '{"prompt": "Hello"}'` | 测试 |
| `agentcore destroy` | 清理 |

## 核心模式

### 多代理编排
- 编排器将任务委托给专业代理（客户服务、电子商务、医疗保健、金融等）
- 专业代理：内联函数或独立部署的代理；全部共享 `session_id` 以共享上下文

### 内存（STM/LTM）
```python
from bedrock_agentcore.memory import MemoryClient
memory = MemoryClient()
memory.create_event(session_id, actor_id, event_type, payload)  # Store
events = memory.list_events(session_id)  # Retrieve (returns list)
```
- **STM**：会话内逐轮 | **LTM**：跨会话/跨代理的事实/决策
- 写入后约 10 秒的最终一致性

### Gateway 工具
```bash
python -m bedrock_agentcore.gateway.deploy --stack-name my-agents --region us-east-1
```
```python
from bedrock_agentcore.gateway import GatewayToolClient
gateway = GatewayToolClient()
result = gateway.call("tool_name", param1=value1, param2=value2)
```
- 传输：回退 Mock（本地）、本地 MCP 服务器、生产 Gateway（Lambda/REST/MCP）
- 部署后自动配置 `BEDROCK_AGENTCORE_GATEWAY_URL`

## 决策树
```
Multiple agents coordinating? → Orchestrator + specialists pattern
Persistent cross-session memory? → AgentCore Memory (not LangGraph checkpoints)
External APIs/Lambda? → AgentCore Gateway
Single agent, simple? → Quick Start above
Complex multi-step logic? → StateGraph + tools_condition + ToolNode
```

## 关键概念
- **AgentCore Runtime**：端口 8080 上的 HTTP 服务（处理 `/invocations`、`/ping`）
- **AgentCore Memory**：托管的跨会话/跨代理内存
- **LangGraph Routing**：`tools_condition` 用于代理→工具的路由，`ToolNode` 用于执行
- **AgentCore Gateway**：将 API/Lambda 转换为带认证的 MCP 工具

## 命名规则
- 以字母开头，仅含字母/数字/下划线，1-48 个字符：用 `my_agent` 而非 `my-agent`

## 故障排查
| 问题 | 修复方法 |
|-------|-----|
| `on-demand throughput isn't supported` | 使用 `us.anthropic.claude-*` 推理配置文件 |
| `Model use case details not submitted` | 在 Bedrock Console 中填写 Anthropic 表单 |
| `Invalid agent name` | 使用下划线而非连字符 |
| 写入后内存为空 | 等待约 10 秒（最终一致性） |
| 容器未读取 .env | 在 Dockerfile 中设置 ENV，而非 .env |
| 部署后内存不工作 | 检查日志中的 "Memory enabled/disabled" |
| `list_events` 返回空 | 检查 actor_id/session_id 是否匹配；`event['payload']` 是一个列表 |
| Gateway "Unknown tool" | Lambda 必须从 `bedrockAgentCoreToolName` 中剥离 `___` 前缀 |
| 平台不匹配警告 | 正常 — CodeBuild 处理 ARM64 跨平台构建 |

## 参考资料
- [agentcore-cli.md](references/agentcore-cli.md) - CLI 命令、部署、生命周期
- [agentcore-runtime.md](references/agentcore-runtime.md) - 流式处理、异步、可观察性
- [agentcore-memory.md](references/agentcore-memory.md) - STM/LTM 模式、API 参考
- [agentcore-gateway.md](references/agentcore-gateway.md) - 工具集成、MCP、Lambda
- [langgraph-patterns.md](references/langgraph-patterns.md) - StateGraph 设计、路由
- [reference-architecture-advertising-agents-use-case.pdf](references/reference-architecture-advertising-agents-use-case.pdf) - 多代理架构示例
