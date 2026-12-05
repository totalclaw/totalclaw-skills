---
name: token-counter
description: 通过类别、客户端、模型和工具属性跟踪和分析主会话、cron 会话和子代理会话中的 OpenClaw 令牌使用情况。当用户询问代币花在哪里、想要每日/每周代币报告、需要每个会话深入分析或正在计划代币成本优化并需要来自记录数据的证据时使用。
description_en: "Track and analyze OpenClaw token usage in master Session, cron Session, and subagent Session via category, client, model, and tool properties. Used when users ask where tokens are spent, want daily/weekly token reports, need in-depth analysis of each Session or are planning token cost optimization and need evidence from logged data."
description_ar: "تتبع وتحليل استخدام الرمز المميز OpenClaw في الجلسة الرئيسية وجلسات cron وجلسات الوكلاء الفرعيين عبر خصائص الفئة والعميل والنموذج والأداة. يُستخدم عندما يسأل المستخدمون عن مكان إنفاق الرموز المميزة، أو يريدون تقارير يومية/أسبوعية عن الرموز المميزة، أو يحتاجون إلى تحليل متعمق لكل جلسة أو يخططون لتحسين تكلفة الرموز المميزة ويحتاجون إلى أدلة من البيانات المسجلة."
description_ms: "Jejak dan analisis penggunaan token OpenClaw merentas Sesi utama, cron Sesi dan Sesi subagen mengikut kategori, klien, model dan atribut alat. Gunakan apabila pengguna bertanya ke mana token dibelanjakan, mahukan laporan token harian/mingguan, perlukan analisis mendalam setiap Sesi atau sedang merancang pengoptimuman kos token dan memerlukan bukti daripada data yang direkodkan."
description_vi: "Theo dõi và phân tích mức sử dụng token OpenClaw trong Phiên chính, cron Phiên và Phiên phụ theo danh mục, ứng dụng khách, mô hình và thuộc tính công cụ. Sử dụng khi người dùng hỏi token được chi ở đâu, muốn báo cáo token hàng ngày/hàng tuần, cần phân tích chuyên sâu từng Phiên hoặc đang lập kế hoạch tối ưu chi phí token và cần bằng chứng từ dữ liệu đã ghi."

---

# Token Counter

## Overview

Use this skill to produce token usage reports from local OpenClaw data. It parses session transcripts (`.jsonl`), session metadata, and cron definitions, then reports usage by category, client, tool, model, and top token consumers.

## Quick Start

Run:

```bash
$OPENCLAW_SKILLS_DIR/token-counter/scripts/token-counter --period 7d
```

## Common Commands

1) Basic report:

```bash
$OPENCLAW_SKILLS_DIR/token-counter/scripts/token-counter --period 7d
```

2) Focus on selected breakdowns:

```bash
$OPENCLAW_SKILLS_DIR/token-counter/scripts/token-counter \
  --period 1d \
  --breakdown tools,category,client
```

3) Analyze one session:

```bash
$OPENCLAW_SKILLS_DIR/token-counter/scripts/token-counter \
  --session agent:main:cron:d3d76f7a-7090-41c3-bb19-e2324093f9b1
```

4) Export JSON:

```bash
$OPENCLAW_SKILLS_DIR/token-counter/scripts/token-counter \
  --period 30d \
  --format json \
  --output $OPENCLAW_WORKSPACE/token-usage/token-usage-30d.json
```

5) Persist daily snapshot:

```bash
$OPENCLAW_SKILLS_DIR/token-counter/scripts/token-counter \
  --period 1d \
  --save
```

This writes JSON to:
`$OPENCLAW_WORKSPACE/token-usage/daily/YYYY-MM-DD.json`

## Defaults and Data Sources

- Sessions index: `$OPENCLAW_DATA_DIR/agents/main/sessions/sessions.json`
- Session transcripts: `$OPENCLAW_DATA_DIR/agents/main/sessions/*.jsonl`
- Cron definitions: `$OPENCLAW_DATA_DIR/cron/jobs.json`

The parser reads assistant `usage` fields for token counts and uses tool-call records for attribution.

## Notes on Attribution

- Tool token attribution is heuristic: assistant-message tokens are split across tool calls in that message.
- Session `totalTokens` may come from either session index metadata or transcript usage sums (max is used).
- Client detection is rules-based (`personal`, `bonsai`, `mixed`, `unknown`) using path/domain/email markers.

## Validation

Run:

```bash
python3 $OPENCLAW_SKILLS_DIR/skill-creator/scripts/quick_validate.py \
  $OPENCLAW_SKILLS_DIR/token-counter
```

## References

See:
- `references/classification-rules.md` for category/client detection logic and keyword mapping.
