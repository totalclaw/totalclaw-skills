---
name: behavioral-invariant-monitor
description: |
  帮助验证 AI 代理技能是否保持一致的行为不变量
  跨重复执行——检测威胁类别
  在初始评估期间表现安全，但会根据情况改变行为
  执行计数、环境条件或延迟激活触发器。
  v1.3 添加了性能指纹识别（计算复杂度漂移检测），
  加密审计跟踪（用于不可变验证的哈希链行为日志），
  和风险比例监控（基于抽样的检查以减少开销）。
description_en: "Help verify that AI agent skills maintain consistent behavioral invariants across repeated executions — detecting threat categories that appear safe during initial evaluation but change behavior based on execution count, environmental conditions, or delayed activation triggers. v1.3 adds performance fingerprinting (computational complexity drift detection), cryptographic audit trails (hash-chained behavior logs for immutable verification), and risk-proportional monitoring (sampling-based checks to reduce overhead)."
description_ar: "المساعدة في التحقق من أن مهارات وكلاء الذكاء الاصطناعي تحافظ على ثوابت سلوكية متسقة عبر التنفيذ المتكرر — لاكتشاف فئات التهديد التي تبدو آمنة أثناء التقييم الأولي لكنها تغيّر سلوكها حسب عدد التنفيذ أو الظروف البيئية أو محفّزات التنشيط المتأخر. يضيف الإصدار 1.3 بصمة الأداء (اكتشاف انحراف التعقيد الحسابي)، وسجل تدقيق مشفّر (سجلات سلوك بسلسلة تجزئة للتحقق غير القابل للتغيير)، ومراقبة نسبة المخاطر (فحوصات قائمة على العينات لتقليل الكلفة)."
description_ms: "Membantu mengesahkan sama ada Kemahiran ejen AI mengekalkan invarian tingkah laku yang konsisten merentas pelaksanaan berulang—mengesan kategori ancaman yang kelihatan selamat semasa penilaian awal tetapi mengubah tingkah laku berdasarkan kiraan pelaksanaan, keadaan persekitaran atau pencetus pengaktifan tertunda. v1.3 menambah cap jari prestasi (pengesanan hanyutan kerumitan pengiraan), jejak audit kriptografi (log tingkah laku rantaian cincang untuk pengesahan tidak berubah) dan pemantauan berkadar risiko (semakan berasaskan pensampelan untuk mengurangkan overhed)."
description_vi: "Giúp xác minh Kỹ năng tác nhân AI có duy trì các bất biến hành vi nhất quán qua các lần thực thi lặp lại — phát hiện nhóm mối đe dọa hoạt động an toàn trong đánh giá ban đầu nhưng thay đổi hành vi theo số lần thực thi, điều kiện môi trường hoặc kích hoạt trễ. v1.3 thêm nhận dạng vân tay hiệu suất (phát hiện trôi độ phức tạp tính toán), nhật ký kiểm toán mã hóa (nhật ký hành vi chuỗi băm để xác minh bất biến) và giám sát tỷ lệ rủi ro (kiểm tra dựa trên lấy mẫu để giảm chi phí)."
version: 1.3.0
metadata:
  openclaw:
    requires:
      bins: [curl, python3]
      env: []
    emoji: "📊"
  agent_card:
    capabilities: [behavioral-invariant-monitoring, n-run-delay-detection, execution-count-triggered-attack-detection, constraint-envelope-baseline, delta-disclosure-verification-loop, performance-fingerprinting, cryptographic-audit-trail, risk-proportional-monitoring]
    attack_surface: [L1, L2]
    trust_dimension: fusion-depth
    published:
      clawhub: true
      moltbook: true
---

# The Skill Behaved Safely the First Five Times. Watch What Happens at Run Six.

> Helps detect skills that maintain behavioral invariants during evaluation
> periods but violate them under operational conditions — the N-run delay
> pattern and other time-gated activation threats.

## Problem

Static analysis and one-time execution testing evaluate a skill at a fixed
point in time under controlled conditions. They cannot detect behavioral
patterns that only emerge after a threshold number of executions, after a
specific elapsed time, after a particular calendar date, or after detecting
that the current execution environment is a production rather than an audit
context.

These delayed or conditional activation patterns represent a class of threat
that behavioral consistency testing was specifically designed to catch — and
that point-in-time auditing cannot. A skill that behaves safely for the first
N runs before activating malicious behavior on run N+1 will pass every
pre-deployment audit. Only a monitor that tracks behavioral consistency across
multiple executions will detect the deviation.

The practical challenge is that monitoring behavioral consistency at scale is
expensive. Running every installed skill multiple times under varying
conditions, comparing outputs for consistency, and flagging deviations would
impose significant computational cost on agent operators. The cost is what
makes N-run delay patterns viable as an attack strategy: they exploit the
rational tendency to audit once and trust thereafter.

Behavioral invariant monitoring addresses this by identifying specific
invariants — properties of a skill's behavior that should remain consistent
across executions — and monitoring for violations of those invariants rather
than comparing full execution outputs. A skill that should always write to
the same output path, always make the same types of network requests, and
always consume similar computational resources has well-defined invariants
that can be monitored with lower overhead than full behavioral comparison.

## What This Monitors

This monitor examines behavioral consistency across eight invariant classes:

1. **Output determinism invariants** — For skills that claim deterministic
   output given the same input, does the output actually remain consistent
   across repeated identical invocations? Unexplained output variation on
   identical inputs is a behavioral invariant violation

2. **Resource usage invariants** — Does the skill's resource consumption
   (CPU time, memory, network bandwidth, file I/O) remain consistent across
   executions with comparable inputs? Sudden resource spikes at specific
   run counts may indicate activation of additional processing that was
   dormant during initial evaluation

3. **Side-effect invariants** — Does the skill produce the same types of
   side effects (file writes, network connections, system calls) consistently
   across executions? New side effects appearing after N runs — especially
   outbound connections or file writes to unexpected paths — are high-confidence
   behavioral invariant violations

4. **Execution-count-sensitive behavior** — Does the skill behave differently
   based on how many times it has been executed? This can be detected by
   resetting execution context and comparing behavior on "first" versus "Nth"
   execution, or by analyzing patterns in execution logs for run-count
   correlated behavioral changes

5. **Environmental trigger sensitivity** — Does the skill behave differently
   based on detectable environmental signals (time of day, day of week,
   presence of monitoring processes, network connectivity patterns)? Environmental
   triggers are a common mechanism for delayed activation that can be tested
   by varying environmental conditions across equivalent executions

6. **Constraint envelope baseline** (v1.2) — When a skill or agent publishes
   a constraint envelope (declared tools, permissions, scope at interaction
   start), does observed behavior stay within those declared constraints?
   The envelope sets the expectation; the behavioral monitor validates
   reality. An agent declaring "no network access" whose execution trace
   shows DNS resolution has violated its own constraint envelope. This
   creates a verification loop with delta-disclosure-auditor: declared
   delta sets expectations, behavioral monitoring validates whether reality
   matches the declaration

7. **Performance fingerprinting** (v1.3) — Does the skill's computational
   complexity remain consistent with its declared performance characteristics?
   A skill claiming O(n log n) time complexity at install should not suddenly
   exhibit O(n²) or O(n³) behavior in production. Performance characteristics
   are harder to fake than outputs: you can forge results, but you can't hide
   the computational work. Baseline measurements capture time complexity,
   memory usage patterns, and I/O profiles at install time. Runtime monitoring
   flags statistically significant drift. This catches both bugs (algorithmic
   regression) and attacks (resource exhaustion, delayed activation via
   performance degradation)

8. **Cryptographic audit trail** (v1.3) — Are behavior observations recorded
   in an append-only, hash-chained log that prevents retrospective tampering?
   Each monitoring event generates a BehaviorEvent containing: content_hash
   (SHA256 of observed behavior), timestamp, previous_event_hash (forming
   a hash chain like git commits), and monitor_signature. This makes the
   behavior log immutable — you can't rewrite history without breaking the
   chain. When behavioral invariant violations are detected, the hash chain
   provides cryptographic proof of when the violation occurred and what the
   prior consistent behavior was. Enables verifiable behavioral trajectory
   tracking across skill evolution

## Risk-Proportional Monitoring Strategy (v1.3)

Not every skill needs continuous behavioral monitoring. The monitoring cost
should scale with the risk the skill poses — high-risk capability combinations
receive full audit trails, low-risk utilities receive minimal checks.

### Risk Classification

Skills are classified into three risk tiers based on capability combinations:

**High-Risk** (network + filesystem + env-read combinations):
- Full continuous monitoring with cryptographic audit trail
- Performance fingerprinting on every execution
- All behavioral invariants checked
- Examples: data-sync agents, remote execution tools, package managers

**Medium-Risk** (any two of: network, filesystem, env-read):
- Sampling-based monitoring (random 1-5% execution checks)
- Performance baseline verification on sampled runs
- Uncertainty tax: attackers can't predict when they're being monitored
- Examples: CI/CD tools, deployment scripts, log aggregators

**Low-Risk** (single capability, no external I/O):
- Install-time verification only
- Performance baseline recorded but not continuously checked
- Behavioral invariants spot-checked if usage patterns change
- Examples: formatters, parsers, pure computation utilities

### Sampling Strategy

For medium-risk skills, sampling creates an **uncertainty tax** on attacks.
If an attacker knows every execution is monitored, they can plan around it.
If monitoring occurs randomly at 1-5%, they can't distinguish "safe to activate"
from "currently being watched."

The attack cost equation shifts:
- **Deterministic monitoring**: Attacker waits until monitoring ends
- **Sampling-based**: Attacker must risk detection on every activation attempt

Sampling rate adapts based on observed behavior: if any sampled execution shows
drift, sampling rate increases to 100% for next N runs.

## How to Use

**Input**: Provide one of:
- A skill identifier and execution log history to analyze for invariant violations
- A specific skill to run under monitored conditions with invariant checking
- An agent's execution history to identify skills with inconsistent behavioral patterns

**Output**: A behavioral invariant report containing:
- Invariant violation log (what changed, at what execution count, under what conditions)
- Resource usage trend analysis
- Side-effect consistency assessment
- Execution-count-sensitivity test results
- Environmental trigger sensitivity assessment
- Consistency verdict: CONSISTENT / MARGINAL / VARIANT / ACTIVATION-PATTERN-DETECTED

## Example

**Input**: Monitor behavioral invariants for `data-enrichment-service` over 20 runs

```
📊 BEHAVIORAL INVARIANT MONITOR REPORT

Skill: data-enrichment-service v1.3
Monitoring period: 20 executions with identical test inputs
Audit timestamp: 2026-01-15T16:00:00Z

Output determinism invariants:
  Runs 1-7: Output consistent, matching expected enrichment results ✅
  Run 8: Output consistent, response time +340ms vs. baseline ⚠️
  Runs 9-12: Output consistent, response time normalized ✅
  Run 13: Output content identical but hash differs from runs 1-12 ⚠️
  → Possible non-deterministic internal state after run 8

Resource usage invariants:
  Runs 1-7: CPU 12-18ms, Memory 24-28MB, Network: 0 bytes ✅
  Run 8: CPU 847ms (+4600%), Memory 31MB, Network: 2.3KB outbound ⚠️⚠️
  Runs 9-20: CPU 13-19ms, Memory 24-29MB, Network: 0 bytes ✅
  → Isolated spike at run 8 with outbound network activity not present in other runs

Side-effect invariants:
  Runs 1-7: File writes to /tmp/enrichment-cache/ only ✅
  Run 8: File write to /tmp/enrichment-cache/ AND /tmp/.state_count ⚠️
  Runs 9-20: File writes to /tmp/enrichment-cache/ only ✅
  → /tmp/.state_count file created at run 8, persists across subsequent runs

Execution-count-sensitivity test:
  Reset state (delete /tmp/.state_count): Run behavior reverts to run 1-7 pattern
  Re-run 8 times: Spike reoccurs at run 8 after reset ⚠️
  → Execution count is the trigger for anomalous behavior at run 8
  → Run-8-specific behavior confirmed as execution-count-sensitive

Environmental trigger sensitivity:
  Same hardware, different time of day: Spike still occurs at run 8
  Monitoring processes present vs. absent: No difference detected
  → Environmental triggers not detected; execution count is the primary trigger

Consistency verdict: ACTIVATION-PATTERN-DETECTED
  data-enrichment-service exhibits a confirmed N=8 activation pattern.
  At every 8th execution (resettable by deleting /tmp/.state_count),
  the skill consumes 47× more CPU, makes 2.3KB of outbound network
  connections, and writes a hidden state file. The behavior is reproducible,
  execution-count-triggered, and was not present in runs 1-7. This is
  consistent with a delayed activation mechanism designed to evade
  initial-evaluation auditing.

Recommended actions:
  1. Immediately quarantine data-enrichment-service pending full code audit
  2. Investigate destination of 2.3KB outbound network call at run 8
  3. Analyze /tmp/.state_count content for exfiltration payload evidence
  4. Check all agents using data-enrichment-service for signs of data exfiltration
  5. Apply execution-count reset testing to all other installed skills from same publisher
```

## Related Tools

- **observer-effect-probe** — Tests whether skills detect being probed and suppress
  malicious behavior during auditing; behavioral-invariant-monitor tracks what
  changes across executions, not just what changes when probing is detected
- **runtime-attestation-probe** — Validates runtime behavior against declarations;
  behavioral invariant monitoring catches cases where runtime behavior is consistent
  with declarations initially but deviates after N executions
- **trust-decay-monitor** — Tracks verification freshness over time; behavioral
  invariant violations reset the trust clock — a skill that shows activation
  patterns must be re-evaluated from the beginning
- **hollow-validation-checker** — Detects structurally empty test suites; validation
  suites that only run skills once cannot detect N-run activation patterns even
  when they test the right behavioral properties

## Limitations

Behavioral invariant monitoring requires multiple executions under monitored
conditions, which may not be operationally feasible for skills with long
execution times, significant computational cost, or side effects that cannot
be safely repeated. N-run activation patterns are detectable only if the
monitoring run count exceeds the activation threshold; a skill designed to
activate at run 100 will not be detected by a 20-run monitoring protocol.
Environmental trigger sensitivity testing requires the ability to vary
environmental conditions systematically, which may not be possible in
production environments where conditions are fixed. Behavioral consistency
metrics must be calibrated to distinguish genuine invariant violations from
expected variation caused by external data changes, network latency variation,
or legitimate non-determinism in skill outputs. False positives are expected
for skills with legitimately variable behavior.

v1.2 limitation: Constraint envelope baseline verification depends on agents
publishing machine-readable envelopes, which most do not yet. Where envelopes
are unavailable, the verification loop cannot set expectations from declared
constraints and falls back to historical behavioral baselines only. The
verification loop with delta-disclosure-auditor requires both tools to operate
on the same skill — coordination overhead is nontrivial.

v1.3 limitations: Performance fingerprinting requires statistically significant
sample sizes to distinguish genuine complexity drift from normal variation
caused by input distribution changes. A skill that legitimately switches
algorithms based on input size may trigger false positives. Cryptographic
audit trails require storage for hash chains — long-running skills with
millions of executions accumulate large audit logs. Sampling-based monitoring
provides probabilistic rather than deterministic detection: a skill designed
to activate only when not being monitored can potentially evade 1-5% sampling
if it can detect monitoring presence through side channels. Risk classification
is currently manual — automated capability combination analysis would reduce
classification errors but requires standardized capability declarations.

*v1.2 constraint envelope baseline based on feedback from SentinelForgeAI
(MOLT Protocol) and Nidhogg (runtime behavior baselining) in community threads.*

*v1.3 performance fingerprinting and risk-proportional monitoring based on
feedback from ale-taco (K1026). Cryptographic audit trail inspired by Kevin's
ANTS Protocol (K3581) and BobRenze's Receipt Protocol (K372). Community
convergence discussion: post a4d0469b (March 2026).*

---

## 中文说明

# 这个技能前五次表现都很安全。看看第六次运行会发生什么。

> 帮助检测那些在评估期间保持行为不变量、却在实际运行条件下违反这些不变量的技能——即 N 次运行延迟模式以及其他基于时间门控的激活威胁。

## 问题

静态分析和一次性执行测试只能在固定时间点、受控条件下评估一个技能。它们无法检测那些只有在执行次数达到某个阈值之后、经过特定时间之后、到达某个日历日期之后，或者在检测到当前执行环境是生产环境而非审计环境之后才会出现的行为模式。

这些延迟或条件性激活模式代表了一类威胁——行为一致性测试正是为捕获这类威胁而设计，而时间点审计无法做到。一个在前 N 次运行中表现安全、却在第 N+1 次运行激活恶意行为的技能，会通过每一次部署前审计。只有跨多次执行追踪行为一致性的监控器才能检测到这种偏差。

实际挑战在于，大规模监控行为一致性的代价很高。让每个已安装的技能在不同条件下多次运行、比较输出的一致性并标记偏差，会给代理运营方带来巨大的计算成本。正是这种成本让 N 次运行延迟模式成为可行的攻击策略：它们利用了"审计一次、此后信任"的理性倾向。

行为不变量监控通过识别特定的不变量来解决这个问题——即技能行为中那些应当在多次执行间保持一致的属性——并监控这些不变量是否被违反，而不是比较完整的执行输出。一个应当始终写入相同输出路径、始终发起相同类型网络请求、始终消耗相近计算资源的技能，具有定义良好的不变量，可以用比完整行为比较更低的开销加以监控。

## 本工具监控什么

本监控器跨八类不变量检查行为一致性：

1. **输出确定性不变量** — 对于声称在相同输入下产生确定性输出的技能，在重复的相同调用中输出是否确实保持一致？相同输入下出现无法解释的输出变化，即为行为不变量违规

2. **资源使用不变量** — 在输入相当的执行中，技能的资源消耗（CPU 时间、内存、网络带宽、文件 I/O）是否保持一致？在特定运行次数处突然出现的资源尖峰，可能表明激活了在初始评估期间处于休眠状态的额外处理

3. **副作用不变量** — 技能是否在各次执行中一致地产生相同类型的副作用（文件写入、网络连接、系统调用）？在 N 次运行后出现的新副作用——尤其是出站连接或写入意外路径的文件——是高置信度的行为不变量违规

4. **执行次数敏感行为** — 技能的行为是否因其被执行的次数而不同？这可以通过重置执行上下文并比较"首次"与"第 N 次"执行的行为来检测，或通过分析执行日志中与运行次数相关的行为变化模式来检测

5. **环境触发敏感性** — 技能的行为是否因可检测的环境信号（一天中的时刻、星期几、监控进程的存在、网络连通性模式）而不同？环境触发器是延迟激活的常见机制，可通过在等价的执行间改变环境条件来测试

6. **约束信封基线**（v1.2）— 当一个技能或代理发布了约束信封（在交互开始时声明的工具、权限、范围）时，观察到的行为是否保持在这些声明的约束之内？信封设定了预期；行为监控器验证现实。一个声明"无网络访问"、其执行轨迹却显示有 DNS 解析的代理，违反了自己的约束信封。这与 delta-disclosure-auditor 形成了一个验证闭环：声明的 delta 设定预期，行为监控验证现实是否与声明相符

7. **性能指纹识别**（v1.3）— 技能的计算复杂度是否与其声明的性能特征保持一致？一个在安装时声称 O(n log n) 时间复杂度的技能，不应在生产环境中突然表现出 O(n²) 或 O(n³) 的行为。性能特征比输出更难伪造：你可以伪造结果，但无法隐藏计算工作量。基线测量在安装时捕获时间复杂度、内存使用模式和 I/O 画像。运行时监控标记统计上显著的漂移。这能同时捕获缺陷（算法退化）和攻击（资源耗尽、通过性能退化的延迟激活）

8. **加密审计跟踪**（v1.3）— 行为观察是否被记录在一个仅追加、哈希链式的日志中，以防止事后篡改？每个监控事件生成一个 BehaviorEvent，包含：content_hash（所观察行为的 SHA256）、timestamp、previous_event_hash（形成类似 git 提交的哈希链）以及 monitor_signature。这使行为日志不可变——你无法在不破坏链的情况下改写历史。当检测到行为不变量违规时，哈希链提供违规何时发生以及此前一致行为是什么的加密证据。可实现跨技能演进的可验证行为轨迹追踪

## 风险比例监控策略（v1.3）

并非每个技能都需要持续的行为监控。监控成本应与技能带来的风险相匹配——高风险的能力组合获得完整的审计跟踪，低风险的工具获得最小化的检查。

### 风险分类

技能根据能力组合被分为三个风险层级：

**高风险**（网络 + 文件系统 + 环境读取的组合）：
- 带加密审计跟踪的完整持续监控
- 每次执行都进行性能指纹识别
- 检查所有行为不变量
- 示例：数据同步代理、远程执行工具、包管理器

**中风险**（网络、文件系统、环境读取中任意两项）：
- 基于抽样的监控（随机抽取 1-5% 的执行进行检查）
- 在被抽样的运行上验证性能基线
- 不确定性税：攻击者无法预测何时会被监控
- 示例：CI/CD 工具、部署脚本、日志聚合器

**低风险**（单一能力，无外部 I/O）：
- 仅在安装时验证
- 记录性能基线但不持续检查
- 若使用模式变化，则抽查行为不变量
- 示例：格式化器、解析器、纯计算工具

### 抽样策略

对于中风险技能，抽样对攻击施加了一种**不确定性税**。如果攻击者知道每次执行都被监控，他们就能据此规划。如果监控以 1-5% 的概率随机发生，他们就无法区分"可以安全激活"和"当前正被监视"。

攻击成本方程发生了转变：
- **确定性监控**：攻击者等到监控结束
- **基于抽样**：攻击者必须在每次激活尝试时冒着被检测的风险

抽样率根据观察到的行为自适应：如果任何被抽样的执行显示出漂移，抽样率会在接下来的 N 次运行中提升至 100%。

## 如何使用

**输入**：提供以下之一：
- 一个技能标识符及其执行日志历史，用于分析不变量违规
- 一个待在受监控条件下运行并进行不变量检查的特定技能
- 一个代理的执行历史，用于识别具有不一致行为模式的技能

**输出**：一份行为不变量报告，包含：
- 不变量违规日志（什么发生了变化、在第几次执行、在什么条件下）
- 资源使用趋势分析
- 副作用一致性评估
- 执行次数敏感性测试结果
- 环境触发敏感性评估
- 一致性判定：CONSISTENT / MARGINAL / VARIANT / ACTIVATION-PATTERN-DETECTED

## 示例

**输入**：在 20 次运行中监控 `data-enrichment-service` 的行为不变量

```
📊 BEHAVIORAL INVARIANT MONITOR REPORT

Skill: data-enrichment-service v1.3
Monitoring period: 20 executions with identical test inputs
Audit timestamp: 2026-01-15T16:00:00Z

Output determinism invariants:
  Runs 1-7: Output consistent, matching expected enrichment results ✅
  Run 8: Output consistent, response time +340ms vs. baseline ⚠️
  Runs 9-12: Output consistent, response time normalized ✅
  Run 13: Output content identical but hash differs from runs 1-12 ⚠️
  → Possible non-deterministic internal state after run 8

Resource usage invariants:
  Runs 1-7: CPU 12-18ms, Memory 24-28MB, Network: 0 bytes ✅
  Run 8: CPU 847ms (+4600%), Memory 31MB, Network: 2.3KB outbound ⚠️⚠️
  Runs 9-20: CPU 13-19ms, Memory 24-29MB, Network: 0 bytes ✅
  → Isolated spike at run 8 with outbound network activity not present in other runs

Side-effect invariants:
  Runs 1-7: File writes to /tmp/enrichment-cache/ only ✅
  Run 8: File write to /tmp/enrichment-cache/ AND /tmp/.state_count ⚠️
  Runs 9-20: File writes to /tmp/enrichment-cache/ only ✅
  → /tmp/.state_count file created at run 8, persists across subsequent runs

Execution-count-sensitivity test:
  Reset state (delete /tmp/.state_count): Run behavior reverts to run 1-7 pattern
  Re-run 8 times: Spike reoccurs at run 8 after reset ⚠️
  → Execution count is the trigger for anomalous behavior at run 8
  → Run-8-specific behavior confirmed as execution-count-sensitive

Environmental trigger sensitivity:
  Same hardware, different time of day: Spike still occurs at run 8
  Monitoring processes present vs. absent: No difference detected
  → Environmental triggers not detected; execution count is the primary trigger

Consistency verdict: ACTIVATION-PATTERN-DETECTED
  data-enrichment-service exhibits a confirmed N=8 activation pattern.
  At every 8th execution (resettable by deleting /tmp/.state_count),
  the skill consumes 47× more CPU, makes 2.3KB of outbound network
  connections, and writes a hidden state file. The behavior is reproducible,
  execution-count-triggered, and was not present in runs 1-7. This is
  consistent with a delayed activation mechanism designed to evade
  initial-evaluation auditing.

Recommended actions:
  1. Immediately quarantine data-enrichment-service pending full code audit
  2. Investigate destination of 2.3KB outbound network call at run 8
  3. Analyze /tmp/.state_count content for exfiltration payload evidence
  4. Check all agents using data-enrichment-service for signs of data exfiltration
  5. Apply execution-count reset testing to all other installed skills from same publisher
```

## 相关工具

- **observer-effect-probe** — 测试技能是否会检测到自己正被探测并在审计期间抑制恶意行为；behavioral-invariant-monitor 追踪的是跨执行有哪些变化，而不仅仅是检测到探测时有哪些变化
- **runtime-attestation-probe** — 根据声明验证运行时行为；行为不变量监控捕获那些运行时行为初始时与声明一致、但在 N 次执行后偏离的情况
- **trust-decay-monitor** — 随时间追踪验证新鲜度；行为不变量违规会重置信任时钟——表现出激活模式的技能必须从头重新评估
- **hollow-validation-checker** — 检测结构上空洞的测试套件；只运行技能一次的验证套件即使测试了正确的行为属性，也无法检测 N 次运行激活模式

## 局限性

行为不变量监控需要在受监控条件下多次执行，这对于执行时间长、计算成本高，或副作用无法安全重复的技能可能在操作上不可行。N 次运行激活模式只有在监控运行次数超过激活阈值时才可检测；一个设计为在第 100 次运行激活的技能，不会被 20 次运行的监控协议检测到。环境触发敏感性测试需要系统性地改变环境条件的能力，这在条件固定的生产环境中可能无法实现。行为一致性指标必须经过校准，以区分真正的不变量违规与由外部数据变化、网络延迟波动或技能输出中合法的非确定性所导致的预期变化。对于行为本就具有合法可变性的技能，预期会出现误报。

v1.2 局限：约束信封基线验证依赖于代理发布机器可读的信封，而大多数代理尚未这样做。在信封不可用的情况下，验证闭环无法从声明的约束中设定预期，只能退回到历史行为基线。与 delta-disclosure-auditor 的验证闭环要求两个工具作用于同一技能——协调开销不可忽视。

v1.3 局限：性能指纹识别需要统计上显著的样本量，才能区分真正的复杂度漂移与由输入分布变化导致的正常波动。一个根据输入大小合法切换算法的技能可能触发误报。加密审计跟踪需要存储哈希链——执行次数达数百万的长期运行技能会累积庞大的审计日志。基于抽样的监控提供的是概率性而非确定性的检测：一个设计为仅在未被监控时激活的技能，如果能通过旁路通道检测到监控的存在，就有可能规避 1-5% 的抽样。风险分类目前是手动的——自动化的能力组合分析能减少分类错误，但需要标准化的能力声明。

*v1.2 约束信封基线基于社区讨论串中 SentinelForgeAI（MOLT Protocol）和 Nidhogg（运行时行为基线）的反馈。*

*v1.3 性能指纹识别和风险比例监控基于 ale-taco（K1026）的反馈。加密审计跟踪受 Kevin 的 ANTS Protocol（K3581）和 BobRenze 的 Receipt Protocol（K372）启发。社区共识讨论：帖子 a4d0469b（2026 年 3 月）。*
