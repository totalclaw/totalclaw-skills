---
name: find-receipts
description: 查找并附上丢失的商业交易收据。在 Gmail、电子邮件或其他来源中搜索发票和收据，然后将其上传到 Norman。当用户询问丢失收据、Belege、附加文档或从电子邮件中查找发票时使用。
description_en: "Find and attach lost business transaction receipts. Search for invoices and receipts in Gmail, email, or other sources and upload them to Norman. Used when users are asking about missing receipts, belege, attached documents or finding invoices from emails."
description_ar: "البحث عن إيصالات المعاملات التجارية المفقودة وإرفاقها. ابحث عن الفواتير والإيصالات في Gmail أو البريد الإلكتروني أو المصادر الأخرى وقم بتحميلها إلى Norman. يُستخدم عندما يسأل المستخدمون عن الإيصالات المفقودة أو المستندات المرفقة أو العثور على الفواتير من رسائل البريد الإلكتروني."
description_ms: "Cari dan lampirkan resit transaksi perniagaan yang hilang. Cari invois dan resit dalam Gmail, e-mel atau sumber lain, kemudian muat naik ke Norman. Gunakan apabila pengguna bertanya tentang resit hilang, Belege, dokumen lampiran atau mencari invois daripada e-mel."
description_vi: "Tìm và đính kèm biên lai giao dịch kinh doanh bị thất lạc. Tìm kiếm hóa đơn và biên lai trong Gmail, email hoặc nguồn khác, rồi tải chúng lên Norman. Sử dụng khi người dùng hỏi về biên lai bị thất lạc, Belege, tài liệu đính kèm hoặc tìm hóa đơn từ email."
version: 1.0.0
argument-hint: "[transaction description or vendor name]"
metadata:
  openclaw:
    emoji: "\U0001F4CE"
    homepage: https://norman.finance
    requires:
      mcp:
        - norman-finance
---

Help the user find and attach receipts to their transactions:

## Step 1: Identify transactions missing receipts
- Call `search_transactions` to find recent transactions
- Call `list_attachments` to check which transactions already have receipts attached
- Present a list of transactions that are missing receipts, sorted by amount (largest first)

## Step 2: Search for receipts
Guide the user to find receipts from various sources:

**Gmail / Email:**
- Suggest searching Gmail with queries like:
  - `from:{vendor} subject:receipt` or `from:{vendor} subject:invoice`
  - `subject:Rechnung from:{vendor}`
  - `subject:Bestellbestätigung` (order confirmation)
  - `has:attachment after:{date} {vendor name}`
- For common vendors, suggest specific search terms:
  - AWS: `from:aws subject:"invoice available"`
  - Google: `from:payments-noreply@google.com`
  - Apple: `from:apple subject:receipt`
  - Amazon: `from:auto-confirm@amazon subject:Bestellung`

**Other sources:**
- Check vendor portals (suggest logging into the vendor's website to download invoices)
- Check cloud storage (Google Drive, Dropbox) for scanned receipts
- Check photo library for photos of paper receipts

## Step 3: Upload and attach
Once the user has the receipt files:
- Use `upload_bulk_attachments` to upload multiple receipts at once
- Use `create_attachment` for individual receipts with metadata (vendor, date, amount)
- Use `link_attachment_transaction` to connect each receipt to its matching transaction

## Step 4: Verify
- After attaching, use `change_transaction_verification` to mark transactions as verified
- Show a summary: how many receipts were found, attached, and how many are still missing

Tips:
- In Germany, receipts must be kept for 10 years (Aufbewahrungspflicht)
- Digital copies are legally accepted (GoBD-compliant) when stored properly
- Prioritize receipts for expenses over 250 EUR (required for Vorsteuerabzug)
