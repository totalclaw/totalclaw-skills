---
name: "ryandeangraves-advisory-council"
description: "Run the Advisory Council — a multi-perspective market analysis that spawns 5 AI advisors (The Skeptic, The Macro Bull, The Risk Manager, The Technical Analyst, The Contrarian) powered by MiniMax M2.5, then synthesizes their views into one actionable report. Cost: ~$0.006 per run."
description_zh: "运行顾问委员会——一种多视角市场分析，启动5位由MiniMax M2.5驱动的AI顾问（怀疑者、宏观多头、风险经理、技术分析师、逆向投资者），然后将他们的观点综合成一份可操作的报告。成本：每次运行约0.006美元。"
description_ar: "شغّل مجلس الاستشارة — تحليل سوقي متعدد المنظورات يولّد 5 مستشارين بالذكاء الاصطناعي (المتشكك، والثوري الكلي، ومدير المخاطر، والمحلل الفني، والمعارض) مدعومين بـ MiniMax M2.5، ثم يدمج آراءهم في تقرير واحد قابل للتنفيذ. التكلفة: نحو 0.006 دولار لكل تشغيل."
description_ms: "Jalankan Majlis Penasihat — analisis pasaran pelbagai perspektif yang menjana 5 penasihat AI (The Skeptic, The Macro Bull, The Risk Manager, The Technical Analyst, The Contrarian) dikuasakan oleh MiniMax M2.5, kemudian mensintesis pandangan mereka menjadi satu laporan yang boleh diambil tindakan. Kos: ~$0.006 setiap larian."
description_vi: "Chạy Hội đồng Cố vấn — phân tích thị trường đa góc nhìn, khởi tạo 5 cố vấn AI (The Skeptic, The Macro Bull, The Risk Manager, The Technical Analyst, The Contrarian) vận hành bởi MiniMax M2.5, rồi tổng hợp quan điểm của họ thành một báo cáo khả thi. Chi phí: ~$0.006 mỗi lần chạy."
---

# Skill: advisory-council

## CRITICAL RULE — NO FABRICATION
**You MUST actually execute the Python command using your shell/exec tool.** Read the real output. NEVER generate fake advisor analyses, fake synthesis, or simulated council responses. If the script fails, report the actual error to Boss Man.

## Purpose
Run the Advisory Council — a multi-perspective market analysis that spawns 5 AI advisors (The Skeptic, The Macro Bull, The Risk Manager, The Technical Analyst, The Contrarian) powered by MiniMax M2.5, then synthesizes their views into one actionable report. Cost: ~$0.006 per run.

## When to Use
- Boss Man asks "what does the council think?" or "run the advisory council"
- Any request for multi-perspective market analysis
- "Should I buy/sell X?" — run the council for a balanced view
- Morning protocol or end-of-day analysis requests
- Boss Man asks to focus analysis on a specific coin

## Run Full Advisory Council (All Assets)
Fetches live prices for BTC, ETH, XRP, SUI and runs all 5 advisors + synthesis.
```bash
cd ~/clawd && python3 advisory_council.py
```

## Run Focused on a Specific Coin
Runs the full council but focuses analysis on one asset.
```bash
cd ~/clawd && python3 advisory_council.py SUI
```
```bash
cd ~/clawd && python3 advisory_council.py BTC
```

## What the Council Returns
The script prints a formatted report with:
1. Each advisor's 3-5 bullet point analysis (with emoji identifiers)
2. A SYNTHESIS section containing:
   - CONSENSUS — what most advisors agree on
   - DISSENT — notable disagreements
   - VERDICT — Bullish/Bearish/Neutral with confidence level
   - ACTIONS — 2-3 concrete action items with price levels

## The 5 Advisors
| Advisor | Emoji | Bias | Focus |
|---------|-------|------|-------|
| The Skeptic | 🔴 | Bearish | Risk, overvaluation, hype detection |
| The Macro Bull | 🟢 | Bullish | Institutional flows, adoption, cycles |
| The Risk Manager | 🟡 | Neutral | Position sizing, correlation, stop-losses |
| The Technical Analyst | 📊 | Data | RSI, Fibonacci, patterns, price levels |
| The Contrarian | 🔄 | Anti-consensus | Crowded trades, sentiment extremes |

## Rules
- **EXECUTE THE PYTHON COMMAND FOR REAL** — use your shell/exec tool. Never simulate council output.
- The script fetches live prices automatically — no need to fetch prices separately first
- The output is formatted for Telegram markdown — you can send it directly to Boss Man
- If Boss Man asks "what does the council think about SUI?", use the focus argument: `python3 advisory_council.py SUI`
- If the script fails (e.g., MiniMax rate limit), report the actual error
- The council runs all 5 advisors in parallel (~10-15 seconds total)
- Boss Man trusts the council for real decisions — never give him fake analysis

---

## 中文说明

# Skill: advisory-council

## 关键规则 —— 严禁捏造
**你必须使用 shell/exec 工具真实执行该 Python 命令。** 读取真实的输出。绝不生成虚假的顾问分析、虚假的综合结论或模拟的委员会回复。如果脚本执行失败，请将实际错误报告给 Boss Man。

## 目的
运行 Advisory Council（顾问委员会）—— 一种多视角市场分析，会生成 5 位 AI 顾问（The Skeptic、The Macro Bull、The Risk Manager、The Technical Analyst、The Contrarian），由 MiniMax M2.5 驱动，然后将他们的观点综合为一份可执行的报告。成本：每次运行约 $0.006。

## 何时使用
- Boss Man 问 "what does the council think?" 或 "run the advisory council"
- 任何需要多视角市场分析的请求
- "Should I buy/sell X?" —— 运行委员会以获得平衡的观点
- 早盘流程或收盘分析请求
- Boss Man 要求将分析聚焦于某个特定币种

## 运行完整顾问委员会（所有资产）
获取 BTC、ETH、XRP、SUI 的实时价格，并运行全部 5 位顾问 + 综合分析。
```bash
cd ~/clawd && python3 advisory_council.py
```

## 聚焦于特定币种运行
运行完整委员会，但将分析聚焦于单一资产。
```bash
cd ~/clawd && python3 advisory_council.py SUI
```
```bash
cd ~/clawd && python3 advisory_council.py BTC
```

## 委员会返回什么
脚本会打印一份格式化报告，包含：
1. 每位顾问的 3-5 条要点分析（带有 emoji 标识）
2. 一个 SYNTHESIS（综合）部分，包含：
   - CONSENSUS —— 大多数顾问达成一致的内容
   - DISSENT —— 值得注意的分歧
   - VERDICT —— 看涨/看跌/中性，并附带置信度
   - ACTIONS —— 2-3 条带有价格水平的具体行动项

## 5 位顾问
| 顾问 | Emoji | 倾向 | 关注点 |
|---------|-------|------|-------|
| The Skeptic | 🔴 | 看跌 | 风险、估值过高、炒作识别 |
| The Macro Bull | 🟢 | 看涨 | 机构资金流、采用度、周期 |
| The Risk Manager | 🟡 | 中性 | 仓位管理、相关性、止损 |
| The Technical Analyst | 📊 | 数据 | RSI、斐波那契、形态、价格水平 |
| The Contrarian | 🔄 | 反共识 | 拥挤交易、情绪极端 |

## 规则
- **真实执行该 Python 命令** —— 使用你的 shell/exec 工具。绝不模拟委员会输出。
- 脚本会自动获取实时价格 —— 无需事先单独获取价格
- 输出已按 Telegram markdown 格式排版 —— 你可以直接发送给 Boss Man
- 如果 Boss Man 问 "what does the council think about SUI?"，使用聚焦参数：`python3 advisory_council.py SUI`
- 如果脚本执行失败（例如 MiniMax 触发速率限制），请报告实际错误
- 委员会会并行运行全部 5 位顾问（总共约 10-15 秒）
- Boss Man 信赖委员会来做真实决策 —— 绝不要给他虚假分析
