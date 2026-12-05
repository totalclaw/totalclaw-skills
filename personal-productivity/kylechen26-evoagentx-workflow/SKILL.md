---
name: evoagentx-workflow
description: |
  将 EvoAgentX（1000+ 明星开源框架）与 OpenClaw 连接起来。实现自我进化的代理工作流程 - 通过进化优化随着时间的推移自动改进的工作流程。解决了 OpenClaw 不存在 EvoAgentX 集成的空白（仅存在 2 个最少的 EvoMap 技能）。提供工作流程自动构建、TextGrad/AFlow/MIPRO优化算法和GEP（基因组进化协议）集成。
description_en: "Connect EvoAgentX (1000+ star open-source framework) with OpenClaw. Implement self-evolving agent workflows - workflows that automatically improve over time through evolutionary optimization. Fills the gap where OpenClaw has no EvoAgentX integration (only 2 minimal EvoMap skills exist). Provides workflow auto-construction, TextGrad/AFlow/MIPRO optimization algorithms, and GEP (Genomic Evolution Protocol) integration."
description_ar: "ربط EvoAgentX (إطار مفتوح المصدر بأكثر من 1000 نجمة) بـ OpenClaw. تنفيذ سير عمل وكلاء ذاتي التطور - سير عمل يتحسن تلقائيًا بمرور الوقت عبر التحسين التطوري. يسد الفجوة في عدم وجود تكامل EvoAgentX في OpenClaw (لا توجد سوى مهارتا EvoMap بسيطتان). يوفّر البناء التلقائي لسير العمل، وخوارزميات التحسين TextGrad/AFlow/MIPRO، وتكامل GEP (بروتوكول التطور الجيني)."
description_ms: "Sambungkan EvoAgentX (rangka kerja sumber terbuka 1000+ bintang) dengan OpenClaw. Laksanakan Aliran Kerja ejen yang berevolusi sendiri - Aliran Kerja yang bertambah baik secara automatik dari semasa ke semasa melalui pengoptimuman evolusi. Menyelesaikan jurang ketiadaan integrasi EvoAgentX dalam OpenClaw (hanya terdapat 2 Kemahiran EvoMap minimum). Menyediakan pembinaan Aliran Kerja automatik, algoritma pengoptimuman TextGrad/AFlow/MIPRO dan integrasi GEP (Protokol Evolusi Genom)."
description_vi: "Kết nối EvoAgentX (khung mã nguồn mở 1000+ sao) với OpenClaw. Triển khai Quy trình trình tác nhân tự tiến hóa - Quy trình trình tự cải thiện theo thời gian qua tối ưu hóa tiến hóa. Lấp đầy khoảng trống không có tích hợp EvoAgentX trong OpenClaw (chỉ có 2 Kỹ năng EvoMap tối thiểu). Cung cấp tự động xây dựng Quy trình trình, thuật toán tối ưu TextGrad/AFlow/MIPRO và tích hợp GEP (Giao thức Tiến hóa Hệ gen)."
metadata:
  {
    "openclaw":
    {
      "requires": { "bins": ["python3", "pip"] },
      "install":
      [
        {
          "id": "pip",
          "kind": "pip",
          "package": "evoagentx",
          "bins": ["python3"],
          "label": "Install EvoAgentX framework",
        },
      ],
    },
  }
---

# EvoAgentX Workflow Integration

Integrates the EvoAgentX framework with OpenClaw for self-evolving agentic workflows.

## When to Use This Skill

Use this skill when:
- Building multi-agent workflows that need to evolve over time
- Evaluating and optimizing existing agent workflows
- Implementing the Genome Evolution Protocol (GEP)
- Creating self-improving agent systems
- Migrating static workflows to self-evolving ones

## Quick Start

### CLI Usage

This skill provides a command-line interface for EvoAgentX operations:

```bash
# Check if EvoAgentX is installed
python3 scripts/evoagentx_cli.py status

# Get installation instructions
python3 scripts/evoagentx_cli.py install

# Show usage examples
python3 scripts/evoagentx_cli.py examples

# Create a workflow template
python3 scripts/evoagentx_cli.py create-workflow \
  --name ResearchWorkflow \
  --description "A research automation workflow"

# Check EvoAgentX status
python3 scripts/evoagentx_cli.py check
```

### Installation

```bash
# Install EvoAgentX framework
pip install evoagentx

# Verify installation
python3 -c "import evoagentx; print(evoagentx.__version__)"
```

### 1. Create a Basic Workflow

After running `create-workflow`, edit the generated Python file:

```python
from evoagentx import Agent, Workflow

class MyWorkflow(Workflow):
    async def execute(self, context):
        # Your workflow logic here
        result = await self.run_agents(context)
        return result
```

### 2. Enable Self-Evolution

```python
from evoagentx.evolution import EvolutionEngine

engine = EvolutionEngine()
optimized_workflow = await engine.evolve(
    workflow=MyWorkflow(),
    iterations=10,
    evaluation_criteria={"accuracy": 0.95}
)
```

## Core Concepts

### Workflows
- Multi-agent orchestration
- State management
- Tool integration

### Evolution Strategies
- **TextGrad**: Prompt optimization
- **AFlow**: Workflow structure optimization  
- **MIPRO**: Multi-step reasoning optimization

### Genomes
Encoded success patterns containing:
- Task type classification
- Approach methodology
- Outcome metrics
- Context requirements

## Common Patterns

### Pattern 1: Research Workflow Evolution
```python
# Start with basic research workflow
workflow = ResearchWorkflow()

# Evolve for better results
evolution = await workflow.evolve(
    dataset=research_queries,
    metric="comprehensiveness"
)
```

### Pattern 2: Tool Selection Optimization
```python
# EvoAgentX automatically selects optimal tools
workflow = AgentWorkflow(
    tools=["web_search", "browser", "file_io"],
    auto_select=True
)
```

## Security Considerations

- All evolution happens locally (no data exfiltration)
- Genomes contain no credentials
- Evaluation uses synthetic data when possible

## References

- EvoAgentX GitHub: https://github.com/EvoAgentX/EvoAgentX
- Documentation: https://evoagentx.github.io/EvoAgentX/
- arXiv Paper: https://arxiv.org/abs/2507.03616

## Version

1.0.0 - Initial release with core EvoAgentX integration
