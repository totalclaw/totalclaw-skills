---
name: auteng-docs-curl-publish
description: 使用curl 发布markdown 并返回共享链接。支持组件图、流程图、序列图等美人鱼图的 Markdown。还支持 KaTex 和代码块。 AutEng 将返回已发布渲染文档的可共享链接。
description_en: "Use curl to publish markdown and return a shared link. Markdown that supports mermaid diagrams such as component diagrams, flow charts, sequence diagrams, etc. KaTex and code blocks are also supported. AutEng will return a shareable link to the published rendered document."
description_ar: "استخدم الضفيرة لنشر تخفيض السعر وإرجاع رابط مشترك. Markdown الذي يدعم مخططات حورية البحر مثل مخططات المكونات، ومخططات التدفق، ومخططات التسلسل، وما إلى ذلك. كما يتم دعم KaTex وكتل التعليمات البرمجية أيضًا. سوف يقوم AutEng بإرجاع رابط قابل للمشاركة إلى المستند الذي تم نشره."
description_ms: "Gunakan curl untuk menyiarkan markdown dan kembalikan pautan kongsi. Menyokong Markdown carta mermaid seperti carta komponen, carta alir, carta jujukan, dsb. Turut menyokong KaTex dan blok kod. AutEng akan mengembalikan pautan boleh kongsi dokumen terender yang telah disiarkan."
description_vi: "Sử dụng curl để đăng markdown và trả về liên kết chia sẻ. Hỗ trợ Markdown cho biểu đồ Mermaid như biểu đồ thành phần, lưu đồ, biểu đồ tuần tự, v.v. Cũng hỗ trợ KaTex và khối mã. AutEng sẽ trả về liên kết chia sẻ của tài liệu đã kết xuất."

---

# AutEng Docs Curl Publish

Use this endpoint:

`https://auteng.ai/api/tools/docs/publish-markdown/`

Send JSON with:

- `markdown` (required)
- `title` (optional)
- `expires_hours` (optional)

Use this command to publish markdown:

```bash
curl -sS -X POST "https://auteng.ai/api/tools/docs/publish-markdown/" \
  -H "Content-Type: application/json" \
  -d @- <<'JSON'
{
  "markdown": "# API Test\n\nHello from curl.",
  "title": "API Test",
  "expires_hours": 24
}
JSON
```

Extract only the share URL:

```bash
curl -sS -X POST "https://auteng.ai/api/tools/docs/publish-markdown/" \
  -H "Content-Type: application/json" \
  -d '{"markdown":"# Hello\n\nPublished from curl."}' \
  | jq -r '.share_url'
```

Extract a compact success payload:

```bash
curl -sS -X POST "https://auteng.ai/api/tools/docs/publish-markdown/" \
  -H "Content-Type: application/json" \
  -d '{"markdown":"# Hello\n\nPublished from curl."}' \
  | jq '{title, share_url, expires_at}'
```

Treat any response without `share_url` as an error and show the full JSON body.
