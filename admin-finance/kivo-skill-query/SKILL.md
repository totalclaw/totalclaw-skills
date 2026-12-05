---
name: knowledge-query
description: "检索知识库并返回相关知识条目。支持语义搜索，按相关性排序，可指定 token 预算控制返回量。"
description_en: "Searches the knowledge base and returns relevant knowledge entries. Supports semantic search, sorting by relevance, and can specify a token budget to control the return amount."
description_ar: "يبحث في قاعدة المعرفة ويعيد إدخالات المعرفة ذات الصلة. يدعم البحث الدلالي، والفرز حسب الصلة، ويمكن تحديد ميزانية رمزية للتحكم في مبلغ الإرجاع."
description_ms: "Cari pangkalan pengetahuan dan kembalikan entri pengetahuan berkaitan. Menyokong carian semantik, disusun mengikut kaitan, bajet token boleh ditentukan untuk mengawal jumlah pulangan."
description_vi: "Truy xuất cơ sở tri thức và trả về các mục tri thức liên quan. Hỗ trợ tìm kiếm ngữ nghĩa, sắp xếp theo độ liên quan, có thể chỉ định ngân sách token để kiểm soát lượng trả về."
---

# KnowledgeQuerySkill — 知识查询

基于语义搜索检索知识库，返回与查询最相关的知识条目。

## 触发词

查知识、搜索记忆、搜索知识库、你知道关于、查一下之前的决策、有没有相关经验、你还记得、recall、query knowledge、search knowledge、what do you know about

## 使用方式

```bash
# 查询相关知识（默认 budget 2000 tokens）
tsx scripts/query.ts --query "用户的交付偏好"

# 指定 token 预算
tsx scripts/query.ts --query "架构决策" --budget 4000
```

## 核心路径

`src/search/semantic-search.ts` → `src/repository/knowledge-repository.ts`
