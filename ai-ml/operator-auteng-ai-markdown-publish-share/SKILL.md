---
name: markdown-publish-share
description: |
  使用curl 发布markdown 并返回共享链接。支持组件图、流程图、序列图等美人鱼图的 Markdown。还支持 KaTex 和代码块。 AutEng 将返回已发布渲染文档的可共享链接。用例包括软件架构图和文档、数学和物理推导以及系统文档。
description_en: "Use curl to publish markdown and return a shareable link. Supports Mermaid diagrams such as component diagrams, flowcharts, and sequence diagrams Markdown. Also supports KaTex and code blocks. AutEng returns a shareable link to the published rendered document. Use cases include software architecture diagrams and documentation, math and physics derivations, and system documentation."
description_ar: "انشر markdown باستخدام curl وأعد رابطًا قابلًا للمشاركة. يدعم Markdown لمخططات Mermaid مثل مخططات المكونات والمخططات الانسيابية ومخططات التسلسل. يدعم أيضًا KaTex وكتل التعليمات البرمجية. يعيد AutEng رابطًا قابلًا للمشاركة للمستند المصدّر المعروض. تشمل حالات الاستخدام مخططات ووثائق هندسة البرمجيات، والاشتقاقات الرياضية والفيزيائية، ووثائق الأنظمة."
description_ms: "Gunakan curl untuk menyiarkan markdown dan kembalikan pautan kongsi. Menyokong Markdown carta mermaid seperti carta komponen, carta alir, carta jujukan, dsb. Turut menyokong KaTex dan blok kod. AutEng akan mengembalikan pautan boleh kongsi dokumen terender yang telah disiarkan. Kes penggunaan termasuk gambar rajah dan dokumentasi seni bina perisian, terbitan matematik dan fizik serta dokumentasi sistem."
description_vi: "Sử dụng curl để đăng markdown và trả về liên kết chia sẻ. Hỗ trợ Markdown cho biểu đồ Mermaid như biểu đồ thành phần, lưu đồ, biểu đồ tuần tự, v.v. Cũng hỗ trợ KaTex và khối mã. AutEng sẽ trả về liên kết chia sẻ của tài liệu đã kết xuất. Các trường hợp sử dụng bao gồm sơ đồ và tài liệu kiến trúc phần mềm, suy luận toán học và vật lý, và tài liệu hệ thống."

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


For full documentation and supported markdown for mermaid, KaTeX and code syntax along with examples, see https://auteng.ai/llms.txt
