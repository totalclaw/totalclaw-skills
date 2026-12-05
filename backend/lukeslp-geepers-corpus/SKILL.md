---
name: geepers-corpus
description: 查询 COCA（当代美国英语语料库）语言学 API 的词频、搭配、索引和历史使用趋势。用于语言研究、写作帮助或了解美式英语中单词的实际使用方式。
description_en: "Query word frequency, collocations, indexes, and historical usage trends for COCA (Corpus of Contemporary American English) Linguistics API. Use it for language research, writing help, or to learn how words are actually used in American English."
description_ar: "تكرار كلمات الاستعلام، والتجميعات، والفهارس، واتجاهات الاستخدام التاريخية لعلم اللغة COCA (مجموعة اللغة الإنجليزية الأمريكية المعاصرة) API. استخدمه للبحث اللغوي أو المساعدة في الكتابة أو لمعرفة كيفية استخدام الكلمات فعليًا في اللغة الإنجليزية الأمريكية."
description_ms: "Kueri kekerapan perkataan, kolokasi, indeks dan trend penggunaan sejarah API linguistik COCA (Corpus of Contemporary American English). Untuk penyelidikan bahasa, bantuan penulisan atau memahami cara perkataan sebenarnya digunakan dalam bahasa Inggeris Amerika."
description_vi: "Truy vấn tần suất từ, kết hợp từ, chỉ mục và xu hướng sử dụng lịch sử của API ngôn ngữ học COCA (Corpus of Contemporary American English). Dùng cho nghiên cứu ngôn ngữ, hỗ trợ viết hoặc tìm hiểu cách dùng thực tế của từ trong tiếng Anh Mỹ."

---

# Dreamer Corpus

Access the COCA corpus API at `https://api.dr.eamer.dev`.

COCA contains 1+ billion words of contemporary American English from spoken, fiction, magazine, newspaper, and academic sources.

## Authentication

```bash
export DREAMER_API_KEY=your_key_here
```

## Endpoints

### Word Search / Concordance
```
GET https://api.dr.eamer.dev/v1/corpus/search?word=serendipity&limit=20
```
Returns KWIC (keyword-in-context) examples showing the word in actual usage.

### Collocations
```
GET https://api.dr.eamer.dev/v1/corpus/collocations?word=run&pos=verb&limit=20
```
Returns words that statistically co-occur with the target word (MI score, frequency).

### Frequency
```
GET https://api.dr.eamer.dev/v1/corpus/frequency?word=algorithm&genre=academic
```
Returns frequency per million words, with optional genre filter: `spoken`, `fiction`, `magazine`, `newspaper`, `academic`.

## When to Use
- Checking how formal or common a word is in real American English
- Finding natural collocations for writing assistance
- Linguistic research on word usage patterns
- Historical frequency trends across decades

## Don't Use When
- You need non-English corpora
- You need corpora other than contemporary American English (COCA is 1990-present)
