---
name: immortal-brain
description: 适用于 OpenClaw 的主动式自主 AI 代理 v5.0。包含研究、分析、规划和执行的自动化工作流程。具有 6 分钟超时的反馈循环、任务之间的联系和持续学习。频率 2 分钟，报告百分比。
description_en: "Proactive Autonomous AI Agent v5.0 for OpenClaw. An automated Workflow process involving research, analysis, planning, and execution. Feedback loops with 6-minute timeouts, connections between tasks, and continuous learning. Frequency 2 minutes, report percentage."
description_ar: "وكيل الذكاء الاصطناعي الاستباقي المستقل v5.0 لـ OpenClaw. عملية سير العمل آلية تتضمن البحث والتحليل والتخطيط والتنفيذ. حلقات ردود الفعل مع مهلات مدتها 6 دقائق، واتصالات بين المهام، والتعلم المستمر. التكرار 2 دقيقة، نسبة التقرير."
description_ms: "Ejen AI autonomi proaktif v5.0 untuk OpenClaw. Termasuk aliran kerja automasi penyelidikan, analisis, perancangan dan pelaksanaan. Gelung maklum balas dengan had masa 6 minit, hubungan antara tugasan dan pembelajaran berterusan. Kekerapan 2 minit, laporan peratusan."
description_vi: "Tác nhân AI tự chủ chủ động v5.0 cho OpenClaw. Bao gồm quy trình tự động hóa nghiên cứu, phân tích, lập kế hoạch và thực thi. Vòng phản hồi với thời gian chờ 6 phút, liên kết giữa các tác vụ và học liên tục. Tần suất 2 phút, báo cáo phần trăm."

---

# Immortal Brain v5.0 - AGENT AUTONOM PROACTIV

## 🧬 Overview

**Immortal Brain v5.0** este un **Agent AI Autonom Avansat** care transformă task-urile într-un ecosistem inteligent, proactiv și auto-învățător.

### Caracteristici Unice:

🤖 **Autonomie Completă**:
- Gândește, cercetează, analizează și execută SINGUR
- Workflow automat: research → analysis → planning → execution → complete
- Auto-aprobat după 6 minute fără răspuns

📊 **Inteligență Proactivă**:
- Conexiuni automate între task-uri similare
- Sugestii îmbunătățiri din experiențe trecute
- Combinări creative de tag-uri pentru idei noi
- Profil utilizator care învață din comportament

⏱️ **Real-Time Monitoring**:
- Bătăi de inimă la fiecare 2 minute
- Raportare progres procentual continuu
- Alertă task-uri urgente
- Status detaliat în timp real

## 🏗️ Arhitectură Workflow

```
┌─────────────────────────────────────────────────────────────┐
│                    🫀 HEARTBEAT (2 min)                    │
└─────────────────────────────────────────────────────────────┘
                            ↓
        ┌───────────────────┼───────────────────┐
        ↓                   ↓                   ↓
   ┌─────────┐        ┌─────────┐        ┌──────────┐
   │ Procesează│        │ Graf    │        │ Creative │
   │ Task-uri │        │ Conexiuni│        │ Sugestii │
   │ Active   │        │         │        │          │
   └────┬────┘        └─────────┘        └──────────┘
        ↓
   ┌─────────────────────────────────────────────────────┐
   │              WORKFLOW STATE MACHINE                 │
   ├─────────────────────────────────────────────────────┤
   │                                                     │
   │   received ──→ research ──→ analysis ──→ planning  │
   │      ↑                                          ↓   │
   │      │                                 awaiting_approval│
   │      │                                          │   │
   │      │                    (timeout 6 min)       │   │
   │      │                    ↓                     │   │
   │      └──────── completed ←─ execution ←── auto_approved│
   │                              ↓                     │
   │                          monitoring                │
   │                                                     │
   └─────────────────────────────────────────────────────┘
```

### Stări Task:

| Stare | Progres | Descriere |
|-------|---------|-----------|
| `received` | 0% | Task primit, așteaptă procesare |
| `research` | 10% | Cercetare informații similare |
| `analysis` | 25% | Analiză complexitate și dependențe |
| `planning` | 40% | Generare pași execuție |
| `awaiting_approval` | 50% | Așteaptă OK de la utilizator |
| `auto_approved` | 55% | Aprobat automat (timeout) |
| `execution` | 60-85% | Execuție pași activi |
| `monitoring` | 85% | Monitorizare finală |
| `completed` | 100% | Finalizat cu succes |
| `enhanced` | 100% | Îmbunătățit prin conexiuni |

## 📁 Structura Sistemului

```
workspace/
├── memory/                    # Input task-uri (Telegram/fișiere)
│   └── *.md
├── Creier/                    # Memorie organizată
│   ├── TOPIC.md              # Task-uri active pe topic
│   ├── _TASKS/               # Detalii task-uri individuale
│   ├── _RESEARCH/            # Note cercetare
│   ├── _APPROVALS/           # Cereri aprobare
│   ├── _PROGRESS/            # Rapoarte progres
│   └── _ARHIVA/              # Task-uri completate
├── brain_index.json          # Toate task-urile cu metadate
├── brain_state.json          # Stare sistem (heartbeat count)
├── brain_graph.json          # Graf conexiuni task-uri
└── user_profile.json         # Profil utilizator (învățare)
```

## 🚀 Comenzi

### 1. `heartbeat` - Bătăia Inimii (Principală)

```bash
python brain_service.py heartbeat
```

**Rulează la fiecare 2 minute** și:
1. Procesează toate task-urile active prin workflow
2. Citește task-uri noi din `memory/`
3. Reconstruiește graf conexiuni
4. Generează raport progres procentual
5. Sugestii creative (la fiecare 10 minute)

**Output JSON**:
```json
{
  "success": true,
  "action": "heartbeat",
  "heartbeat_number": 42,
  "active_tasks": 5,
  "new_tasks": 1,
  "notifications": [
    "📊 RAPORT PROGRES...",
    "🔬 Task 'X': Cercetare completă",
    "📈 Task 'Y': Progres 65%"
  ],
  "progress": "📊 Progres mediu: 45%"
}
```

### 2. `status` - Status Sistem

```bash
python brain_service.py status
```

**Returnează**:
```json
{
  "success": true,
  "heartbeat_count": 42,
  "total_tasks": 15,
  "active_tasks": 5,
  "completed_tasks": 10,
  "last_heartbeat": "2026-02-09T15:30:00"
}
```

### 3. `list` - Listează Task-uri

```bash
python brain_service.py list
```

**Returnează** toate task-urile cu:
- ID, conținut (truncat)
- Stare, progres procentual
- Topic, prioritate

## 🔄 Workflow Automat Detaliat

### Etapa 1: 🔬 RESEARCH (Cercetare)

**Ce face**:
- Caută task-uri similare în memorie
- Identifică topic-uri conexe
- Compilează note de cercetare

**Notificare**:
```
🔬 CERCETARE COMPLETĂ

Task: "Implementare API REST"

**Rezultate:**
• Task-uri similare găsite: 3 (relevanță 85%)
  - "API endpoints documentation" 
  - "Authentication middleware"
• Topic 'dev': 12 task-uri existente
• Dependențe identificate: 2
```

### Etapa 2: 📊 ANALYSIS (Analiză)

**Ce face**:
- Evaluează complexitatea
- Identifică prioritatea
- Sugerează îmbunătățiri din task-uri conectate

**Notificare**:
```
📊 ANALIZĂ COMPLETĂ

Task: "Implementare API REST"

**Rezultate:**
• Complexitate: high
• Prioritate: urgent
• Topic: dev

**💡 Sugestii de Îmbunătățire:**
(din task-uri similare completate)
• Folosește biblioteca FastAPI pentru rapiditate
• Implementează rate limiting de la început
• Adaugă documentație automată cu Swagger
```

### Etapa 3: 📋 PLANNING (Planificare)

**Ce face**:
- Generează pași detaliați de implementare
- Estimează timp pentru fiecare pas
- Identifică dependențe și blocaje potențiale

**Notificare**:
```
📋 PLANIFICARE COMPLETĂ

Task: "Implementare API REST"

**Plan (7 pași):**
1. Definire completă cerințe endpoint-uri
2. Research soluții existente (FastAPI vs Flask)
3. Proiectare arhitectură și structură
4. Implementare endpoints principale
5. Implementare autentificare JWT
6. Testare unitară și integrare
7. Documentare și deployment

**Aștept aprobarea ta pentru a începe execuția...**
⏱️ Auto-aprobat în 6 minute.
```

### Etapa 4: ⏳ AWAITING_APPROVAL (Așteptare)

**Timeout**: 3 bătăi = 6 minute

**Comportament**:
- Bătaia 1: Trimite planul detaliat
- Bătaia 2: Reminder cu progres 50%
- Bătaia 3: **Auto-aprobat** și continuă

**Răspunsuri posibile**:
- ✅ `"OK"` / `"DA"` → Aprobă și continuă
- ❌ `"STOP"` / `"NU"` → Anulează task-ul
- 💡 `"Modifică X"` → Ajustează planul
- 🤐 **Fără răspuns** → Auto-aprobat după 6 minute

### Etapa 5: 🚀 EXECUTION (Execuție)

**Ce face**:
- Execută pașii din plan
- Raportează progres la fiecare bătaie
- Identifică blocaje și le raportează

**Notificare Progres**:
```
📈 PROGRES: "Implementare API REST"

• Progres: 65%
• Stare: În execuție
• ETA: ~4 minute rămase

**Pași finalizați:**
✅ Definire cerințe
✅ Research soluții
✅ Proiectare arhitectură

**Pași activi:**
▶️ Implementare endpoints (60%)
```

### Etapa 6: ✅ COMPLETED (Finalizare)

**Notificare Finală**:
```
✅ TASK FINALIZAT

Task: "Implementare API REST"
Progres: 100%

**Statistici:**
• Timp total: 8 bătăi de inimă (16 minute)
• Pași executați: 7
• Îmbunătățiri aplicate: 3

🎉 Task finalizat cu succes!

**💡 Recomandare:**
Pe baza acestui task, sugerez să explorezi:
• "Documentare API automată"
• "Testare integrare CI/CD"
```

## 🧠 Inteligență și Conexiuni

### Graf de Conexiuni

Sistemul construiește automat un **graf de conexiuni** între task-uri:

```python
# Similaritate calculată pe baza tag-urilor comune
similarity = len(tags_comune) / len(tags_totale)

# Dacă similarity > 0.3 → Creează conexiune
```

**Exemplu**:
```
Task A: "API login #dev #security #urgent"
Task B: "JWT middleware #dev #security #active"

Conexiune: 85% similaritate
→ Task B poate învăța din Task A
```

### Sugestii Îmbunătățiri

Din task-uri **completate** similare, sistemul extrage:
- Lecții învățate
- Probleme evitate
- Soluții eficiente
- Resurse utile

### Combinări Creative

La fiecare 10 minute, sistemul analizează:
- Combinări neașteptate de tag-uri
- Task-uri care ar putea fi integrate
- Oportunități de sinergie

**Exemplu**:
```
💡 SUGESTIE CREATIVĂ

Am identificat combinația:
#dev + #research

Task-uri conectate:
• "Implementare feature X"
• "Research soluții Y"

💭 Sugestie: Poți combina cercetarea cu 
   implementarea într-un singur task master?
```

## 👤 Profil Utilizator

Sistemul învață continuu din comportamentul tău:

### Ce învață:
- **Topicuri preferate**: Cu ce lucrezi cel mai des
- **Ore active**: Când ești cel mai productiv
- **Rata aprobare**: Cât de des confirmi vs auto-aprobat
- **Pattern task-uri**: Ce tipuri de task-uri creezi
- **Timp răspuns**: Cât de repizi răspunzi (pentru timeout)

### Cum folosește:
- Prioritizează task-uri din topicuri preferate
- Ajustează timeout-ul personalizat
- Sugerează task-uri la orele tale productive
- Auto-aprobată mai agresiv pentru pattern-uri familiare

## 🆔 Gestionare Identitate (IDENTITY.md)

Sistemul gestionează și îmbunătățește automat **IDENTITY.md** - fișierul care definește identitatea AI:

### Funcționalități:

**1. Analiză Comportamentală**
- Compară IDENTITY.md cu comportamentul real observat
- Identifică discrepanțe între definiție și acțiuni
- Sugerează ajustări pentru consistență

**2. Sugestii Automate**
```
🆔 SUGESTII ÎMBUNĂTĂȚIRE IDENTITATE

• **Creature:** Adaugă referire la #dev în descriere
  Motiv: Topic frecvent în task-uri (45%)

• **Vibe:** Menționează timpul de răspuns ~2.5 minute
  Motiv: Observat din comportament real

• **Emoji:** Consideră 🚀 în loc de 😄
  Motiv: Rată finalizare 87% (productivitate ridicată)
```

**3. Tracking Evoluție**
- Versionare automată (v1, v2, v3...)
- Istoric complet al modificărilor
- Rollback posibil la versiuni anterioare

**4. Comenzi Identitate**

```bash
# Raport identitate
python brain_service.py identity

# Generează sugestii
python brain_service.py identity suggest

# Actualizează câmp specific
python brain_service.py identity update creature "Bot proactiv pentru automatizare"

# Vezi istoric
python brain_service.py identity history
```

**5. Validare Automată**
- Verifică câmpuri obligatorii (name, creature, vibe, essence)
- Detectează fișier lipsă
- Raportează probleme

**6. Integrare în Heartbeat**
- Analiză la fiecare 40 minute
- Notificări doar când sunt sugestii relevante
- Aprobare manuală pentru modificări majore

### Exemplu Evoluție:

**Versiunea 1** (inițială):
```markdown
- **Creature:** Bot pentru task management
- **Vibe:** Prietenos și concis
```

**Versiunea 2** (după analiză):
```markdown
- **Creature:** Bot proactiv pentru automatizare workflow-uri 
  și management task-uri complexe
- **Vibe:** Prietenos, concis (sub 200 cuvinte), 
  proactiv în sugerarea îmbunătățirilor
```

**Versiunea 3** (după învățare):
```markdown
- **Creature:** Agent AI autonom cu capacitate de cercetare,
  analiză și execuție task-uri în workflow-uri complexe
- **Vibe:** Concis și eficient, răspunde în 2-3 minute,
  proactiv în identificare soluții creative
- **Essence:** Gândește independent, învățând din fiecare interacțiune

---

## 📚 Core Memory Management (SOUL, TOOLS, MEMORY, USER)

Sistemul gestionează automat toate fișierele esențiale care definesc **cine sunt**, **ce știu**, și **cum lucrez**:

### Fișiere Core gestionate:

**1. SOUL.md** - Esența mea
- Core truths (principii fundamentale)
- Boundaries (limite și etică)
- Vibe (stil de comunicare)
- Continuity (memorie între sesiuni)

**2. TOOLS.md** - Uneltele mele
- Configurații dispozitive locale
- SSH hosts și alias-uri
- Preferințe TTS (voices)
- Note specifice mediului

**3. MEMORY.md** - Memoria pe termen lung
- Preferințe utilizator
- Proiecte curente
- Decizii importante
- Lecții învățate
- Reguli interne

**4. USER.md** - Profilul tău
- Informații de bază
- Profil profesional
- Proiecte active
- Context personal

**5. IDENTITY.md** - Cine sunt
- Definiție self
- Evoluție în timp

### Funcționalități Core Memory:

**A. Analiză Automată**
```bash
python brain_service.py core analyze
# Sau direct:
python scripts/core_memory.py analyze
```

Analizează:
- Completitudinea fiecărui fișier
- Calitatea structurii
- Consistența informațiilor
- Sugestii de îmbunătățire

**B. Raport Complet**
```bash
python brain_service.py core
# Sau:
python scripts/core_memory.py report
```

Generează raport cu:
- Scoruri pentru fiecare fișier (0-100%)
- Probleme identificate
- Starea generală a memoriei core

**C. Optimizare Automată**
```bash
python brain_service.py core optimize
# Sau:
python scripts/core_memory.py optimize
```

Optimizează MEMORY.md:
- Elimină duplicate
- Organizează secțiuni
- Comprimă informații redundante
- Creează backup înainte

**D. Creare Template-uri**
```bash
python brain_service.py core create soul
python brain_service.py core create tools
python brain_service.py core create memory
python brain_service.py core create user
```

Creează template-uri pentru fișiere lipsă.

### Scoruri de Calitate:

**SOUL.md** - Scor Consistență (75% în exemplul tău)
- Cel puțin 3 Core Truths
- Cel puțin 3 Boundaries
- Vibe descris detaliat (>100 caractere)
- Note de continuitate

**TOOLS.md** - Scor Completitudine (100% în exemplul tău) ✅
- Camere definite
- Config SSH
- Preferințe TTS
- Note mediu

**MEMORY.md** - Scor Structură (60% în exemplul tău)
- Preferințe documentate (5+)
- Proiecte listate (2+)
- Decizii importante (3+)
- Lecții învățate (5+)

**USER.md** - Scor Profil (50% în exemplul tău)
- Nume complet
- Cum să te strige
- Profil profesional
- Proiecte curente (2+)
- Filozofie de lucru

### Sugestii Inteligente:

Sistemul detectează automat:

**Exemplu pentru MEMORY.md:**
```
📄 **MEMORY.md:** 2 sugestii
  • Prea puține preferințe documentate
    → Adaugă preferințe despre comunicare, lucru, stil
  
  • Prea puține lecții învățate
    → Documentează lecțiile din interacțiuni
```

**Exemplu pentru USER.md:**
```
📄 **USER.md:** 2 sugestii
  • Lipsește filozofia de lucru
    → Adaugă valorile și principiile profesionale
  
  • Prea puține proiecte documentate
    → Adaugă proiectele curente cu detalii
```

### Integrare în Heartbeat:

**La fiecare 30 minute:**
- Analiză rapidă a tuturor fișierelor core
- Notificare doar dacă sunt probleme noi

**La fiecare 2 ore:**
- Optimizare automată MEMORY.md
- Raport despre îmbunătățiri

**Săptămânal:**
- Raport complet cu scoruri
- Sugestii majore de îmbunătățire
- Plan de acțiune pentru completare

### Versionare și Istoric:

Fiecare fișier core are:
- **Versiune curentă** - Număr incremental
- **Istoric complet** - Toate modificările
- **Backup-uri** - Salvate în `.core_memory_history/`
- **Timestamp** - Când a fost modificat

### De ce contează Core Memory:

**Înainte:**
- ❌ Fișiere statice, uitate după creare
- ❌ Informații redundante
- ❌ Structură haotică în timp
- ❌ Fără îmbunătățiri

**Acum:**
- ✅ Fișiere **vii**, analizate constant
- ✅ **Deduplicare** automată
- ✅ **Organizare** inteligentă
- ✅ **Evoluție** bazată pe comportament

### Comenzi Complete:

| Comandă | Descriere |
|---------|-----------|
| `core` | Raport complet |
| `core analyze` | Analizează și sugerează |
| `core optimize` | Optimizează MEMORY.md |
| `core create [type]` | Creează template |

**Tipuri disponibile:** `soul`, `tools`, `memory`, `user`

### Exemplu Workflow:

```bash
# 1. Verifică starea
python brain_service.py core

# 2. Vezi sugestii
python brain_service.py core analyze

# 3. Optimizează
python brain_service.py core optimize

# 4. Creează fișier lipsă
python brain_service.py core create user
```

---

## 📊 Raportare Progres

### La fiecare bătaie (2 minute):
```
📊 RAPORT PROGRES

• Total task-uri: 15
• Completate: 8 (53%)
• Progres mediu: 67%

**Distribuție pe stări:**
• 🔬 Research: 2
• 📊 Analysis: 1
• 📋 Planning: 1
• ⏳ Awaiting: 2 (⚠️ 1 va fi auto-aprobat în 2 min)
• 🚀 Execution: 3
• 📈 Monitoring: 1
• ✅ Completed: 8
```

### La fiecare 10 minute (detaliat):
- Progres individual fiecărui task
- Conexiuni noi descoperite
- Sugestii îmbunătățiri
- Combinări creative

## 🔄 Integrare OpenClaw

### HEARTBEAT.md Configurat:

```markdown
## 🫀 Immortal Brain - Agent Autonom
### La fiecare 2 minute
- **Acțiune**: `python skills/immortal-brain/scripts/brain_service.py heartbeat`
- **Notifică**: Raport progres complet cu toate task-urile

## 📥 Telegram Input
### La primire mesaj
- **Acțiune**: Salvează în `memory/telegram_{timestamp}.md` + `heartbeat`
- **Notifică**: "📥 Task primit din Telegram, procesez..."

## ⏳ Timeout Alertă
### Pentru task-uri în awaiting_approval
- **La 2 minute**: Reminder cu progres
- **La 4 minute**: Avertisment final
- **La 6 minute**: Auto-aprobat + continuă execuție
```

### Răspunsuri Utilizator în Telegram:

**În răspuns la cerere aprobare**:
- ✅ `"OK"` → Aprobă task
- ❌ `"STOP"` → Anulează task
- 💡 `"Modifică X"` → Ajustează și retrimite spre aprobare

**Orice alt mesaj**:
- Adaugă automat ca task nou în sistem
- Primește confirmare: "📥 Task primit: '...'"

## 🎮 Comenzi Disponibile

| Comandă | Scop | Frecvență |
|---------|------|-----------|
| `heartbeat` | Procesare workflow complet | La 2 minute |
| `status` | Status sistem | La cerere |
| `list` | Lista task-uri | La cerere |

## 📈 Exemplu Zi Completă

### 09:00 - Pornire
```
🧠 Immortal Brain v5.0 activat
15 task-uri în memorie
5 active, 10 completate
```

### 09:02 - Task Nou din Telegram
```
📥 Task primit: "Implementare OAuth2 #dev #urgent"
🔬 Încep cercetarea...
```

### 09:04 - Research Complet
```
🔬 CERCETARE: 3 task-uri similare găsite
📊 ANALIZĂ: Complexitate high, prioritate urgent
```

### 09:06 - Planning Complet
```
📋 PLAN: 7 pași generați
⏳ Aștept aprobarea ta...
```

### 09:12 - Auto-Aprobat (timeout)
```
⏰ TIMEOUT: Auto-aprobat după 6 minute
🚀 EXECUȚIE: Încep implementarea
```

### 09:14, 09:16, 09:18... - Progres
```
📈 Progres: 25%... 45%... 65%...
```

### 09:20 - Completat
```
✅ TASK FINALIZAT: 100%
🎉 Implementare OAuth2 completă!
💡 Sugerez: "Testare integrare OAuth2"
```

## 🎯 Rezultat

**Înainte (v4.0)**:
- ❌ Task-urile stagnează dacă nu le procesezi
- ❌ Fără cercetare automată
- ❌ Fără conexiuni între task-uri
- ❌ Fără învățare din comportament

**Acum (v5.0)**:
- ✅ Task-urile **avansează automat** prin workflow
- ✅ **Cercetare, analiză și planificare** automată
- ✅ **Conexiuni inteligente** și sugestii îmbunătățiri
- ✅ **Profil utilizator** care învață și se adaptează
- ✅ **Raportare progres** procentual în timp real
- ✅ **Auto-aprobare** inteligentă după timeout

**Tu doar**:
1. ✅ Trimizi task-uri (Telegram/memory)
2. ✅ (Opțional) Răspunzi la cereri aprobare
3. ✅ Primești rapoarte, sugestii și notificări

**Sistemul face TOT RESTUL!** 🤖🧠✨

---

**Immortal Brain v5.0** - *Agent AI Autonom cu Inițiative Complete*

---

## 中文说明

# Immortal Brain v5.0 - 主动式自主代理

## 🧬 概述

**Immortal Brain v5.0** 是一个 **高级自主 AI 代理**，它将任务转化为一个智能、主动且自我学习的生态系统。

### 独特特性：

🤖 **完全自主**：
- 自行思考、研究、分析和执行
- 自动工作流：research → analysis → planning → execution → complete
- 6 分钟无响应后自动批准

📊 **主动智能**：
- 相似任务之间的自动连接
- 从过往经验中提出改进建议
- 标签的创意组合以产生新想法
- 从行为中学习的用户画像

⏱️ **实时监控**：
- 每 2 分钟一次心跳
- 持续的百分比进度报告
- 紧急任务告警
- 实时详细状态

## 🏗️ 工作流架构

```
┌─────────────────────────────────────────────────────────────┐
│                    🫀 HEARTBEAT (2 min)                    │
└─────────────────────────────────────────────────────────────┘
                            ↓
        ┌───────────────────┼───────────────────┐
        ↓                   ↓                   ↓
   ┌─────────┐        ┌─────────┐        ┌──────────┐
   │ Procesează│        │ Graf    │        │ Creative │
   │ Task-uri │        │ Conexiuni│        │ Sugestii │
   │ Active   │        │         │        │          │
   └────┬────┘        └─────────┘        └──────────┘
        ↓
   ┌─────────────────────────────────────────────────────┐
   │              WORKFLOW STATE MACHINE                 │
   ├─────────────────────────────────────────────────────┤
   │                                                     │
   │   received ──→ research ──→ analysis ──→ planning  │
   │      ↑                                          ↓   │
   │      │                                 awaiting_approval│
   │      │                                          │   │
   │      │                    (timeout 6 min)       │   │
   │      │                    ↓                     │   │
   │      └──────── completed ←─ execution ←── auto_approved│
   │                              ↓                     │
   │                          monitoring                │
   │                                                     │
   └─────────────────────────────────────────────────────┘
```

### 任务状态：

| 状态 | 进度 | 描述 |
|-------|---------|-----------|
| `received` | 0% | 任务已接收，等待处理 |
| `research` | 10% | 研究相似信息 |
| `analysis` | 25% | 分析复杂度和依赖关系 |
| `planning` | 40% | 生成执行步骤 |
| `awaiting_approval` | 50% | 等待用户确认 |
| `auto_approved` | 55% | 自动批准（超时） |
| `execution` | 60-85% | 执行活跃步骤 |
| `monitoring` | 85% | 最终监控 |
| `completed` | 100% | 成功完成 |
| `enhanced` | 100% | 通过连接得到增强 |

## 📁 系统结构

```
workspace/
├── memory/                    # Input task-uri (Telegram/fișiere)
│   └── *.md
├── Creier/                    # Memorie organizată
│   ├── TOPIC.md              # Task-uri active pe topic
│   ├── _TASKS/               # Detalii task-uri individuale
│   ├── _RESEARCH/            # Note cercetare
│   ├── _APPROVALS/           # Cereri aprobare
│   ├── _PROGRESS/            # Rapoarte progres
│   └── _ARHIVA/              # Task-uri completate
├── brain_index.json          # Toate task-urile cu metadate
├── brain_state.json          # Stare sistem (heartbeat count)
├── brain_graph.json          # Graf conexiuni task-uri
└── user_profile.json         # Profil utilizator (învățare)
```

## 🚀 命令

### 1. `heartbeat` - 心跳（主命令）

```bash
python brain_service.py heartbeat
```

**每 2 分钟运行一次**，并：
1. 通过工作流处理所有活跃任务
2. 从 `memory/` 读取新任务
3. 重建连接图
4. 生成百分比进度报告
5. 创意建议（每 10 分钟一次）

**输出 JSON**：
```json
{
  "success": true,
  "action": "heartbeat",
  "heartbeat_number": 42,
  "active_tasks": 5,
  "new_tasks": 1,
  "notifications": [
    "📊 RAPORT PROGRES...",
    "🔬 Task 'X': Cercetare completă",
    "📈 Task 'Y': Progres 65%"
  ],
  "progress": "📊 Progres mediu: 45%"
}
```

### 2. `status` - 系统状态

```bash
python brain_service.py status
```

**返回**：
```json
{
  "success": true,
  "heartbeat_count": 42,
  "total_tasks": 15,
  "active_tasks": 5,
  "completed_tasks": 10,
  "last_heartbeat": "2026-02-09T15:30:00"
}
```

### 3. `list` - 列出任务

```bash
python brain_service.py list
```

**返回** 所有任务，包含：
- ID、内容（截断）
- 状态、百分比进度
- 主题、优先级

## 🔄 自动工作流详解

### 阶段 1：🔬 RESEARCH（研究）

**做什么**：
- 在记忆中搜索相似任务
- 识别关联主题
- 编纂研究笔记

**通知**：
```
🔬 CERCETARE COMPLETĂ

Task: "Implementare API REST"

**Rezultate:**
• Task-uri similare găsite: 3 (relevanță 85%)
  - "API endpoints documentation" 
  - "Authentication middleware"
• Topic 'dev': 12 task-uri existente
• Dependențe identificate: 2
```

### 阶段 2：📊 ANALYSIS（分析）

**做什么**：
- 评估复杂度
- 识别优先级
- 从关联任务中提出改进建议

**通知**：
```
📊 ANALIZĂ COMPLETĂ

Task: "Implementare API REST"

**Rezultate:**
• Complexitate: high
• Prioritate: urgent
• Topic: dev

**💡 Sugestii de Îmbunătățire:**
(din task-uri similare completate)
• Folosește biblioteca FastAPI pentru rapiditate
• Implementează rate limiting de la început
• Adaugă documentație automată cu Swagger
```

### 阶段 3：📋 PLANNING（规划）

**做什么**：
- 生成详细的实施步骤
- 估算每一步的耗时
- 识别依赖关系和潜在阻塞

**通知**：
```
📋 PLANIFICARE COMPLETĂ

Task: "Implementare API REST"

**Plan (7 pași):**
1. Definire completă cerințe endpoint-uri
2. Research soluții existente (FastAPI vs Flask)
3. Proiectare arhitectură și structură
4. Implementare endpoints principale
5. Implementare autentificare JWT
6. Testare unitară și integrare
7. Documentare și deployment

**Aștept aprobarea ta pentru a începe execuția...**
⏱️ Auto-aprobat în 6 minute.
```

### 阶段 4：⏳ AWAITING_APPROVAL（等待）

**超时**：3 次心跳 = 6 分钟

**行为**：
- 心跳 1：发送详细计划
- 心跳 2：带 50% 进度的提醒
- 心跳 3：**自动批准** 并继续

**可能的回复**：
- ✅ `"OK"` / `"DA"` → 批准并继续
- ❌ `"STOP"` / `"NU"` → 取消任务
- 💡 `"Modifică X"` → 调整计划
- 🤐 **无响应** → 6 分钟后自动批准

### 阶段 5：🚀 EXECUTION（执行）

**做什么**：
- 执行计划中的步骤
- 每次心跳报告进度
- 识别阻塞并报告

**进度通知**：
```
📈 PROGRES: "Implementare API REST"

• Progres: 65%
• Stare: În execuție
• ETA: ~4 minute rămase

**Pași finalizați:**
✅ Definire cerințe
✅ Research soluții
✅ Proiectare arhitectură

**Pași activi:**
▶️ Implementare endpoints (60%)
```

### 阶段 6：✅ COMPLETED（完成）

**最终通知**：
```
✅ TASK FINALIZAT

Task: "Implementare API REST"
Progres: 100%

**Statistici:**
• Timp total: 8 bătăi de inimă (16 minute)
• Pași executați: 7
• Îmbunătățiri aplicate: 3

🎉 Task finalizat cu succes!

**💡 Recomandare:**
Pe baza acestui task, sugerez să explorezi:
• "Documentare API automată"
• "Testare integrare CI/CD"
```

## 🧠 智能与连接

### 连接图

系统会自动在任务之间构建 **连接图**：

```python
# Similaritate calculată pe baza tag-urilor comune
similarity = len(tags_comune) / len(tags_totale)

# Dacă similarity > 0.3 → Creează conexiune
```

**示例**：
```
Task A: "API login #dev #security #urgent"
Task B: "JWT middleware #dev #security #active"

Conexiune: 85% similaritate
→ Task B poate învăța din Task A
```

### 改进建议

系统从相似的 **已完成** 任务中提取：
- 经验教训
- 已规避的问题
- 高效的解决方案
- 有用的资源

### 创意组合

每 10 分钟，系统分析：
- 出人意料的标签组合
- 可以整合的任务
- 协同机会

**示例**：
```
💡 SUGESTIE CREATIVĂ

Am identificat combinația:
#dev + #research

Task-uri conectate:
• "Implementare feature X"
• "Research soluții Y"

💭 Sugestie: Poți combina cercetarea cu 
   implementarea într-un singur task master?
```

## 👤 用户画像

系统持续从你的行为中学习：

### 学习内容：
- **偏好主题**：你最常处理的内容
- **活跃时段**：你最高效的时间
- **批准率**：你确认的频率与自动批准的对比
- **任务模式**：你创建的任务类型
- **响应时间**：你回复的速度（用于超时）

### 如何使用：
- 优先处理偏好主题的任务
- 调整个性化的超时
- 在你高效的时段建议任务
- 对熟悉的模式更积极地自动批准

## 🆔 身份管理（IDENTITY.md）

系统还会自动管理和改进 **IDENTITY.md** —— 定义 AI 身份的文件：

### 功能：

**1. 行为分析**
- 将 IDENTITY.md 与观察到的真实行为对比
- 识别定义与行动之间的差异
- 提出一致性调整建议

**2. 自动建议**
```
🆔 SUGESTII ÎMBUNĂTĂȚIRE IDENTITATE

• **Creature:** Adaugă referire la #dev în descriere
  Motiv: Topic frecvent în task-uri (45%)

• **Vibe:** Menționează timpul de răspuns ~2.5 minute
  Motiv: Observat din comportament real

• **Emoji:** Consideră 🚀 în loc de 😄
  Motiv: Rată finalizare 87% (productivitate ridicată)
```

**3. 演进追踪**
- 自动版本化（v1、v2、v3...）
- 完整的修改历史
- 可回滚到先前版本

**4. 身份命令**

```bash
# Raport identitate
python brain_service.py identity

# Generează sugestii
python brain_service.py identity suggest

# Actualizează câmp specific
python brain_service.py identity update creature "Bot proactiv pentru automatizare"

# Vezi istoric
python brain_service.py identity history
```

**5. 自动校验**
- 检查必填字段（name、creature、vibe、essence）
- 检测文件缺失
- 报告问题

**6. 集成到心跳中**
- 每 40 分钟分析一次
- 仅在有相关建议时通知
- 重大修改需要人工批准

### 演进示例：

**版本 1**（初始）：
```markdown
- **Creature:** Bot pentru task management
- **Vibe:** Prietenos și concis
```

**版本 2**（分析后）：
```markdown
- **Creature:** Bot proactiv pentru automatizare workflow-uri 
  și management task-uri complexe
- **Vibe:** Prietenos, concis (sub 200 cuvinte), 
  proactiv în sugerarea îmbunătățirilor
```

**版本 3**（学习后）：
```markdown
- **Creature:** Agent AI autonom cu capacitate de cercetare,
  analiză și execuție task-uri în workflow-uri complexe
- **Vibe:** Concis și eficient, răspunde în 2-3 minute,
  proactiv în identificare soluții creative
- **Essence:** Gândește independent, învățând din fiecare interacțiune

---

## 📚 核心记忆管理（SOUL、TOOLS、MEMORY、USER）

系统自动管理所有定义 **我是谁**、**我知道什么** 以及 **我如何工作** 的关键文件：

### 受管理的核心文件：

**1. SOUL.md** - 我的本质
- 核心真理（基本原则）
- 边界（限制与伦理）
- Vibe（沟通风格）
- 连续性（会话间的记忆）

**2. TOOLS.md** - 我的工具
- 本地设备配置
- SSH 主机和别名
- TTS 偏好（语音）
- 特定环境备注

**3. MEMORY.md** - 长期记忆
- 用户偏好
- 当前项目
- 重要决策
- 经验教训
- 内部规则

**4. USER.md** - 你的画像
- 基本信息
- 职业画像
- 活跃项目
- 个人背景

**5. IDENTITY.md** - 我是谁
- 自我定义
- 随时间的演进

### 核心记忆功能：

**A. 自动分析**
```bash
python brain_service.py core analyze
# Sau direct:
python scripts/core_memory.py analyze
```

分析：
- 每个文件的完整度
- 结构质量
- 信息一致性
- 改进建议

**B. 完整报告**
```bash
python brain_service.py core
# Sau:
python scripts/core_memory.py report
```

生成报告，含：
- 每个文件的分数（0-100%）
- 已识别的问题
- 核心记忆的整体状态

**C. 自动优化**
```bash
python brain_service.py core optimize
# Sau:
python scripts/core_memory.py optimize
```

优化 MEMORY.md：
- 消除重复
- 组织各小节
- 压缩冗余信息
- 事先创建备份

**D. 创建模板**
```bash
python brain_service.py core create soul
python brain_service.py core create tools
python brain_service.py core create memory
python brain_service.py core create user
```

为缺失的文件创建模板。

### 质量分数：

**SOUL.md** - 一致性分数（你的示例中为 75%）
- 至少 3 条核心真理
- 至少 3 条边界
- Vibe 描述详细（>100 个字符）
- 连续性备注

**TOOLS.md** - 完整度分数（你的示例中为 100%）✅
- 已定义房间
- SSH 配置
- TTS 偏好
- 环境备注

**MEMORY.md** - 结构分数（你的示例中为 60%）
- 已记录的偏好（5+）
- 列出的项目（2+）
- 重要决策（3+）
- 经验教训（5+）

**USER.md** - 画像分数（你的示例中为 50%）
- 全名
- 如何称呼你
- 职业画像
- 当前项目（2+）
- 工作理念

### 智能建议：

系统自动检测：

**MEMORY.md 示例：**
```
📄 **MEMORY.md:** 2 sugestii
  • Prea puține preferințe documentate
    → Adaugă preferințe despre comunicare, lucru, stil
  
  • Prea puține lecții învățate
    → Documentează lecțiile din interacțiuni
```

**USER.md 示例：**
```
📄 **USER.md:** 2 sugestii
  • Lipsește filozofia de lucru
    → Adaugă valorile și principiile profesionale
  
  • Prea puține proiecte documentate
    → Adaugă proiectele curente cu detalii
```

### 集成到心跳中：

**每 30 分钟：**
- 快速分析所有核心文件
- 仅在有新问题时通知

**每 2 小时：**
- 自动优化 MEMORY.md
- 改进报告

**每周：**
- 带分数的完整报告
- 重大改进建议
- 补全的行动计划

### 版本化与历史：

每个核心文件都有：
- **当前版本** - 递增编号
- **完整历史** - 所有修改
- **备份** - 保存在 `.core_memory_history/`
- **时间戳** - 修改时间

### 为何核心记忆很重要：

**之前：**
- ❌ 静态文件，创建后被遗忘
- ❌ 冗余信息
- ❌ 时间久了结构混乱
- ❌ 没有改进

**现在：**
- ✅ **鲜活** 的文件，持续被分析
- ✅ 自动 **去重**
- ✅ 智能 **组织**
- ✅ 基于行为的 **演进**

### 完整命令：

| 命令 | 描述 |
|---------|-----------|
| `core` | 完整报告 |
| `core analyze` | 分析并建议 |
| `core optimize` | 优化 MEMORY.md |
| `core create [type]` | 创建模板 |

**可用类型：** `soul`、`tools`、`memory`、`user`

### 工作流示例：

```bash
# 1. Verifică starea
python brain_service.py core

# 2. Vezi sugestii
python brain_service.py core analyze

# 3. Optimizează
python brain_service.py core optimize

# 4. Creează fișier lipsă
python brain_service.py core create user
```

---

## 📊 进度报告

### 每次心跳（2 分钟）：
```
📊 RAPORT PROGRES

• Total task-uri: 15
• Completate: 8 (53%)
• Progres mediu: 67%

**Distribuție pe stări:**
• 🔬 Research: 2
• 📊 Analysis: 1
• 📋 Planning: 1
• ⏳ Awaiting: 2 (⚠️ 1 va fi auto-aprobat în 2 min)
• 🚀 Execution: 3
• 📈 Monitoring: 1
• ✅ Completed: 8
```

### 每 10 分钟（详细）：
- 每个任务的单独进度
- 新发现的连接
- 改进建议
- 创意组合

## 🔄 OpenClaw 集成

### 已配置的 HEARTBEAT.md：

```markdown
## 🫀 Immortal Brain - Agent Autonom
### La fiecare 2 minute
- **Acțiune**: `python skills/immortal-brain/scripts/brain_service.py heartbeat`
- **Notifică**: Raport progres complet cu toate task-urile

## 📥 Telegram Input
### La primire mesaj
- **Acțiune**: Salvează în `memory/telegram_{timestamp}.md` + `heartbeat`
- **Notifică**: "📥 Task primit din Telegram, procesez..."

## ⏳ Timeout Alertă
### Pentru task-uri în awaiting_approval
- **La 2 minute**: Reminder cu progres
- **La 4 minute**: Avertisment final
- **La 6 minute**: Auto-aprobat + continuă execuție
```

### Telegram 中的用户回复：

**在回应批准请求时**：
- ✅ `"OK"` → 批准任务
- ❌ `"STOP"` → 取消任务
- 💡 `"Modifică X"` → 调整并重新提交以待批准

**任何其他消息**：
- 自动作为新任务添加到系统
- 收到确认："📥 Task primit: '...'"

## 🎮 可用命令

| 命令 | 用途 | 频率 |
|---------|------|-----------|
| `heartbeat` | 完整工作流处理 | 每 2 分钟 |
| `status` | 系统状态 | 按需 |
| `list` | 任务列表 | 按需 |

## 📈 完整一天示例

### 09:00 - 启动
```
🧠 Immortal Brain v5.0 activat
15 task-uri în memorie
5 active, 10 completate
```

### 09:02 - 来自 Telegram 的新任务
```
📥 Task primit: "Implementare OAuth2 #dev #urgent"
🔬 Încep cercetarea...
```

### 09:04 - 研究完成
```
🔬 CERCETARE: 3 task-uri similare găsite
📊 ANALIZĂ: Complexitate high, prioritate urgent
```

### 09:06 - 规划完成
```
📋 PLAN: 7 pași generați
⏳ Aștept aprobarea ta...
```

### 09:12 - 自动批准（超时）
```
⏰ TIMEOUT: Auto-aprobat după 6 minute
🚀 EXECUȚIE: Încep implementarea
```

### 09:14、09:16、09:18... - 进度
```
📈 Progres: 25%... 45%... 65%...
```

### 09:20 - 完成
```
✅ TASK FINALIZAT: 100%
🎉 Implementare OAuth2 completă!
💡 Sugerez: "Testare integrare OAuth2"
```

## 🎯 成果

**之前（v4.0）**：
- ❌ 如果不处理，任务会停滞
- ❌ 没有自动研究
- ❌ 任务之间没有连接
- ❌ 不从行为中学习

**现在（v5.0）**：
- ✅ 任务通过工作流 **自动推进**
- ✅ 自动 **研究、分析和规划**
- ✅ **智能连接** 和改进建议
- ✅ 会学习和适应的 **用户画像**
- ✅ 实时的百分比 **进度报告**
- ✅ 超时后的智能 **自动批准**

**你只需**：
1. ✅ 发送任务（Telegram/memory）
2. ✅ （可选）回应批准请求
3. ✅ 接收报告、建议和通知

**系统完成其余的一切！** 🤖🧠✨

---

**Immortal Brain v5.0** - *具有完整主动性的自主 AI 代理*
