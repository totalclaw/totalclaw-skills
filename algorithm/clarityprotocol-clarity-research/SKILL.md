---
name: clarity-research
description: |
  从 Clarity Protocol 中搜索蛋白质折叠研究数据。
  当用户要求搜索变体、查询蛋白质研究、
  查找折叠结果，或探索疾病特异性蛋白质数据。
  功能：按疾病或蛋白质名称列出变体，获取 API 信息。
description_en: "Search protein folding research data from Clarity Protocol. Use when the user asks to search variants, query protein research, find folding results, or explore disease-specific protein data. Features: list variants by disease or protein name, get API information."
description_ar: "البحث في بيانات أبحاث طي البروتين من Clarity Protocol. يُستخدم عندما يطلب المستخدم البحث عن متغيرات، الاستعلام عن أبحاث البروتين، العثور على نتائج الطي أو استكشاف بيانات بروتين خاصة بمرض معين. الوظائف: سرد المتغيرات حسب المرض أو اسم البروتين، الحصول على معلومات API."
description_ms: "Cari data penyelidikan lipatan protein daripada Clarity Protocol. Apabila pengguna meminta untuk mencari varian, menyiasat penyelidikan protein, mencari hasil lipatan, atau meneroka data protein khusus penyakit. Fungsi: senaraikan varian mengikut penyakit atau nama protein, dapatkan maklumat API."
description_vi: "Tìm kiếm dữ liệu nghiên cứu gấp protein từ Clarity Protocol. Sử dụng khi người dùng yêu cầu tìm kiếm biến thể, truy vấn nghiên cứu protein, tìm kết quả gấp, hoặc khám phá dữ liệu protein đặc thù theo bệnh. Tính năng: liệt kê biến thể theo bệnh hoặc tên protein, lấy thông tin API."
license: MIT
compatibility: Requires internet access to clarityprotocol.io. Optional CLARITY_API_KEY env var for 100 req/min (vs 10 req/min).
metadata:
  author: clarity-protocol
  version: "1.0.0"
  homepage: https://clarityprotocol.io
---

# Clarity Research Skill

Search protein folding research data from Clarity Protocol, a community-driven platform for protein mutation analysis using AlphaFold2 via ColabFold.

## Quick Start

List all available variants:

```bash
python scripts/query_variants.py
```

Filter by disease:

```bash
python scripts/query_variants.py --disease Alzheimer
```

Filter by protein name:

```bash
python scripts/query_variants.py --protein-name MAPT
```

## Output Fields

Each variant result includes:

- `id`: Unique fold identifier
- `protein_name`: Protein name (e.g., "tau", "APP")
- `variant`: Mutation notation (e.g., "P301L", "A246E")
- `disease`: Associated disease
- `uniprot_id`: UniProt database identifier
- `average_confidence`: AlphaFold confidence score (0-100)
- `created_at`: When the fold was created

## Rate Limits

- **Anonymous (no API key)**: 10 requests/minute
- **With API key**: 100 requests/minute

To use an API key, set the `CLARITY_API_KEY` environment variable:

```bash
export CLARITY_API_KEY=your_key_here
python scripts/query_variants.py
```

Get your API key at https://clarityprotocol.io

## Error Handling

**404 Not Found**: The endpoint or resource does not exist.

**429 Rate Limit**: You've exceeded the rate limit. The script will display how long to wait before retrying.

**500 Server Error**: The API server encountered an error. Try again later.

**Timeout**: The request took longer than 30 seconds. The server may be under heavy load.

## Pagination

Results are paginated. The API returns a `next_cursor` field if more results are available. The script automatically handles pagination for typical queries.

## Use Cases

- Explore available protein variants for a specific disease
- Find all folded mutations for a particular protein
- Get an overview of research data available in Clarity Protocol
- Identify fold IDs for detailed analysis with other skills
