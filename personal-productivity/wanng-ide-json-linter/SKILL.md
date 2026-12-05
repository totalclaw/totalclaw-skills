---
name: json-linter
description: 跨工作区验证 JSON 语法。使用此技能检查配置文件、内存文件或数据资产中的语法错误。
description_en: "Verify JSON syntax across Workspace. Use this Skill to check for syntax errors in configuration files, memory files, or data assets."
description_ar: "تحقق من بناء جملة JSON عبر مساحة العمل. استخدم هذا مهارة للتحقق من وجود أخطاء في بناء الجملة في ملفات التكوين أو ملفات الذاكرة أو أصول البيانات."
description_ms: "Lint sintaks merentas Ruang Kerja pengesahan JSON. Gunakan Kemahiran ini untuk menyemak ralat sintaks dalam fail konfigurasi, fail memori atau aset data."
description_vi: "Xác minh cú pháp JSON trên Không gian làm việc. Dùng Kỹ năng này để kiểm tra lỗi cú pháp trong tệp cấu hình, tệp bộ nhớ hoặc tài sản dữ liệu."

---

# JSON Linter

A simple utility to recursively scan the workspace for `.json` files and validate their syntax using `JSON.parse()`.

## Usage

```bash
# Scan the entire workspace (from current working directory)
node skills/json-linter/index.js

# Scan a specific directory
node skills/json-linter/index.js --dir path/to/dir
```

## Output

JSON report containing:
- `scanned_at`: Timestamp
- `total_files`: Number of `.json` files scanned
- `valid_files`: Number of valid files
- `invalid_files`: Number of invalid files
- `errors`: Array of error objects:
  - `path`: Relative path to file
  - `error`: Error message (e.g., "Unexpected token } in JSON at position 42")

## Example Output

```json
{
  "scanned_at": "2026-02-14T21:45:00.000Z",
  "total_files": 150,
  "valid_files": 149,
  "invalid_files": 1,
  "errors": [
    {
      "path": "config/broken.json",
      "error": "Unexpected token } in JSON at position 42"
    }
  ]
}
```
