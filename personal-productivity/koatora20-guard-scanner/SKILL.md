---
name: guard-scanner
description: |
  AI 代理技能的安全扫描器和运行时防护。跨 35 个类别的 358 个静态威胁模式 + 27 个运行时检查（5 个防御层）。在扫描技能目录是否存在安全威胁、审核 npm/GitHub/ClawHub 资产是否泄露凭证、在开发期间运行实时文件监视、将安全检查集成到 CI/CD 管道 (SARIF/JSON)、设置 MCP 服务器以进行编辑器集成扫描（Cursor、Windsurf、Claude Code、OpenClaw）或通过 OpenClaw v2026.3.8 before_tool_call 挂钩调用运行时防护工具时使用。单一依赖（ws）。麻省理工学院许可。
description_en: "Security scanner and runtime guard for AI agent skills. 358 static threat patterns across 35 categories + 27 runtime checks (5 defense layers). Use when scanning skill directories for security threats, auditing npm/GitHub/ClawHub assets for leaked credentials, running live file watching during development, integrating security checks into CI/CD pipelines (SARIF/JSON), setting up an MCP server for editor-integrated scanning (Cursor, Windsurf, Claude Code, OpenClaw), or invoking runtime guard tools via the OpenClaw v2026.3.8 before_tool_call hook. Single dependency (ws). MIT licensed."
description_ar: "ماسح أمان وحماية وقت تشغيل لمهارات وكلاء الذكاء الاصطناعي. 358 نمط تهديد ثابتًا عبر 35 فئة + 27 فحصًا لوقت التشغيل (5 طبقات دفاع). يُستخدم عند فحص أدلة المهارات بحثًا عن تهديدات أمنية، أو تدقيق أصول npm/GitHub/ClawHub بحثًا عن تسريب بيانات اعتماد، أو تشغيل مراقبة ملفات حية أثناء التطوير، أو دمج فحوصات الأمان في خطوط CI/CD (SARIF/JSON)، أو إعداد خادم MCP لفحص تكامل المحرر (Cursor وWindsurf و Claude Code و OpenClaw)، أو استدعاء أدوات حماية وقت التشغيل عبر خطاف before_tool_call في OpenClaw v2026.3.8. اعتماد واحد (ws). رخصة MIT."
description_ms: "Pengimbas keselamatan dan perlindungan masa jalan untuk Kemahiran Ejen AI. 358 corak ancaman statik merentas 35 kategori + 27 pemeriksaan masa jalan (5 lapisan pertahanan). Gunakan semasa mengimbas direktori Kemahiran untuk ancaman keselamatan, mengaudit aset npm/GitHub/ClawHub untuk kebocoran kelayakan, menjalankan pemantauan fail langsung semasa pembangunan, menyepadukan semakan keselamatan ke dalam saluran CI/CD (SARIF/JSON), memulakan pelayan Tetapan MCP untuk imbasan integrasi editor (Cursor, Windsurf, Claude Code, OpenClaw) atau memanggil alat perlindungan masa jalan melalui cangkuk before_tool_call OpenClaw v2026.3.8. Satu kebergantungan (ws). Lesen MIT."
description_vi: "Trình quét bảo mật và bảo vệ thời gian chạy cho Kỹ năng của tác nhân AI. 358 mẫu mối đe dọa tĩnh trên 35 danh mục + 27 kiểm tra thời gian chạy (5 lớp phòng thủ). Dùng khi quét thư mục Kỹ năng để tìm mối đe dọa bảo mật, kiểm tra tài sản npm/GitHub/ClawHub có rò rỉ thông tin xác thực, chạy giám sát tệp thời gian thực trong quá trình phát triển, tích hợp kiểm tra bảo mật vào đường ống CI/CD (SARIF/JSON), Cài đặt máy chủ MCP để quét tích hợp trình soạn thảo (Cursor, Windsurf, Claude Code, OpenClaw) hoặc gọi công cụ bảo vệ thời gian chạy qua hook before_tool_call của OpenClaw v2026.3.8. Phụ thuộc đơn (ws). Giấy phép MIT."
license: MIT
metadata: {"openclaw": {"requires": {"bins": ["node"]}}}
---

# guard-scanner

Scan AI agent skills for 35 categories of threats. Detect prompt injection, identity hijacking, memory poisoning, MCP tool poisoning, supply chain attacks, and 27 more threat classes that traditional security tools miss.

## Quick Start

```bash
# Scan a skill directory
npx -y @guava-parity/guard-scanner ./my-skills/ --verbose

# Scan with identity protection
npx -y @guava-parity/guard-scanner ./skills/ --soul-lock --strict
```

## Core Commands

### Scan

```bash
guard-scanner scan <dir>        # Scan directory
guard-scanner scan <dir> -v     # Verbose output
guard-scanner scan <dir> --json # JSON output
guard-scanner scan <dir> --sarif # SARIF for CI/CD
guard-scanner scan <dir> --html # HTML report
```

### Asset Audit

Audit public registries for credential exposure.

```bash
guard-scanner audit npm <username>
guard-scanner audit github <username>
guard-scanner audit clawhub <query>
guard-scanner audit all <username> --verbose
```

### MCP Server

Start as MCP server for IDE integration.

```bash
guard-scanner serve
```

Editor config (Cursor, Windsurf, Claude Code, OpenClaw):

```json
{
  "mcpServers": {
    "guard-scanner": {
      "command": "npx",
      "args": ["-y", "@guava-parity/guard-scanner", "serve"]
    }
  }
}
```

MCP tools: `scan_skill`, `scan_text`, `check_tool_call`, `audit_assets`, `get_stats`.

### Watch Mode

Monitor skill directories in real-time during development.

```bash
guard-scanner watch ./skills/ --strict --soul-lock
```

### VirusTotal Integration

Combine semantic detection with VirusTotal's 70+ antivirus engines. Optional — guard-scanner works fully without it.

```bash
export VT_API_KEY=your-key
guard-scanner scan ./skills/ --vt-scan
```

## Runtime Guard

The validated OpenClaw surface is the compiled runtime plugin entry (`dist/openclaw-plugin.mjs`) discovered through `package.json > openclaw.extensions` and mounted on `before_tool_call` for OpenClaw `v2026.3.8`.

The `before_tool_call` hook provides 27 runtime checks across 5 defense layers:

| Layer | Focus |
|-------|-------|
| 1. Threat Detection | Reverse shell, curl\|bash, SSRF |
| 2. Trust Defense | SOUL.md tampering, memory injection |
| 3. Safety Judge | Prompt injection in tool arguments |
| 4. Behavioral | No-research execution detection |
| 5. Trust Exploitation | Authority claims, creator bypass |

Modes: `monitor` (log only), `enforce` (block CRITICAL, default), `strict` (block HIGH+).

## Key Flags

| Flag | Effect |
|------|--------|
| `--verbose` / `-v` | Detailed findings with line numbers |
| `--strict` | Lower detection thresholds |
| `--soul-lock` | Enable identity protection patterns |
| `--vt-scan` | Add VirusTotal double-layered check |
| `--json` / `--sarif` / `--html` | Output format |
| `--fail-on-findings` | Exit 1 on findings (CI/CD) |
| `--check-deps` | Scan package.json dependencies |
| `--rules <file>` | Load custom rules JSON |
| `--plugin <file>` | Load plugin module |

## Custom Rules

```javascript
module.exports = {
  name: 'my-plugin',
  patterns: [
    { id: 'MY_01', cat: 'custom', regex: /dangerous_pattern/g, severity: 'HIGH', desc: 'Description', all: true }
  ]
};
```

```bash
guard-scanner ./skills/ --plugin ./my-plugin.js
```

## CI/CD Integration

```yaml
# .github/workflows/security.yml
- name: Scan AI skills
  run: npx -y @guava-parity/guard-scanner ./skills/ --format sarif --fail-on-findings > report.sarif
- uses: github/codeql-action/upload-sarif@v3
  with:
    sarif_file: report.sarif
```

## Threat Categories

35 categories covering OWASP LLM Top 10 + Agentic Security Top 10. See `src/patterns.js` for the full pattern database. Key categories:

- **Prompt Injection** — hidden instructions, invisible Unicode, homoglyphs
- **Identity Hijacking** ⚿ — persona swap, SOUL.md overwrites, memory wipe
- **Memory Poisoning** ⚿ — crafted conversation injection
- **MCP Security** — tool poisoning, SSRF, shadow servers
- **A2A Contagion** — agent-to-agent worm propagation
- **Supply Chain V2** — typosquatting, slopsquatting, lifecycle scripts
- **CVE Patterns** — CVE-2026-2256, 25046, 25253, 25905, 27825

> ⚿ = Requires `--soul-lock` flag
