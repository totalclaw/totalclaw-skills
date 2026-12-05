---
name: baidu-baike-data
description: 百度百科组件是一款旨在查询各种名词的权威百科解释的知识服务工具。其核心功能是给定用户提供的特定“名词”（物体、人、地点、概念、事件等），返回来自百度百科的标准化、详细的词条解释。
description_en: >-
  Baidu Encyclopedia component is a knowledge service tool designed to query authoritative encyclopedia explanations of various terms. Its core function is to return a standardized and detailed entry explanation from Baidu Encyclopedia given a specific "noun" (object, person, place, concept, event, etc.) provided by the user.
description_ar: >-
  يعد مكون Baidu Encyclopedia أداة خدمة معرفية مصممة للاستعلام عن تفسيرات الموسوعة الموثوقة لمختلف المصطلحات. وتتمثل وظيفتها الأساسية في إرجاع شرح إدخال موحد ومفصل من Baidu Encyclopedia مع إعطاء "اسم" محدد (كائن، شخص، مكان، مفهوم، حدث، وما إلى ذلك) يقدمه المستخدم.
description_ms: >-
  Komponen Baidu Baike ialah alat perkhidmatan pengetahuan yang bertujuan untuk mencari penjelasan ensiklopedia berwibawa bagi pelbagai istilah. Fungsi terasnya ialah diberikan "istilah" tertentu yang disediakan oleh pengguna (objek, orang, tempat, konsep, peristiwa, dsb.), ia mengembalikan penjelasan entri yang standard dan terperinci daripada Baidu Baike.
description_vi: >-
  Thành phần Baidu Bách khoa là công cụ dịch vụ tri thức nhằm tra cứu giải thích bách khoa có thẩm quyền cho các danh từ khác nhau. Chức năng cốt lõi của nó là với một "danh từ" cụ thể do người dùng cung cấp (vật thể, người, địa điểm, khái niệm, sự kiện, v.v.), trả về giải thích mục từ chuẩn hóa, chi tiết từ Baidu Bách khoa.
homepage: https://baike.baidu.com/
metadata: { "openclaw": { "emoji": "📖", "requires": { "bins": ["python3"] ,"env":["BAIDU_API_KEY"]},"primaryEnv":"BAIDU_API_KEY" } }
---

# Baidu Baike

Query encyclopedia entries from Baidu Baike.

## Two Usage Scenarios

### Scenario 1: Direct Search
Get default matching entry for a keyword.
```bash
python3 scripts/baidu_baike.py --search_type=lemmaTitle --search_key="keyword"
```

### Scenario 2: Homonym Resolution
When term has multiple entries, list them and select by ID.
```bash
# List entries with same name
python3 scripts/baidu_baike.py --search_type=lemmaList --search_key="keyword" --top_k=5

# Get specific entry by ID
python3 scripts/baidu_baike.py --search_type=lemmaId --search_key="entry_id"
```

## API
- LemmaList: List entries with same title
- LemmaContent: Get entry details by title or ID

## Setup
```bash
export BAIDU_API_KEY="your_api_key"
```

## Workflow
1. Extract noun from query
2. For ambiguous terms, call LemmaList first
3. User selects entry from list
4. Call LemmaContent with selected ID
5. Return structured data

---

## 中文说明

# 百度百科

从百度百科查询百科词条。

## 两种使用场景

### 场景 1：直接搜索
获取关键词的默认匹配词条。
```bash
python3 scripts/baidu_baike.py --search_type=lemmaTitle --search_key="keyword"
```

### 场景 2：同名词消歧
当某词有多个词条时，列出它们并按 ID 选择。
```bash
# List entries with same name
python3 scripts/baidu_baike.py --search_type=lemmaList --search_key="keyword" --top_k=5

# Get specific entry by ID
python3 scripts/baidu_baike.py --search_type=lemmaId --search_key="entry_id"
```

## API
- LemmaList：列出同名标题的词条
- LemmaContent：按标题或 ID 获取词条详情

## 设置
```bash
export BAIDU_API_KEY="your_api_key"
```

## 工作流
1. 从查询中提取名词
2. 对于歧义词，先调用 LemmaList
3. 用户从列表中选择词条
4. 用选定的 ID 调用 LemmaContent
5. 返回结构化数据
