---
name: security-audit
description: 对代理的完整技能堆栈进行全面的安全审核。将扫描器、差异器、信任验证器和运行状况监控器链接到单个评估中，并提供优先结果和信任证明。
description_en: "Conduct a comprehensive security audit of the agent's complete Skill stack. Link scanners, differentiators, trust validators, and health monitors into a single assessment and provide prioritized results and proof of trust."
description_ar: "قم بإجراء تدقيق أمني شامل لمجموعة مهارة الكاملة للوكيل. قم بربط الماسحات الضوئية وأدوات التفاضل والتحقق من الثقة ومراقبي الصحة في تقييم واحد وتوفير النتائج ذات الأولوية وإثبات الثقة."
description_ms: "Audit keselamatan menyeluruh bagi keseluruhan tindanan Kemahiran ejen. Pautkan pengimbas, pembeza, pengesah kepercayaan dan pemantau kesihatan ke dalam satu penilaian, dengan keputusan keutamaan dan bukti kepercayaan."
description_vi: "Kiểm toán bảo mật toàn diện cho toàn bộ ngăn xếp Kỹ năng của agent. Liên kết trình quét, trình so sánh, trình xác minh tin cậy và trình giám sát tình trạng vào một đánh giá duy nhất, kèm kết quả ưu tiên và bằng chứng tin cậy."
user-invocable: true
metadata: {"openclaw": {"emoji": "🛡️", "os": ["darwin", "linux"], "requires": {"bins": ["python3"]}}}
---

# Security Audit

One command to audit your entire skill stack. Chains together arc-skill-scanner, arc-trust-verifier, and generates a comprehensive risk report with prioritized findings.

## Why This Exists

Running individual security tools one at a time is tedious. A full audit needs scanning, trust assessment, binary verification, and a unified report. This skill does it all in one pass.

## Commands

### Audit all installed skills
```bash
python3 {baseDir}/scripts/audit.py full
```

### Audit a specific skill
```bash
python3 {baseDir}/scripts/audit.py single --path ~/.openclaw/skills/some-skill/
```

### Generate audit report as JSON
```bash
python3 {baseDir}/scripts/audit.py full --json --output report.json
```

### Audit with trust attestations
```bash
python3 {baseDir}/scripts/audit.py full --attest
```

## What It Does

1. **Scans** every installed skill with arc-skill-scanner patterns
2. **Assesses trust** for each skill (provenance, code cleanliness, binary presence)
3. **Checks binary integrity** with SHA-256 checksums
4. **Generates a prioritized report** sorted by risk level
5. **Optionally creates trust attestations** for skills that pass all checks

## Output

The audit report includes:
- Summary: total skills scanned, findings by severity, overall risk level
- Per-skill breakdown: findings, trust score, recommendations
- Critical actions: what to fix immediately
- Trust attestations for passing skills (if --attest flag used)
