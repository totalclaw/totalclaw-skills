---
name: nocodb
description: 通过 REST API 访问和管理 NocoDB 数据库、表和记录。当用户想要查看库、列出表、检查列模式、查询或筛选行数据或将新记录插入自托管 NocoDB 实例时使用。还用于电子表格样式的数据库查找和数据输入。
description_en: "Access and manage NocoDB databases, tables and records via REST API. Used when users want to view the library, list tables, check column patterns, query or filter row data, or insert new records into a self-hosted NocoDB instance. Also used for spreadsheet style database lookups and data entry."
description_ar: "الوصول إلى قواعد بيانات NocoDB والجداول والسجلات وإدارتها عبر REST API. يُستخدم عندما يريد المستخدمون عرض المكتبة، أو سرد الجداول، أو التحقق من أنماط الأعمدة، أو الاستعلام عن بيانات الصف أو تصفيتها، أو إدراج سجلات جديدة في مثيل NocoDB مستضاف ذاتيًا. يستخدم أيضًا لعمليات البحث في قاعدة بيانات نمط جدول البيانات وإدخال البيانات."
description_ms: "Akses dan urus pangkalan data, jadual dan rekod NocoDB melalui REST API. Gunakan apabila pengguna ingin melihat pangkalan data, menyenaraikan jadual, menyemak skema lajur, menany atau menapis data baris atau memasukkan rekod baharu ke dalam instans NocoDB yang dihoskan sendiri. Juga untuk carian pangkalan data gaya hamparan dan kemasukan data."
description_vi: "Truy cập và quản lý cơ sở dữ liệu, bảng và bản ghi NocoDB qua REST API. Sử dụng khi người dùng muốn xem thư viện, liệt kê bảng, kiểm tra lược đồ cột, truy vấn hoặc lọc dữ liệu hàng hoặc chèn bản ghi mới vào phiên bản NocoDB tự lưu trữ. Cũng dùng cho tra cứu và nhập dữ liệu kiểu bảng tính."

---

# NocoDB

Manage bases, tables, and rows on a self-hosted NocoDB instance via REST API.

## Setup

```bash
export NOCODB_URL="https://your-nocodb-instance.com"
export NOCODB_TOKEN="your-api-token"
```

Get your API token: NocoDB → Team & Settings → API Tokens → Add New Token.

## Commands

### List bases

```bash
{baseDir}/scripts/nocodb.sh bases
```

### List tables in a base

```bash
{baseDir}/scripts/nocodb.sh tables --base "Library"
{baseDir}/scripts/nocodb.sh tables --base pz38oanbzcaqfae
```

Base and table args accept names (case-insensitive) or IDs.

### Show columns (schema)

```bash
{baseDir}/scripts/nocodb.sh columns --base "Library" --table "Books"
```

### Query rows

```bash
{baseDir}/scripts/nocodb.sh rows --base "Library" --table "Books" --limit 10
{baseDir}/scripts/nocodb.sh rows --base "Library" --table "Books" --sort "-CreatedAt"
{baseDir}/scripts/nocodb.sh rows --base "Library" --table "Books" --where "(Title,like,%Preparation%)"
{baseDir}/scripts/nocodb.sh rows --base "Library" --table "Books" --limit 5 --offset 10
```

Sort: prefix with `-` for descending. Where: NocoDB filter syntax `(Field,op,value)`.

### Get single row

```bash
{baseDir}/scripts/nocodb.sh row --base "Library" --table "Books" --id 1
```

### Insert a row

```bash
{baseDir}/scripts/nocodb.sh insert --base "Library" --table "Books" --json '{"Title": "New Book", "Publish Date": 2026}'
```

Pass field values as a JSON object. Check columns first to see available fields.

## Filter Operators

Common NocoDB where operators: `eq`, `neq`, `like`, `gt`, `lt`, `gte`, `lte`, `is`, `isnot`, `null`, `notnull`.

Combine filters: `(Field1,eq,val1)~and(Field2,gt,val2)`
