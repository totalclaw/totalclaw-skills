# Tech Debt Tracker

A comprehensive technical debt management system that helps engineering teams identify, prioritize, and track technical debt across codebases. This skill provides three interconnected tools for a complete debt management workflow.

## Overview

Technical debt is like financial debt - it compounds over time and reduces team velocity if not managed systematically. This skill provides:

- **Automated Debt Detection**: Scan codebases to identify various types of technical debt
- **Intelligent Prioritization**: Use proven frameworks to prioritize debt based on business impact
- **Trend Analysis**: Track debt evolution over time with executive-friendly dashboards

## Tools

### 1. Debt Scanner (`debt_scanner.py`)

Scans codebases to automatically detect technical debt signals using AST parsing for Python and regex patterns for other languages.

**Features:**
- Detects 15+ types of technical debt (large functions, complexity, duplicates, security issues, etc.)
- Multi-language support (Python, JavaScript, Java, C#, Go, etc.)
- Configurable thresholds and rules
- Dual output: JSON for tools, human-readable for reports

**Usage:**
```bash
# Basic scan
python scripts/debt_scanner.py /path/to/codebase

# With custom config and output
python scripts/debt_scanner.py /path/to/codebase --config config.json --output report.json

# Different output formats
python scripts/debt_scanner.py /path/to/codebase --format both
```

### 2. Debt Prioritizer (`debt_prioritizer.py`)

Takes debt inventory and creates prioritized backlog using proven prioritization frameworks.

**Features:**
- Multiple prioritization frameworks (Cost of Delay, WSJF, RICE)
- Business impact analysis with ROI calculations  
- Sprint allocation recommendations
- Effort estimation with risk adjustment
- Executive and engineering reports

**Usage:**
```bash
# Basic prioritization
python scripts/debt_prioritizer.py debt_inventory.json

# Custom framework and team size
python scripts/debt_prioritizer.py inventory.json --framework wsjf --team-size 8

# Sprint capacity planning
python scripts/debt_prioritizer.py inventory.json --sprint-capacity 80 --output backlog.json
```

### 3. Debt Dashboard (`debt_dashboard.py`)

Analyzes historical debt data to provide trend analysis, health scoring, and executive reporting.

**Features:**
- Health score trending over time
- Debt velocity analysis (accumulation vs resolution)
- Executive summary with business impact
- Forecasting based on current trends
- Strategic recommendations

**Usage:**
```bash
# Single directory of scans
python scripts/debt_dashboard.py --input-dir ./debt_scans/

# Multiple specific files
python scripts/debt_dashboard.py scan1.json scan2.json scan3.json

# Custom analysis period
python scripts/debt_dashboard.py data.json --period quarterly --team-size 6
```

## Quick Start

### 1. Scan Your Codebase

```bash
# Scan your project
python scripts/debt_scanner.py ~/my-project --output initial_scan.json

# Review the results
python scripts/debt_scanner.py ~/my-project --format text
```

### 2. Prioritize Your Debt

```bash
# Create prioritized backlog
python scripts/debt_prioritizer.py initial_scan.json --output backlog.json

# View sprint recommendations
python scripts/debt_prioritizer.py initial_scan.json --format text
```

### 3. Track Over Time

```bash
# After multiple scans, analyze trends
python scripts/debt_dashboard.py scan1.json scan2.json scan3.json --output dashboard.json

# Generate executive report
python scripts/debt_dashboard.py --input-dir ./scans/ --format text
```

## Configuration

### Scanner Configuration

Create `config.json` to customize detection rules:

```json
{
  "max_function_length": 50,
  "max_complexity": 10,
  "max_nesting_depth": 4,
  "ignore_patterns": ["*.test.js", "build/", "node_modules/"],
  "file_extensions": {
    "python": [".py"],
    "javascript": [".js", ".jsx", ".ts", ".tsx"]
  }
}
```

### Team Configuration

Adjust tools for your team size and sprint capacity:

```bash
# 8-person team with 2-week sprints
python scripts/debt_prioritizer.py inventory.json --team-size 8 --sprint-capacity 160
```

## Sample Data

The `assets/` directory contains sample data for testing:

- `sample_codebase/`: Example codebase with various debt types
- `sample_debt_inventory.json`: Example debt inventory
- `historical_debt_*.json`: Sample historical data for trending

Try the tools on sample data:

```bash
# Test scanner
python scripts/debt_scanner.py assets/sample_codebase

# Test prioritizer  
python scripts/debt_prioritizer.py assets/sample_debt_inventory.json

# Test dashboard
python scripts/debt_dashboard.py assets/historical_debt_*.json
```

## Understanding the Output

### Health Score (0-100)

- **85-100**: Excellent - Minimal debt, sustainable practices
- **70-84**: Good - Manageable debt level, some attention needed
- **55-69**: Fair - Debt accumulating, requires focused effort
- **40-54**: Poor - High debt level, impacts productivity
- **0-39**: Critical - Immediate action required

### Priority Levels

- **Critical**: Security issues, blocking problems (fix immediately)
- **High**: Significant impact on quality or velocity (next sprint)
- **Medium**: Moderate impact, plan for upcoming work (next quarter)
- **Low**: Minor issues, fix opportunistically (when convenient)

### Debt Categories

- **Code Quality**: Large functions, complexity, duplicates
- **Architecture**: Design issues, coupling problems
- **Security**: Vulnerabilities, hardcoded secrets
- **Testing**: Missing tests, poor coverage
- **Documentation**: Missing or outdated docs
- **Dependencies**: Outdated packages, license issues

## Integration with Development Workflow

### CI/CD Integration

Add debt scanning to your CI pipeline:

```bash
# In your CI script
python scripts/debt_scanner.py . --output ci_scan.json
# Compare with baseline, fail build if critical issues found
```

### Sprint Planning

1. **Weekly**: Run scanner to detect new debt
2. **Sprint Planning**: Use prioritizer for debt story sizing
3. **Monthly**: Generate dashboard for trend analysis
4. **Quarterly**: Executive review with strategic recommendations

### Code Review Integration

Use scanner output to focus code reviews:

```bash
# Scan PR branch
python scripts/debt_scanner.py . --output pr_scan.json

# Compare with main branch baseline
# Focus review on areas with new debt
```

## Best Practices

### Debt Management Strategy

1. **Prevention**: Use scanner in CI to catch debt early
2. **Prioritization**: Always use business impact for priority
3. **Allocation**: Reserve 15-20% sprint capacity for debt work
4. **Measurement**: Track health score and velocity impact
5. **Communication**: Use dashboard reports for stakeholders

### Common Pitfalls to Avoid

- **Analysis Paralysis**: Don't spend too long on perfect prioritization
- **Technical Focus Only**: Always consider business impact
- **Inconsistent Application**: Ensure all teams use same approach
- **Ignoring Trends**: Pay attention to debt accumulation rate
- **All-or-Nothing**: Incremental debt reduction is better than none

### Success Metrics

- **Health Score Improvement**: Target 5+ point quarterly improvement
- **Velocity Impact**: Keep debt velocity impact below 20%
- **Team Satisfaction**: Survey developers on code quality satisfaction
- **Incident Reduction**: Track correlation between debt and production issues

## Advanced Usage

### Custom Debt Types

Extend the scanner for organization-specific debt patterns:

1. Add patterns to `config.json`
2. Modify detection logic in scanner
3. Update categorization in prioritizer

### Integration with External Tools

- **Jira/GitHub**: Import debt items as tickets
- **SonarQube**: Combine with static analysis metrics
- **APM Tools**: Correlate debt with performance metrics
- **Chat Systems**: Send debt alerts to team channels

### Automated Reporting

Set up automated debt reporting:

```bash
#!/bin/bash
# Daily debt monitoring script
python scripts/debt_scanner.py . --output daily_scan.json
python scripts/debt_dashboard.py daily_scan.json --output daily_report.json
# Send report to stakeholders
```

## Troubleshooting

### Common Issues

**Scanner not finding files**: Check `ignore_patterns` in config
**Prioritizer giving unexpected results**: Verify business impact scoring
**Dashboard shows flat trends**: Need more historical data points

### Performance Tips

- Use `.gitignore` patterns to exclude irrelevant files
- Limit scan depth for large monorepos
- Run dashboard analysis on subset for faster iteration

### Getting Help

1. Check the `references/` directory for detailed documentation
2. Review sample data and expected outputs
3. Examine the tool source code for customization ideas

## Contributing

This skill is designed to be customized for your organization's needs:

1. **Add Detection Rules**: Extend scanner patterns for your tech stack
2. **Custom Prioritization**: Modify scoring algorithms for your business context
3. **New Report Formats**: Add output formats for your stakeholders
4. **Integration Hooks**: Add connectors to your existing tools

The codebase is designed with extensibility in mind - each tool is modular and can be enhanced independently.

---

**Remember**: Technical debt management is a journey, not a destination. These tools help you make informed decisions about balancing new feature development with technical excellence. Start small, measure impact, and iterate based on what works for your team.

---

## 中文说明

# Tech Debt Tracker

一套全面的技术债务管理系统，帮助工程团队在整个代码库中识别、排定优先级并跟踪技术债务。该技能提供三个相互关联的工具，构成完整的债务管理工作流。

## 概述

技术债务就像金融债务——如果不加以系统化管理，它会随时间累积，降低团队效率。该技能提供：

- **自动债务检测**：扫描代码库以识别各类技术债务
- **智能优先级排定**：使用经过验证的框架，根据业务影响对债务排定优先级
- **趋势分析**：通过面向管理层的友好仪表盘跟踪债务随时间的演变

## 工具

### 1. 债务扫描器 (`debt_scanner.py`)

扫描代码库，使用 AST 解析（针对 Python）和正则模式（针对其他语言）自动检测技术债务信号。

**功能：**
- 检测 15 种以上的技术债务类型（超长函数、复杂度、重复代码、安全问题等）
- 多语言支持（Python、JavaScript、Java、C#、Go 等）
- 可配置的阈值和规则
- 双重输出：供工具使用的 JSON，以及供报告使用的可读格式

**用法：**
```bash
# Basic scan
python scripts/debt_scanner.py /path/to/codebase

# With custom config and output
python scripts/debt_scanner.py /path/to/codebase --config config.json --output report.json

# Different output formats
python scripts/debt_scanner.py /path/to/codebase --format both
```

### 2. 债务优先级排定器 (`debt_prioritizer.py`)

接收债务清单，并使用经过验证的优先级框架创建排序后的待办列表。

**功能：**
- 多种优先级框架（Cost of Delay、WSJF、RICE）
- 含 ROI 计算的业务影响分析
- 冲刺分配建议
- 含风险调整的工作量估算
- 面向管理层和工程团队的报告

**用法：**
```bash
# Basic prioritization
python scripts/debt_prioritizer.py debt_inventory.json

# Custom framework and team size
python scripts/debt_prioritizer.py inventory.json --framework wsjf --team-size 8

# Sprint capacity planning
python scripts/debt_prioritizer.py inventory.json --sprint-capacity 80 --output backlog.json
```

### 3. 债务仪表盘 (`debt_dashboard.py`)

分析历史债务数据，提供趋势分析、健康评分和面向管理层的报告。

**功能：**
- 健康评分随时间的趋势
- 债务速度分析（累积与解决）
- 含业务影响的执行摘要
- 基于当前趋势的预测
- 战略性建议

**用法：**
```bash
# Single directory of scans
python scripts/debt_dashboard.py --input-dir ./debt_scans/

# Multiple specific files
python scripts/debt_dashboard.py scan1.json scan2.json scan3.json

# Custom analysis period
python scripts/debt_dashboard.py data.json --period quarterly --team-size 6
```

## 快速开始

### 1. 扫描你的代码库

```bash
# Scan your project
python scripts/debt_scanner.py ~/my-project --output initial_scan.json

# Review the results
python scripts/debt_scanner.py ~/my-project --format text
```

### 2. 为债务排定优先级

```bash
# Create prioritized backlog
python scripts/debt_prioritizer.py initial_scan.json --output backlog.json

# View sprint recommendations
python scripts/debt_prioritizer.py initial_scan.json --format text
```

### 3. 持续跟踪

```bash
# After multiple scans, analyze trends
python scripts/debt_dashboard.py scan1.json scan2.json scan3.json --output dashboard.json

# Generate executive report
python scripts/debt_dashboard.py --input-dir ./scans/ --format text
```

## 配置

### 扫描器配置

创建 `config.json` 以自定义检测规则：

```json
{
  "max_function_length": 50,
  "max_complexity": 10,
  "max_nesting_depth": 4,
  "ignore_patterns": ["*.test.js", "build/", "node_modules/"],
  "file_extensions": {
    "python": [".py"],
    "javascript": [".js", ".jsx", ".ts", ".tsx"]
  }
}
```

### 团队配置

根据团队规模和冲刺容量调整工具：

```bash
# 8-person team with 2-week sprints
python scripts/debt_prioritizer.py inventory.json --team-size 8 --sprint-capacity 160
```

## 示例数据

`assets/` 目录包含用于测试的示例数据：

- `sample_codebase/`：包含各类债务类型的示例代码库
- `sample_debt_inventory.json`：示例债务清单
- `historical_debt_*.json`：用于趋势分析的示例历史数据

在示例数据上试用工具：

```bash
# Test scanner
python scripts/debt_scanner.py assets/sample_codebase

# Test prioritizer  
python scripts/debt_prioritizer.py assets/sample_debt_inventory.json

# Test dashboard
python scripts/debt_dashboard.py assets/historical_debt_*.json
```

## 理解输出

### 健康评分 (0-100)

- **85-100**：优秀——债务极少，实践可持续
- **70-84**：良好——债务水平可控，需要一些关注
- **55-69**：一般——债务在累积，需要集中投入精力
- **40-54**：较差——债务水平高，影响生产力
- **0-39**：严重——需要立即采取行动

### 优先级等级

- **Critical**：安全问题、阻塞性问题（立即修复）
- **High**：对质量或效率有重大影响（下个冲刺）
- **Medium**：中等影响，计划在后续工作中处理（下个季度）
- **Low**：次要问题，伺机修复（方便时处理）

### 债务类别

- **Code Quality**：超长函数、复杂度、重复代码
- **Architecture**：设计问题、耦合问题
- **Security**：漏洞、硬编码密钥
- **Testing**：缺失测试、覆盖率不足
- **Documentation**：文档缺失或过时
- **Dependencies**：过时的依赖包、许可证问题

## 与开发工作流集成

### CI/CD 集成

将债务扫描加入你的 CI 流水线：

```bash
# In your CI script
python scripts/debt_scanner.py . --output ci_scan.json
# Compare with baseline, fail build if critical issues found
```

### 冲刺规划

1. **每周**：运行扫描器以检测新增债务
2. **冲刺规划**：使用优先级排定器进行债务故事估算
3. **每月**：生成仪表盘以进行趋势分析
4. **每季度**：进行含战略性建议的管理层评审

### 代码评审集成

使用扫描器输出来聚焦代码评审：

```bash
# Scan PR branch
python scripts/debt_scanner.py . --output pr_scan.json

# Compare with main branch baseline
# Focus review on areas with new debt
```

## 最佳实践

### 债务管理策略

1. **预防**：在 CI 中使用扫描器尽早发现债务
2. **优先级排定**：始终以业务影响来确定优先级
3. **分配**：为债务工作保留 15-20% 的冲刺容量
4. **度量**：跟踪健康评分及对效率的影响
5. **沟通**：使用仪表盘报告向利益相关方汇报

### 应避免的常见陷阱

- **分析瘫痪**：不要在完美的优先级排定上耗费过多时间
- **只关注技术**：始终考虑业务影响
- **应用不一致**：确保所有团队采用相同的方法
- **忽视趋势**：关注债务累积速率
- **全有或全无**：渐进式减少债务胜过毫无作为

### 成功指标

- **健康评分提升**：目标为每季度提升 5 分以上
- **效率影响**：将债务对效率的影响保持在 20% 以下
- **团队满意度**：就代码质量满意度对开发者进行调查
- **事故减少**：跟踪债务与生产事故之间的相关性

## 进阶用法

### 自定义债务类型

扩展扫描器以适应组织特定的债务模式：

1. 在 `config.json` 中添加模式
2. 修改扫描器中的检测逻辑
3. 更新优先级排定器中的分类

### 与外部工具集成

- **Jira/GitHub**：将债务项导入为工单
- **SonarQube**：与静态分析指标结合
- **APM Tools**：将债务与性能指标关联
- **Chat Systems**：向团队频道发送债务告警

### 自动化报告

设置自动化债务报告：

```bash
#!/bin/bash
# Daily debt monitoring script
python scripts/debt_scanner.py . --output daily_scan.json
python scripts/debt_dashboard.py daily_scan.json --output daily_report.json
# Send report to stakeholders
```

## 故障排查

### 常见问题

**扫描器找不到文件**：检查配置中的 `ignore_patterns`
**优先级排定器给出意外结果**：核实业务影响评分
**仪表盘显示趋势平缓**：需要更多历史数据点

### 性能提示

- 使用 `.gitignore` 模式排除无关文件
- 对大型单体仓库限制扫描深度
- 在子集上运行仪表盘分析以加快迭代

### 获取帮助

1. 查看 `references/` 目录中的详细文档
2. 查阅示例数据及预期输出
3. 研究工具源代码以获取自定义思路

## 贡献

该技能旨在按照你所在组织的需求进行自定义：

1. **添加检测规则**：为你的技术栈扩展扫描器模式
2. **自定义优先级排定**：根据你的业务背景修改评分算法
3. **新的报告格式**：为你的利益相关方添加输出格式
4. **集成钩子**：添加连接到现有工具的连接器

代码库的设计充分考虑了可扩展性——每个工具都是模块化的，可以独立增强。

---

**请记住**：技术债务管理是一段旅程，而非终点。这些工具帮助你在新功能开发与技术卓越之间做出明智的权衡决策。从小处着手，度量影响，并根据对你的团队有效的做法进行迭代。
