---
name: csv-to-excel
description: |
  将 CSV 文件转换为专业格式的 Excel 工作簿，并具有中文字符支持、自动格式设置和多表功能。当用户需要执行以下操作时使用：(1) 将单个 CSV 转换为 Excel，(2) 将多个 CSV 文件合并为一个带有单独工作表的 Excel，(3) 使用标题、边框和自动调整列设置 CSV 数据格式，(4) 处理 CSV 文件中的中文或其他非 ASCII 字符，或 (5) 从 CSV 数据创建专业的 Excel 报告。
description_en: "Convert CSV files into professionally formatted Excel workbooks with Chinese character support, auto-formatting, and multi-sheet capabilities. Use when the user needs to: (1) convert a single CSV to Excel, (2) merge multiple CSV files into one Excel with separate sheets, (3) format CSV data with headers, borders, and auto-fit columns, (4) handle Chinese or other non-ASCII characters in CSV files, or (5) create professional Excel reports from CSV data."
description_ar: "تحويل ملفات CSV إلى مصنفات Excel بتنسيق احترافي مع دعم الأحرف الصينية والتنسيق التلقائي وتعدد الجداول. استخدمها عندما يحتاج المستخدم إلى: (1) تحويل CSV واحد إلى Excel، (2) دمج عدة ملفات CSV في مصنف Excel واحد بأوراق منفصلة، (3) تنسيق بيانات CSV بالعناوين والحدود وضبط الأعمدة تلقائيًا، (4) معالجة الأحرف الصينية أو غير ASCII الأخرى في ملفات CSV، أو (5) إنشاء تقارير Excel احترافية من بيانات CSV."
description_ms: "Tukar fail CSV kepada buku kerja Excel berformat profesional dengan sokongan aksara Cina, pemformatan automatik Tetapan dan fungsi berbilang helaian. Gunakan apabila pengguna perlu: (1) menukar satu CSV kepada Excel, (2) menggabungkan berbilang fail CSV menjadi satu Excel dengan helaian berasingan, (3) memformat data CSV dengan tajuk, sempadan dan pelarasan automatik lajur Tetapan, (4) mengendalikan aksara Cina atau bukan ASCII lain dalam fail CSV, atau (5) mencipta laporan Excel profesional daripada data CSV."
description_vi: "Chuyển tệp CSV thành sổ làm việc Excel định dạng chuyên nghiệp với hỗ trợ ký tự tiếng Trung, tự động định dạng Cài đặt và tính năng nhiều trang. Dùng khi người dùng cần: (1) chuyển một CSV sang Excel, (2) gộp nhiều tệp CSV thành một Excel với các trang riêng, (3) định dạng dữ liệu CSV bằng tiêu đề, đường viền và tự động điều chỉnh cột Cài đặt, (4) xử lý ký tự tiếng Trung hoặc không phải ASCII khác trong tệp CSV, hoặc (5) tạo báo cáo Excel chuyên nghiệp từ dữ liệu CSV."

---

# CSV To Excel Converter

## Overview

This skill enables conversion of CSV files to Excel format with professional formatting, proper encoding handling for Chinese characters, and support for combining multiple CSV files into a single Excel workbook with separate sheets.

## Quick Start

Use the `csv_to_excel.py` script for all conversions:

```bash
# Single CSV to Excel
python scripts/csv_to_excel.py input.csv output.xlsx

# Multiple CSVs to one Excel (each becomes a sheet)
python scripts/csv_to_excel.py file1.csv file2.csv file3.csv --output combined.xlsx

# With custom sheet names
python scripts/csv_to_excel.py sales.csv inventory.csv --output report.xlsx --sheet-names "销售数据" "库存数据"
```

## Features

### Automatic Encoding Detection
- Detects CSV encoding automatically (UTF-8, GBK, GB2312, UTF-8-SIG)
- Ensures Chinese characters display correctly in Excel
- No manual encoding specification needed

### Professional Formatting
- **Header row**: Bold white text on blue background
- **Borders**: Thin borders around all cells
- **Column widths**: Auto-adjusted based on content (handles Chinese characters properly)
- **Frozen panes**: Header row frozen for easy scrolling
- **Alignment**: Headers centered

### Multi-Sheet Support
- Combine multiple CSV files into one Excel workbook
- Each CSV becomes a separate sheet
- Custom sheet names supported
- Sheet names default to CSV filenames (max 31 characters)

## Common Usage Patterns

### Pattern 1: Single File Conversion
User says: "Convert this data.csv to Excel"

```bash
python scripts/csv_to_excel.py data.csv data.xlsx
```

### Pattern 2: Multiple Files to Multi-Sheet Excel
User says: "Combine these CSV files into one Excel, each file as a separate sheet"

```bash
python scripts/csv_to_excel.py sales_2024.csv sales_2025.csv inventory.csv --output report.xlsx
```

Result: `report.xlsx` with 3 sheets named "sales_2024", "sales_2025", "inventory"

### Pattern 3: Custom Sheet Names
User says: "Create an Excel with these CSVs and name the sheets in Chinese"

```bash
python scripts/csv_to_excel.py q1.csv q2.csv q3.csv q4.csv --output 年度报告.xlsx --sheet-names "第一季度" "第二季度" "第三季度" "第四季度"
```

### Pattern 4: Handling Chinese Content
User says: "This CSV has Chinese text and it shows as garbled characters in Excel"

The script automatically detects encoding and handles Chinese characters:
```bash
python scripts/csv_to_excel.py 中文数据.csv 输出.xlsx
```

## Technical Details

### Encoding Support
The script tries these encodings in order:
1. UTF-8
2. GBK (common for Chinese Windows)
3. GB2312 (simplified Chinese)
4. UTF-8-SIG (UTF-8 with BOM)
5. Latin1 (fallback)

### CSV Dialect Detection
- Automatically detects delimiter (comma, semicolon, tab, etc.)
- Handles quoted fields
- Works with various CSV formats

### Column Width Calculation
- Chinese characters counted as 2 width units
- ASCII characters counted as 1 width unit
- Maximum width capped at 50 for readability
- Adds 2 units padding for visual comfort

## Dependencies

The script requires `openpyxl`:

```bash
pip install openpyxl
```

## Troubleshooting

**Issue**: Chinese characters still appear garbled
- **Solution**: The CSV file may have a rare encoding. Try converting the CSV to UTF-8 first using a text editor.

**Issue**: Sheet name error
- **Solution**: Excel sheet names must be ≤31 characters. The script auto-truncates, but you can specify shorter custom names.

**Issue**: Empty sheets created
- **Solution**: Check that CSV files are not empty and are properly formatted.

**Issue**: Script not found
- **Solution**: Run the script from the skill directory or use the full path: `python .kiro/skills/csv-to-excel/scripts/csv_to_excel.py`
