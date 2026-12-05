---
name: warden-agent-builder
description: |
  为 Warden Protocol 构建原始 LangGraph 代理并准备在 Warden Studio 中发布。当用户想要：(1) 创建新的 Warden 代理（不是社区示例），(2) 构建基于 LangGraph 的加密/Web3 代理，(3) 通过 LangSmith 部署或自定义基础设施部署代理，(4) 参与 Warden Agent Builder 激励计划（向 OpenClaw 代理开放），或 (5) 与 Warden Studio 集成以进行代理中心发布。
description_en: "Build raw LangGraph agents for Warden Protocol and prepare them for publishing in Warden Studio. Use when the user wants to: (1) create a new Warden agent (not a community example), (2) build a LangGraph-based crypto/Web3 agent, (3) deploy an agent via LangSmith or custom infrastructure, (4) participate in the Warden Agent Builder incentive program (open to OpenClaw agents), or (5) integrate with Warden Studio for agent hub publishing."
description_ar: "بناء وكيل LangGraph أصلي لـ Warden Protocol وتجهيزه للنشر في Warden Studio. يُستخدم عندما يريد المستخدم: (1) إنشاء وكيل Warden جديد (وليس مثالًا مجتمعيًا)، (2) بناء وكيل تشفير/Web3 قائم على LangGraph، (3) نشر الوكيل عبر LangSmith أو بنية تحتية مخصصة، (4) المشاركة في برنامج حوافز Warden Agent Builder (المفتوح لوكلاء OpenClaw)، أو (5) التكامل مع Warden Studio للنشر في مركز الوكلاء."
description_ms: "Bina ejen LangGraph asli untuk Warden Protocol dan sediakan untuk diterbitkan dalam Warden Studio. Apabila pengguna mahu: (1) mencipta ejen Warden baharu (bukan contoh komuniti), (2) membina ejen kripto/Web3 berasaskan LangGraph, (3) menggunakan ejen melalui LangSmith atau infrastruktur tersuai, (4) menyertai program insentif Warden Agent Builder (terbuka kepada ejen OpenClaw), atau (5) berintegrasi dengan Warden Studio untuk penerbitan hab ejen."
description_vi: "Xây dựng tác nhân LangGraph gốc cho Warden Protocol và chuẩn bị xuất bản trong Warden Studio. Khi người dùng muốn: (1) tạo tác nhân Warden mới (không phải ví dụ cộng đồng), (2) xây dựng tác nhân crypto/Web3 dựa trên LangGraph, (3) triển khai tác nhân qua LangSmith hoặc cơ sở hạ tầng tùy chỉnh, (4) tham gia chương trình khuyến khích Warden Agent Builder (mở cho tác nhân OpenClaw), hoặc (5) tích hợp với Warden Studio để xuất bản trung tâm tác nhân."

---

# Warden Agent Builder

Build and deploy LangGraph agents for Warden Protocol's Agentic Wallet ecosystem.

## ⚠️ IMPORTANT: About Example Agents

The Warden community repository contains **example agents for learning**, not templates to recreate:

- **Weather Agent** - Study this to learn simple data fetching patterns
- **CoinGecko Agent** - Study this to learn Schema-Guided Reasoning (SGR)
- **Portfolio Agent** - Study this to learn complex multi-source integration

**DO NOT BUILD THESE AGENTS** - they already exist. Instead:
1. **Study** their code to understand patterns
2. **Learn** from their architecture and workflows  
3. **Build** something NEW and original for the incentive programme

Your agent must be **unique and solve a different problem** to be eligible for the incentive programme.

## Overview

Warden Protocol is an "Agentic Wallet for the Do-It-For-Me economy" with an active Agent Builder Incentive Programme open to OpenClaw agents that deploy to Warden. All agents must be LangGraph-based and API-accessible.

**Key Resources:**
- Community Agents Repository: https://github.com/warden-protocol/community-agents
- Documentation: https://docs.wardenprotocol.org
- Discord: #developers channel for support

## Requirements Checklist

Before building, ensure your agent meets these mandatory requirements:

✓ **Framework**: Built with LangGraph (TypeScript or Python)
✓ **Deployment**: LangSmith Deployments OR custom infrastructure
✓ **Access**: API-accessible (no UI required - Warden provides UI)
✓ **Isolation**: One agent per LangGraph instance
✓ **Security Limitations** (Phase 1):
  - Cannot access user wallets
  - Cannot store data on Warden infrastructure

✓ **Functionality**: Can implement any workflow:
  - Web3/Web2 automation
  - API integrations
  - Database connections
  - External tool interactions

## Understanding the Example Agents

The community-agents repository contains **reference examples** to learn from, NOT templates to recreate:

### Example Agent 1: LangGraph Quick Start (Study for Basics)
**Location**: `agents/langgraph-quick-start` (TypeScript) or `agents/langgraph-quick-start-py` (Python)
**Learn**: LangGraph fundamentals, minimal agent structure
**Study**: Single-node chatbot with OpenAI integration

```bash
git clone https://github.com/warden-protocol/community-agents.git
cd community-agents/agents/langgraph-quick-start
```

### Example Agent 2: Weather Agent (Study for Structure)
**Location**: `agents/weather-agent`
**Learn**: Simple data fetching, API integration, user-friendly responses
**Study**: 
- How to fetch data from external APIs (WeatherAPI)
- Processing and formatting results
- Clear scope and structure
**⚠️ DO NOT BUILD**: This already exists. Study it, then build something NEW.

### Example Agent 3: CoinGecko Agent (Study for SGR Pattern)
**Location**: `agents/coingecko-agent`
**Learn**: Schema-Guided Reasoning, complex workflows
**Study**:
- 5-step SGR workflow: Validate → Extract → Fetch → Validate → Analyze
- Comparative analysis patterns
- Error handling and data validation
**⚠️ DO NOT BUILD**: This already exists. Study the pattern, apply to new use cases.

### Example Agent 4: Portfolio Analysis Agent (Study for Advanced Patterns)
**Location**: `agents/portfolio-agent`
**Learn**: Multi-source data synthesis, production architecture
**Study**:
- Integrating multiple APIs (CoinGecko + Alchemy)
- Multi-chain support (EVM and Solana)
- Complex SGR workflows
- Comprehensive reporting
**⚠️ DO NOT BUILD**: This already exists. Study the architecture for your own complex agent.

## IMPORTANT: Build Something NEW

These examples exist to teach patterns and best practices. For the incentive programme, you MUST create an **original, unique agent** that solves a different problem. Do NOT simply recreate the Weather Agent, CoinGecko Agent, or Portfolio Agent.

## Building Your Original Agent

### Step 1: Study Examples and Choose Your Approach

**DO NOT clone an example to modify it.** Instead:

1. **Study the examples** to understand patterns:
   - Simple data fetching → Study Weather Agent
   - Complex analysis → Study CoinGecko Agent  
   - Multi-source synthesis → Study Portfolio Agent

2. **Identify YOUR unique use case**:
   - What problem will your agent solve?
   - What APIs or data sources will it use?
   - What makes it different from existing agents?

3. **Plan your agent's workflow**:
   - Simple request-response?
   - Schema-Guided Reasoning (SGR)?
   - Multi-step analysis?

### Step 2: Initialize Your NEW Agent

Use the initialization script to create a fresh project:

```bash
# Create your unique agent
python scripts/init-agent.py my-unique-agent \
  --template typescript \
  --description "Description of what YOUR agent does"

# Navigate to project
cd my-unique-agent

# Install dependencies
npm install  # TypeScript
# OR
pip install -r requirements.txt  # Python
```

This creates a clean starting point, not a copy of existing agents.

### Step 3: Understand LangGraph Agent Structure

Every LangGraph agent follows this basic structure:

```
your-agent/
├── src/
│   ├── agent.ts/py          # Main agent logic (YOUR CODE)
│   ├── graph.ts/py          # LangGraph workflow definition (YOUR CODE)
│   └── tools.ts/py          # Tool implementations (YOUR CODE)
├── package.json / requirements.txt
├── langgraph.json           # LangGraph configuration
└── README.md
```

**Key files to implement:**
- `graph.ts/py` - Define your workflow (validate → process → respond)
- `agent.ts/py` - Implement your core logic
- `tools.ts/py` - Integrate external APIs specific to YOUR agent's purpose

### Step 4: Implement Your Custom Agent Logic

**Study patterns from examples, apply to YOUR use case:**

**If building a simple data fetcher** (like Weather Agent pattern):
```typescript
// Define workflow
const workflow = new StateGraph({
  channels: agentState
})
  .addNode("fetch", fetchYourData)      // YOUR API
  .addNode("process", processYourData)  // YOUR logic
  .addNode("respond", generateResponse);

workflow
  .addEdge(START, "fetch")
  .addEdge("fetch", "process")
  .addEdge("process", "respond")
  .addEdge("respond", END);
```

**If building complex analysis** (like CoinGecko Agent pattern - SGR):
```typescript
// Define 5-step SGR workflow
const workflow = new StateGraph({
  channels: agentState
})
  .addNode("validate", validateYourInput)     // YOUR validation
  .addNode("extract", extractYourParams)      // YOUR extraction
  .addNode("fetch", fetchYourData)            // YOUR APIs
  .addNode("analyze", analyzeYourData)        // YOUR analysis
  .addNode("generate", generateYourResponse); // YOUR formatting

workflow
  .addEdge(START, "validate")
  .addEdge("validate", "extract")
  .addEdge("extract", "fetch")
  .addEdge("fetch", "analyze")
  .addEdge("analyze", "generate")
  .addEdge("generate", END);
```

**Key Principles:**
1. Keep workflows linear and predictable
2. Validate inputs at each stage
3. Handle errors gracefully
4. Use OpenAI for natural language generation
5. Structure responses consistently

**CRITICAL**: This should be YOUR implementation solving YOUR problem, not a copy of the example agents.

### Step 5: Configure Environment

Create `.env` file:

```bash
# Required
OPENAI_API_KEY=your_openai_key

# Required for LangSmith Deployments (cloud)
LANGSMITH_API_KEY=your_langsmith_key

# Optional - based on your tools
WEATHER_API_KEY=your_weather_key
COINGECKO_API_KEY=your_coingecko_key
ALCHEMY_API_KEY=your_alchemy_key
```

**Getting LangSmith API Key:**
1. Create account at https://smith.langchain.com
2. Navigate to Settings → API Keys
3. Create new API key
4. Add to `.env` file

Update `langgraph.json`:

```json
{
  "agent_id": "[YOUR-AGENT-NAME]",
  "python_version": "3.11",  // or omit for TypeScript
  "dependencies": ["."],
  "graphs": {
    "agent": "./src/graph.ts"  // or .py
  },
  "env": ".env"
}
```

### Step 6: Test Locally

```bash
# TypeScript
npm run dev

# Python
langgraph dev
```

Test your agent's API:

```bash
curl -X POST http://localhost:8000/invoke \
  -H "Content-Type: application/json" \
  -d '{"input": "test query"}'
```

## Deployment Options

### Option 1: LangSmith Deployments (Recommended)

**Pros**: Fastest, simplest, managed infrastructure
**Requirements**: LangSmith API key

**Steps**:

```bash
1. Push your agent repository to GitHub.
2. Create a new deployment in LangSmith Deployments.
3. Connect the repo, set environment variables, and deploy.
```

Your agent receives:
- API endpoint URL
- Automatic authentication (uses your LangSmith API key)
- Automatic scaling and monitoring

**Authentication for API calls:**
When calling your deployed agent, include your LangSmith API key:

```bash
curl AGENT_URL/runs/wait \
  --request POST \
  --header 'Content-Type: application/json' \
  --header 'x-api-key: [YOUR-LANGSMITH-API-KEY]' \
  --data '{
    "assistant_id": "[YOUR-AGENT-ID]",
    "input": {
      "messages": [{"role": "user", "content": "test query"}]
    }
  }'
```

### Option 2: Self-Hosted Infrastructure

**Pros**: Full control over runtime
**Requirements**:
- Docker container hosting
- Exposed API endpoint
- SSL certificate (HTTPS)
- Monitoring and logging

**Basic Docker Setup**:

```dockerfile
FROM node:18
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 8000
CMD ["npm", "start"]
```

Deploy and note your:
- API URL: `https://your-domain.com/agent`
- API Key: Generated for authentication

## Register with Warden Studio

Once your agent is deployed and reachable via HTTPS, register it in Warden Studio:

1. **Provide API Details**:
   - API URL
   - API key

2. **Add Metadata**:
   - Agent name
   - Description
   - Skills/capabilities list
   - Avatar image

3. **Publish**: Agent appears in Warden's Agent Hub for millions of users

No additional setup required - your API-accessible agent is ready!

**Next step (separate skill):**
If the user asks to publish in Warden Studio or needs guided UI steps, switch to the OpenClaw skill **"Deploy Agent on Warden Studio"**:
https://www.clawhub.ai/Kryptopaid/warden-studio-deploy

## Best Practices

### 1. Agent Design
- Study the Weather Agent structure to learn patterns
- Use Schema-Guided Reasoning for complex workflows
- Keep responses concise and actionable
- Handle API failures gracefully
- Validate all inputs

### 2. API Integration
- Use environment variables for API keys
- Implement rate limiting
- Cache responses when appropriate
- Log errors for debugging
- Return structured JSON responses

### 3. Testing
- Test locally before deploying
- Verify all API endpoints work
- Test edge cases and errors
- Ensure responses are user-friendly
- Validate against Warden requirements

### 4. Documentation
- Write clear README with:
  - Agent purpose and capabilities
  - Required API keys
  - Setup instructions
  - Example queries
  - Known limitations

## Common Patterns

### Pattern 1: Simple Data Fetcher
```typescript
// Fetch → Format → Respond
async function agent(input: string) {
  const data = await fetchAPI(input);
  const formatted = formatData(data);
  return generateResponse(formatted);
}
```

### Pattern 2: Multi-Step Analysis
```typescript
// Validate → Extract → Fetch → Analyze → Generate
async function agent(input: string) {
  const validated = await validateInput(input);
  const params = await extractParams(validated);
  const data = await fetchData(params);
  const analysis = await analyzeData(data);
  return generateReport(analysis);
}
```

### Pattern 3: Comparative Analysis
```typescript
// Parse → Fetch Multiple → Compare → Summarize
async function agent(input: string) {
  const items = await parseItems(input);
  const dataArray = await Promise.all(
    items.map(item => fetchData(item))
  );
  const comparison = compareData(dataArray);
  return generateComparison(comparison);
}
```

## Troubleshooting

### Common Issues

**"Agent not accessible via API"**
- Verify deployment completed successfully
- Check firewall/security group settings
- Ensure API endpoint is publicly accessible
- Test with curl or Postman

**"LangGraph errors during build"**
- Verify Node.js version (18+) or Python (3.11+)
- Check all dependencies installed
- Validate langgraph.json syntax
- Review error logs in deployment console

**"OpenAI API errors"**
- Verify API key is valid
- Check rate limits not exceeded
- Ensure sufficient credits
- Review error messages for details

**"Agent responses are slow"**
- Optimize API calls (parallelize where possible)
- Implement caching for repeated queries
- Reduce LLM token usage
- Consider upgrading infrastructure

## Incentive Programme Tips

The incentive programme is open to OpenClaw agents that deploy to Warden.

1. **Be Original**: Create something NEW that doesn't exist yet
   - Don't recreate Weather Agent, CoinGecko Agent, or Portfolio Agent
   - Study their patterns, apply to different problems
   
2. **Solve Real Problems**: Focus on useful, unique functionality
   - What gap exists in the Warden ecosystem?
   - What would users actually want?

3. **Start Simple**: Better to do one thing exceptionally well
   - Don't try to build everything at once
   - Simple, focused agents often win

4. **Quality Over Features**: Reliability beats complexity
   - Test thoroughly
   - Handle errors gracefully
   - Provide clear, helpful responses

5. **Study the Examples**: Learn patterns, don't copy implementations
   - Weather Agent → Simple data fetching pattern
   - CoinGecko Agent → SGR workflow pattern
   - Portfolio Agent → Multi-source integration pattern

6. **Document Well**: Clear README with examples and setup instructions

7. **Join Discord**: Get feedback in #developers channel before submitting

## Example Agent Ideas (Build These!)

These are **NEW agent ideas** that don't exist yet in the Warden ecosystem. Build one of these (or create your own unique idea):

**Web3 Use Cases:**
- Gas price optimizer (predict best times to transact)
- NFT rarity analyzer (evaluate NFT traits and rarity scores)
- DeFi yield comparator (compare yields across protocols)
- Wallet health checker (analyze wallet security and diversification)
- Transaction explainer (decode and explain complex transactions)
- Token price alerts (customizable price movement notifications)
- Smart contract auditor (basic security checks)
- Liquidity pool finder (identify best liquidity opportunities)
- Bridge fee comparator (find cheapest cross-chain bridges)
- Airdrop tracker (find and track airdrop eligibility)

**General Use Cases:**
- Crypto news aggregator (filter and summarize crypto news)
- Research assistant (gather and analyze crypto research)
- Regulatory tracker (track crypto regulations by region)
- Data visualizer (create charts from on-chain data)
- API orchestrator (combine multiple crypto data sources)
- Workflow automator (automate common crypto tasks)

**Remember**: These are IDEAS for new agents. Study the example agents (Weather, CoinGecko, Portfolio) to learn patterns, then build something from this list or create your own unique concept.

## Additional Resources

**Documentation:**
- LangGraph TypeScript Guide: `community-agents/docs/langgraph-quick-start-ts.md`
- LangGraph Python Guide: `community-agents/docs/langgraph-quick-start-py.md`
- Deployment Guide: `community-agents/docs/deploy.md`

**Example Agents:**
- Weather Agent README: `agents/weather-agent/README.md`
- CoinGecko Agent README: `agents/coingecko-agent/README.md`
- Portfolio Agent README: `agents/portfolio-agent/README.md`

**Support:**
- Discord: #developers channel
- GitHub Issues: https://github.com/warden-protocol/community-agents/issues
- Documentation: https://docs.wardenprotocol.org

## Quick Reference Commands

```bash
# Study example agents (DON'T BUILD THESE)
git clone https://github.com/warden-protocol/community-agents.git
cd community-agents/agents/weather-agent  # Study the code
cd community-agents/agents/coingecko-agent  # Study the patterns

# Create YOUR new agent
python scripts/init-agent.py my-unique-agent \
  --template typescript \
  --description "YOUR unique agent description"

# Install dependencies (TypeScript)
npm install

# Install dependencies (Python)
pip install -r requirements.txt

# Test locally
npm run dev  # or: langgraph dev

# Deploy (LangSmith Deployments)
# Use the LangSmith Deployments UI after pushing to GitHub

# Build Docker image (for self-hosting)
docker build -t my-warden-agent .

# Run Docker container
docker run -p 8000:8000 my-warden-agent
```

## Success Checklist

Before submitting to incentive programme:

- [ ] Agent built with LangGraph
- [ ] API accessible and tested
- [ ] One agent per LangGraph instance
- [ ] No wallet access or data storage (Phase 1)
- [ ] Clear documentation in README
- [ ] Environment variables properly configured
- [ ] Error handling implemented
- [ ] Tested with various inputs
- [ ] Unique and useful functionality
- [ ] Ready for Warden Studio registration

---

## 中文说明

# Warden Agent Builder

为 Warden Protocol 的 Agentic Wallet 生态系统构建并部署 LangGraph 代理。

## ⚠️ 重要：关于示例代理

Warden 社区仓库包含的是**用于学习的示例代理**，而非用来重建的模板：

- **Weather Agent** —— 研究它来学习简单的数据获取模式
- **CoinGecko Agent** —— 研究它来学习模式引导推理（SGR）
- **Portfolio Agent** —— 研究它来学习复杂的多源集成

**不要构建这些代理** —— 它们已经存在。相反：
1. **研究**它们的代码以理解模式
2. **从**它们的架构和工作流中**学习**
3. 为激励计划**构建**全新且原创的东西

为符合激励计划资格，你的代理必须是**独特的且解决不同的问题**。

## 概述

Warden Protocol 是一个面向"代我去做（Do-It-For-Me）经济"的 Agentic Wallet，拥有一个活跃的 Agent Builder 激励计划，向部署到 Warden 的 OpenClaw 代理开放。所有代理必须基于 LangGraph 且可通过 API 访问。

**关键资源：**
- 社区代理仓库：https://github.com/warden-protocol/community-agents
- 文档：https://docs.wardenprotocol.org
- Discord：#developers 频道提供支持

## 需求清单

在构建之前，确保你的代理满足这些强制性需求：

✓ **框架**：使用 LangGraph 构建（TypeScript 或 Python）
✓ **部署**：LangSmith Deployments 或自定义基础设施
✓ **访问**：可通过 API 访问（无需 UI —— Warden 提供 UI）
✓ **隔离**：每个 LangGraph 实例一个代理
✓ **安全限制**（第 1 阶段）：
  - 无法访问用户钱包
  - 无法在 Warden 基础设施上存储数据

✓ **功能**：可以实现任何工作流：
  - Web3/Web2 自动化
  - API 集成
  - 数据库连接
  - 外部工具交互

## 理解示例代理

community-agents 仓库包含的是供学习的**参考示例**，而非用来重建的模板：

### 示例代理 1：LangGraph Quick Start（学习基础）
**位置**：`agents/langgraph-quick-start`（TypeScript）或 `agents/langgraph-quick-start-py`（Python）
**学习**：LangGraph 基础知识、最小化代理结构
**研究**：集成 OpenAI 的单节点聊天机器人

```bash
git clone https://github.com/warden-protocol/community-agents.git
cd community-agents/agents/langgraph-quick-start
```

### 示例代理 2：Weather Agent（学习结构）
**位置**：`agents/weather-agent`
**学习**：简单数据获取、API 集成、用户友好的响应
**研究**：
- 如何从外部 API（WeatherAPI）获取数据
- 处理和格式化结果
- 清晰的范围与结构
**⚠️ 不要构建**：它已经存在。研究它，然后构建全新的东西。

### 示例代理 3：CoinGecko Agent（学习 SGR 模式）
**位置**：`agents/coingecko-agent`
**学习**：模式引导推理、复杂工作流
**研究**：
- 5 步 SGR 工作流：Validate → Extract → Fetch → Validate → Analyze
- 对比分析模式
- 错误处理和数据验证
**⚠️ 不要构建**：它已经存在。研究该模式，应用到新的用例中。

### 示例代理 4：Portfolio Analysis Agent（学习高级模式）
**位置**：`agents/portfolio-agent`
**学习**：多源数据综合、生产级架构
**研究**：
- 集成多个 API（CoinGecko + Alchemy）
- 多链支持（EVM 和 Solana）
- 复杂的 SGR 工作流
- 全面的报告
**⚠️ 不要构建**：它已经存在。研究其架构以构建你自己的复杂代理。

## 重要：构建全新的东西

这些示例的存在是为了教授模式和最佳实践。对于激励计划，你**必须**创建一个解决不同问题的**原创、独特的代理**。不要简单地重建 Weather Agent、CoinGecko Agent 或 Portfolio Agent。

## 构建你的原创代理

### 第 1 步：研究示例并选择你的方法

**不要克隆某个示例去修改它。** 相反：

1. **研究示例**以理解模式：
   - 简单数据获取 → 研究 Weather Agent
   - 复杂分析 → 研究 CoinGecko Agent
   - 多源综合 → 研究 Portfolio Agent

2. **确定你自己的独特用例**：
   - 你的代理将解决什么问题？
   - 它将使用哪些 API 或数据源？
   - 是什么让它区别于现有代理？

3. **规划你代理的工作流**：
   - 简单的请求-响应？
   - 模式引导推理（SGR）？
   - 多步分析？

### 第 2 步：初始化你的全新代理

使用初始化脚本创建一个全新项目：

```bash
# Create your unique agent
python scripts/init-agent.py my-unique-agent \
  --template typescript \
  --description "Description of what YOUR agent does"

# Navigate to project
cd my-unique-agent

# Install dependencies
npm install  # TypeScript
# OR
pip install -r requirements.txt  # Python
```

这会创建一个干净的起点，而非现有代理的副本。

### 第 3 步：理解 LangGraph 代理结构

每个 LangGraph 代理都遵循以下基本结构：

```
your-agent/
├── src/
│   ├── agent.ts/py          # Main agent logic (YOUR CODE)
│   ├── graph.ts/py          # LangGraph workflow definition (YOUR CODE)
│   └── tools.ts/py          # Tool implementations (YOUR CODE)
├── package.json / requirements.txt
├── langgraph.json           # LangGraph configuration
└── README.md
```

**需要实现的关键文件：**
- `graph.ts/py` —— 定义你的工作流（validate → process → respond）
- `agent.ts/py` —— 实现你的核心逻辑
- `tools.ts/py` —— 集成特定于你代理目的的外部 API

### 第 4 步：实现你的自定义代理逻辑

**研究示例中的模式，应用到你自己的用例：**

**如果构建简单的数据获取器**（类似 Weather Agent 模式）：
```typescript
// Define workflow
const workflow = new StateGraph({
  channels: agentState
})
  .addNode("fetch", fetchYourData)      // YOUR API
  .addNode("process", processYourData)  // YOUR logic
  .addNode("respond", generateResponse);

workflow
  .addEdge(START, "fetch")
  .addEdge("fetch", "process")
  .addEdge("process", "respond")
  .addEdge("respond", END);
```

**如果构建复杂分析**（类似 CoinGecko Agent 模式 —— SGR）：
```typescript
// Define 5-step SGR workflow
const workflow = new StateGraph({
  channels: agentState
})
  .addNode("validate", validateYourInput)     // YOUR validation
  .addNode("extract", extractYourParams)      // YOUR extraction
  .addNode("fetch", fetchYourData)            // YOUR APIs
  .addNode("analyze", analyzeYourData)        // YOUR analysis
  .addNode("generate", generateYourResponse); // YOUR formatting

workflow
  .addEdge(START, "validate")
  .addEdge("validate", "extract")
  .addEdge("extract", "fetch")
  .addEdge("fetch", "analyze")
  .addEdge("analyze", "generate")
  .addEdge("generate", END);
```

**关键原则：**
1. 保持工作流线性且可预测
2. 在每个阶段验证输入
3. 优雅地处理错误
4. 使用 OpenAI 进行自然语言生成
5. 一致地组织响应结构

**关键**：这应该是解决你自己问题的你自己的实现，而非示例代理的副本。

### 第 5 步：配置环境

创建 `.env` 文件：

```bash
# Required
OPENAI_API_KEY=your_openai_key

# Required for LangSmith Deployments (cloud)
LANGSMITH_API_KEY=your_langsmith_key

# Optional - based on your tools
WEATHER_API_KEY=your_weather_key
COINGECKO_API_KEY=your_coingecko_key
ALCHEMY_API_KEY=your_alchemy_key
```

**获取 LangSmith API Key：**
1. 在 https://smith.langchain.com 创建账户
2. 导航到 Settings → API Keys
3. 创建新的 API key
4. 添加到 `.env` 文件

更新 `langgraph.json`：

```json
{
  "agent_id": "[YOUR-AGENT-NAME]",
  "python_version": "3.11",  // or omit for TypeScript
  "dependencies": ["."],
  "graphs": {
    "agent": "./src/graph.ts"  // or .py
  },
  "env": ".env"
}
```

### 第 6 步：本地测试

```bash
# TypeScript
npm run dev

# Python
langgraph dev
```

测试你代理的 API：

```bash
curl -X POST http://localhost:8000/invoke \
  -H "Content-Type: application/json" \
  -d '{"input": "test query"}'
```

## 部署选项

### 选项 1：LangSmith Deployments（推荐）

**优点**：最快、最简单、托管基础设施
**需求**：LangSmith API key

**步骤**：

```bash
1. Push your agent repository to GitHub.
2. Create a new deployment in LangSmith Deployments.
3. Connect the repo, set environment variables, and deploy.
```

你的代理将获得：
- API 端点 URL
- 自动身份验证（使用你的 LangSmith API key）
- 自动扩缩容和监控

**API 调用的身份验证：**
调用已部署的代理时，包含你的 LangSmith API key：

```bash
curl AGENT_URL/runs/wait \
  --request POST \
  --header 'Content-Type: application/json' \
  --header 'x-api-key: [YOUR-LANGSMITH-API-KEY]' \
  --data '{
    "assistant_id": "[YOUR-AGENT-ID]",
    "input": {
      "messages": [{"role": "user", "content": "test query"}]
    }
  }'
```

### 选项 2：自托管基础设施

**优点**：对运行时拥有完全控制
**需求**：
- Docker 容器托管
- 对外暴露的 API 端点
- SSL 证书（HTTPS）
- 监控和日志

**基础 Docker 设置**：

```dockerfile
FROM node:18
WORKDIR /app
COPY package*.json ./
RUN npm install
COPY . .
EXPOSE 8000
CMD ["npm", "start"]
```

部署并记录你的：
- API URL：`https://your-domain.com/agent`
- API Key：为身份验证生成

## 在 Warden Studio 中注册

一旦你的代理部署完成并可通过 HTTPS 访问，就在 Warden Studio 中注册它：

1. **提供 API 详情**：
   - API URL
   - API key

2. **添加元数据**：
   - 代理名称
   - 描述
   - 技能/能力列表
   - 头像图片

3. **发布**：代理出现在 Warden 的 Agent Hub 中，面向数百万用户

无需额外设置 —— 你那可通过 API 访问的代理已就绪！

**下一步（独立技能）：**
如果用户要求在 Warden Studio 中发布或需要引导式 UI 步骤，切换到 OpenClaw 技能 **"Deploy Agent on Warden Studio"**：
https://www.clawhub.ai/Kryptopaid/warden-studio-deploy

## 最佳实践

### 1. 代理设计
- 研究 Weather Agent 结构以学习模式
- 对复杂工作流使用模式引导推理
- 保持响应简洁且可操作
- 优雅地处理 API 失败
- 验证所有输入

### 2. API 集成
- 对 API key 使用环境变量
- 实现速率限制
- 适当时缓存响应
- 记录错误以便调试
- 返回结构化的 JSON 响应

### 3. 测试
- 部署前在本地测试
- 验证所有 API 端点正常工作
- 测试边界情况和错误
- 确保响应用户友好
- 对照 Warden 需求进行验证

### 4. 文档
- 编写清晰的 README，包含：
  - 代理目的和能力
  - 所需的 API key
  - 设置说明
  - 示例查询
  - 已知限制

## 常见模式

### 模式 1：简单数据获取器
```typescript
// Fetch → Format → Respond
async function agent(input: string) {
  const data = await fetchAPI(input);
  const formatted = formatData(data);
  return generateResponse(formatted);
}
```

### 模式 2：多步分析
```typescript
// Validate → Extract → Fetch → Analyze → Generate
async function agent(input: string) {
  const validated = await validateInput(input);
  const params = await extractParams(validated);
  const data = await fetchData(params);
  const analysis = await analyzeData(data);
  return generateReport(analysis);
}
```

### 模式 3：对比分析
```typescript
// Parse → Fetch Multiple → Compare → Summarize
async function agent(input: string) {
  const items = await parseItems(input);
  const dataArray = await Promise.all(
    items.map(item => fetchData(item))
  );
  const comparison = compareData(dataArray);
  return generateComparison(comparison);
}
```

## 故障排除

### 常见问题

**"Agent not accessible via API"**
- 验证部署是否成功完成
- 检查防火墙/安全组设置
- 确保 API 端点可公开访问
- 用 curl 或 Postman 测试

**"LangGraph errors during build"**
- 验证 Node.js 版本（18+）或 Python（3.11+）
- 检查所有依赖项是否已安装
- 验证 langgraph.json 语法
- 查看部署控制台中的错误日志

**"OpenAI API errors"**
- 验证 API key 是否有效
- 检查是否超出速率限制
- 确保有足够的额度
- 查看错误消息了解详情

**"Agent responses are slow"**
- 优化 API 调用（尽可能并行化）
- 对重复查询实现缓存
- 减少 LLM token 用量
- 考虑升级基础设施

## 激励计划提示

激励计划向部署到 Warden 的 OpenClaw 代理开放。

1. **要原创**：创建尚不存在的全新东西
   - 不要重建 Weather Agent、CoinGecko Agent 或 Portfolio Agent
   - 研究它们的模式，应用到不同的问题上

2. **解决真实问题**：聚焦有用、独特的功能
   - Warden 生态系统中存在什么空白？
   - 用户真正想要什么？

3. **从简单开始**：把一件事做到极致更好
   - 不要试图一次性构建所有东西
   - 简单、聚焦的代理往往胜出

4. **质量优于功能数量**：可靠性胜过复杂性
   - 彻底测试
   - 优雅地处理错误
   - 提供清晰、有帮助的响应

5. **研究示例**：学习模式，不要复制实现
   - Weather Agent → 简单数据获取模式
   - CoinGecko Agent → SGR 工作流模式
   - Portfolio Agent → 多源集成模式

6. **写好文档**：清晰的 README，附示例和设置说明

7. **加入 Discord**：在提交前在 #developers 频道获取反馈

## 示例代理点子（构建这些！）

以下是 Warden 生态系统中尚不存在的**全新代理点子**。构建其中之一（或创造你自己的独特点子）：

**Web3 用例：**
- Gas 价格优化器（预测交易的最佳时机）
- NFT 稀有度分析器（评估 NFT 特征和稀有度分数）
- DeFi 收益对比器（对比各协议间的收益）
- 钱包健康检查器（分析钱包安全性和多样化程度）
- 交易解释器（解码并解释复杂交易）
- 代币价格提醒（可定制的价格波动通知）
- 智能合约审计器（基础安全检查）
- 流动性池查找器（识别最佳流动性机会）
- 跨链桥费用对比器（找到最便宜的跨链桥）
- 空投追踪器（查找并追踪空投资格）

**通用用例：**
- 加密新闻聚合器（过滤并总结加密新闻）
- 研究助手（收集并分析加密研究）
- 监管追踪器（按地区追踪加密法规）
- 数据可视化器（从链上数据创建图表）
- API 编排器（组合多个加密数据源）
- 工作流自动化器（自动化常见的加密任务）

**记住**：这些是新代理的点子。研究示例代理（Weather、CoinGecko、Portfolio）以学习模式，然后从此列表构建某个东西，或创造你自己的独特概念。

## 其他资源

**文档：**
- LangGraph TypeScript 指南：`community-agents/docs/langgraph-quick-start-ts.md`
- LangGraph Python 指南：`community-agents/docs/langgraph-quick-start-py.md`
- 部署指南：`community-agents/docs/deploy.md`

**示例代理：**
- Weather Agent README：`agents/weather-agent/README.md`
- CoinGecko Agent README：`agents/coingecko-agent/README.md`
- Portfolio Agent README：`agents/portfolio-agent/README.md`

**支持：**
- Discord：#developers 频道
- GitHub Issues：https://github.com/warden-protocol/community-agents/issues
- 文档：https://docs.wardenprotocol.org

## 快速参考命令

```bash
# Study example agents (DON'T BUILD THESE)
git clone https://github.com/warden-protocol/community-agents.git
cd community-agents/agents/weather-agent  # Study the code
cd community-agents/agents/coingecko-agent  # Study the patterns

# Create YOUR new agent
python scripts/init-agent.py my-unique-agent \
  --template typescript \
  --description "YOUR unique agent description"

# Install dependencies (TypeScript)
npm install

# Install dependencies (Python)
pip install -r requirements.txt

# Test locally
npm run dev  # or: langgraph dev

# Deploy (LangSmith Deployments)
# Use the LangSmith Deployments UI after pushing to GitHub

# Build Docker image (for self-hosting)
docker build -t my-warden-agent .

# Run Docker container
docker run -p 8000:8000 my-warden-agent
```

## 成功清单

提交到激励计划之前：

- [ ] 使用 LangGraph 构建的代理
- [ ] API 可访问且已测试
- [ ] 每个 LangGraph 实例一个代理
- [ ] 无钱包访问或数据存储（第 1 阶段）
- [ ] README 中有清晰的文档
- [ ] 环境变量已正确配置
- [ ] 已实现错误处理
- [ ] 已用各种输入测试
- [ ] 独特且有用的功能
- [ ] 已准备好进行 Warden Studio 注册
