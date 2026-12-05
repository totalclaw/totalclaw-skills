---
name: omie
description: 通过 API 集成 Omie ERP。管理客户、产品、订单、发票 (NF-e)、财务（包含收据/pagar）和库存。当用户询问 Omie 的 ERP 数据、财务、订单、发票、库存或客户时使用。还处理实时事件的网络钩子。
description_en: "Integrate Omie ERP via API. Manage customers, products, orders, invoices (NF-e), financials (including receipts/pagar) and inventory. Used when users query Omie for ERP data, financials, orders, invoices, inventory or customers. Also handles webhooks for real-time events."
description_ar: "دمج Omie ERP عبر API. إدارة العملاء والمنتجات والأوامر والفواتير (NF-e) والبيانات المالية (بما في ذلك الإيصالات/الباجار) والمخزون. يُستخدم عندما يقوم المستخدمون بالاستعلام عن Omie للحصول على بيانات ERP أو البيانات المالية أو الطلبات أو الفواتير أو المخزون أو العملاء. يتعامل أيضًا مع خطافات الويب للأحداث في الوقت الفعلي."
description_ms: "Integrasi Omie ERP melalui API. Urus pelanggan, produk, pesanan, invois (NF-e), kewangan (termasuk resit/pagar) dan inventori. Gunakan apabila pengguna bertanya tentang data ERP, kewangan, pesanan, invois, inventori atau pelanggan Omie. Turut mengendalikan webhook untuk peristiwa masa nyata."
description_vi: "Tích hợp Omie ERP qua API. Quản lý khách hàng, sản phẩm, đơn hàng, hóa đơn (NF-e), tài chính (các khoản phải thu/phải trả) và tồn kho. Dùng khi người dùng hỏi về dữ liệu ERP, tài chính, đơn hàng, hóa đơn, tồn kho hoặc khách hàng của Omie. Cũng xử lý webhook cho sự kiện thời gian thực."

---

# Omie ERP Skill

Integração com o Omie ERP via API REST.

## Setup

Requer variáveis de ambiente:
```bash
export OMIE_APP_KEY="your_app_key_here"
export OMIE_APP_SECRET="your_app_secret_here"
```

## API Client

Use o script Python para todas as operações:

```bash
python3 skills/omie/scripts/omie_client.py <command> [args]
```

### Comandos disponíveis

#### Clientes
```bash
python3 scripts/omie_client.py clientes_listar [pagina] [por_pagina]
python3 scripts/omie_client.py clientes_buscar cnpj_cpf=00.000.000/0001-00
python3 scripts/omie_client.py clientes_buscar codigo=1234567
python3 scripts/omie_client.py clientes_detalhar codigo=1234567
```

#### Produtos
```bash
python3 scripts/omie_client.py produtos_listar [pagina] [por_pagina]
python3 scripts/omie_client.py produtos_detalhar codigo=1234567
```

#### Pedidos de Venda
```bash
python3 scripts/omie_client.py pedidos_listar [pagina] [por_pagina]
python3 scripts/omie_client.py pedidos_detalhar numero=1234
python3 scripts/omie_client.py pedidos_status numero=1234
```

#### Financeiro
```bash
python3 scripts/omie_client.py contas_receber [pagina] [por_pagina]
python3 scripts/omie_client.py contas_pagar [pagina] [por_pagina]
python3 scripts/omie_client.py resumo_financeiro
```

#### Notas Fiscais
```bash
python3 scripts/omie_client.py nfe_listar [pagina] [por_pagina]
python3 scripts/omie_client.py nfe_detalhar numero=1234
```

#### Estoque
```bash
python3 scripts/omie_client.py estoque_posicao [pagina] [por_pagina]
python3 scripts/omie_client.py estoque_produto codigo=1234567
```

## Webhook

O Omie pode enviar eventos para um endpoint HTTP. Configurar em:
Omie → Configurações → Integrações → Webhooks

Eventos suportados:
- `pedido.incluido` / `pedido.alterado`
- `nfe.emitida` / `nfe.cancelada`
- `financas.recebido` / `financas.pago`
- `cliente.incluido` / `cliente.alterado`

Para iniciar o receptor de webhooks:
```bash
python3 scripts/omie_webhook.py --port 8089
```

## Limites da API
- **Rate limit:** 3 requisições/segundo por app
- **Paginação:** máximo 500 registros por página
- **Timeout:** 30 segundos
