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

🦸 **一体化多智能体编排**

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

1. **拆解（Decompose）** — 将任务分解为子任务
2. **编排（Compose）** — 为每个子任务分配专门的智能体
3. **执行（Execute）** — 并行或顺序运行
4. **整合（Consolidate）** — 收集并合并结果
5. **汇报（Report）** — 交付最终成果

## 智能体类型

| 类型 | 职责 |
|------|------|
| 🔬 Researcher | 调查、数据收集 |
| 🔍 Analyst | 分析、模式发现 |
| 🖊️ Writer | 文档撰写、内容创作 |
| 💻 Coder | 代码实现 |
| ✅ Reviewer | 质量审查 |
| 🔧 Integrator | 结果整合 |

## 智能体模式

| 模式 | 说明 |
|------|-------------|
| 🔷 Existing | 使用已注册的智能体（watson、picasso 等） |
| 🔶 Spawned | 按需创建一次性子智能体 |
| 🟣 Multi-Profile | 引入其他 OpenClaw 机器人实例 |
| 🔷🔶🟣 Hybrid | 组合所有模式（推荐） |

## 涌现式协作模式

- 🗳️ **竞争稿（Competitive Draft）** — 多个智能体独立工作，最佳方案胜出
- 🎭 **角色轮换（Role Rotation）** — 智能体每轮互换角色
- ⚔️ **对抗式协作（Adversarial Collaboration）** — 创作者与批评者反复迭代
- 🧬 **进化式选择（Evolutionary Selection）** — 方案杂交并进化
- 🐝 **群体智能（Swarm Intelligence）** — 众多微型智能体处理小块任务
- 🔗 **链式接力（Chain Relay）** — 输出 → 输入的链式传递
- 💭 **共识协议（Consensus Protocol）** — 需要一致同意
- 🎪 **跨领域即兴（Cross-Domain Jam）** — 结合不同专业领域
- 🪞 **元观察者（Meta Observer）** — 智能体观察并指导团队
- ⏰ **时间维度拆分（Temporal Split）** — 短期/中期/长期并行方案
- 🎰 **任务竞拍（Task Auction）** — 基于信心的竞标
- 🧠 **共享记忆（Shared Memory）** — 实时发现共享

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
| `scripts/assemble.py` | 任务拆解与计划生成 |
| `scripts/execute.py` | 生成执行命令 |
| `scripts/monitor.py` | 进度监控（支持 --watch） |
| `scripts/consolidate.py` | 结果整合 |

## 许可证

MIT
