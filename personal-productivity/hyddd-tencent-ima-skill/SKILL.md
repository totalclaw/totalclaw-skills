---
name: ima-agent-skill
description: 控制 IMA (ima.copilot) 桌面应用程序进行 AI 搜索和私人知识检索。
description_en: "Control the IMA (ima.copilot) desktop application for AI search and private knowledge retrieval."
description_ar: "التحكم في تطبيق سطح المكتب IMA (ima.copilot) للبحث بالذكاء الاصطناعي واسترجاع المعرفة الخاصة."
description_ms: "Kawal aplikasi desktop IMA (ima.copilot) untuk carian AI dan capaian pengetahuan peribadi."
description_vi: "Điều khiển ứng dụng máy tính IMA (ima.copilot) để tìm kiếm AI và truy xuất kiến thức riêng tư."

---

# IMA Skill

Control the **IMA (ima.copilot)** desktop application for AI search and private knowledge retrieval.

## Tools

### ima_search
Launches IMA and performs a search. Supports "Private Knowledge Base" mode via special tags.

- **query** (required): The search query. Prefix with `@个人知识库` or `@knowledge` to search your private knowledge base (requires `config.json`).
- **autoclose** (optional): "true" to close the app after searching. Default: "false".

**Implementation:**
```bash
/usr/bin/python3 /opt/homebrew/lib/node_modules/clawdbot/skills/ima/scripts/ima.py "{query}" --autoclose="{autoclose}"
```

## Configuration

To enable private knowledge base search, you must providing your `knowledge_id`.
The script looks for config in:
1. `~/.clawd_ima_config.json`
2. `skills/ima/config.json`

**Format:**
```json
{
  "knowledge_id": "your_id_string"
}
```

## Examples

- **Public:** `clawdbot ima_search query="DeepSeek analysis"`
- **Private:** `clawdbot ima_search query="@knowledge project update"`
