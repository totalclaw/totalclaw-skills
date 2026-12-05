---
name: db-readonly
description: 针对 MySQL 或 PostgreSQL 运行安全的只读查询以进行数据检查、报告和故障排除。当用户要求读取表、检查架构、计算行数、示例数据或导出查询结果而不修改数据时使用。
description_en: "Run secure read-only queries against MySQL or PostgreSQL for data inspection, reporting, and troubleshooting. Used when the user asks to read a table, check the schema, count rows, sample data, or export query results without modifying the data."
description_ar: "قم بتشغيل استعلامات القراءة فقط الآمنة مقابل MySQL أو PostgreSQL لفحص البيانات وإعداد التقارير واستكشاف الأخطاء وإصلاحها. يُستخدم عندما يطلب المستخدم قراءة جدول، أو التحقق من المخطط، أو حساب الصفوف، أو نموذج البيانات، أو تصدير نتائج الاستعلام دون تعديل البيانات."
description_ms: "Jalankan pertanyaan baca sahaja yang selamat terhadap MySQL atau PostgreSQL untuk pemeriksaan data, laporan dan penyelesaian masalah. Gunakan apabila pengguna meminta untuk membaca jadual, menyemak skema, mengira baris, contoh data atau mengeksport hasil pertanyaan tanpa mengubah data."
description_vi: "Chạy truy vấn chỉ đọc an toàn trên MySQL hoặc PostgreSQL để kiểm tra dữ liệu, báo cáo và khắc phục sự cố. Sử dụng khi người dùng yêu cầu đọc bảng, kiểm tra lược đồ, đếm hàng, lấy mẫu dữ liệu hoặc xuất kết quả truy vấn mà không sửa đổi dữ liệu."

---

# db-readonly

Use this skill for database read tasks only.

## What this skill does

- Connect to **PostgreSQL** or **MySQL** using connection env vars
- Execute **SELECT / WITH / EXPLAIN** queries only
- Optionally save output to CSV/TSV/JSON
- Block risky SQL (`INSERT`, `UPDATE`, `DELETE`, `DROP`, `ALTER`, etc.)

## Connection env vars

### PostgreSQL

- `PGHOST`
- `PGPORT` (optional, default 5432)
- `PGDATABASE`
- `PGUSER`
- `PGPASSWORD`

### MySQL

- `MYSQL_HOST`
- `MYSQL_PORT` (optional, default 3306)
- `MYSQL_DATABASE`
- `MYSQL_USER`
- `MYSQL_PASSWORD`

## Run

Use script:

- `scripts/db_readonly.sh postgres "SELECT now();"`
- `scripts/db_readonly.sh mysql "SELECT NOW();"`

Export example:

- `scripts/db_readonly.sh postgres "SELECT * FROM users LIMIT 100" --format csv --out /tmp/users.csv`

## Safety rules

1. Refuse non-read SQL.
2. Prefer `LIMIT` for exploratory queries.
3. When user asks for updates/deletes/schema changes, ask explicit confirmation and do not run via this skill.
4. Avoid printing secrets from env vars.

## Reference

- Query cookbook: `references/query-cookbook.md`
