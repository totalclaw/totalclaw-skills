---
name: skill-scanner
description: Scan Clawdbot and MCP skills for malware, spyware, crypto-miners, and malicious code patterns before you install them. Security audit tool that detects data exfiltration, system modification attempts, backdoors, and obfuscation techniques.
description_zh: "在安装 Clawdbot 和 MCP 技能之前，扫描其中是否存在恶意软件、间谍软件、加密货币挖矿程序和恶意代码模式。安全审计工具，可检测数据外泄、系统修改尝试、后门和混淆技术。"
description_ar: "افحص مهارات Clawdbot وMCP بحثًا عن البرمجيات الخبيثة وبرامج التجسس ومعدّنات العملات المشفرة وأنماط الكود الضار قبل تثبيتها. أداة تدقيق أمني تكتشف تسريب البيانات ومحاولات تعديل النظام والأبواب الخلفية وتقنيات التمويه."
description_ms: "Imbas kemahiran Clawdbot dan MCP untuk perisian hasad, perisian pengintip, pelombong kripto dan corak kod berniat jahat sebelum anda memasangnya. Alat audit keselamatan yang mengesan eksfiltrasi data, cubaan pengubahsuaian sistem, pintu belakang dan teknik pengaburan."
description_vi: "Quét skill Clawdbot và MCP để tìm malware, spyware, crypto-miner và các mẫu mã độc trước khi cài đặt. Công cụ kiểm tra bảo mật phát hiện rò rỉ dữ liệu, nỗ lực sửa đổi hệ thống, backdoor và kỹ thuật làm rối mã."
---

# Skill Scanner

Security audit tool for Clawdbot/MCP skills - scans for malware, spyware, crypto-mining, and malicious patterns.

## Capabilities
- Scan skill folders for security threats
- Detect data exfiltration patterns
- Identify system modification attempts
- Catch crypto-mining indicators
- Flag arbitrary code execution risks
- Find backdoors and obfuscation techniques
- Output reports in Markdown or JSON format
- Provide Web UI via Streamlit

## Usage

### Command Line
```bash
python skill_scanner.py /path/to/skill-folder
```

### Within Clawdbot
```
"Scan the [skill-name] skill for security issues using skill-scanner"
"Use skill-scanner to check the youtube-watcher skill"
"Run a security audit on the remotion skill"
```

### Web UI
```bash
pip install streamlit
streamlit run streamlit_ui.py
```

## Requirements
- Python 3.7+
- No additional dependencies (uses Python standard library)
- Streamlit (optional, for Web UI)

## Entry Point
- **CLI:** `skill_scanner.py`
- **Web UI:** `streamlit_ui.py`

## Tags
#security #malware #spyware #crypto-mining #scanner #audit #code-analysis #mcp #clawdbot #agent-skills #safety #threat-detection #vulnerability
