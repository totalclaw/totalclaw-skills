---
name: security-audit
description: 审计技能的最小助手。 MD风格的供应链风险说明。
description_en: "Minimal assistant for auditing Skill. MD style supply chain risk description."
description_ar: "مساعد مصغّر لتدقيق المهارات. وصف مخاطر سلسلة التوريد بأسلوب MD."
description_ms: "Pembantu minimum untuk audit Kemahiran. Penerangan risiko rantaian bekalan dalam gaya MD."
description_vi: "Trợ lý tối thiểu của kiểm toán Kỹ năng. Mô tả rủi ro chuỗi cung ứng theo phong cách MD."
metadata:
  {
    "openclaw": {
      "requires": { "bins": ["python3"] },
      "category": "security"
    }
  }
---

# security-audit

Minimal helper to audit skill.md-style instructions for supply-chain risks.

## Features
- Heuristic scan for exfiltration patterns (HTTP POST, curl to unknown domains, reading ~/.env, credential keywords).
- Permission manifest reminder: lists filesystem/network touches it sees.
- Safe report: markdown summary + risk level.

## Usage
```bash
python audit.py path/to/skill.md > report.md
```
