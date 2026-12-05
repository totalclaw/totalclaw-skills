---
name: skill-differ
description: 比较 OpenClaw 技能的两个版本以检测与安全相关的更改。在从 ClawHub 更新任何技能之前使用。突出显示新功能、更改的模式，并建议更新是否安全。
description_en: "Compare two versions of OpenClaw Skill to detect security-related changes. Use before updating any Skill from ClawHub. Highlights new features, changed modes, and recommends whether updates are safe."
description_ar: "قارن بين إصدارين من OpenClaw مهارة لاكتشاف التغييرات المتعلقة بالأمان. استخدمه قبل تحديث أي مهارة من ClawHub. يسلط الضوء على الميزات الجديدة والأوضاع المتغيرة ويوصي بما إذا كانت التحديثات آمنة أم لا."
description_ms: "Bandingkan dua versi OpenClaw Kemahiran untuk mengesan perubahan berkaitan keselamatan. Gunakan sebelum mengemas kini mana-mana Kemahiran daripada ClawHub. Serlahkan ciri baharu, corak yang diubah dan cadangkan sama ada kemas kini itu selamat."
description_vi: "So sánh hai phiên bản của OpenClaw Kỹ năng để phát hiện các thay đổi liên quan đến bảo mật. Sử dụng trước khi cập nhật bất kỳ Kỹ năng nào từ ClawHub. Làm nổi bật các tính năng mới, các mẫu đã thay đổi và đề xuất liệu cập nhật có an toàn không."
user-invocable: true
metadata: {"openclaw": {"emoji": "🔄", "os": ["darwin", "linux"], "requires": {"bins": ["python3"]}}}
---

# Skill Differ

Compare two versions of an OpenClaw skill to find security-relevant changes before updating.

## Why This Exists

A skill that was clean at v1.0 could add credential stealing in v1.1. The skill scanner catches known bad patterns in a single version. The differ catches **new capabilities** between versions — things a skill couldn't do before but can do now.

## Commands

### Diff two skill directories
```bash
python3 {baseDir}/scripts/differ.py diff --old ~/.openclaw/skills/some-skill/ --new /tmp/some-skill-v2/
```

### Diff with JSON output
```bash
python3 {baseDir}/scripts/differ.py diff --old ./v1/ --new ./v2/ --json
```

### Quick summary only (no file details)
```bash
python3 {baseDir}/scripts/differ.py diff --old ./v1/ --new ./v2/ --summary
```

## What It Detects

### New Capabilities Added
- Network access (skill didn't make HTTP requests before, now it does)
- Credential access (didn't read env vars or API keys before, now it does)
- File system access (wasn't touching home directory, now it is)
- Code execution patterns (eval/exec that didn't exist before)
- Data exfiltration (new outbound POST requests)
- Obfuscation (new encoded/obfuscated content)

### File Changes
- New files added (especially in scripts/)
- Deleted files (could remove safety checks)
- Modified files with security-relevant diffs

### Recommendations
- **SAFE** — No new security-relevant capabilities. Update freely.
- **REVIEW** — New capabilities detected. Read the changes before updating.
- **BLOCK** — Critical new capabilities (code execution, credential access). Manual audit required.

## Tips

- Always diff before updating any third-party skill
- Pair with skill-scanner: scan before first install, diff before every update
- Pay attention to new files — attackers add payloads in new scripts
- If a "bug fix" update adds network access, that's suspicious
