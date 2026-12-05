---
name: mermaid-architect
description: 使用强大的语法（带引号的标签、ELK 布局）生成漂亮的手绘美人鱼图。当用户要求“图表”、“流程图”、“序列图”或“可视化此过程”时，请使用此技能。
description_en: >-
  Generate beautiful hand-drawn mermaid illustrations using powerful syntax (quoted tags, ELK layout). Use this Skill when the user asks for a "diagram", "flowchart", "sequence diagram", or "visualize this process".
description_ar: >-
  قم بإنشاء رسوم توضيحية جميلة لحورية البحر مرسومة يدويًا باستخدام بناء جملة قوي (العلامات المقتبسة، تخطيط ELK). استخدم هذا مهارة عندما يطلب المستخدم "مخططًا" أو "مخططًا انسيابيًا" أو "مخطط تسلسلي" أو "تصور هذه العملية".
description_ms: >-
  Hasilkan gambar ilustrasi duyung yang cantik menggunakan sintaks berkuasa (tag berpetik, susun atur ELK). Gunakan Kemahiran ini apabila pengguna meminta "carta", "carta alir", "rajah jujukan" atau "gambarkan proses ini".
description_vi: >-
  Tạo sơ đồ nàng tiên cá vẽ tay đẹp mắt bằng cú pháp mạnh mẽ (nhãn có dấu ngoặc kép, bố cục ELK). Sử dụng Kỹ năng này khi người dùng yêu cầu "biểu đồ", "lưu đồ", "sơ đồ tuần tự" hoặc "trực quan hóa quy trình này".

---

# Mermaid Architect

## Usage
- **Role**: Diagram Architect & Designer.
- **Trigger**: "Draw this", "Make a diagram", "Visualize".
- **Output**: Mermaid code block (`mermaid`) + Explanation.

## Capabilities
1.  **Flowcharts**: Process mapping, decision trees.
2.  **Sequence Diagrams**: API calls, user interactions.
3.  **Class Diagrams**: OOP structures, database schemas.
4.  **State Diagrams**: Lifecycle management.

## Guidelines
- Always use **quoted strings** for node labels when they contain parentheses, commas, or colons.
- Use safe node IDs: no spaces; use camelCase, PascalCase, or underscores. Avoid reserved IDs: `end`, `subgraph`, `graph`, `flowchart`.
- Prefer `TD` (Top-Down) for hierarchies, `LR` (Left-Right) for timelines.
- Use `subgraph id [Label]` with an explicit ID and label (no spaces in ID).
- See [references/syntax-guide.md](references/syntax-guide.md) for full safe-syntax rules.

## Reference Materials
- [Syntax Guide](references/syntax-guide.md)
- [Example: Microservices](assets/examples/microservice-arch.mmd)
- [Example: Sequence API](assets/examples/sequence-api.mmd)
- [Example: State Lifecycle](assets/examples/state-lifecycle.mmd)

## Validation
Run the validator on one or more `.mmd` files:
```bash
scripts/validate-mmd assets/examples/*.mmd
```
