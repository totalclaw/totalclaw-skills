---
name: manage-clients
description: 管理业务客户 - 列出、搜索、创建或更新客户信息。当用户提及客户、联系人、客户、Kunden 或需要管理其客户数据库时使用。
description_en: "Manage business customers - list, search, create or update customer information. Used when users refer to Accounts, Contacts, Customers, Kunden or need to manage their customer database."
description_ar: "إدارة عملاء الأعمال - قائمة معلومات العملاء أو البحث فيها أو إنشائها أو تحديثها. يُستخدم عندما يشير المستخدمون إلى الحسابات أو جهات الاتصال أو العملاء أو Kunden أو عندما يحتاجون إلى إدارة قاعدة بيانات العملاء الخاصة بهم."
description_ms: "Urus pelanggan perniagaan - senaraikan, cari, cipta atau kemas kini maklumat pelanggan. Gunakan apabila pengguna menyebut pelanggan, kenalan, klien, Kunden atau perlu mengurus pangkalan data pelanggan mereka."
description_vi: "Quản lý khách hàng doanh nghiệp - liệt kê, tìm kiếm, tạo hoặc cập nhật thông tin khách hàng. Sử dụng khi người dùng đề cập đến khách hàng, người liên hệ, khách hàng, Kunden hoặc cần quản lý cơ sở dữ liệu khách hàng của họ."
version: 1.0.0
metadata:
  openclaw:
    emoji: "\U0001F465"
    homepage: https://norman.finance
    requires:
      mcp:
        - norman-finance
---

Help the user manage their client database:

## Listing and searching
- Call `list_clients` to show all clients
- Present results in a clean table format: Name, Email, Phone, Outstanding balance

## Creating a new client
When creating a client with `create_client`, gather:
- **Required**: Client name (company or individual)
- **Recommended**: Email, phone, address (street, city, postal code, country)
- **Optional**: Tax ID (Steuernummer), VAT ID (USt-IdNr.), payment terms, notes
- For German businesses: ask about Kleinunternehmer status if relevant

## Updating a client
- Call `get_client` first to show current details
- Call `update_client` with only the fields that need changing
- Confirm changes with the user before updating

## Best practices
- Always verify client details before creating invoices
- For EU clients, the VAT ID (USt-IdNr.) is important for reverse charge invoices
- Suggest cleaning up duplicate clients if detected
