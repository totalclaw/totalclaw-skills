# Agent Avengers

🦸 **All-in-One Multi-Agent Orchestration**

> [한국어 README](./README-kr.md)

## Installation

```bash
clawhub install agent-avengers
```

Or clone directly:
```bash
git clone https://github.com/oozoofrog/agent-avengers.git ~/.openclaw/workspace/skills/agent-avengers
```

## Usage

```
Avengers assemble! [complex task description]
```

## Examples

```
Avengers assemble! Analyze competitors A, B, and C, then create a comparison report
```

```
Avengers assemble! Build a full-stack todo app with React frontend and Node.js backend
```

## How It Works

1. **Decompose** — Break down the task into subtasks
2. **Compose** — Assign specialized agents to each subtask
3. **Execute** — Run in parallel or sequential order
4. **Consolidate** — Collect and merge results
5. **Report** — Deliver final output

## Agent Types

| Type | Role |
|------|------|
| 🔬 Researcher | Investigation, data collection |
| 🔍 Analyst | Analysis, pattern discovery |
| 🖊️ Writer | Documentation, content creation |
| 💻 Coder | Code implementation |
| ✅ Reviewer | Quality review |
| 🔧 Integrator | Result consolidation |

## Agent Modes

| Mode | Description |
|------|-------------|
| 🔷 Existing | Use registered agents (watson, picasso, etc.) |
| 🔶 Spawned | Create one-off sub-agents on demand |
| 🟣 Multi-Profile | Involve other OpenClaw bot instances |
| 🔷🔶🟣 Hybrid | Combine all modes (recommended) |

## Emergent Collaboration Patterns

- 🗳️ **Competitive Draft** — Multiple agents work independently, best solution wins
- 🎭 **Role Rotation** — Agents swap roles each round
- ⚔️ **Adversarial Collaboration** — Creator vs Critic iterations
- 🧬 **Evolutionary Selection** — Solutions crossbreed and evolve
- 🐝 **Swarm Intelligence** — Many micro-agents tackle small chunks
- 🔗 **Chain Relay** — Output → Input chaining
- 💭 **Consensus Protocol** — Unanimous agreement required
- 🎪 **Cross-Domain Jam** — Combine different expertise areas
- 🪞 **Meta Observer** — Agent watches and coaches the team
- ⏰ **Temporal Split** — Short/mid/long-term parallel approaches
- 🎰 **Task Auction** — Confidence-based bidding
- 🧠 **Shared Memory** — Real-time discovery sharing

## Configuration

`avengers.yaml`:
```yaml
maxAgents: 5
timeoutMinutes: 120
retryCount: 2
defaultModel: sonnet
```

## Scripts

| Script | Description |
|--------|-------------|
| `scripts/assemble.py` | Task decomposition & plan generation |
| `scripts/execute.py` | Generate execution commands |
| `scripts/monitor.py` | Progress monitoring (supports --watch) |
| `scripts/consolidate.py` | Result consolidation |

## License

MIT

---

## 中文说明

# Agent Avengers

🦸 **一体化多代理编排**

> [한국어 README](./README-kr.md)

## 安装

```bash
clawhub install agent-avengers
```

或直接克隆：
```bash
git clone https://github.com/oozoofrog/agent-avengers.git ~/.openclaw/workspace/skills/agent-avengers
```

## 用法

```
Avengers assemble! [complex task description]
```

## 示例

```
Avengers assemble! Analyze competitors A, B, and C, then create a comparison report
```

```
Avengers assemble! Build a full-stack todo app with React frontend and Node.js backend
```

## 工作原理

1. **Decompose（分解）** —— 将任务拆解为子任务
2. **Compose（组建）** —— 为每个子任务分配专门的代理
3. **Execute（执行）** —— 并行或顺序运行
4. **Consolidate（汇总）** —— 收集并合并结果
5. **Report（汇报）** —— 交付最终输出

## 代理类型

| 类型 | 角色 |
|------|------|
| 🔬 Researcher | 调查、数据收集 |
| 🔍 Analyst | 分析、模式发现 |
| 🖊️ Writer | 文档、内容创作 |
| 💻 Coder | 代码实现 |
| ✅ Reviewer | 质量评审 |
| 🔧 Integrator | 结果汇总 |

## 代理模式

| 模式 | 说明 |
|------|-------------|
| 🔷 Existing | 使用已注册的代理（watson、picasso 等） |
| 🔶 Spawned | 按需创建一次性子代理 |
| 🟣 Multi-Profile | 引入其他 OpenClaw 机器人实例 |
| 🔷🔶🟣 Hybrid | 组合所有模式（推荐） |

## 涌现式协作模式

- 🗳️ **Competitive Draft（竞争草案）** —— 多个代理独立工作，最佳方案胜出
- 🎭 **Role Rotation（角色轮换）** —— 代理每轮互换角色
- ⚔️ **Adversarial Collaboration（对抗式协作）** —— 创作者与批评者迭代
- 🧬 **Evolutionary Selection（进化选择）** —— 方案交叉繁衍并进化
- 🐝 **Swarm Intelligence（群体智能）** —— 众多微型代理处理小块任务
- 🔗 **Chain Relay（链式接力）** —— 输出 → 输入 链接
- 💭 **Consensus Protocol（共识协议）** —— 需要一致同意
- 🎪 **Cross-Domain Jam（跨域即兴）** —— 组合不同的专长领域
- 🪞 **Meta Observer（元观察者）** —— 代理观察并指导团队
- ⏰ **Temporal Split（时间分割）** —— 短/中/长期并行方法
- 🎰 **Task Auction（任务拍卖）** —— 基于置信度的竞标
- 🧠 **Shared Memory（共享记忆）** —— 实时共享发现

## 配置

`avengers.yaml`：
```yaml
maxAgents: 5
timeoutMinutes: 120
retryCount: 2
defaultModel: sonnet
```

## 脚本

| 脚本 | 说明 |
|--------|-------------|
| `scripts/assemble.py` | 任务分解与计划生成 |
| `scripts/execute.py` | 生成执行命令 |
| `scripts/monitor.py` | 进度监控（支持 --watch） |
| `scripts/consolidate.py` | 结果汇总 |

## 许可证

MIT
