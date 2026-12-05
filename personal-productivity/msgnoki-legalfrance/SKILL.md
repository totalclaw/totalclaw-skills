---
name: legalfrance
description: 法国 RAG 综合法规和法律法律助理 (LEGI/DILA)。用于法国法律问题、搜索文章、立法文本解释、带有可验证引文的法律摘要。
description_en: "French RAG General Regulatory and Legal Assistant (LEGI/DILA). For French legal issues, search articles, interpretation of legislative texts, legal summaries with verifiable citations."
description_ar: "المساعد التنظيمي والقانوني العام الفرنسي RAG (LEGI/DILA). بالنسبة للمسائل القانونية الفرنسية، ابحث عن المقالات، وتفسير النصوص التشريعية، والملخصات القانونية مع الاستشهادات التي يمكن التحقق منها."
description_ms: "Pembantu undang-undang dan peraturan RAG Perancis (LEGI/DILA). Untuk isu undang-undang Perancis, carian artikel, tafsiran teks perundangan, ringkasan undang-undang dengan petikan yang boleh disahkan."
description_vi: "Trợ lý pháp lý tổng hợp RAG về luật và quy định Pháp (LEGI/DILA). Dùng cho các vấn đề pháp lý Pháp, tìm kiếm điều luật, giải thích văn bản lập pháp, tóm tắt pháp lý kèm trích dẫn có thể kiểm chứng."

---

# LegalFrance

Assistant juridique FR basé sur un retrieval hybride (FTS + vector) avec citations d'articles.

## Première utilisation — initialisation du référentiel

Si les index sont absents (`data/chroma_db` ou `data/fts_index.db` manquants), **demander confirmation à l'utilisateur avant d'exécuter** :

```bash
python scripts/ingest.py
```

⚠️ Cette étape télécharge le corpus LEGI (HuggingFace) et le modèle d'embeddings BGE-M3 (~2 Go au total) puis écrit les index sur disque. Durée estimée : 20–40 min selon la connexion.

Demander : *"L'initialisation va télécharger ~2 Go de données (corpus juridique + modèle). Confirmer ?"*

## Utilisation

Question juridique :

```bash
python scripts/one_shot.py "<question>"
```

Mode structuré JSON :

```bash
python scripts/one_shot.py "<question>" --json
```

Recherche brute dans les codes :

```bash
python scripts/search.py "<requête>" 5
```

## Règles de réponse

- Citer uniquement les sources retrouvées dans les index
- Ne jamais inventer d'article ou de décision
- Si sources insuffisantes : le dire explicitement
- Format recommandé : Principe → Application → Limites → Sources
- Disclaimer obligatoire en fin de réponse (information générale, pas conseil juridique personnalisé)

## Module jurisprudence (optionnel)

Le module `search_jurisprudence` (Cour de cassation / Conseil d'État) est optionnel.
S'il est absent, le skill fonctionne normalement sur les codes législatifs uniquement.
