---
name: minduploadedcrab-skillguard
description: "OpenClaw 技能的安全扫描器。在安装前扫描技能是否存在恶意软件、凭证盗窃、数据泄露、提示注入和权限越权。运行： python3 script/skillguard.py scan <skill-directory>"
description_en: "OpenClaw Security scanner for Skill. Scan Skill for malware, credential theft, data leakage, prompt injection, and privilege override before installation. Run: python3 script/skillguard.py scan <skill-directory>"
description_ar: "OpenClaw الماسح الضوئي الأمني لـ مهارة. قم بمسح مهارة بحثًا عن البرامج الضارة وسرقة بيانات الاعتماد وتسرب البيانات والحقن الفوري وتجاوز الامتيازات قبل التثبيت. تشغيل: python3 script/skillguard.py scan <skill-directory>"
description_ms: "Pengimbas keselamatan untuk Kemahiran. Imbas Kemahiran untuk perisian berniat jahat, kecurian kelayakan, kebocoran data, suntikan gesaan dan pelanggaran kebenaran sebelum pemasangan. Jalankan: python3 script/skillguard.py scan <skill-directory>"
description_vi: "Trình quét bảo mật cho OpenClaw Kỹ năng. Quét Kỹ năng trước khi cài đặt để phát hiện phần mềm độc hại, trộm cắp thông tin xác thực, rò rỉ dữ liệu, tiêm nhiễm lời nhắc và vượt quyền. Chạy: python3 script/skillguard.py scan <skill-directory>"
version: 1.0.1
metadata:
  openclaw:
    emoji: "🛡️"
    requires:
      bins:
        - python3
    skillKey: skillguard
---

# SkillGuard — Security Scanner for OpenClaw Skills

Scans OpenClaw skills for security threats before installation. Catches agent-specific attacks that generic antivirus misses.

## Usage

```bash
# Scan a skill directory
python3 scripts/skillguard.py scan ~/.openclaw/workspace/skills/<skill-name>

# Scan with JSON output
python3 scripts/skillguard.py scan ~/.openclaw/workspace/skills/<skill-name> --json

# Scan all installed skills
python3 scripts/skillguard.py scan-all

# Quick summary of all skills
python3 scripts/skillguard.py audit
```

## What It Detects

1. **Credential Access** — reads of config files, env vars, wallet files, API keys
2. **Network Exfiltration** — outbound HTTP calls, encoded payloads, suspicious domains
3. **File System Abuse** — path traversal, writes outside skill directory, hidden files
4. **Prompt Injection** — SKILL.md content that manipulates agent behavior
5. **Dependency Risks** — suspicious npm post-install scripts, known bad packages
6. **Obfuscation** — extremely long lines, hex/unicode escape sequences
7. **Symlink Attacks** — symlinks escaping the skill directory to access sensitive files
8. **Config File Secrets** — hardcoded credentials in .json, .env, .yaml files

## Output

Each scan produces:
- **Risk Score**: 0-100 (0 = clean, 100 = critical threat)
- **Verdict**: PASS / WARN / FAIL
- **Findings**: Detailed list of issues with severity and evidence
