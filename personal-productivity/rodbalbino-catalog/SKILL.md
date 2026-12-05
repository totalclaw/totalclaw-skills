---
name: catalog
description: 简单的工作室目录（hello world）
description_en: "Simple studio directory (hello world)"
description_ar: "دليل الاستوديو البسيط (مرحبا بالعالم)"
description_ms: "Direktori studio ringkas (hello world)"
description_vi: "Thư mục studio đơn giản (hello world)"
user-invocable: true
---

Quando o usuário perguntar por serviços/preços, execute um comando local que retorna JSON e então responda de forma curta e clara.

Use a ferramenta de execução de comandos (Exec Tool) para rodar:

node {baseDir}/catalog.js

O comando retorna uma lista JSON de serviços com `name`, `price`, `duration`.
Não invente valores: use apenas o JSON retornado.

---

## 中文说明

当用户询问服务/价格时，执行一个返回 JSON 的本地命令，然后简短清晰地作答。

使用命令执行工具（Exec Tool）来运行：

node {baseDir}/catalog.js

该命令返回一个服务的 JSON 列表，包含 `name`、`price`、`duration`。
不要编造数值：只使用返回的 JSON。
