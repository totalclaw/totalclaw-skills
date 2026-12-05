---
name: hebrew-nikud
description: AI 代理的希伯来语 nikud（元音点）参考。纠正动词变形 (binyanim)、dagesh、性别后缀、同形异义词和常见错误的 nikud 规则。在将 nikud 添加到希伯来语文本（尤其是 TTS）之前使用。
description_en: "Hebrew nikud (vowel point) reference for AI agents. nikud rules that correct verb conjugations (binyanim), dagesh, gender suffixes, homographs, and common errors. Used before adding nikud to a Hebrew text (especially TTS)."
description_ar: "مرجع عبري nikud (حرف علة) لوكلاء الذكاء الاصطناعي. قواعد النكود التي تصحح تصريفات الأفعال (بنيانيم)، والداغيش، ولاحقات الجنس، والتجانس، والأخطاء الشائعة. يُستخدم قبل إضافة النكود إلى النص العبري (خاصة تحويل النص إلى كلام)."
description_ms: "Rujukan nikud (titik vokal) Ibrani untuk ejen AI. Betulkan konjugasi kata kerja (binyanim), dagesh, akhiran jantina, homograf dan peraturan nikud yang lazim salah. Gunakan sebelum menambah nikud pada teks Ibrani (terutamanya TTS)."
description_vi: "Tham chiếu nikud (dấu nguyên âm) tiếng Do Thái cho tác nhân AI. Sửa quy tắc nikud cho biến đổi động từ (binyanim), dagesh, hậu tố giống, từ đồng âm và lỗi phổ biến. Dùng trước khi thêm nikud vào văn bản tiếng Do Thái (đặc biệt là TTS)."
tags: [hebrew, nikud, vowels, pronunciation, tts, language, reference]
allowed-tools: []
---

# Hebrew Nikud (ניקוד) Reference

A reference guide for adding **selective nikud** to Hebrew text. Designed for AI agents that need accurate pronunciation hints (e.g., for TTS).

## Golden Rule

**Only add nikud when you're 100% certain it's correct.** Wrong nikud is worse than no nikud — the TTS model will read your mistake literally instead of guessing correctly from context.

## When to Add Nikud

1. **Ambiguous consonants** (dagesh in בכ"פ)
2. **Gender-specific suffixes**
3. **Homographs** (same spelling, different pronunciation)
4. **Foreign names and loanwords**
5. **Stress placement** that changes meaning

When in doubt — don't nikud. Let the TTS model guess from context.

---

## 1. Vowel Symbols Reference

| Symbol | Name | Sound | Example |
|--------|------|-------|---------|
| ַ | פַּתָח (Patach) | a | כַּלְבּ (kalb) |
| ָ | קָמָץ (Kamatz) | a (sometimes o) | שָׁלוֹם (shalom) |
| ֶ | סֶגוֹל (Segol) | e | מֶלֶךְ (melekh) |
| ֵ | צֵרֵי (Tzere) | e | לֵב (lev) |
| ִ | חִירִיק (Hiriq) | i | סִפֵּר (siper) |
| ֹ | חוֹלָם (Holam) | o | כֹּל (kol) |
| וֹ | חוֹלָם מָלֵא | o | שׁוֹמֵר (shomer) |
| ֻ | קֻבּוּץ (Kubutz) | u | קֻבּוּץ (kubutz) |
| וּ | שׁוּרוּק (Shuruk) | u | סוּס (sus) |
| ְ | שְׁוָא (Shva) | silent or e | זְמַן (zman) |
| ֲ | חֲטַף פַּתַח | short a | חֲלוֹם (khalom) |
| ֱ | חֲטַף סֶגוֹל | short e | נֶאֱמָן (ne'eman) |
| ֳ | חֲטַף קָמָץ | short o | צׇהֳרַיִם (tzohorayim) |

### Shva Rules (שְׁוָא)
- **Start of word** → vocal (na): בְּרֵאשִׁית (bereshit)
- **End of word** → silent (nach): כָּתַבְתְּ (katavt)
- **Two consecutive** → first silent, second vocal: יִשְׁמְרוּ (yishmeru)
- **After long vowel** → vocal: כּוֹתְבִים (kotvim)
- **After short vowel** → silent: מַלְכָּה (malka)

---

## 2. Dagesh (דגש) — Hard vs Soft Consonants

### Begedkefet (בגדכפ"ת)

Six letters historically changed sound with dagesh. In **modern Hebrew**, only three still have audible differences:

| Letter | With dagesh (hard) | Without dagesh (soft) | Audible in modern Hebrew? |
|--------|-------------------|----------------------|--------------------------|
| בּ | B | V (ב) | ✅ Yes |
| גּ | G | Gh (ג) | ❌ No (both G) |
| דּ | D | Dh (ד) | ❌ No (both D) |
| כּ | K | Kh (כ) | ✅ Yes |
| פּ | P | F (פ) | ✅ Yes |
| תּ | T | Th (ת) | ❌ No (both T) |

**For TTS purposes, only בכ"פ matter** (B/V, K/Kh, P/F).

### When does dagesh appear?

**Dagesh Lene (light)** — hardening, in begedkefet letters:
- At the start of a word (after pause): בַּיִת (bayit)
- After a silent shva: מִסְפָּר (mispar - the פ has dagesh)

**Dagesh Forte (strong)** — doubling, in any letter except gutturals (אהחע"ר):
- After the definite article הַ: הַבַּיִת (habayit)
- In Pi'el/Pu'al/Hitpa'el verb patterns: סִפֵּר, דִּבֵּר
- After prepositions with article: בַּבַּיִת (babayit)

### Common dagesh examples for TTS

**Pe/Fe (פּ/פ) — most error-prone:**
- פִּיצָה (pizza), פִּייר (Pierre), פַּעַם (pa'am)
- פּוֹלִיטִיקָה (politika), פָּרִיז (Paris)
- אוֹפֶּרָה (opera), קָפּוּצִ'ינוֹ (cappuccino)

**Bet/Vet (בּ/ב):**
- בְּסֵדֶר (b'seder), בְּדִיוּק (bediyuk), בְּרָכָה (brakha)
- בּוֹסְטוֹן (Boston), בֵּירָה (bira - beer)

**Kaf/Khaf (כּ/כ):**
- כּוֹס (kos), כַּמָּה (kama), כּוֹכָב (kokhav)
- כְּרִיסְטִינָה (Christina)

---

## 3. Verb Conjugations (בניינים)

Hebrew has 7 verb patterns. **This is the hardest part** — if unsure of the binyan, don't nikud the verb.

### פָּעַל (Pa'al / Qal) — Basic active
| Form | Pattern | Example |
|------|---------|---------|
| Past 3ms | קָטַל | כָּתַב (wrote), שָׁמַר (guarded), לָמַד (learned) |
| Past 3fs | קָטְלָה | כָּתְבָה, שָׁמְרָה |
| Past 1s | קָטַלְתִּי | כָּתַבְתִּי |
| Present ms | קוֹטֵל | כּוֹתֵב (writes), שׁוֹמֵר, לוֹמֵד |
| Present fs | קוֹטֶלֶת | כּוֹתֶבֶת |
| Future 3ms | יִקְטוֹל | יִכְתּוֹב, יִשְׁמוֹר |
| Infinitive | לִקְטוֹל | לִכְתּוֹב, לִשְׁמוֹר |

### פִּעֵל (Pi'el) — Intensive active
| Form | Pattern | Example |
|------|---------|---------|
| Past 3ms | קִטֵּל | סִפֵּר (told), דִּבֵּר (spoke), בִּקֵּשׁ (asked), לִמֵּד (taught) |
| Past 3fs | קִטְּלָה | סִפְּרָה, דִּבְּרָה |
| Present ms | מְקַטֵּל | מְסַפֵּר (tells), מְדַבֵּר (speaks), מְלַמֵּד (teaches) |
| Future 3ms | יְקַטֵּל | יְסַפֵּר, יְדַבֵּר |
| Infinitive | לְקַטֵּל | לְסַפֵּר, לְדַבֵּר |

### הִפְעִיל (Hif'il) — Causative active
| Form | Pattern | Example |
|------|---------|---------|
| Past 3ms | הִקְטִיל | הִסְבִּיר (explained), הִזְמִין (invited), הִתְחִיל (started) |
| Present ms | מַקְטִיל | מַסְבִּיר (explains), מַזְמִין (invites) |
| Future 3ms | יַקְטִיל | יַסְבִּיר, יַזְמִין |
| Infinitive | לְהַקְטִיל | לְהַסְבִּיר, לְהַזְמִין |

### הִתְפַּעֵל (Hitpa'el) — Reflexive
| Form | Pattern | Example |
|------|---------|---------|
| Past 3ms | הִתְקַטֵּל | הִתְקַשֵּׁר (called), הִסְתַּכֵּל (looked) |
| Present ms | מִתְקַטֵּל | מִתְקַשֵּׁר, מִסְתַּכֵּל |
| Infinitive | לְהִתְקַטֵּל | לְהִתְקַשֵּׁר |

### נִפְעַל (Nif'al) — Passive of Pa'al
| Form | Pattern | Example |
|------|---------|---------|
| Past 3ms | נִקְטַל | נִכְתַּב (was written), נִשְׁמַר (was guarded) |
| Present ms | נִקְטָל | נִכְתָּב, נִשְׁמָר |
| Infinitive | לְהִקָּטֵל | לְהִכָּתֵב |

### פֻּעַל (Pu'al) — Passive of Pi'el
| Form | Pattern | Example |
|------|---------|---------|
| Past 3ms | קֻטַּל | סֻפַּר (was told), בֻּקַּשׁ (was requested) |
| Present ms | מְקֻטָּל | מְסֻפָּר (is told), מְבֻקָּשׁ (wanted/requested) |

### הֻפְעַל (Huf'al) — Passive of Hif'il
| Form | Pattern | Example |
|------|---------|---------|
| Past 3ms | הֻקְטַל | הֻסְבַּר (was explained), הֻזְמַן (was invited) |
| Present ms | מֻקְטָל | מֻסְבָּר (is explained), מֻזְמָן (is invited) |

### ⚠️ Common Verb Confusions

| Word | Wrong | Right | Why |
|------|-------|-------|-----|
| סיפר | סָפַר (counted, Pa'al) | סִפֵּר (told, Pi'el) | Different binyan! |
| דיבר | דָּבַר (thing/noun) | דִּבֵּר (spoke, Pi'el) | Noun vs verb |
| ביקש | בָּקַשׁ | בִּקֵּשׁ (asked, Pi'el) | Pi'el, not Pa'al |
| למד | לָמַד (learned, Pa'al) | לִמֵּד (taught, Pi'el) | Pa'al vs Pi'el |
| הסביר | הֶסְבֵּר | הִסְבִּיר (explained, Hif'il) | Hif'il pattern |
| שמר | שָׂמַר (guarded) | שִׂמֵּר (preserved, Pi'el) | Context-dependent |

**Rule of thumb:**
- Simple action → Pa'al (כָּתַב wrote, שָׁמַר guarded)
- Intensive / caused action → Pi'el (סִפֵּר told, דִּבֵּר spoke, לִמֵּד taught)
- Made someone do → Hif'il (הִסְבִּיר explained, הִזְמִין invited)
- Was done to → Nif'al/Pu'al/Huf'al (נִכְתַּב was written)

---

## 4. Gender Suffixes

| Suffix | Male | Female |
|--------|------|--------|
| Your (singular) | ְךָ (-kha) | ֵךְ (-ekh) |
| You (pronoun) | אַתָּה | אַתְּ |
| To you | לְךָ | לָךְ |
| You (object) | אוֹתְךָ | אוֹתָךְ |
| Of you | שֶׁלְּךָ | שֶׁלָּךְ |
| Your (plural) | ְכֶם (-khem, m) | ְכֶן (-khen, f) |

### Examples
```
מה שלומְךָ? (to male)
מה שלומֵךְ? (to female)
יש לְךָ זמן? (to male)
יש לָךְ זמן? (to female)
אני אוהב אוֹתְךָ (male object)
אני אוהב אוֹתָךְ (female object)
```

---

## 5. Common Homographs

Words spelled the same but pronounced differently:

| Spelling | Pronunciation 1 | Pronunciation 2 | Pronunciation 3 |
|----------|-----------------|-----------------|-----------------|
| ספר | סֵפֶר (book) | סָפַר (counted) | סִפֵּר (told) / סַפָּר (barber) |
| בקר | בּוֹקֶר (morning) | בָּקָר (cattle) | בִּקֵּר (visited) |
| עולם | עוֹלָם (world) | עוֹלֵם (concealing) | |
| ילד | יֶלֶד (child) | יָלַד (gave birth) | |
| חלק | חֵלֶק (part) | חָלָק (smooth) | חִלֵּק (divided) |
| קרא | קָרָא (read/called) | קוֹרֵא (reader) | |
| ערב | עֶרֶב (evening) | עָרֵב (pleasant) | עָרַב (guaranteed) |
| כלב | כֶּלֶב (dog) | כָּלֵב (Caleb, name) | |
| אכל | אָכַל (ate) | אוֹכֵל (food/eating) | |
| גדול | גָּדוֹל (big) | גִּדּוּל (growth/tumor) | |

---

## 6. Foreign Names & Loanwords

The model often mispronounces foreign words. Add dagesh for P/B/K sounds:

| Word | Nikud | Why |
|------|-------|-----|
| פִּייר (Pierre) | dagesh in פ | P not F |
| פָּרִיז (Paris) | dagesh in פ | P not F |
| פִּיצָה (pizza) | dagesh in פ | P not F |
| בּוֹסְטוֹן (Boston) | dagesh in ב | B not V |
| כְּרִיסְטִינָה (Christina) | dagesh in כ | K not Kh |
| פּוֹלִין (Poland) | dagesh in פ | P not F |
| קָפּוּצִ'ינוֹ (cappuccino) | dagesh in פ | P not F |
| בּוּדָפֶּשְׁט (Budapest) | dagesh in בּ and פּ | B and P |
| פּוֹרְטוּגָל (Portugal) | dagesh in פ | P not F |
| בַּרְצֶלוֹנָה (Barcelona) | dagesh in ב | B not V |

---

## 7. Preposition Nikud Rules

Prepositions בְּ (be-), כְּ (ke-), לְ (le-) change nikud in certain situations:

| Before... | Rule | Example |
|-----------|------|---------|
| Regular consonant | Shva: בְּ | בְּבַיִת (bevayit) |
| Shva consonant | Hiriq: בִּ | בִּירוּשָׁלַיִם (birushalayim) |
| Definite article הַ | Absorb article: בַּ | בַּבַּיִת (babayit = in the house) |
| Hataf vowel | Match the hataf | בַּאֲמִתָּה (ba'amita) |

---

## 8. Quick Decision Tree

```
Should I add nikud to this word?
│
├─ Is it a common word with obvious pronunciation?
│  └─ YES → Don't nikud (מה, יש, אני, הוא, שלום, טוב, etc.)
│
├─ Is it a בכ"פ letter that could go either way?
│  └─ YES → Add dagesh if it's P/B/K (not F/V/Kh)
│
├─ Is it a gender suffix (ך, את)?
│  └─ YES → Add nikud for the correct gender
│
├─ Could it be read as a different word (homograph)?
│  └─ YES → Add nikud to disambiguate
│
├─ Is it a foreign name or loanword?
│  └─ YES → Add dagesh for P/B/K sounds
│
├─ Is it a verb where the binyan matters?
│  │
│  ├─ Am I certain of the binyan?
│  │  └─ YES → Add nikud per the binyan table above
│  │
│  └─ Am I NOT certain?
│     └─ DON'T nikud it! Let TTS guess.
│
├─ Am I 100% sure of the correct nikud?
│  ├─ YES → Add it
│  └─ NO → Don't add it!
│
└─ Default: Don't nikud.
```

---

## 9. Common Mistakes to Avoid

1. **Over-nikuding** — Adding nikud to every word makes TTS worse, not better
2. **Wrong binyan** — סָפַר (counted) instead of סִפֵּר (told) is a classic
3. **Forgetting dagesh in loanwords** — פיצה sounds like "fitza" without dagesh
4. **Kamatz vs Kamatz Katan** — Both look like ָ but kamatz katan sounds "o" (כָּל = kol)
5. **Mixing gender suffixes** — ְךָ (male) vs ֵךְ (female) are easy to confuse
6. **Nikuding when unsure** — If you're not 100% certain, DON'T. The TTS model's contextual guess is usually better than wrong nikud.

---

## 中文说明

# 希伯来语 Nikud (ניקוד) 参考

一份为希伯来语文本添加**选择性 nikud（元音点）**的参考指南。专为需要准确发音提示（例如用于 TTS）的 AI 代理设计。

## 黄金法则

**仅在你 100% 确定正确时才添加 nikud。** 错误的 nikud 比没有 nikud 更糟糕 —— TTS 模型会照字面读出你的错误，而不是根据上下文正确猜测。

## 何时添加 Nikud

1. **歧义辅音**（בכ"פ 中的 dagesh）
2. **性别特定后缀**
3. **同形异义词**（拼写相同，发音不同）
4. **外来人名和借词**
5. **改变含义的重音位置**

拿不准时 —— 不要加 nikud。让 TTS 模型根据上下文猜测。

---

## 1. 元音符号参考

| 符号 | 名称 | 发音 | 示例 |
|--------|------|-------|---------|
| ַ | פַּתָח (Patach) | a | כַּלְבּ (kalb) |
| ָ | קָמָץ (Kamatz) | a（有时为 o） | שָׁלוֹם (shalom) |
| ֶ | סֶגוֹל (Segol) | e | מֶלֶךְ (melekh) |
| ֵ | צֵרֵי (Tzere) | e | לֵב (lev) |
| ִ | חִירִיק (Hiriq) | i | סִפֵּר (siper) |
| ֹ | חוֹלָם (Holam) | o | כֹּל (kol) |
| וֹ | חוֹלָם מָלֵא | o | שׁוֹמֵר (shomer) |
| ֻ | קֻבּוּץ (Kubutz) | u | קֻבּוּץ (kubutz) |
| וּ | שׁוּרוּק (Shuruk) | u | סוּס (sus) |
| ְ | שְׁוָא (Shva) | 不发音或 e | זְמַן (zman) |
| ֲ | חֲטַף פַּתַח | 短 a | חֲלוֹם (khalom) |
| ֱ | חֲטַף סֶגוֹל | 短 e | נֶאֱמָן (ne'eman) |
| ֳ | חֲטַף קָמָץ | 短 o | צׇהֳרַיִם (tzohorayim) |

### Shva 规则 (שְׁוָא)
- **词首** → 发音的（na）：בְּרֵאשִׁית (bereshit)
- **词尾** → 不发音的（nach）：כָּתַבְתְּ (katavt)
- **两个连续** → 第一个不发音，第二个发音：יִשְׁמְרוּ (yishmeru)
- **长元音之后** → 发音的：כּוֹתְבִים (kotvim)
- **短元音之后** → 不发音的：מַלְכָּה (malka)

---

## 2. Dagesh (דגש) —— 硬辅音与软辅音

### Begedkefet (בגדכפ"ת)

六个字母在历史上会因 dagesh 而改变发音。在**现代希伯来语**中，只有三个仍有可听辨的差异：

| 字母 | 带 dagesh（硬） | 不带 dagesh（软） | 现代希伯来语中可听辨吗？ |
|--------|-------------------|----------------------|--------------------------|
| בּ | B | V (ב) | ✅ 是 |
| גּ | G | Gh (ג) | ❌ 否（都是 G） |
| דּ | D | Dh (ד) | ❌ 否（都是 D） |
| כּ | K | Kh (כ) | ✅ 是 |
| פּ | P | F (פ) | ✅ 是 |
| תּ | T | Th (ת) | ❌ 否（都是 T） |

**就 TTS 而言，只有 בכ"פ 重要**（B/V、K/Kh、P/F）。

### Dagesh 何时出现？

**Dagesh Lene（轻）** —— 硬化，出现在 begedkefet 字母中：
- 在词首（停顿之后）：בַּיִת (bayit)
- 在不发音的 shva 之后：מִסְפָּר (mispar —— 其中 פ 带 dagesh)

**Dagesh Forte（强）** —— 双写，出现在除喉音（אהחע"ר）以外的任何字母中：
- 在定冠词 הַ 之后：הַבַּיִת (habayit)
- 在 Pi'el/Pu'al/Hitpa'el 动词式中：סִפֵּר, דִּבֵּר
- 在带冠词的介词之后：בַּבַּיִת (babayit)

### 用于 TTS 的常见 dagesh 示例

**Pe/Fe (פּ/פ) —— 最易出错：**
- פִּיצָה (pizza), פִּייר (Pierre), פַּעַם (pa'am)
- פּוֹלִיטִיקָה (politika), פָּרִיז (Paris)
- אוֹפֶּרָה (opera), קָפּוּצִ'ינוֹ (cappuccino)

**Bet/Vet (בּ/ב)：**
- בְּסֵדֶר (b'seder), בְּדִיוּק (bediyuk), בְּרָכָה (brakha)
- בּוֹסְטוֹן (Boston), בֵּירָה (bira - beer)

**Kaf/Khaf (כּ/כ)：**
- כּוֹס (kos), כַּמָּה (kama), כּוֹכָב (kokhav)
- כְּרִיסְטִינָה (Christina)

---

## 3. 动词变位 (בניינים)

希伯来语有 7 种动词式。**这是最难的部分** —— 如果不确定 binyan，不要给该动词加 nikud。

### פָּעַל (Pa'al / Qal) —— 基本主动态
| 形式 | 模式 | 示例 |
|------|---------|---------|
| 过去时 3ms | קָטַל | כָּתַב (wrote), שָׁמַר (guarded), לָמַד (learned) |
| 过去时 3fs | קָטְלָה | כָּתְבָה, שָׁמְרָה |
| 过去时 1s | קָטַלְתִּי | כָּתַבְתִּי |
| 现在时 ms | קוֹטֵל | כּוֹתֵב (writes), שׁוֹמֵר, לוֹמֵד |
| 现在时 fs | קוֹטֶלֶת | כּוֹתֶבֶת |
| 将来时 3ms | יִקְטוֹל | יִכְתּוֹב, יִשְׁמוֹר |
| 不定式 | לִקְטוֹל | לִכְתּוֹב, לִשְׁמוֹר |

### פִּעֵל (Pi'el) —— 强化主动态
| 形式 | 模式 | 示例 |
|------|---------|---------|
| 过去时 3ms | קִטֵּל | סִפֵּר (told), דִּבֵּר (spoke), בִּקֵּשׁ (asked), לִמֵּד (taught) |
| 过去时 3fs | קִטְּלָה | סִפְּרָה, דִּבְּרָה |
| 现在时 ms | מְקַטֵּל | מְסַפֵּר (tells), מְדַבֵּר (speaks), מְלַמֵּד (teaches) |
| 将来时 3ms | יְקַטֵּל | יְסַפֵּר, יְדַבֵּר |
| 不定式 | לְקַטֵּל | לְסַפֵּר, לְדַבֵּר |

### הִפְעִיל (Hif'il) —— 使役主动态
| 形式 | 模式 | 示例 |
|------|---------|---------|
| 过去时 3ms | הִקְטִיל | הִסְבִּיר (explained), הִזְמִין (invited), הִתְחִיל (started) |
| 现在时 ms | מַקְטִיל | מַסְבִּיר (explains), מַזְמִין (invites) |
| 将来时 3ms | יַקְטִיל | יַסְבִּיר, יַזְמִין |
| 不定式 | לְהַקְטִיל | לְהַסְבִּיר, לְהַזְמִין |

### הִתְפַּעֵל (Hitpa'el) —— 反身态
| 形式 | 模式 | 示例 |
|------|---------|---------|
| 过去时 3ms | הִתְקַטֵּל | הִתְקַשֵּׁר (called), הִסְתַּכֵּל (looked) |
| 现在时 ms | מִתְקַטֵּל | מִתְקַשֵּׁר, מִסְתַּכֵּל |
| 不定式 | לְהִתְקַטֵּל | לְהִתְקַשֵּׁר |

### נִפְעַל (Nif'al) —— Pa'al 的被动态
| 形式 | 模式 | 示例 |
|------|---------|---------|
| 过去时 3ms | נִקְטַל | נִכְתַּב (was written), נִשְׁמַר (was guarded) |
| 现在时 ms | נִקְטָל | נִכְתָּב, נִשְׁמָר |
| 不定式 | לְהִקָּטֵל | לְהִכָּתֵב |

### פֻּעַל (Pu'al) —— Pi'el 的被动态
| 形式 | 模式 | 示例 |
|------|---------|---------|
| 过去时 3ms | קֻטַּל | סֻפַּר (was told), בֻּקַּשׁ (was requested) |
| 现在时 ms | מְקֻטָּל | מְסֻפָּר (is told), מְבֻקָּשׁ (wanted/requested) |

### הֻפְעַל (Huf'al) —— Hif'il 的被动态
| 形式 | 模式 | 示例 |
|------|---------|---------|
| 过去时 3ms | הֻקְטַל | הֻסְבַּר (was explained), הֻזְמַן (was invited) |
| 现在时 ms | מֻקְטָל | מֻסְבָּר (is explained), מֻזְמָן (is invited) |

### ⚠️ 常见动词混淆

| 词 | 错误 | 正确 | 原因 |
|------|-------|-------|-----|
| סיפר | סָפַר (counted, Pa'al) | סִפֵּר (told, Pi'el) | binyan 不同！ |
| דיבר | דָּבַר (thing/noun) | דִּבֵּר (spoke, Pi'el) | 名词 vs 动词 |
| ביקש | בָּקַשׁ | בִּקֵּשׁ (asked, Pi'el) | 是 Pi'el，不是 Pa'al |
| למד | לָמַד (learned, Pa'al) | לִמֵּד (taught, Pi'el) | Pa'al vs Pi'el |
| הסביר | הֶסְבֵּר | הִסְבִּיר (explained, Hif'il) | Hif'il 模式 |
| שמר | שָׂמַר (guarded) | שִׂמֵּר (preserved, Pi'el) | 取决于上下文 |

**经验法则：**
- 简单动作 → Pa'al (כָּתַב wrote, שָׁמַר guarded)
- 强化 / 致使的动作 → Pi'el (סִפֵּר told, דִּבֵּר spoke, לִמֵּד taught)
- 使某人做某事 → Hif'il (הִסְבִּיר explained, הִזְמִין invited)
- 被施以某动作 → Nif'al/Pu'al/Huf'al (נִכְתַּב was written)

---

## 4. 性别后缀

| 后缀 | 阳性 | 阴性 |
|--------|------|--------|
| 你的（单数） | ְךָ (-kha) | ֵךְ (-ekh) |
| 你（代词） | אַתָּה | אַתְּ |
| 给你 | לְךָ | לָךְ |
| 你（宾格） | אוֹתְךָ | אוֹתָךְ |
| 你的（所属） | שֶׁלְּךָ | שֶׁלָּךְ |
| 你们的（复数） | ְכֶם (-khem, m) | ְכֶן (-khen, f) |

### 示例
```
מה שלומְךָ? (to male)
מה שלומֵךְ? (to female)
יש לְךָ זמן? (to male)
יש לָךְ זמן? (to female)
אני אוהב אוֹתְךָ (male object)
אני אוהב אוֹתָךְ (female object)
```

---

## 5. 常见同形异义词

拼写相同但发音不同的词：

| 拼写 | 发音 1 | 发音 2 | 发音 3 |
|----------|-----------------|-----------------|-----------------|
| ספר | סֵפֶר (book) | סָפַר (counted) | סִפֵּר (told) / סַפָּר (barber) |
| בקר | בּוֹקֶר (morning) | בָּקָר (cattle) | בִּקֵּר (visited) |
| עולם | עוֹלָם (world) | עוֹלֵם (concealing) | |
| ילד | יֶלֶד (child) | יָלַד (gave birth) | |
| חלק | חֵלֶק (part) | חָלָק (smooth) | חִלֵּק (divided) |
| קרא | קָרָא (read/called) | קוֹרֵא (reader) | |
| ערב | עֶרֶב (evening) | עָרֵב (pleasant) | עָרַב (guaranteed) |
| כלב | כֶּלֶב (dog) | כָּלֵב (Caleb, name) | |
| אכל | אָכַל (ate) | אוֹכֵל (food/eating) | |
| גדול | גָּדוֹל (big) | גִּדּוּל (growth/tumor) | |

---

## 6. 外来人名与借词

模型常常把外来词读错。为 P/B/K 音添加 dagesh：

| 词 | Nikud | 原因 |
|------|-------|-----|
| פִּייר (Pierre) | פ 中带 dagesh | 是 P 不是 F |
| פָּרִיז (Paris) | פ 中带 dagesh | 是 P 不是 F |
| פִּיצָה (pizza) | פ 中带 dagesh | 是 P 不是 F |
| בּוֹסְטוֹן (Boston) | ב 中带 dagesh | 是 B 不是 V |
| כְּרִיסְטִינָה (Christina) | כ 中带 dagesh | 是 K 不是 Kh |
| פּוֹלִין (Poland) | פ 中带 dagesh | 是 P 不是 F |
| קָפּוּצִ'ינוֹ (cappuccino) | פ 中带 dagesh | 是 P 不是 F |
| בּוּדָפֶּשְׁט (Budapest) | בּ 和 פּ 中带 dagesh | B 和 P |
| פּוֹרְטוּגָל (Portugal) | פ 中带 dagesh | 是 P 不是 F |
| בַּרְצֶלוֹנָה (Barcelona) | ב 中带 dagesh | 是 B 不是 V |

---

## 7. 介词 Nikud 规则

介词 בְּ (be-)、כְּ (ke-)、לְ (le-) 在特定情况下会改变 nikud：

| 在……之前 | 规则 | 示例 |
|-----------|------|---------|
| 普通辅音 | Shva：בְּ | בְּבַיִת (bevayit) |
| Shva 辅音 | Hiriq：בִּ | בִּירוּשָׁלַיִם (birushalayim) |
| 定冠词 הַ | 吸收冠词：בַּ | בַּבַּיִת (babayit = in the house) |
| Hataf 元音 | 匹配该 hataf | בַּאֲמִתָּה (ba'amita) |

---

## 8. 快速决策树

```
Should I add nikud to this word?
│
├─ Is it a common word with obvious pronunciation?
│  └─ YES → Don't nikud (מה, יש, אני, הוא, שלום, טוב, etc.)
│
├─ Is it a בכ"פ letter that could go either way?
│  └─ YES → Add dagesh if it's P/B/K (not F/V/Kh)
│
├─ Is it a gender suffix (ך, את)?
│  └─ YES → Add nikud for the correct gender
│
├─ Could it be read as a different word (homograph)?
│  └─ YES → Add nikud to disambiguate
│
├─ Is it a foreign name or loanword?
│  └─ YES → Add dagesh for P/B/K sounds
│
├─ Is it a verb where the binyan matters?
│  │
│  ├─ Am I certain of the binyan?
│  │  └─ YES → Add nikud per the binyan table above
│  │
│  └─ Am I NOT certain?
│     └─ DON'T nikud it! Let TTS guess.
│
├─ Am I 100% sure of the correct nikud?
│  ├─ YES → Add it
│  └─ NO → Don't add it!
│
└─ Default: Don't nikud.
```

---

## 9. 应避免的常见错误

1. **过度加 nikud** —— 给每个词都加 nikud 会让 TTS 变差而不是变好
2. **错误的 binyan** —— 把 סִפֵּר (told) 误作 סָפַר (counted) 是经典错误
3. **借词中遗漏 dagesh** —— 不带 dagesh 时 פיצה 听起来像 "fitza"
4. **Kamatz vs Kamatz Katan** —— 二者看起来都像 ָ，但 kamatz katan 发 "o" 音（כָּל = kol）
5. **混淆性别后缀** —— ְךָ（阳性）vs ֵךְ（阴性）很容易搞混
6. **不确定时仍加 nikud** —— 如果你不是 100% 确定，就不要加。TTS 模型基于上下文的猜测通常比错误的 nikud 更好。
