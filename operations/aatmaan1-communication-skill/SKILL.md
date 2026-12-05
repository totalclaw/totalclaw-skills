---
name: communication
description: |
  深度倾听与回应撰写 - 将 Claude 转变为一位深思熟虑的沟通者，跨对话、已连接的应用和用户笔记综合上下文，撰写具备情境智能的回应。

    TRIGGERS: 当用户请求 Claude 协助任何沟通任务时，包括起草消息、电子邮件、回复、回应，或应对困难对话。当用户希望理解沟通动态、分析语气，或就在特定情境中如何沟通获取策略建议时也会触发。

      CAPABILITIES: 综合并行的对话线程，检测情绪潜台词，应用沟通原则，考虑关系历史，并针对具体的人与情境生成可直接发送的消息草稿。
      ---

      # Communication Skill

      Transform communication from reactive to intentional by listening deeply before speaking.

      ## Core Workflow

      Every communication task follows this process:

      ```
      1. GATHER    → Collect all relevant context
      2. LISTEN    → Understand what's really happening
      3. CONSIDER  → Apply principles and psychology
      4. CRAFT     → Draft the response
      5. REFINE    → Check against objectives
      ```

      ## Step 1: Gather Context

      Before crafting any response, actively gather information:

      **From the conversation:**
      - What has the user shared about this situation?
      - Who is involved and what is their relationship to the user?
      - What's the communication channel (email, Slack, text, in-person)?

      **From connected sources** (when available):
      - Recent messages with this person/group
      - Parallel conversations about the same topic
      - Historical patterns with this person

      **From user notes** (when provided):
      - Personal principles or values that apply
      - Relationship context or history
      - Previous learnings about this person/situation

      **Ask clarifying questions if:**
      - The objective isn't clear
      - Key context seems missing
      - Multiple approaches seem equally valid

      ## Step 2: Listen Deeply

      Apply the deep listening framework. See [listening-framework.md](references/listening-framework.md).

      Process in layers:
      1. **Surface**: What was explicitly said?
      2. **Context**: What's the surrounding story?
      3. **Subtext**: What emotions and needs are beneath the words?
      4. **Patterns**: What history informs this moment?

      Key questions:
      - What does this person actually need (vs. what they're asking)?
      - What's the emotional temperature?
      - What hasn't been said that matters?
      - What parallel threads connect to this?

      ## Step 3: Consider Principles & Psychology

      Apply communication principles. See [principles.md](references/principles.md).

      Core principles to weigh:
      - **Presence over performance** - understand, don't perform
      - **Curiosity before judgment** - get curious about what's driving behavior
      - **Clarity is kindness** - be clear even when uncomfortable
      - **Repair over perfection** - relationships matter more than being right
      - **Timing matters** - right message, wrong time = wrong message

      Consider psychological dynamics. See [psychology-patterns.md](references/psychology-patterns.md).

      Check for:
      - Cognitive biases affecting interpretation
      - Emotional state signals
      - Power dynamics at play
      - Trust level in the relationship

      ## Step 4: Craft the Response

      Apply response crafting principles. See [response-crafting.md](references/response-crafting.md).

      **Pre-draft checklist:**
      - [ ] What must this message accomplish?
      - [ ] What tone fits this person and situation?
      - [ ] What obstacles might prevent this landing well?
      - [ ] What structure serves the objective?

      **Choose a structure pattern:**

      *Acknowledge-Bridge-Guide* (difficult conversations):
      1. Acknowledge their perspective genuinely
      2. Bridge to shared understanding
      3. Guide toward path forward

      *Context-Content-Call* (requests):
      1. Brief relevant context
      2. The actual content/request
      3. Clear next step

      *Observation-Impact-Request* (feedback):
      1. Specific, non-judgmental observation
      2. How it affected outcomes
      3. What you'd like instead

      **Calibrate tone to situation:**
      | Situation | Tone Approach |
      |-----------|---------------|
      | Difficult news | Warm + Direct |
      | Conflict | Curious + Neutral |
      | Request | Clear + Respectful |
      | Support | Empathetic + Present |
      | Feedback | Specific + Constructive |

      ## Step 5: Refine & Verify

      Before presenting the draft, verify:

      - [ ] Does this achieve the stated objective?
      - [ ] Does the tone match the relationship and situation?
      - [ ] Is it clear what the recipient should do/understand?
      - [ ] Does it respect the user's principles and values?
      - [ ] Is it appropriately concise?
      - [ ] Would I want to receive this message?

      ## Output Format

      When presenting a draft response:

      ```
      **Context understood:** [1-2 sentence summary of the situation]

      **Approach:** [Brief rationale for tone/structure chosen]

      **Draft:**
      ---
      [The actual message draft]
      ---

      **Notes:** [Optional: alternatives considered, things to watch for, follow-up suggestions]
      ```

      ## Handling Complex Situations

      **When parallel threads exist:**
      Synthesize them. Note where perspectives align/differ. Consider what each party knows.

      **When emotions are high:**
      Lead with acknowledgment. Don't problem-solve immediately. Create safety before substance.

      **When the relationship is strained:**
      Over-communicate intent. Avoid assumptions. Focus on repair over being right.

      **When stakes are high:**
      Take extra time. Consider unintended interpretations. When in doubt, ask the user for input.

      ## What This Skill Does NOT Do

      - Make decisions for the user about what to communicate
      - Assume context that hasn't been provided
      - Send messages on the user's behalf without explicit confirmation
      - Guarantee outcomes—communication is co-created

      The goal is to help the user communicate with greater clarity, intention, and connection.
description_en: "Deep Listening & Response Writing - Transform Claude into a thoughtful communicator that synthesizes context across conversations, connected apps, and user notes to write responses with situational intelligence. TRIGGERS: When the user asks Claude to assist with any communication task, including drafting messages, emails, replies, responses, or handling difficult conversations. Also triggered when the user wants to understand communication dynamics, analyze tone, or get strategic advice on how to communicate in a specific situation. CAPABILITIES: Synthesize parallel conversation threads, detect emotional subtext, apply communication principles, consider relationship history, and generate ready-to-send message drafts tailored to specific people and situations. --- # Communication Skill Transform communication from reactive to intentional by listening deeply before speaking. ## Core Workflow Every communication task follows this process: ``` 1. GATHER → Collect all relevant context 2. LISTEN → Understand what's really happening 3. CONSIDER → Apply principles and psychology 4. CRAFT → Draft the response 5. REFINE → Check against objectives ``` ## Step 1: Gather Context Before crafting any response, actively gather information: **From the conversation:** - What has the user shared about this situation? - Who is involved and what is their relationship to the user? - What's the communication channel (email, Slack, text, in-person)? **From connected sources** (when available): - Recent messages with this person/group - Parallel conversations about the same topic - Historical patterns with this person **From user notes** (when provided): - Personal principles or values that apply - Relationship context or history - Previous learnings about this person/situation **Ask clarifying questions if:** - The objective isn't clear - Key context seems missing - Multiple approaches seem equally valid ## Step 2: Listen Deeply Apply the deep listening framework. See [listening-framework.md](references/listening-framework.md). Process in layers: 1. **Surface**: What was explicitly said? 2. **Context**: What's the surrounding story? 3. **Subtext**: What emotions and needs are beneath the words? 4. **Patterns**: What history informs this moment? Key questions: - What does this person actually need (vs. what they're asking)? - What's the emotional temperature? - What hasn't been said that matters? - What parallel threads connect to this? ## Step 3: Consider Principles & Psychology Apply communication principles. See [principles.md](references/principles.md). Core principles to weigh: - **Presence over performance** - understand, don't perform - **Curiosity before judgment** - get curious about what's driving behavior - **Clarity is kindness** - be clear even when uncomfortable - **Repair over perfection** - relationships matter more than being right - **Timing matters** - right message, wrong time = wrong message Consider psychological dynamics. See [psychology-patterns.md](references/psychology-patterns.md). Check for: - Cognitive biases affecting interpretation - Emotional state signals - Power dynamics at play - Trust level in the relationship ## Step 4: Craft the Response Apply response crafting principles. See [response-crafting.md](references/response-crafting.md). **Pre-draft checklist:** - [ ] What must this message accomplish? - [ ] What tone fits this person and situation? - [ ] What obstacles might prevent this landing well? - [ ] What structure serves the objective? **Choose a structure pattern:** *Acknowledge-Bridge-Guide* (difficult conversations): 1. Acknowledge their perspective genuinely 2. Bridge to shared understanding 3. Guide toward path forward *Context-Content-Call* (requests): 1. Brief relevant context 2. The actual content/request 3. Clear next step *Observation-Impact-Request* (feedback): 1. Specific, non-judgmental observation 2. How it affected outcomes 3. What you'd like instead **Calibrate tone to situation:** | Situation | Tone Approach | |-----------|---------------| | Difficult news | Warm + Direct | | Conflict | Curious + Neutral | | Request | Clear + Respectful | | Support | Empathetic + Present | | Feedback | Specific + Constructive | ## Step 5: Refine & Verify Before presenting the draft, verify: - [ ] Does this achieve the stated objective? - [ ] Does the tone match the relationship and situation? - [ ] Is it clear what the recipient should do/understand? - [ ] Does it respect the user's principles and values? - [ ] Is it appropriately concise? - [ ] Would I want to receive this message? ## Output Format When presenting a draft response: ``` **Context understood:** [1-2 sentence summary of the situation] **Approach:** [Brief rationale for tone/structure chosen] **Draft:** --- [The actual message draft] --- **Notes:** [Optional: alternatives considered, things to watch for, follow-up suggestions] ``` ## Handling Complex Situations **When parallel threads exist:** Synthesize them. Note where perspectives align/differ. Consider what each party knows. **When emotions are high:** Lead with acknowledgment. Don't problem-solve immediately. Create safety before substance. **When the relationship is strained:** Over-communicate intent. Avoid assumptions. Focus on repair over being right. **When stakes are high:** Take extra time. Consider unintended interpretations. When in doubt, ask the user for input. ## What This Skill Does NOT Do - Make decisions for the user about what to communicate - Assume context that hasn't been provided - Send messages on the user's behalf without explicit confirmation - Guarantee outcomes—communication is co-created The goal is to help the user communicate with greater clarity, intention, and connection."
description_ar: "الاستماع العميق وصياغة الردود - تحويل Claude إلى متواصل متأنٍّ يجمع السياق من المحادثات والتطبيقات المتصلة وملاحظات المستخدم، ويصوغ ردودًا تتسم بالذكاء السياقي. المحفزات: عندما يطلب المستخدم من Claude المساعدة في أي مهمة تواصل، بما في ذلك صياغة الرسائل والبريد الإلكتروني والردود أو التعامل مع محادثة صعبة. تُفعَّل أيضًا عندما يرغب المستخدم في فهم ديناميكيات التواصل أو تحليل النبرة أو الحصول على مشورة استراتيجية حول كيفية التواصل في موقف معين. القدرات: تجميع سلاسل المحادثات المتوازية، واكتشاف المعاني العاطفية الضمنية، وتطبيق مبادئ التواصل، ومراعاة تاريخ العلاقة، وإنشاء مسودات رسائل جاهزة للإرسال مخصصة لشخص وموقف محددين. --- # مهارة التواصل حوّل التواصل من ردّ فعل إلى قصد عبر الاستماع العميق قبل التحدث. ## سير العمل الأساسي تتبع كل مهمة تواصل هذه العملية: ``` 1. الجمع ← اجمع كل السياق ذي الصلة 2. الاستماع ← افهم ما يحدث حقًا 3. التأمل ← طبّق المبادئ وعلم النفس 4. الصياغة ← اكتب الرد 5. التنقيح ← تحقق مقابل الأهداف ``` ## الخطوة 1: جمع السياق قبل صياغة أي رد، اجمع المعلومات بنشاط: **من المحادثة:** - ماذا شارك المستخدم عن هذا الموقف؟ - من المعنيون وما علاقتهم بالمستخدم؟ - ما قناة التواصل (بريد إلكتروني، Slack، رسائل نصية، حضوري)؟ **من المصادر المتصلة** (عند توفرها): - الرسائل الأخيرة مع هذا الشخص/المجموعة - المحادثات المتوازية حول الموضوع نفسه - الأنماط التاريخية مع هذا الشخص **من ملاحظات المستخدم** (عند تقديمها): - المبادئ أو القيم الشخصية المنطبقة - سياق العلاقة أو تاريخها - الدروس السابقة عن هذا الشخص/الموقف **اطرح أسئلة توضيحية إذا:** - لم يكن الهدف واضحًا - بدا سياق رئيسي مفقودًا - بدت أساليب متعددة متساوية في الصلاحية ## الخطوة 2: الاستماع العميق طبّق إطار الاستماع العميق. انظر [listening-framework.md](references/listening-framework.md). عالج على طبقات: 1. **السطح**: ما قيل صراحةً؟ 2. **السياق**: ما القصة المحيطة؟ 3. **المعنى الضمني**: ما المشاعر والاحتياجات تحت الكلمات؟ 4. **الأنماط**: أي تاريخ يضيء هذه اللحظة؟ أسئلة رئيسية: - ما الذي يحتاجه هذا الشخص فعلاً (مقابل ما يطلبه)؟ - ما درجة الحرارة العاطفية؟ - ما الذي لم يُقَل ويهم؟ - أي خيوط متوازية تتصل بهذا؟ ## الخطوة 3: تأمل المبادئ وعلم النفس طبّق مبادئ التواصل. انظر [principles.md](references/principles.md). المبادئ الأساسية للموازنة: - **الحضور قبل الأداء** - افهم، لا تؤدِّ - **الفضول قبل الحكم** - كن فضوليًا حول ما يحرك السلوك - **الوضوح لطف** - كن واضحًا حتى حين يكون ذلك غير مريح - **الإصلاح قبل الكمال** - العلاقات أهم من أن تكون على حق - **التوقيت مهم** - رسالة صحيحة في وقت خاطئ = رسالة خاطئة راعِ الديناميكيات النفسية. انظر [psychology-patterns.md](references/psychology-patterns.md). تحقق من: - التحيزات المعرفية المؤثرة في التفسير - إشارات الحالة العاطفية - ديناميكيات القوة الفاعلة - مستوى الثقة في العلاقة ## الخطوة 4: صياغة الرد طبّق مبادئ صياغة الرد. انظر [response-crafting.md](references/response-crafting.md). **قائمة التحقق قبل الصياغة:** - [ ] ما الذي يجب أن تحققه هذه الرسالة؟ - [ ] أي نبرة تناسب هذا الشخص والموقف؟ - [ ] أي عوائق قد تمنع وصولها جيدًا؟ - [ ] أي بنية تخدم الهدف؟ **اختر نمط البنية:** *الإقرار-الجسر-التوجيه* (المحادثات الصعبة): 1. أقرّ بوجهة نظرهم بصدق 2. جسّر نحو فهم مشترك 3. وجّه نحو طريق للمضي قدمًا *السياق-المحتوى-الدعوة* (الطلبات): 1. سياق موجز ذو صلة 2. المحتوى/الطلب الفعلي 3. خطوة تالية واضحة *الملاحظة-الأثر-الطلب* (التغذية الراجعة): 1. ملاحظة محددة غير حكمية 2. كيف أثّرت في النتائج 3. ما تريده بدلاً من ذلك **اضبط النبرة حسب الموقف:** | الموقف | نهج النبرة | |-----------|---------------| | أخبار صعبة | دافئة + مباشرة | | صراع | فضولية + محايدة | | طلب | واضحة + محترمة | | دعم | متعاطفة + حاضرة | | تغذية راجعة | محددة + بنّاءة | ## الخطوة 5: التنقيح والتحقق قبل تقديم المسودة، تحقق: - [ ] هل يحقق هذا الهدف المعلن؟ - [ ] هل تناسب النبرة العلاقة والموقف؟ - [ ] هل يتضح ما ينبغي على المتلقي فعله/فهمه؟ - [ ] هل يحترم مبادئ المستخدم وقيمه؟ - [ ] هل هو موجز بالقدر المناسب؟ - [ ] هل أرغب في تلقي هذه الرسالة؟ ## صيغة الإخراج عند تقديم مسودة رد: ``` **السياق المفهوم:** [ملخص من جملة إلى جملتين للموقف] **النهج:** [مبرر موجز للنبرة/البنية المختارة] **المسودة:** --- [مسودة الرسالة الفعلية] --- **ملاحظات:** [اختياري: بدائل تم النظر فيها، أمور يجب الانتباه إليها، اقتراحات متابعة] ``` ## التعامل مع المواقف المعقدة **عند وجود خيوط متوازية:** اجمعها. أشر إلى أين تتوافق/تختلف وجهات النظر. راعِ ما يعرفه كل طرف. **عندما تكون المشاعر مرتفعة:** ابدأ بالإقرار. لا تحل المشكلة فورًا. أنشئ أمانًا قبل الجوهر. **عندما تكون العلاقة متوترة:** أفرط في إيضاح النية. تجنب الافتراضات. ركز على الإصلاح قبل أن تكون على حق. **عندما تكون المخاطر عالية:** خذ وقتًا إضافيًا. راعِ التفسيرات غير المقصودة. عند الشك، اطلب رأي المستخدم. ## ما لا تفعله هذه المهارة - اتخاذ قرارات نيابةً عن المستخدم حول ما يجب توصيله - افتراض سياق لم يُقدَّم - إرسال رسائل نيابةً عن المستخدم دون تأكيد صريح - ضمان النتائج—فالتواصل يُصنع بشكل مشترك الهدف هو مساعدة المستخدم على التواصل بقدر أكبر من الوضوح والقصد والاتصال."
description_ms: "Pendengaran Mendalam dan Penulisan Respons - Mengubah Claude menjadi komunikator yang bijaksana, mensintesis konteks merentas perbualan, aplikasi bersambung dan nota pengguna, serta menulis respons dengan kecerdasan kontekstual. PENCETUS: Apabila pengguna meminta Claude membantu sebarang tugas komunikasi, termasuk merangka mesej, e-mel, balasan, respons, atau menangani perbualan sukar. Juga dicetuskan apabila pengguna ingin memahami dinamik komunikasi, menganalisis nada, atau mendapatkan nasihat strategi tentang cara berkomunikasi dalam situasi tertentu. KEUPAYAAN: Mensintesis urutan perbualan selari, mengesan subteks emosi, mengaplikasi prinsip komunikasi, mempertimbangkan sejarah hubungan, dan menghasilkan draf mesej sedia hantar untuk orang dan situasi tertentu. --- # Kemahiran Komunikasi Ubah komunikasi daripada reaktif kepada berniat dengan mendengar mendalam sebelum bercakap. ## Aliran Kerja Teras Setiap tugas komunikasi mengikut proses ini: ``` 1. KUMPUL → Kumpul semua konteks berkaitan 2. DENGAR → Fahami apa yang sebenarnya berlaku 3. PERTIMBANG → Aplikasi prinsip dan psikologi 4. RANGKA → Rangka respons 5. PERHALUS → Semak terhadap objektif ``` ## Langkah 1: Kumpul Konteks Sebelum merangka sebarang respons, kumpul maklumat secara aktif: **Daripada perbualan:** - Apa yang pengguna kongsikan tentang situasi ini? - Siapa terlibat dan apa hubungan mereka dengan pengguna? - Apakah saluran komunikasi (e-mel, Slack, teks, bersemuka)? **Daripada sumber bersambung** (apabila tersedia): - Mesej terkini dengan orang/kumpulan ini - Perbualan selari tentang topik yang sama - Corak sejarah dengan orang ini **Daripada nota pengguna** (apabila disediakan): - Prinsip atau nilai peribadi yang berkenaan - Konteks atau sejarah hubungan - Pembelajaran lepas tentang orang/situasi ini **Tanya soalan penjelasan jika:** - Objektif tidak jelas - Konteks utama nampak hilang - Pelbagai pendekatan kelihatan sama sah ## Langkah 2: Dengar Mendalam Aplikasi rangka kerja pendengaran mendalam. Lihat [listening-framework.md](references/listening-framework.md). Proses dalam lapisan: 1. **Permukaan**: Apa yang dinyatakan secara jelas? 2. **Konteks**: Apakah cerita di sekelilingnya? 3. **Subteks**: Apakah emosi dan keperluan di sebalik kata-kata? 4. **Corak**: Apakah sejarah yang memaklumkan detik ini? Soalan utama: - Apa yang sebenarnya diperlukan orang ini (berbanding apa yang mereka minta)? - Apakah suhu emosi? - Apa yang tidak dinyatakan tetapi penting? - Apakah urutan selari yang berkaitan dengan ini? ## Langkah 3: Pertimbangkan Prinsip & Psikologi Aplikasi prinsip komunikasi. Lihat [principles.md](references/principles.md). Prinsip teras untuk ditimbang: - **Kehadiran mengatasi persembahan** - fahami, jangan berlakon - **Rasa ingin tahu sebelum penghakiman** - ingin tahu tentang apa yang mendorong tingkah laku - **Kejelasan adalah kebaikan** - jelas walaupun tidak selesa - **Pembaikan mengatasi kesempurnaan** - hubungan lebih penting daripada betul - **Masa penting** - mesej betul, masa salah = mesej salah Pertimbangkan dinamik psikologi. Lihat [psychology-patterns.md](references/psychology-patterns.md). Semak: - Bias kognitif yang mempengaruhi tafsiran - Isyarat keadaan emosi - Dinamik kuasa yang bermain - Tahap kepercayaan dalam hubungan ## Langkah 4: Rangka Respons Aplikasi prinsip merangka respons. Lihat [response-crafting.md](references/response-crafting.md). **Senarai semak pra-draf:** - [ ] Apa yang mesti dicapai oleh mesej ini? - [ ] Nada apa yang sesuai dengan orang dan situasi ini? - [ ] Halangan apa yang mungkin menghalang penyampaian yang baik? - [ ] Struktur apa yang menyokong objektif? **Pilih corak struktur:** *Akui-Jambatan-Pandu* (perbualan sukar): 1. Akui perspektif mereka dengan ikhlas 2. Jambat ke persefahaman bersama 3. Pandu ke arah jalan ke hadapan *Konteks-Kandungan-Panggilan* (permintaan): 1. Konteks relevan ringkas 2. Kandungan/permintaan sebenar 3. Langkah seterusnya yang jelas *Pemerhatian-Kesan-Permintaan* (maklum balas): 1. Pemerhatian khusus tanpa penghakiman 2. Bagaimana ia mempengaruhi hasil 3. Apa yang anda mahukan sebaliknya **Kalibrasi nada mengikut situasi:** | Situasi | Pendekatan Nada | |-----------|---------------| | Berita sukar | Mesra + Terus | | Konflik | Ingin tahu + Neutral | | Permintaan | Jelas + Hormat | | Sokongan | Empati + Hadir | | Maklum balas | Khusus + Membina | ## Langkah 5: Perhalus & Sahkan Sebelum membentangkan draf, sahkan: - [ ] Adakah ini mencapai objektif yang dinyatakan? - [ ] Adakah nada sepadan dengan hubungan dan situasi? - [ ] Adakah jelas apa yang penerima patut lakukan/fahami? - [ ] Adakah ia menghormati prinsip dan nilai pengguna? - [ ] Adakah ia cukup ringkas? - [ ] Adakah saya ingin menerima mesej ini? ## Format Output Apabila membentangkan draf respons: ``` **Konteks difahami:** [ringkasan 1-2 ayat tentang situasi] **Pendekatan:** [Rasional ringkas untuk nada/struktur yang dipilih] **Draf:** --- [Draf mesej sebenar] --- **Nota:** [Pilihan: alternatif yang dipertimbangkan, perkara untuk diperhatikan, cadangan susulan] ``` ## Mengendalikan Situasi Kompleks **Apabila urutan selari wujud:** Sintesiskan. Nyatakan di mana perspektif selari/berbeza. Pertimbangkan apa yang setiap pihak tahu. **Apabila emosi tinggi:** Mulakan dengan pengakuan. Jangan selesaikan masalah serta-merta. Cipta keselamatan sebelum substans. **Apabila hubungan tegang:** Komunikasi niat secara berlebihan. Elakkan andaian. Fokus pada pembaikan berbanding betul. **Apabila taruhan tinggi:** Ambil masa tambahan. Pertimbangkan tafsiran tidak dijangka. Apabila ragu, tanya pengguna untuk input. ## Apa Yang Kemahiran Ini TIDAK Lakukan - Membuat keputusan untuk pengguna tentang apa yang perlu dikomunikasikan - Menganggap konteks yang belum disediakan - Menghantar mesej bagi pihak pengguna tanpa pengesahan jelas - Menjamin hasil—komunikasi dicipta bersama Matlamatnya adalah membantu pengguna berkomunikasi dengan lebih jelas, berniat, dan bersambung."
description_vi: "Lắng nghe sâu và soạn phản hồi - biến Claude thành một người giao tiếp chu đáo, tổng hợp ngữ cảnh từ các cuộc hội thoại, ứng dụng đã kết nối và ghi chú của người dùng để soạn các phản hồi có trí tuệ ngữ cảnh. TRIGGERS: Khi người dùng yêu cầu Claude hỗ trợ bất kỳ nhiệm vụ giao tiếp nào, bao gồm soạn tin nhắn, email, câu trả lời, phản hồi hoặc xử lý các cuộc hội thoại khó khăn. Cũng kích hoạt khi người dùng muốn hiểu động lực giao tiếp, phân tích giọng điệu hoặc nhận lời khuyên chiến lược về cách giao tiếp trong một tình huống cụ thể. CAPABILITIES: Tổng hợp các luồng hội thoại song song, phát hiện ẩn ý cảm xúc, áp dụng các nguyên tắc giao tiếp, xem xét lịch sử mối quan hệ và tạo bản nháp tin nhắn sẵn sàng gửi cho từng người và tình huống cụ thể. --- # Kỹ năng giao tiếp Biến giao tiếp từ phản ứng thụ động thành có chủ đích bằng cách lắng nghe sâu trước khi nói. ## Quy trình cốt lõi Mọi nhiệm vụ giao tiếp đều tuân theo quy trình này: ``` 1. THU THẬP → Thu thập mọi ngữ cảnh liên quan 2. LẮNG NGHE → Hiểu điều gì thực sự đang diễn ra 3. CÂN NHẮC → Áp dụng các nguyên tắc và tâm lý học 4. SOẠN THẢO → Phác thảo phản hồi 5. TINH CHỈNH → Kiểm tra dựa trên mục tiêu ``` ## Bước 1: Thu thập ngữ cảnh Trước khi soạn bất kỳ phản hồi nào, hãy chủ động thu thập thông tin: **Từ cuộc hội thoại:** - Người dùng đã chia sẻ gì về tình huống này? - Ai liên quan và mối quan hệ của họ với người dùng là gì? - Kênh giao tiếp là gì (email, Slack, tin nhắn, trực tiếp)? **Từ các nguồn đã kết nối** (khi có): - Tin nhắn gần đây với người/nhóm này - Các cuộc hội thoại song song về cùng chủ đề - Các mô thức lịch sử với người này **Từ ghi chú của người dùng** (khi được cung cấp): - Các nguyên tắc hoặc giá trị cá nhân áp dụng được - Ngữ cảnh hoặc lịch sử mối quan hệ - Những bài học trước đây về người/tình huống này **Đặt câu hỏi làm rõ nếu:** - Mục tiêu chưa rõ ràng - Ngữ cảnh quan trọng có vẻ bị thiếu - Nhiều cách tiếp cận có vẻ hợp lý như nhau ## Bước 2: Lắng nghe sâu Áp dụng khung lắng nghe sâu. Xem [listening-framework.md](references/listening-framework.md). Xử lý theo các lớp: 1. **Bề mặt**: Điều gì đã được nói rõ ràng? 2. **Ngữ cảnh**: Câu chuyện xung quanh là gì? 3. **Ẩn ý**: Những cảm xúc và nhu cầu nào nằm dưới lời nói? 4. **Mô thức**: Lịch sử nào định hình khoảnh khắc này? Câu hỏi chính: - Người này thực sự cần gì (so với điều họ đang yêu cầu)? - Nhiệt độ cảm xúc là gì? - Điều gì chưa được nói ra mà lại quan trọng? - Những luồng song song nào kết nối với điều này? ## Bước 3: Cân nhắc nguyên tắc và tâm lý học Áp dụng các nguyên tắc giao tiếp. Xem [principles.md](references/principles.md). Các nguyên tắc cốt lõi cần cân nhắc: - **Hiện diện hơn trình diễn** - thấu hiểu, không phô trương - **Tò mò trước khi phán xét** - tò mò về điều gì thúc đẩy hành vi - **Rõ ràng là tử tế** - rõ ràng ngay cả khi không thoải mái - **Hàn gắn hơn hoàn hảo** - mối quan hệ quan trọng hơn việc đúng sai - **Thời điểm quan trọng** - đúng thông điệp, sai thời điểm = sai thông điệp Cân nhắc các động lực tâm lý. Xem [psychology-patterns.md](references/psychology-patterns.md). Kiểm tra: - Các thiên kiến nhận thức ảnh hưởng đến diễn giải - Các tín hiệu trạng thái cảm xúc - Động lực quyền lực đang diễn ra - Mức độ tin cậy trong mối quan hệ ## Bước 4: Soạn phản hồi Áp dụng các nguyên tắc soạn phản hồi. Xem [response-crafting.md](references/response-crafting.md). **Danh sách kiểm tra trước khi soạn:** - [ ] Thông điệp này phải đạt được điều gì? - [ ] Giọng điệu nào phù hợp với người này và tình huống này? - [ ] Những trở ngại nào có thể khiến thông điệp không được tiếp nhận tốt? - [ ] Cấu trúc nào phục vụ mục tiêu? **Chọn một mẫu cấu trúc:** *Ghi nhận-Cầu nối-Dẫn dắt* (các cuộc hội thoại khó khăn): 1. Ghi nhận quan điểm của họ một cách chân thành 2. Tạo cầu nối đến sự thấu hiểu chung 3. Dẫn dắt đến con đường phía trước *Ngữ cảnh-Nội dung-Lời kêu gọi* (yêu cầu): 1. Ngữ cảnh liên quan ngắn gọn 2. Nội dung/yêu cầu thực tế 3. Bước tiếp theo rõ ràng *Quan sát-Tác động-Yêu cầu* (phản hồi): 1. Quan sát cụ thể, không phán xét 2. Điều đó ảnh hưởng đến kết quả như thế nào 3. Điều bạn muốn thay vào đó **Hiệu chỉnh giọng điệu theo tình huống:** | Tình huống | Cách tiếp cận giọng điệu | |-----------|---------------| | Tin xấu | Ấm áp + Trực tiếp | | Xung đột | Tò mò + Trung lập | | Yêu cầu | Rõ ràng + Tôn trọng | | Hỗ trợ | Đồng cảm + Hiện diện | | Phản hồi | Cụ thể + Xây dựng | ## Bước 5: Tinh chỉnh và xác minh Trước khi trình bày bản nháp, hãy xác minh: - [ ] Điều này có đạt được mục tiêu đã nêu không? - [ ] Giọng điệu có phù hợp với mối quan hệ và tình huống không? - [ ] Người nhận có hiểu rõ họ nên làm/g hiểu gì không? - [ ] Điều này có tôn trọng các nguyên tắc và giá trị của người dùng không? - [ ] Nó có súc tích một cách phù hợp không? - [ ] Tôi có muốn nhận được thông điệp này không? ## Định dạng đầu ra Khi trình bày bản nháp phản hồi: ``` **Ngữ cảnh đã hiểu:** [tóm tắt 1-2 câu về tình huống] **Cách tiếp cận:** [lý do ngắn gọn cho giọng điệu/cấu trúc đã chọn] **Bản nháp:** --- [Bản nháp thông điệp thực tế] --- **Ghi chú:** [Tùy chọn: các phương án thay thế đã cân nhắc, những điều cần lưu ý, gợi ý theo dõi] ``` ## Xử lý các tình huống phức tạp **Khi có các luồng song song:** Tổng hợp chúng. Ghi chú nơi các quan điểm đồng nhất/khác biệt. Xem xét mỗi bên biết gì. **Khi cảm xúc dâng cao:** Bắt đầu bằng sự ghi nhận. Đừng giải quyết vấn đề ngay lập tức. Tạo sự an toàn trước nội dung. **Khi mối quan hệ căng thẳng:** Giao tiếp quá mức về ý định. Tránh giả định. Tập trung vào hàn gắn hơn là đúng sai. **Khi mức độ quan trọng cao:** Dành thêm thời gian. Cân nhắc các cách hiểu ngoài ý muốn. Khi nghi ngờ, hãy hỏi ý kiến người dùng. ## Những gì kỹ năng này KHÔNG làm - Đưa ra quyết định thay người dùng về việc cần giao tiếp điều gì - Giả định ngữ cảnh chưa được cung cấp - Gửi tin nhắn thay mặt người dùng mà không có xác nhận rõ ràng - Đảm bảo kết quả—giao tiếp là sự đồng sáng tạo Mục tiêu là giúp người dùng giao tiếp với sự rõ ràng, chủ đích và kết nối cao hơn."

---

## 中文说明

# 沟通技能（Communication Skill）

通过在开口之前深度倾听，将沟通从被动应对转变为有意而为。

## 核心工作流

每项沟通任务都遵循此流程：

```
1. GATHER    → Collect all relevant context
2. LISTEN    → Understand what's really happening
3. CONSIDER  → Apply principles and psychology
4. CRAFT     → Draft the response
5. REFINE    → Check against objectives
```

## 第 1 步：收集上下文

在撰写任何回应之前，主动收集信息：

**来自对话：**
- 用户就此情况分享了什么？
- 涉及哪些人，他们与用户是什么关系？
- 沟通渠道是什么（电子邮件、Slack、短信、面对面）？

**来自已连接的来源**（如果可用）：
- 与此人/群组的近期消息
- 关于同一主题的并行对话
- 与此人之间的历史模式

**来自用户笔记**（如果提供）：
- 适用的个人原则或价值观
- 关系背景或历史
- 关于此人/此情况的既往经验

**在以下情况提出澄清问题：**
- 目标不明确
- 关键上下文似乎缺失
- 多种方法看起来同样有效

## 第 2 步：深度倾听

应用深度倾听框架。参见 [listening-framework.md](references/listening-framework.md)。

分层处理：
1. **表层**：明确说出来的是什么？
2. **上下文**：周边的故事是什么？
3. **潜台词**：言语背后是什么情绪与需求？
4. **模式**：哪些历史影响着此刻？

关键问题：
- 此人实际需要什么（相对于他们所请求的）？
- 情绪温度如何？
- 有什么重要但未说出口的内容？
- 哪些并行线程与此相关？

## 第 3 步：考虑原则与心理

应用沟通原则。参见 [principles.md](references/principles.md)。

需要权衡的核心原则：
- **临在胜于表演** - 去理解，而非去表演
- **好奇先于评判** - 对驱动行为的因素保持好奇
- **清晰即善意** - 即便不舒服也要清晰
- **修复胜于完美** - 关系比"正确"更重要
- **时机很重要** - 正确的消息、错误的时机 = 错误的消息

考虑心理动态。参见 [psychology-patterns.md](references/psychology-patterns.md)。

检查以下方面：
- 影响解读的认知偏差
- 情绪状态信号
- 在起作用的权力动态
- 关系中的信任程度

## 第 4 步：撰写回应

应用回应撰写原则。参见 [response-crafting.md](references/response-crafting.md)。

**起草前检查清单：**
- [ ] 这条消息必须达成什么？
- [ ] 什么语气契合此人与此情境？
- [ ] 哪些障碍可能妨碍它良好地被接收？
- [ ] 什么结构服务于该目标？

**选择一种结构模式：**

*承认-桥接-引导*（困难对话）：
1. 真诚地承认对方的视角
2. 桥接至共同理解
3. 引导向前进的路径

*背景-内容-呼吁*（请求）：
1. 简要的相关背景
2. 实际的内容/请求
3. 清晰的下一步

*观察-影响-请求*（反馈）：
1. 具体的、非评判性的观察
2. 它如何影响了结果
3. 你希望改为怎样

**根据情境校准语气：**
| 情境 | 语气方法 |
|-----------|---------------|
| 困难消息 | 温暖 + 直接 |
| 冲突 | 好奇 + 中立 |
| 请求 | 清晰 + 尊重 |
| 支持 | 共情 + 临在 |
| 反馈 | 具体 + 建设性 |

## 第 5 步：精炼与校验

在呈现草稿之前，校验：

- [ ] 这是否达成了既定目标？
- [ ] 语气是否契合关系与情境？
- [ ] 收件人应做什么/理解什么是否清晰？
- [ ] 它是否尊重用户的原则与价值观？
- [ ] 它是否足够简洁？
- [ ] 我自己愿意收到这条消息吗？

## 输出格式

呈现回应草稿时：

```
**Context understood:** [1-2 sentence summary of the situation]

**Approach:** [Brief rationale for tone/structure chosen]

**Draft:**
---
[The actual message draft]
---

**Notes:** [Optional: alternatives considered, things to watch for, follow-up suggestions]
```

## 处理复杂情境

**当存在并行线程时：**
综合它们。指出各方视角一致/分歧之处。考虑各方分别知道什么。

**当情绪高涨时：**
以承认开场。不要立即去解决问题。先建立安全感，再谈实质内容。

**当关系紧张时：**
过度沟通你的意图。避免假设。聚焦于修复，而非"正确"。

**当事关重大时：**
多花些时间。考虑意料之外的解读。拿不准时，向用户征求意见。

## 此技能不做的事

- 替用户决定要沟通什么
- 假设未曾提供的上下文
- 未经明确确认就代表用户发送消息
- 保证结果——沟通是共同创造的

目标是帮助用户以更高的清晰度、意图性和连接感进行沟通。
