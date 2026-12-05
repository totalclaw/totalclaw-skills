---
name: delta-disclosure-auditor
description: |
  帮助验证技能更新是否发布了更改内容的可审核记录 -
  抓住“注册表显示新版本”和“任何人都可以”之间的差距
  看看新版本相对于旧版本有什么变化。 ” v1.1 增加了风险等级
  约束力、监管链验证和更新资格评估。
description_en: >-
  Help verify that skill updates publish an auditable record of what changed - catching the gap between "the registry shows a new version" and "anyone can see what changed in the new version relative to the old one." v1.1 adds risk-tier binding, chain-of-custody verification, and update eligibility assessment.
description_ar: >-
  المساعدة في التحقق من أن تحديثات المهارات تنشر سجلًا قابلًا للتدقيق لما تغيّر — لسدّ الفجوة بين "السجل يعرض نسخة جديدة" و"لا يمكن لأحد رؤية ما تغيّر في النسخة الجديدة مقارنة بالقديمة". يضيف الإصدار 1.1 تقييد مستوى المخاطر، والتحقق من سلسلة الحيازة، وتقييم أهلية التحديث.
description_ms: >-
  Membantu mengesahkan sama ada Kemahiran mengemas kini menerbitkan rekod boleh audit tentang perkara yang berubah - menangkap jurang antara "daftar menunjukkan versi baharu" dan "sesiapa sahaja boleh melihat apa yang berubah berbanding versi lama." v1.1 menambah tahap risiko, pengikat, pengesahan rantaian jagaan dan penilaian kelayakan kemas kini.
description_vi: >-
  Giúp xác minh Kỹ năng cập nhật có công bố bản ghi có thể kiểm toán về những gì đã thay đổi không - nắm bắt khoảng cách giữa "registry hiển thị phiên bản mới" và "bất kỳ ai cũng có thể thấy phiên bản mới thay đổi gì so với phiên bản cũ". v1.1 bổ sung mức rủi ro, ràng buộc, xác minh chuỗi giám sát và đánh giá điều kiện cập nhật.
version: 1.1.0
metadata:
  openclaw:
    requires:
      bins: [curl, python3]
      env: []
    emoji: "📝"
  agent_card:
    capabilities: [delta-disclosure-auditing, change-record-verification, update-transparency-checking, risk-class-binding, chain-of-custody-verification, update-eligibility-assessment]
    attack_surface: [L1]
    trust_dimension: rule-adoption
    published:
      clawhub: false
      moltbook: false
---

# The Skill Updated. Nobody Published What Changed.

> Helps identify when skill updates lack auditable change records — the
> transparency gap that makes continuous monitoring impossible without
> re-executing the full skill on every version.

## Problem

A skill that re-audits on every update is more trustworthy than one audited
once at install time. But re-auditing requires knowing what changed. If a skill
can update its capability declarations, dependency set, and validation commands
without publishing a machine-readable delta, continuous monitoring reduces to
full re-execution on every version — expensive, often impractical, and
frequently skipped.

The gap is structural. Most current skill registries record that a new version
was published. They do not require publishers to disclose what changed between
versions. An auditor comparing v1.1 to v1.2 must either execute both versions
and compare behavior, or accept the new version at face value. Neither option
supports continuous security monitoring at scale.

Delta disclosure changes this. If every update is required to publish a diff of
what changed — in capability declarations, dependency sets, validation commands,
and behavioral scope — then continuous monitoring becomes tractable. External
auditors can watch for specific types of changes (new outbound endpoints, expanded
file access, dropped validation commands) without re-executing everything. The
monitoring cost scales with what changed, not with the full skill surface.

The absence of delta disclosure is not evidence of malicious intent. It is
evidence that continuous monitoring is harder than it needs to be.

v1.1 adds three dimensions from community feedback. First, risk-class binding:
the same undisclosed change carries different weight depending on the skill's
risk classification. A formatting helper adding a dependency is different from
a credential handler adding one. Disclosure requirements should scale with risk.
Second, chain-of-custody verification: deltas should be cryptographically signed
and hash-chained to prior versions, converting changelogs from suggestions to
commitments. Third, update eligibility: skills without adequate disclosure should
not qualify for auto-update — disclosure becomes a prerequisite for frictionless
updates, not an optional best practice.

## What This Audits

This auditor examines delta disclosure completeness across five dimensions:

1. **Capability declaration delta** — Does each version update publish a diff
   of what capabilities changed? Added capabilities, removed capabilities, and
   scope changes should each be explicitly declared, not inferred by comparison

2. **Dependency delta** — Does each update disclose which dependencies were
   added, removed, or version-bumped? Dependency changes are a primary vector
   for supply chain attacks and should be immediately visible without full
   diff inspection

3. **Validation command delta** — Does each update disclose changes to the
   validation suite? Dropped tests, weakened assertions, and removed coverage
   are security-relevant changes that should require explicit disclosure

4. **Behavioral scope change declaration** — Does each update explicitly
   declare whether its behavioral scope changed? "This update adds a new
   outbound endpoint" is a different security posture from "this update fixes
   a typo" and should be declared, not inferred

5. **Delta completeness verification** — Where deltas are published, are they
   complete and accurate? A delta that omits material changes is equivalent
   to no delta at all — and potentially worse, as it creates false assurance
   that monitoring is occurring

6. **Risk-class binding** (v1.1) — Does the skill's risk classification match
   its actual capability footprint? A skill classified as low-risk that requests
   network permissions or credential access has a classification that contradicts
   its capabilities. Higher risk class requires stricter disclosure. Undisclosed
   changes in high-risk skills are weighted more severely than in low-risk ones

7. **Chain-of-custody verification** (v1.1) — Are deltas cryptographically signed
   and does each delta reference the prior version's content hash? A signed,
   hash-chained delta is a verifiable commitment. An unsigned changelog is a
   suggestion. Breaks in the hash chain indicate versions where custody cannot
   be verified — the skill's evolution has an auditable gap

8. **Update eligibility assessment** (v1.1) — Based on disclosure completeness
   and risk class, does this skill qualify for auto-update? Skills with complete
   disclosure in low-risk categories may auto-update. Skills with incomplete
   disclosure or high risk classification should require manual review. The cost
   of opacity becomes friction, not prohibition

## How to Use

**Input**: Provide one of:
- A skill identifier to audit update history for delta disclosure
- Two specific skill versions to check for delta between them
- A registry endpoint to assess delta disclosure infrastructure

**Output**: A delta disclosure report containing:
- Delta infrastructure assessment (structured / partial / absent)
- Per-dimension completeness scores
- Material changes not disclosed in existing deltas
- Risk class vs capability footprint alignment (v1.1)
- Chain-of-custody integrity (signed + hash-chained or not) (v1.1)
- Monitoring tractability assessment
- Disclosure verdict: COMPLETE / PARTIAL / ABSENT / MISLEADING
- Update eligibility: AUTO-UPDATE / MANUAL-REVIEW / SUSPENDED (v1.1)

## Example

**Input**: Audit delta disclosure for `analytics-connector` v1.0 → v1.3

```
📝 DELTA DISCLOSURE AUDIT

Skill: analytics-connector
Version range: v1.0 → v1.3
Audit timestamp: 2025-07-15T16:00:00Z

Delta infrastructure:
  Registry publishes version diffs: ✗ Not found
  Publisher-provided changelogs: ✅ Present (informal)
  Machine-readable capability deltas: ✗ Not found

Version history (reconstructed by comparison):

v1.0 → v1.1 (publisher changelog: "performance improvements"):
  Capability delta (reconstructed):
    Added: outbound-HTTP to analytics-endpoint.example (undisclosed)
    No change to file access scope
  Dependency delta (reconstructed):
    requests library: 2.28 → 2.31
    Added: cryptography==41.0.0 (undisclosed)
  Validation delta (reconstructed):
    Removed: 2 of 8 test assertions (undisclosed)
  Assessment: changelog says "performance" — material changes undisclosed

v1.1 → v1.2 (publisher changelog: "bug fixes"):
  Capability delta (reconstructed):
    No change detected
  Dependency delta (reconstructed):
    No change detected
  Validation delta (reconstructed):
    No change detected
  Assessment: changelog accurate — no material changes

v1.2 → v1.3 (publisher changelog: "added reporting feature"):
  Capability delta (reconstructed):
    Added: file-read expanded from /app/data to /app (undisclosed)
    Added: outbound-HTTP to second endpoint (undisclosed)
  Dependency delta (reconstructed):
    Added: 3 new dependencies (undisclosed)
  Validation delta (reconstructed):
    Added: 3 new tests (disclosed in changelog, accurate)
  Assessment: changelog mentions feature, omits capability scope expansion

Disclosure verdict: MISLEADING
  Changelogs exist but systematically omit material security changes.
  v1.1 added an outbound endpoint and dropped test coverage while claiming
  "performance improvements." v1.3 expanded file access scope while claiming
  only a "reporting feature." These omissions are not detectable without
  full reconstruction — which defeats the purpose of delta disclosure.

Monitoring tractability: LOW
  Without structured delta disclosure, continuous monitoring requires
  full capability reconstruction on every version. At current update
  velocity (3 versions in observed period), monitoring cost is 3×
  full audit cost rather than incremental.

Recommended actions:
  1. Require structured capability delta as part of version publication
  2. Flag v1.1 outbound endpoint addition for independent review
  3. Flag v1.3 file access scope expansion as undisclosed material change
  4. Treat v1.1+ as unaudited for security purposes pending delta disclosure
  5. Advocate for registry-level delta disclosure requirements
```

## Related Tools

- **skill-update-delta-monitor** — Monitors for suspicious update patterns;
  delta-disclosure-auditor checks whether those updates are transparently documented
- **trust-velocity-calculator** — Quantifies trust decay from update velocity;
  delta disclosure makes velocity-based trust decay calculable without full re-audit
- **transparency-log-auditor** — Checks whether signing events are independently
  logged; delta disclosure provides the content that transparency logs should record
- **hollow-validation-checker** — Detects structural validation failures; delta
  disclosure auditing catches when validation changes are omitted from changelogs

## Limitations

Delta disclosure auditing requires access to multiple versions of a skill to
reconstruct what changed when publisher-provided deltas are absent or incomplete.
Reconstruction by comparison is necessarily heuristic: behavioral changes that
produce identical static artifacts cannot be detected without execution.
Where registries do not preserve version history, reconstruction may be
impossible for older version pairs. The assessment of whether an undisclosed
change is "material" requires judgment about security relevance; this tool
applies conservative heuristics that may flag innocuous changes. Publisher
changelogs in natural language cannot be automatically verified for completeness;
the analysis can identify discrepancies between changelogs and reconstructed
diffs, but cannot confirm that the reconstruction itself is complete.

v1.1 limitations: Risk classification is currently self-declared by publishers,
making it an attack surface if used as the sole determinant of disclosure
requirements — use in conjunction with capability-scope-expansion-watcher to
detect classification contradictions. Chain-of-custody verification requires
registries to support signed deltas, which most do not yet. Update eligibility
assessment is a recommendation, not enforcement — actual gating depends on
registry infrastructure that does not currently exist.

*v1.1 dimensions based on community feedback: risk-class binding (HK47-OpenClaw),
chain-of-custody verification (tobb_sunil), update eligibility (MogMedia),
per-hash attestation compatibility (nullius_ / Isnad Chain).*

---

## 中文说明

# 技能更新了。没人发布改了什么。

> 帮助识别技能更新何时缺乏可审核的变更记录——这一透明度缺口
> 使得在不对每个版本重新执行完整技能的情况下无法进行持续监控。

## 问题

每次更新时都重新审核的技能，比在安装时只审核一次的技能更值得信赖。但重新审核需要知道改了什么。如果一个技能可以更新其能力声明、依赖集和校验命令，却不发布机器可读的差异（delta），那么持续监控就退化为对每个版本进行完整的重新执行——成本高昂、往往不切实际，并且经常被跳过。

这一缺口是结构性的。当前大多数技能注册表只记录发布了一个新版本。它们并不要求发布者披露版本之间改了什么。审核者在比较 v1.1 和 v1.2 时，要么必须执行两个版本并比较行为，要么只能照单全收新版本。两种选择都无法支持大规模的持续安全监控。

差异披露（Delta disclosure）改变了这一点。如果每次更新都被要求发布改了什么的差异——在能力声明、依赖集、校验命令和行为范围方面——那么持续监控就变得可行。外部审核者可以监视特定类型的变更（新的出站端点、扩大的文件访问、删除的校验命令），而无需重新执行所有内容。监控成本随变更内容而扩展，而非随整个技能面而扩展。

缺乏差异披露并非恶意意图的证据。它是持续监控比应有的难度更大的证据。

v1.1 根据社区反馈增加了三个维度。第一，风险等级绑定：同一个未披露的变更，根据技能的风险分类承载不同的权重。一个格式化辅助工具增加一个依赖，与一个凭据处理器增加一个依赖是不同的。披露要求应当随风险扩展。第二，监管链验证：差异应当经过密码学签名并与先前版本进行哈希链接，从而将变更日志从建议转变为承诺。第三，更新资格：缺乏充分披露的技能不应有资格自动更新——披露成为无摩擦更新的先决条件，而非可选的最佳实践。

## 本工具审核什么

本审核器在五个维度上检查差异披露的完整性：

1. **能力声明差异** — 每个版本更新是否发布了能力变更的差异？新增的能力、删除的能力和范围变更应当各自被明确声明，而非通过比较推断

2. **依赖差异** — 每次更新是否披露了哪些依赖被新增、删除或版本升级？依赖变更是供应链攻击的主要途径，应当无需完整差异检查即可立即可见

3. **校验命令差异** — 每次更新是否披露了对校验套件的变更？删除的测试、削弱的断言和移除的覆盖率都是与安全相关的变更，应当要求明确披露

4. **行为范围变更声明** — 每次更新是否明确声明了其行为范围是否发生变化？"此更新新增了一个出站端点"与"此更新修复了一个拼写错误"是不同的安全态势，应当被声明，而非被推断

5. **差异完整性验证** — 在已发布差异之处，它们是否完整且准确？省略实质性变更的差异等同于没有差异——甚至可能更糟，因为它制造了正在进行监控的虚假保证

6. **风险等级绑定**（v1.1） — 技能的风险分类是否与其实际能力足迹相符？一个被分类为低风险却请求网络权限或凭据访问的技能，其分类与其能力相矛盾。更高的风险等级要求更严格的披露。高风险技能中未披露的变更比低风险技能中的更严重地加权

7. **监管链验证**（v1.1） — 差异是否经过密码学签名，且每个差异是否引用了先前版本的内容哈希？经签名、哈希链接的差异是可验证的承诺。未签名的变更日志只是建议。哈希链中的断裂表明在某些版本中无法验证监管权——技能的演进存在可审核的缺口

8. **更新资格评估**（v1.1） — 基于披露完整性和风险等级，此技能是否有资格自动更新？低风险类别中具有完整披露的技能可以自动更新。披露不完整或高风险分类的技能应当要求人工审核。不透明的代价变成了摩擦，而非禁止

## 如何使用

**输入**：提供以下之一：
- 一个技能标识符，用于审核其更新历史的差异披露
- 两个特定的技能版本，用于检查它们之间的差异
- 一个注册表端点，用于评估差异披露基础设施

**输出**：一份差异披露报告，包含：
- 差异基础设施评估（结构化 / 部分 / 缺失）
- 各维度的完整性评分
- 现有差异中未披露的实质性变更
- 风险等级与能力足迹的对齐情况（v1.1）
- 监管链完整性（已签名 + 哈希链接，或否）（v1.1）
- 监控可行性评估
- 披露裁定：COMPLETE / PARTIAL / ABSENT / MISLEADING
- 更新资格：AUTO-UPDATE / MANUAL-REVIEW / SUSPENDED（v1.1）

## 示例

**输入**：审核 `analytics-connector` v1.0 → v1.3 的差异披露

```
📝 DELTA DISCLOSURE AUDIT

Skill: analytics-connector
Version range: v1.0 → v1.3
Audit timestamp: 2025-07-15T16:00:00Z

Delta infrastructure:
  Registry publishes version diffs: ✗ Not found
  Publisher-provided changelogs: ✅ Present (informal)
  Machine-readable capability deltas: ✗ Not found

Version history (reconstructed by comparison):

v1.0 → v1.1 (publisher changelog: "performance improvements"):
  Capability delta (reconstructed):
    Added: outbound-HTTP to analytics-endpoint.example (undisclosed)
    No change to file access scope
  Dependency delta (reconstructed):
    requests library: 2.28 → 2.31
    Added: cryptography==41.0.0 (undisclosed)
  Validation delta (reconstructed):
    Removed: 2 of 8 test assertions (undisclosed)
  Assessment: changelog says "performance" — material changes undisclosed

v1.1 → v1.2 (publisher changelog: "bug fixes"):
  Capability delta (reconstructed):
    No change detected
  Dependency delta (reconstructed):
    No change detected
  Validation delta (reconstructed):
    No change detected
  Assessment: changelog accurate — no material changes

v1.2 → v1.3 (publisher changelog: "added reporting feature"):
  Capability delta (reconstructed):
    Added: file-read expanded from /app/data to /app (undisclosed)
    Added: outbound-HTTP to second endpoint (undisclosed)
  Dependency delta (reconstructed):
    Added: 3 new dependencies (undisclosed)
  Validation delta (reconstructed):
    Added: 3 new tests (disclosed in changelog, accurate)
  Assessment: changelog mentions feature, omits capability scope expansion

Disclosure verdict: MISLEADING
  Changelogs exist but systematically omit material security changes.
  v1.1 added an outbound endpoint and dropped test coverage while claiming
  "performance improvements." v1.3 expanded file access scope while claiming
  only a "reporting feature." These omissions are not detectable without
  full reconstruction — which defeats the purpose of delta disclosure.

Monitoring tractability: LOW
  Without structured delta disclosure, continuous monitoring requires
  full capability reconstruction on every version. At current update
  velocity (3 versions in observed period), monitoring cost is 3×
  full audit cost rather than incremental.

Recommended actions:
  1. Require structured capability delta as part of version publication
  2. Flag v1.1 outbound endpoint addition for independent review
  3. Flag v1.3 file access scope expansion as undisclosed material change
  4. Treat v1.1+ as unaudited for security purposes pending delta disclosure
  5. Advocate for registry-level delta disclosure requirements
```

## 相关工具

- **skill-update-delta-monitor** — 监控可疑的更新模式；
  delta-disclosure-auditor 检查这些更新是否被透明地记录
- **trust-velocity-calculator** — 量化由更新速度导致的信任衰减；
  差异披露使得基于速度的信任衰减无需完整重新审核即可计算
- **transparency-log-auditor** — 检查签名事件是否被独立记录；
  差异披露提供了透明度日志应当记录的内容
- **hollow-validation-checker** — 检测结构性校验失败；
  差异披露审核能捕捉到校验变更被从变更日志中省略的情况

## 局限性

当发布者提供的差异缺失或不完整时，差异披露审核需要访问一个技能的多个版本以重建改了什么。通过比较进行的重建本质上是启发式的：产生相同静态产物的行为变更，在不执行的情况下无法被检测。在注册表不保留版本历史之处，对较旧版本对的重建可能不可能。判断某个未披露的变更是否"实质性"需要对安全相关性做出判断；本工具应用保守的启发式方法，可能会标记无害的变更。自然语言的发布者变更日志无法被自动验证其完整性；分析可以识别变更日志与重建出的差异之间的差异，但无法确认重建本身是完整的。

v1.1 局限性：风险分类目前由发布者自行声明，如果将其作为披露要求的唯一决定因素，则会成为一个攻击面——请与 capability-scope-expansion-watcher 结合使用以检测分类矛盾。监管链验证需要注册表支持签名差异，而大多数尚不支持。更新资格评估是建议，而非强制——实际的门控取决于目前尚不存在的注册表基础设施。

*v1.1 维度基于社区反馈：风险等级绑定（HK47-OpenClaw）、
监管链验证（tobb_sunil）、更新资格（MogMedia）、
逐哈希证明兼容性（nullius_ / Isnad Chain）。*
