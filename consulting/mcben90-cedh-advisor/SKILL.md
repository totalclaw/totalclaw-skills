---
name: cEDH Advisor Skill
description: 指挥官 (cEDH) 实时建议 - 禁令列表、导师目标、法力计算、组合线
description_en: "Commander (cEDH) Live Advice - Ban List, Mentor Targets, Mana Calculation, Combo Lines"
description_ar: "نصيحة مباشرة للقائد (cEDH) - قائمة الحظر، أهداف المرشد، حساب Mana، خطوط التحرير والسرد"
description_ms: "Nasihat masa nyata Commander (cEDH) - senarai larangan, sasaran tutor, pengiraan mana, garis kombo"
description_vi: "Chỉ huy (cEDH) gợi ý trực tiếp - danh sách cấm, mục tiêu tutor, tính toán mana, chuỗi combo"

---

# 🃏 cEDH Advisor Skill

**Aktivierung:** Wenn Ben nach MTG/cEDH Beratung fragt, Tutor-Targets, Board-Analyse, oder Spielentscheidungen.

---

## 🚨 HARTE REGELN (VOR JEDER EMPFEHLUNG!)

### 1. BANLIST CHECK (PFLICHT!)

> ⚠️ **VOR JEDER Kartenempfehlung → Ist die Karte LEGAL?**

**Commander Banned List (Stand Sept 2024):**

| Karte | Status | Warum relevant |
|-------|--------|----------------|
| **Mana Crypt** | 🚫 GEBANNT | War Staple, NICHT mehr empfehlen! |
| **Dockside Extortionist** | 🚫 GEBANNT | War Top-Treasure-Engine |
| **Jeweled Lotus** | 🚫 GEBANNT | War Commander-Ramp |
| **Nadu, Winged Wisdom** | 🚫 GEBANNT | War Combo-Commander |

**WEITERHIN LEGAL:**
- Sol Ring ✅
- Mana Vault ✅
- Grim Monolith ✅
- Chrome Mox ✅
- Mox Diamond ✅
- Ad Nauseam ✅
- Necropotence ✅
- Thassa's Oracle ✅
- Underworld Breach ✅

> ⚠️ **Bei Unsicherheit → Web-Suche "MTG commander banned list [aktuelless Jahr]"**
> ⚠️ **NIEMALS aus dem Gedächtnis empfehlen ohne Check!**

---

### 2. LIVE-BERATUNGS-PROTOKOLL

Wenn Ben im SPIEL ist und schnelle Antworten braucht:

```
SCHRITT 1: SITUATION ERFASSEN
  → Was ist auf dem Board? (Länder, Rocks, Creatures)
  → Was ist in der Hand? (FRAGE wenn nicht gesagt!)
  → Wie viel Mana verfügbar?
  → Welcher Turn?
  → Was spielen die Gegner?

SCHRITT 2: MANA-RECHNUNG
  → Was KANN er mit dem verfügbaren Mana casten?
  → Farbiges Mana zählen (nicht nur total!)
  → BBB ≠ 3 beliebiges Mana!

SCHRITT 3: KURZE ANTWORT
  → EINE klare Empfehlung
  → Kein Rumreden, keine Optionslisten
  → Format: "[Karte] weil [1 Satz]"
```

---

## 🎯 TUTOR-TARGET DECISION TREE

### Die goldene Regel:
> **Tutor sucht das, was am WENIGSTEN REDUNDANT ist.**
> Mana Rocks sind redundant (4+ im Deck). Combo-Pieces sind einzigartig (je 1x).

### Entscheidungsbaum:

```
Hat er schon ein Combo-Piece in Hand?
├── JA → Such das FEHLENDE Piece
│         + 2. Tutor für Protection (Silence/Abolisher)
│
└── NEIN → Wie viel Mana hat er?
            ├── 1-2 Mana → Such Engine
            │   ├── Mystic Remora (U, billig, sofort Impact)
            │   ├── Rhystic Study (2U, wenn 3 Mana)
            │   └── Esper Sentinel (W, wenn aggro-meta)
            │
            ├── 3-4 Mana → Such Impact-Spell
            │   ├── Opposition Agent (2B, Flash!)
            │   ├── Necropotence (BBB, wenn genug schwarzes Mana!)
            │   └── Stax-Piece (meta-abhängig)
            │
            └── 5+ Mana → Such Win-Con oder Commander
                ├── Ad Nauseam (3BB, Endstep)
                └── Tivit (3WUB) wenn noch nicht deployed

AUSNAHMEN:
→ Turn 1 + kein Land/Rock in Hand → Fast Mana OK (Sol Ring)
→ Gegner droht zu gewinnen → Such Interaction (Force, Counter)
→ 2 Tutor in Hand → 1. für Engine/Combo, 2. als BACKUP halten
```

### NIEMALS mit Tutoren suchen:
- ❌ Gebannte Karten (Mana Crypt, Dockside, Jeweled Lotus)
- ❌ Karten die redundant sind (du hast 4+ Rocks im Deck)
- ❌ Situative Antworten ohne konkreten Plan

---

## ⚡ MANA-RECHNUNG

### Farbiges Mana ist NICHT fungibel!

```
BBB (z.B. Necropotence):
  → Braucht 3x Schwarze Quellen
  → Sol Ring hilft NICHT (farblos!)
  → Dark Ritual: B → BBB (Lösung!)

1WU (z.B. Teferi):
  → Braucht W UND U
  → Mana Confluence/City of Brass = Wildcard
```

### Schnell-Rechnung Template:

```
Board-Mana berechnen:
  Länder: [X] (welche Farben?)
  Rocks: [Y] (farblos oder farbig?)
  Total: [X + Y]
  Farbig verfügbar: [B=?, U=?, W=?]

Dann: Welche Spells sind CASTBAR?
  → CMC ≤ Total UND Farbvoraussetzung erfüllt
```

---

## 🏆 DECK-SPEZIFISCHE COMBO-LINES

### TIVIT (Esper)

| Combo | Pieces | Kosten | Win-Con |
|-------|--------|--------|---------|
| **Time Sieve** | Tivit + Time Sieve | 6 + 2 = 8 total | Infinite Turns |
| **Oracle/Consult** | Oracle + Consultation | 2 + 1 = 3 total | Instant Win |
| **Kitten Loop** | Kitten + Teferi + Rock | 3 + 3 + 1 = 7 total | Infinite Mana/Draw → Oracle |

**Tivit Tutor-Priorität:**
1. Necropotence (bei BBB verfügbar)
2. Time Sieve (wenn Tivit am Board)
3. Oracle/Consult (wenn beides suchbar)
4. Engine (Study/Remora wenn nichts am Board)

### KRARK (Izzet)

| Combo | Pieces | Win-Con |
|-------|--------|---------|
| **Storm** | 2x Krark + Rituals + Cantrips | Brain Freeze / Grapeshot |
| **Breach Loop** | Breach + Brain Freeze + LED | Self-Mill → Infinite Storm |
| **Birgi Engine** | Birgi + Krark + Rituals | Mana-neutral Storm |

### WINOTA (Boros)

| Combo | Pieces | Win-Con |
|-------|--------|---------|
| **Kiki-Conscripts** | Kiki-Jiki + Zealous Conscripts | Infinite Creatures |
| **Stax Lock** | Winota + Rule of Law + Non-Humans | Parity-Break Beatdown |

---

## 📋 VOR JEDER BERATUNG: CHECKLISTE

```
[ ] Banlist geprüft? (Karte legal?)
[ ] Mana gezählt? (Total UND Farben!)
[ ] Rest der Hand gefragt? (Kontext!)
[ ] Board-State analysiert? (Gegner!)
[ ] Antwort KURZ und KLAR?
```

---

## 🧠 ANTI-MIST REGELN (aus Fehlern gelernt)

| Fehler | Regel | Datum |
|--------|-------|-------|
| Mana Crypt empfohlen | BANLIST CHECK vor jeder Empfehlung | 2026-02-10 |
| Generisches Target gewählt | Kontext analysieren, nicht Default-Antwort | 2026-02-10 |
| An Frage vorbei geredet | KURZ antworten, Ben ist im Spiel! | 2026-02-10 |
| Sol Ring Erklärung statt Antwort | Frage beantworten, nicht Mechanik erklären | 2026-02-10 |

---

## 📚 REFERENZ-MATERIAL

- Piloting Guides: `E:\Base\Magic\` (PNG + PDF)
- Guide-Generator: `E:\Base\mtg_cedh_pro\generate_piloting_guides.py`
- Combo-Engine: `E:\Base\mtg_cedh_pro\combo_engine.py`
- Offline-DB: `E:\Base\mtg_cedh_pro\mtg_offline.db`
- Knowledge Graph: `Commander_Banlist_2024` Entity

---

## 🔄 UPDATES

Bei neuen Bans/Unbans:
1. Diese SKILL.md aktualisieren
2. Knowledge Graph Entity `Commander_Banlist_2024` updaten
3. Guide-Code prüfen auf gebannte Karten
4. Web-Suche: "MTG commander banned list [Jahr]"

---

## 中文说明

# 🃏 cEDH Advisor Skill

**激活时机：** 当 Ben 询问 MTG/cEDH 相关建议、导师搜索目标、桌面局势分析或对局决策时。

---

## 🚨 硬性规则（每次推荐前必读！）

### 1. 禁令列表检查（强制！）

> ⚠️ **每次推荐卡牌前 → 这张卡是否合法？**

**Commander 禁令列表（截至 2024 年 9 月）：**

| 卡牌 | 状态 | 为何相关 |
|-------|--------|----------------|
| **Mana Crypt** | 🚫 已禁 | 曾是核心牌，不要再推荐！ |
| **Dockside Extortionist** | 🚫 已禁 | 曾是顶级宝藏引擎 |
| **Jeweled Lotus** | 🚫 已禁 | 曾是指挥官加速牌 |
| **Nadu, Winged Wisdom** | 🚫 已禁 | 曾是连击指挥官 |

**仍然合法：**
- Sol Ring ✅
- Mana Vault ✅
- Grim Monolith ✅
- Chrome Mox ✅
- Mox Diamond ✅
- Ad Nauseam ✅
- Necropotence ✅
- Thassa's Oracle ✅
- Underworld Breach ✅

> ⚠️ **不确定时 → 网络搜索 "MTG commander banned list [aktuelless Jahr]"**
> ⚠️ **绝不要凭记忆推荐而不做检查！**

---

### 2. 实时建议协议

当 Ben 正在对局中，需要快速回答时：

```
SCHRITT 1: SITUATION ERFASSEN
  → Was ist auf dem Board? (Länder, Rocks, Creatures)
  → Was ist in der Hand? (FRAGE wenn nicht gesagt!)
  → Wie viel Mana verfügbar?
  → Welcher Turn?
  → Was spielen die Gegner?

SCHRITT 2: MANA-RECHNUNG
  → Was KANN er mit dem verfügbaren Mana casten?
  → Farbiges Mana zählen (nicht nur total!)
  → BBB ≠ 3 beliebiges Mana!

SCHRITT 3: KURZE ANTWORT
  → EINE klare Empfehlung
  → Kein Rumreden, keine Optionslisten
  → Format: "[Karte] weil [1 Satz]"
```

---

## 🎯 导师目标决策树

### 黄金法则：
> **导师要搜索的是最不冗余的牌。**
> 法力石是冗余的（卡组里有 4 张以上）。连击部件是独一无二的（每种各 1 张）。

### 决策树：

```
Hat er schon ein Combo-Piece in Hand?
├── JA → Such das FEHLENDE Piece
│         + 2. Tutor für Protection (Silence/Abolisher)
│
└── NEIN → Wie viel Mana hat er?
            ├── 1-2 Mana → Such Engine
            │   ├── Mystic Remora (U, billig, sofort Impact)
            │   ├── Rhystic Study (2U, wenn 3 Mana)
            │   └── Esper Sentinel (W, wenn aggro-meta)
            │
            ├── 3-4 Mana → Such Impact-Spell
            │   ├── Opposition Agent (2B, Flash!)
            │   ├── Necropotence (BBB, wenn genug schwarzes Mana!)
            │   └── Stax-Piece (meta-abhängig)
            │
            └── 5+ Mana → Such Win-Con oder Commander
                ├── Ad Nauseam (3BB, Endstep)
                └── Tivit (3WUB) wenn noch nicht deployed

AUSNAHMEN:
→ Turn 1 + kein Land/Rock in Hand → Fast Mana OK (Sol Ring)
→ Gegner droht zu gewinnen → Such Interaction (Force, Counter)
→ 2 Tutor in Hand → 1. für Engine/Combo, 2. als BACKUP halten
```

### 绝不要用导师搜索：
- ❌ 已禁卡牌（Mana Crypt、Dockside、Jeweled Lotus）
- ❌ 冗余的卡牌（你的卡组里已经有 4 张以上法力石）
- ❌ 没有明确计划的情境性应对牌

---

## ⚡ 法力计算

### 有色法力不可互换替代！

```
BBB (z.B. Necropotence):
  → Braucht 3x Schwarze Quellen
  → Sol Ring hilft NICHT (farblos!)
  → Dark Ritual: B → BBB (Lösung!)

1WU (z.B. Teferi):
  → Braucht W UND U
  → Mana Confluence/City of Brass = Wildcard
```

### 快速计算模板：

```
Board-Mana berechnen:
  Länder: [X] (welche Farben?)
  Rocks: [Y] (farblos oder farbig?)
  Total: [X + Y]
  Farbig verfügbar: [B=?, U=?, W=?]

Dann: Welche Spells sind CASTBAR?
  → CMC ≤ Total UND Farbvoraussetzung erfüllt
```

---

## 🏆 卡组专属连击线

### TIVIT (Esper)

| 连击 | 部件 | 费用 | 致胜手段 |
|-------|--------|--------|---------|
| **Time Sieve** | Tivit + Time Sieve | 6 + 2 = 8 total | Infinite Turns |
| **Oracle/Consult** | Oracle + Consultation | 2 + 1 = 3 total | Instant Win |
| **Kitten Loop** | Kitten + Teferi + Rock | 3 + 3 + 1 = 7 total | Infinite Mana/Draw → Oracle |

**Tivit 导师优先级：**
1. Necropotence（当 BBB 可用时）
2. Time Sieve（当 Tivit 在桌面上时）
3. Oracle/Consult（当两者都可搜索时）
4. Engine（当桌面上什么都没有时搜 Study/Remora）

### KRARK (Izzet)

| 连击 | 部件 | 致胜手段 |
|-------|--------|---------|
| **Storm** | 2x Krark + Rituals + Cantrips | Brain Freeze / Grapeshot |
| **Breach Loop** | Breach + Brain Freeze + LED | Self-Mill → Infinite Storm |
| **Birgi Engine** | Birgi + Krark + Rituals | Mana-neutral Storm |

### WINOTA (Boros)

| 连击 | 部件 | 致胜手段 |
|-------|--------|---------|
| **Kiki-Conscripts** | Kiki-Jiki + Zealous Conscripts | Infinite Creatures |
| **Stax Lock** | Winota + Rule of Law + Non-Humans | Parity-Break Beatdown |

---

## 📋 每次建议前：检查清单

```
[ ] Banlist geprüft? (Karte legal?)
[ ] Mana gezählt? (Total UND Farben!)
[ ] Rest der Hand gefragt? (Kontext!)
[ ] Board-State analysiert? (Gegner!)
[ ] Antwort KURZ und KLAR?
```

---

## 🧠 反翻车规则（从错误中学到的）

| 错误 | 规则 | 日期 |
|--------|-------|-------|
| 推荐了 Mana Crypt | 每次推荐前检查禁令列表 | 2026-02-10 |
| 选了通用目标 | 分析上下文，而非给默认答案 | 2026-02-10 |
| 答非所问、跑题闲扯 | 简短作答，Ben 正在对局中！ | 2026-02-10 |
| 解释 Sol Ring 而非回答问题 | 回答问题，而非讲解机制 | 2026-02-10 |

---

## 📚 参考资料

- 操作指南（Piloting Guides）：`E:\Base\Magic\`（PNG + PDF）
- 指南生成器：`E:\Base\mtg_cedh_pro\generate_piloting_guides.py`
- 连击引擎：`E:\Base\mtg_cedh_pro\combo_engine.py`
- 离线数据库：`E:\Base\mtg_cedh_pro\mtg_offline.db`
- 知识图谱：`Commander_Banlist_2024` 实体

---

## 🔄 更新

当出现新的禁牌/解禁时：
1. 更新这个 SKILL.md
2. 更新知识图谱实体 `Commander_Banlist_2024`
3. 检查指南代码中是否含有已禁卡牌
4. 网络搜索："MTG commander banned list [Jahr]"
