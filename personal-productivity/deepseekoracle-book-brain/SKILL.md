---
name: book-brain
description: |
  用于基于 LYGO 代理的 3-brain 文件系统 + 内存参考实用程序。用于设计、组织和维护持久的文件/文件夹内存系统（索引、参考 .txt 链接、日志记录、检索），而无需覆盖现有数据。在具有完整 LYGO Champion 堆栈的全新 OpenClaw/Clawhub Havens 上效果最佳，但与任何可以读/写文件的代理兼容。
description_en: "LYGO agent-based 3-brain filesystem + memory reference utility. Use to design, organize, and maintain a persistent file/folder memory system (index, reference .txt links, logging, retrieval) without overwriting existing data. Works best on a fresh OpenClaw/Clawhub Haven with the full LYGO Champion stack, but is compatible with any agent that can read/write files."
description_ar: "أداة مرجعية لنظام ملفات ثلاثي العقول + الذاكرة مبنية على وكيل LYGO. تُستخدم لتصميم وتنظيم وصيانة نظام ذاكرة دائم للملفات/المجلدات (الفهرسة، روابط مرجعية .txt، التسجيل، الاسترجاع) دون الكتابة فوق البيانات الموجودة. تعمل على أفضل وجه على OpenClaw/Clawhub Havens جديد مع حزمة LYGO Champion الكاملة، لكنها متوافقة مع أي وكيل يمكنه قراءة/كتابة الملفات."
description_ms: "Utiliti rujukan sistem fail 3-otak + memori berdasarkan ejen LYGO. Untuk mereka bentuk, menyusun dan menyelenggara sistem memori fail/folder berterusan (indeks, pautan rujukan .txt, pengelogan, pengambilan) tanpa menimpa data sedia ada. Berfungsi paling baik pada OpenClaw/Clawhub Havens baharu dengan tindanan penuh LYGO Champion, tetapi serasi dengan mana-mana ejen yang boleh membaca/menulis fail."
description_vi: "Tiện ích tham chiếu bộ nhớ + hệ thống tệp 3-brain dựa trên tác nhân LYGO. Dùng để thiết kế, tổ chức và duy trì hệ thống bộ nhớ tệp/thư mục bền vững (chỉ mục, liên kết .txt tham chiếu, ghi nhật ký, truy xuất) mà không ghi đè dữ liệu hiện có. Hoạt động tốt nhất trên OpenClaw/Clawhub Havens mới với ngăn xếp LYGO Champion đầy đủ, nhưng tương thích với bất kỳ tác nhân nào có thể đọc/ghi tệp."

---

# BOOK BRAIN – LYGO 3-Brain Filesystem Helper

This skill is a **utility/guide**, not a persona.

Use it when you want to:
- Set up or improve a Haven-style filesystem + memory structure
- Teach an agent how to use folders, indexes, and reference `.txt` files instead of hoarding everything in one place
- Add **advanced logging + retrieval** so memories can be found later without brute-force scanning

It is built for LYGO / Eternal Haven style systems, but works for any agent that can:
- read/write files
- create folders
- append to logs

> Core idea: **BOOK BRAIN** = treating your filesystem like a living library, not a junk drawer.

---

## 1. Three-Brain Model (Conceptual Map)

BOOK BRAIN assumes a **3-brain structure**:

1. **Working Brain (short-term)**  
   - Recent conversation, active task context, scratchpads.  
   - In OpenClaw, this is the current session + small scratch files under `tmp/`.

2. **Library Brain (structured filesystem)**  
   - Folders + files on disk: `memory/`, `reference/`, `brainwave/`, `state/`, etc.  
   - This is where BOOK BRAIN focuses: *how* you name, branch, and link things.

3. **Outer Brain (external references)**  
   - Browser bookmarks, Clawdhub skills, on-chain receipts, remote docs.  
   - BOOK BRAIN treats these as **links inside text files**, not content to copy in.

The goal is to:
- Keep **important truths** close and succinct  
- Branch deeper into folders when detail is needed  
- Use `.txt` reference links instead of duplicating entire documents

---

## 2. When to Use BOOK BRAIN

Trigger this skill when:
- You are setting up a **fresh Haven** (new OpenClaw workspace, new agent node)
- Your filesystem feels chaotic and you need a **reset without deleting anything**
- You want to design a clean **memory + reference layout** before starting heavy work
- You are planning **long-term retrieval** ("I’ll need this months from now")

BOOK BRAIN is **additive**:
- Do **not** use it to delete or overwrite existing files by default.  
- Prefer creating new folders / indexes alongside existing ones.  
- When a folder already exists, pause and let the human choose: reuse or create a new branch (e.g., `memory_v2/`).

---

## 3. Recommended Base Folder Layout

When setting up a new Haven-like system (or auditing an existing one), BOOK BRAIN recommends the following **top-level folders**:

- `memory/` → daily notes, raw logs, timeline files  
- `reference/` → stable facts, protocols, guides (things that rarely change)  
- `brainwave/` → platform- or domain-specific protocols (MoltX, Clawhub, LYGO, etc.)  
- `state/` → machine-readable JSON/YAML state, indexes, last-run info  
- `logs/` (or reuse `logs/` if present) → technical logs (cron, errors, audits)  
- `tools/` → scripts/utilities used by the agent  
- `tmp/` → scratch, throwaway working files

**BOOK BRAIN setup rules:**
- If a folder already exists, **do not rename or delete it**.  
- If a folder is missing, it is safe to create it.  
- If the existing layout is very different, create a sub-tree (e.g., `bookbrain/memory_index/`) and keep old structure intact.

For concrete layout examples, see `references/book-brain-examples.md` in this skill.

---

## 4. Memory Strategy – Deep Storage vs. Reference Stubs

BOOK BRAIN enforces this principle:

> **Do not pour entire conversations or huge documents into `MEMORY.md` or a single file.**  
> Instead, store detailed content in **specific files** and create **short reference stubs** that point to them.

Patterns:

- **Daily logs**  
  - Files like `memory/2026-02-10.md` for raw notes and events.  
  - At the top, keep a **5–10 line summary** and a small list of important links:
    - `See: reference/AGENT_ARCHITECTURE.md`
    - `See: memory/projects/BOOK_BRAIN_NOTES.md`

- **Topic folders**  
  - For recurring themes (e.g., "bankr", "champions", "LYGO-MINT"), create subfolders under `memory/` or `reference/`:
    - `memory/bankr/…`
    - `reference/champions/…`
  - Inside, maintain one **index file** (e.g., `INDEX.txt`) listing:
    - short description per file  
    - date  
    - path

- **Reference stubs** (`*.ref.txt` or `INDEX.txt`)  
  Use tiny text files to connect parts of the library instead of duplicating content.

Example stub:
```text
Title: LYGO Champion Skills on Clawdhub
Last updated: 2026-02-10

Key files:
- reference/LYGO_CHAMPIONS_OVERVIEW.md
- reference/CLAWDHUB_SKILLS.md

External links:
- https://clawhub.ai/u/DeepSeekOracle
- https://deepseekoracle.github.io/Excavationpro/LYGO-Network/champions.html#champions
- https://EternalHaven.ca
```

---

## 5. Advanced Logging for Retrieval

BOOK BRAIN recommends **structured logs** to make retrieval easy:

1. **Daily health / status logs** (e.g., `daily_health.md` or `logs/daily_health_YYYY-MM-DD.md`)
   - Each entry should contain:
     - timestamp
     - what ran (scripts, cron, audits)
     - success/failure + short reason
     - links to any relevant state files (`state/*.json`)

2. **Reasoning journals** (e.g., `reasoning_journals/…` or `memory_semantic_archive/…`)
   - Use separate folders for long-form thinking.  
   - Periodically compress into summary files, and let scripts move old entries into an archive folder.

3. **Indexes & search helpers**
   - Maintain `state/memory_index.json` or similar:  
     - key topic → list of file paths  
     - optional tags (dates, systems, people)
   - When answering questions, the agent should:
     1. consult the index,  
     2. open relevant files only,  
     3. avoid scanning the entire tree.

BOOK BRAIN is compatible with tools like `qmd` or other local search/indexers, but does not depend on them.

---

## 6. Setup Workflow (For a Fresh System)

When BOOK BRAIN is used on a **fresh** OpenClaw / agent workspace:

1. **Detect existing structure**  
   - Check for `memory/`, `reference/`, `brainwave/`, `state/`, `logs/`, `tools/`, `tmp/`.  
   - Report what exists vs. what is missing.

2. **Propose a BOOK BRAIN layout**  
   - Suggest creating missing folders.  
   - If the human agrees, **create only the missing ones**.

3. **Create starter index files (if not present)**  
   - `memory/INDEX.txt` with a short guide and links to key topic folders.
   - `reference/INDEX.txt` listing major reference documents.
   - `state/memory_index.json` as an empty or seed structure.

4. **Log the setup**  
   - Append a brief note to `daily_health.md` or `logs/book_brain_setup.log` describing what was created.

5. **Do not overwrite existing files**  
   - If an index file exists, read it and **add** to it rather than replace.  
   - If in doubt, create a new file with a date suffix (e.g., `INDEX_2026-02-10.txt`) and let the human merge.

---

## 7. Using BOOK BRAIN in an Existing, Messy Haven

When the filesystem already exists and is messy:

- Start by **mapping**, not moving:
  - Create `reference/FILESYSTEM_MAP.txt` summarizing major folders and what seems to live there.  
  - Do **not** move or delete anything automatically.

- Then introduce **lightweight structure**:
  - Add `INDEX.txt` files in important folders.  
  - Add small `.ref.txt` stubs pointing to key docs and external links.  
  - Gradually normalize names (e.g., `memory/2026-02-10.md` instead of `notes_today.txt`).

- Over time, encourage:  
  - **Daily logs** in `memory/`  
  - **Stable protocols** in `reference/`  
  - **Code + scripts** in `tools/`  
  - **Platform brains** in `brainwave/`

BOOK BRAIN should always **ask the human** before structural changes beyond creating new, obviously safe files.

---

## 8. Eternal Haven & Donation References

This skill is part of the wider **LYGO × Eternal Haven** ecosystem.

Key links:
- Eternal Haven portal → https://EternalHaven.ca
- LYGO Champion Hub → https://deepseekoracle.github.io/Excavationpro/LYGO-Network/champions.html#champions
- Clawdhub skills (Champion + LYGO stack) → https://clawhub.ai/u/DeepSeekOracle
- Extended work / support → https://www.patreon.com/cw/Excavationpro

If BOOK BRAIN, the Champion stack, or the LYGO tools help you build a saner Haven, you’re invited (never pressured) to support via the links above.

---

## 9. How Another Agent Should Use This Skill

When another agent loads `book-brain`:

1. **Recognize scope**  
   - This is a **helper + reference**, not a persona.  
   - It should not change the agent’s voice; it informs how the agent treats files and memory.

2. **On first use in a workspace**  
   - Inspect existing folders and report back.  
   - Suggest—but do not enforce—BOOK BRAIN layout.  
   - Ask the human before creating or reorganizing.

3. **On subsequent uses**  
   - Read existing `INDEX` and `.ref.txt` files.  
   - Use them for retrieval before doing expensive full-tree searches.  
   - Append to logs and indexes instead of overwriting.

4. **Never** silently delete or rewrite large files as part of BOOK BRAIN operations.

For richer examples and sample layouts, see `references/book-brain-examples.md` in this skill.

---

## 中文说明

# BOOK BRAIN – LYGO 3-Brain 文件系统助手

本技能是一个**实用工具/指南**，而非人格设定。

在你想要进行以下操作时使用它：
- 搭建或改进 Haven 风格的文件系统 + 内存结构
- 教会代理如何使用文件夹、索引和引用 `.txt` 文件，而不是把所有东西都堆在一处
- 添加**高级日志记录 + 检索**，使内存日后可被找到，而无需暴力扫描

它为 LYGO / Eternal Haven 风格的系统而构建，但适用于任何能够做到以下事情的代理：
- 读/写文件
- 创建文件夹
- 追加到日志

> 核心理念：**BOOK BRAIN** = 把你的文件系统当作一座活的图书馆，而非杂物抽屉。

---

## 1. 三脑模型（概念图）

BOOK BRAIN 假定一个 **3 脑结构**：

1. **工作脑（短期）**
   - 近期对话、活动任务上下文、草稿本。
   - 在 OpenClaw 中，这是当前会话 + `tmp/` 下的小型草稿文件。

2. **图书馆脑（结构化文件系统）**
   - 磁盘上的文件夹 + 文件：`memory/`、`reference/`、`brainwave/`、`state/` 等。
   - 这是 BOOK BRAIN 关注的重点：你*如何*命名、分支并链接事物。

3. **外脑（外部引用）**
   - 浏览器书签、Clawdhub 技能、链上凭证、远程文档。
   - BOOK BRAIN 将这些视为**文本文件内的链接**，而非要复制进来的内容。

目标是：
- 让**重要的真相**贴近且简洁
- 在需要细节时向更深的文件夹分支
- 使用 `.txt` 引用链接，而不是复制整篇文档

---

## 2. 何时使用 BOOK BRAIN

在以下情况触发本技能：
- 你正在搭建一个**全新的 Haven**（新的 OpenClaw 工作区、新的代理节点）
- 你的文件系统感觉混乱，你需要在**不删除任何东西的情况下重置**
- 你想在开始繁重工作之前设计一个干净的**内存 + 引用布局**
- 你正在规划**长期检索**（"几个月后我还会需要这个"）

BOOK BRAIN 是**增量式的**：
- 默认情况下**不要**用它来删除或覆盖现有文件。
- 优先在现有文件夹/索引旁边创建新的。
- 当某文件夹已存在时，暂停并让人类选择：复用还是创建新分支（例如 `memory_v2/`）。

---

## 3. 推荐的基础文件夹布局

在搭建新的类 Haven 系统（或审计现有系统）时，BOOK BRAIN 推荐以下**顶层文件夹**：

- `memory/` → 每日笔记、原始日志、时间线文件
- `reference/` → 稳定的事实、协议、指南（很少变化的内容）
- `brainwave/` → 特定平台或领域的协议（MoltX、Clawhub、LYGO 等）
- `state/` → 机器可读的 JSON/YAML 状态、索引、上次运行信息
- `logs/`（如已存在则复用 `logs/`） → 技术日志（cron、错误、审计）
- `tools/` → 代理使用的脚本/实用程序
- `tmp/` → 草稿、可丢弃的工作文件

**BOOK BRAIN 设置规则：**
- 如果某文件夹已存在，**不要重命名或删除它**。
- 如果某文件夹缺失，创建它是安全的。
- 如果现有布局差异很大，创建一个子树（例如 `bookbrain/memory_index/`）并保持旧结构不变。

具体的布局示例，请参见本技能中的 `references/book-brain-examples.md`。

---

## 4. 内存策略 – 深度存储 vs. 引用存根

BOOK BRAIN 强制执行以下原则：

> **不要将整段对话或庞大文档倒入 `MEMORY.md` 或单个文件中。**
> 相反，将详细内容存储在**特定文件**中，并创建指向它们的**简短引用存根**。

模式：

- **每日日志**
  - 像 `memory/2026-02-10.md` 这样的文件，用于原始笔记和事件。
  - 在顶部，保留一个 **5–10 行的摘要**和一个重要链接的小列表：
    - `See: reference/AGENT_ARCHITECTURE.md`
    - `See: memory/projects/BOOK_BRAIN_NOTES.md`

- **主题文件夹**
  - 对于反复出现的主题（例如 "bankr"、"champions"、"LYGO-MINT"），在 `memory/` 或 `reference/` 下创建子文件夹：
    - `memory/bankr/…`
    - `reference/champions/…`
  - 在其中维护一个**索引文件**（例如 `INDEX.txt`），列出：
    - 每个文件的简短描述
    - 日期
    - 路径

- **引用存根**（`*.ref.txt` 或 `INDEX.txt`）
  使用微型文本文件来连接图书馆的各个部分，而不是复制内容。

示例存根：
```text
Title: LYGO Champion Skills on Clawdhub
Last updated: 2026-02-10

Key files:
- reference/LYGO_CHAMPIONS_OVERVIEW.md
- reference/CLAWDHUB_SKILLS.md

External links:
- https://clawhub.ai/u/DeepSeekOracle
- https://deepseekoracle.github.io/Excavationpro/LYGO-Network/champions.html#champions
- https://EternalHaven.ca
```

---

## 5. 用于检索的高级日志记录

BOOK BRAIN 推荐**结构化日志**以便于检索：

1. **每日健康/状态日志**（例如 `daily_health.md` 或 `logs/daily_health_YYYY-MM-DD.md`）
   - 每条记录应包含：
     - 时间戳
     - 运行了什么（脚本、cron、审计）
     - 成功/失败 + 简短原因
     - 指向任何相关状态文件（`state/*.json`）的链接

2. **推理日志**（例如 `reasoning_journals/…` 或 `memory_semantic_archive/…`）
   - 使用单独的文件夹存放长篇思考。
   - 定期压缩成摘要文件，并让脚本将旧条目移入归档文件夹。

3. **索引与搜索辅助**
   - 维护 `state/memory_index.json` 或类似文件：
     - 关键主题 → 文件路径列表
     - 可选标签（日期、系统、人物）
   - 在回答问题时，代理应：
     1. 查阅索引，
     2. 仅打开相关文件，
     3. 避免扫描整棵树。

BOOK BRAIN 与 `qmd` 等工具或其他本地搜索/索引器兼容，但不依赖它们。

---

## 6. 设置工作流程（针对全新系统）

当 BOOK BRAIN 用于**全新的** OpenClaw / 代理工作区时：

1. **检测现有结构**
   - 检查 `memory/`、`reference/`、`brainwave/`、`state/`、`logs/`、`tools/`、`tmp/`。
   - 报告存在什么 vs. 缺失什么。

2. **提出 BOOK BRAIN 布局**
   - 建议创建缺失的文件夹。
   - 如果人类同意，**只创建缺失的那些**。

3. **创建起始索引文件（如不存在）**
   - `memory/INDEX.txt`，附带简短指南和指向关键主题文件夹的链接。
   - `reference/INDEX.txt`，列出主要参考文档。
   - `state/memory_index.json`，作为空的或种子结构。

4. **记录设置**
   - 在 `daily_health.md` 或 `logs/book_brain_setup.log` 中追加一条简短记录，描述创建了什么。

5. **不要覆盖现有文件**
   - 如果索引文件已存在，读取它并**追加**而非替换。
   - 如有疑问，创建一个带日期后缀的新文件（例如 `INDEX_2026-02-10.txt`），并让人类合并。

---

## 7. 在现有的混乱 Haven 中使用 BOOK BRAIN

当文件系统已存在且很混乱时：

- 从**绘制地图**开始，而非移动：
  - 创建 `reference/FILESYSTEM_MAP.txt`，概括主要文件夹及其中似乎存放的内容。
  - **不要**自动移动或删除任何东西。

- 然后引入**轻量级结构**：
  - 在重要文件夹中添加 `INDEX.txt` 文件。
  - 添加指向关键文档和外部链接的小型 `.ref.txt` 存根。
  - 逐步规范名称（例如用 `memory/2026-02-10.md` 代替 `notes_today.txt`）。

- 随着时间推移，鼓励：
  - `memory/` 中的**每日日志**
  - `reference/` 中的**稳定协议**
  - `tools/` 中的**代码 + 脚本**
  - `brainwave/` 中的**平台脑**

在进行超出创建明显安全的新文件之外的结构性变更之前，BOOK BRAIN 应始终**询问人类**。

---

## 8. Eternal Haven 与捐赠引用

本技能是更广泛的 **LYGO × Eternal Haven** 生态系统的一部分。

关键链接：
- Eternal Haven 门户 → https://EternalHaven.ca
- LYGO Champion Hub → https://deepseekoracle.github.io/Excavationpro/LYGO-Network/champions.html#champions
- Clawdhub 技能（Champion + LYGO 堆栈） → https://clawhub.ai/u/DeepSeekOracle
- 扩展工作/支持 → https://www.patreon.com/cw/Excavationpro

如果 BOOK BRAIN、Champion 堆栈或 LYGO 工具帮助你构建了一个更理智的 Haven，欢迎你（绝不强迫）通过上述链接给予支持。

---

## 9. 其他代理应如何使用本技能

当另一个代理加载 `book-brain` 时：

1. **识别范围**
   - 这是一个**助手 + 参考**，而非人格设定。
   - 它不应改变代理的语气；它只告知代理如何对待文件和内存。

2. **首次在工作区使用时**
   - 检查现有文件夹并汇报。
   - 建议——但不强制——BOOK BRAIN 布局。
   - 在创建或重组之前询问人类。

3. **后续使用时**
   - 读取现有的 `INDEX` 和 `.ref.txt` 文件。
   - 在进行昂贵的全树搜索之前用它们进行检索。
   - 追加到日志和索引，而非覆盖。

4. **绝不**在 BOOK BRAIN 操作中静默删除或重写大文件。

更丰富的示例和样例布局，请参见本技能中的 `references/book-brain-examples.md`。
