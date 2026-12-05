---
name: feishu-sheets
description: |
  飞书在线电子表格（Sheets）操作包括创建、读取、写入、追加数据、管理工作表。
  当用户提及飞书表格、在线电子表格、电子表格（非Bitable/多维表）时使用。
  支持：创建电子表格、写入/读取单元格值、追加行、插入/删除行/列、管理工作表。
description_en: "Feishu online spreadsheet (Sheets) operations including creating, reading, writing, appending data, and managing worksheets. Use when the user mentions Feishu spreadsheets, online spreadsheets, or spreadsheets (not Bitable/multi-dimensional tables). Supports: creating spreadsheets, writing/reading cell values, appending rows, inserting/deleting rows/columns, and managing worksheets."
description_ar: "عمليات جداول بيانات Feishu Sheets الإلكترونية عبر الإنترنت تشمل الإنشاء والقراءة والكتابة وإلحاق البيانات وإدارة أوراق العمل. استخدمه عندما يذكر المستخدم جداول Feishu أو جداول بيانات إلكترونية عبر الإنترنت أو جداول بيانات إلكترونية (غير Bitable/الجداول متعددة الأبعاد). يدعم: إنشاء جداول بيانات إلكترونية، وكتابة/قراءة قيم الخلايا، وإلحاق الصفوف، وإدراج/حذف الصفوف/الأعمدة، وإدارة أوراق العمل."
description_ms: "Operasi Feishu Sheets termasuk mencipta, membaca, menulis, menambah data dan mengurus lembaran kerja. Gunakan apabila pengguna menyebut jadual Feishu, hamparan dalam talian atau hamparan (bukan Bitable/jadual berbilang dimensi). Sokongan: cipta hamparan, tulis/baca nilai sel, tambah baris, sisip/padam baris/lajur, urus lembaran kerja."
description_vi: "Thao tác trên bảng tính trực tuyến Feishu (Sheets) bao gồm tạo, đọc, ghi, thêm dữ liệu, quản lý trang tính. Sử dụng khi người dùng đề cập đến bảng tính Feishu, bảng tính trực tuyến, bảng tính (không phải Bitable/bảng đa chiều). Hỗ trợ: tạo bảng tính, ghi/đọc giá trị ô, thêm hàng, chèn/xóa hàng/cột, quản lý trang tính."

---

# Feishu Sheets Tool

Single tool `feishu_sheets` with action parameter for all spreadsheet operations.

## Token Extraction

From URL `https://xxx.feishu.cn/sheets/shtABC123` → `spreadsheet_token` = `shtABC123`

## Actions

### Create Spreadsheet

```json
{ "action": "create", "title": "New Spreadsheet" }
```

Optional folder:
```json
{ "action": "create", "title": "New Spreadsheet", "folder_token": "fldcnXXX" }
```

Returns: spreadsheet_token, url, title

### Write Values

```json
{
  "action": "write",
  "spreadsheet_token": "shtABC123",
  "sheet_id": "0bxxxx",
  "range": "A1:C3",
  "values": [["Name", "Age", "City"], ["Alice", 25, "Beijing"], ["Bob", 30, "Shanghai"]]
}
```

### Read Values

```json
{
  "action": "read",
  "spreadsheet_token": "shtABC123",
  "sheet_id": "0bxxxx",
  "range": "A1:C10"
}
```

### Append Values

```json
{
  "action": "append",
  "spreadsheet_token": "shtABC123",
  "sheet_id": "0bxxxx",
  "values": [["Charlie", 28, "Shenzhen"]]
}
```

### Insert Rows/Columns

```json
{
  "action": "insert_dimension",
  "spreadsheet_token": "shtABC123",
  "sheet_id": "0bxxxx",
  "dimension": "ROWS",
  "start_index": 5,
  "end_index": 7
}
```

### Delete Rows/Columns

```json
{
  "action": "delete_dimension",
  "spreadsheet_token": "shtABC123",
  "sheet_id": "0bxxxx",
  "dimension": "ROWS",
  "start_index": 5,
  "end_index": 7
}
```

### Get Spreadsheet Info

```json
{ "action": "get_info", "spreadsheet_token": "shtABC123" }
```

Returns: metadata including all sheet_ids and titles

### Add Worksheet

```json
{
  "action": "add_sheet",
  "spreadsheet_token": "shtABC123",
  "title": "Sheet2"
}
```

### Delete Worksheet

```json
{
  "action": "delete_sheet",
  "spreadsheet_token": "shtABC123",
  "sheet_id": "0bxxxx"
}
```

## Range Format

- Cell: `A1`, `B5`
- Range: `A1:C10`, `B2:D5`
- Entire column: `A:A`, `B:D`
- Entire row: `1:1`, `3:5`
- With sheet_id: `0bxxxx!A1:C10`

## Sheet ID

- From URL: `https://xxx.feishu.cn/sheets/shtABC123?sheet=0bxxxx`
- From get_info action
- Default first sheet often has simple id like `0bxxxx`

## Data Types

Values can be:
- String: `"Hello"`
- Number: `123`, `45.67`
- Formula: `{"type": "formula", "text": "=SUM(A1:A10)"}`
- Link: `{"type": "url", "text": "Click here", "link": "https://..."}`

## Configuration

```yaml
channels:
  feishu:
    tools:
      sheets: true  # default: true
```

## Permissions Required

- `sheets:spreadsheet` - Create and manage spreadsheets
- `sheets:spreadsheet:readonly` - Read spreadsheet data
- `drive:drive` - Access cloud storage

## API Reference

Base URL: `https://open.feishu.cn/open-apis/sheets/v2/spreadsheets/`

See references/api-reference.md for detailed API documentation.
