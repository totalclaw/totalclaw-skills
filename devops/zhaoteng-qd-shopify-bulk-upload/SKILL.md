---
name: shopify-bulk-upload
description: 批量上传产品到 Shopify 商店。从 Excel/CSV 读取产品数据，自动创建产品、图像、变体、价格和库存。使用案例：（1）批量上架新产品（2）将产品从其他平台迁移到Shopify（3）批量更新现有产品信息。
description_en: "Bulk upload products to your Shopify store. Read product data from Excel/CSV and automatically create products, images, variations, prices and inventory. Use cases: (1) List new products in batches (2) Migrate products from other platforms to Shopify (3) Update existing product information in batches."
description_ar: "تحميل المنتجات بشكل جماعي إلى متجر Shopify الخاص بك. اقرأ بيانات المنتج من Excel/CSV وقم تلقائيًا بإنشاء المنتجات والصور والتنوعات والأسعار والمخزون. حالات الاستخدام: (1) إدراج منتجات جديدة على دفعات (2) ترحيل المنتجات من منصات أخرى إلى Shopify (3) تحديث معلومات المنتج الموجودة على دفعات."
description_ms: "Muat naik produk secara pukal ke kedai Shopify. Baca data produk daripada Excel/CSV, cipta produk, imej, varian, harga dan inventori secara automatik. Kes penggunaan: (1) Senaraikan produk baharu secara pukal (2) Pindahkan produk daripada platform lain ke Shopify (3) Kemas kini maklumat produk sedia ada secara pukal."
description_vi: "Tải hàng loạt sản phẩm lên cửa hàng Shopify. Đọc dữ liệu sản phẩm từ Excel/CSV, tự động tạo sản phẩm, hình ảnh, biến thể, giá và tồn kho. Trường hợp sử dụng: (1) Đăng hàng loạt sản phẩm mới (2) Di chuyển sản phẩm từ nền tảng khác sang Shopify (3) Cập nhật hàng loạt thông tin sản phẩm hiện có."

---

# Shopify Bulk Upload Tool

A powerful tool to bulk upload products to your Shopify store from Excel/CSV files.

## Features

- ✅ Read Excel/CSV product data
- ✅ Create products with multiple images
- ✅ Support product variants (color, size, etc.)
- ✅ Auto image upload processing
- ✅ Inventory management
- ✅ Error logging and retry
- ✅ Incremental update by SKU
- ✅ Upload progress display

## Quick Start

### 1. Prepare Product Data File

Prepare product data in `assets/products.xlsx` or `assets/products.csv`:

| Field | Required | Description |
|-------|----------|-------------|
| title | ✅ | Product title |
| description | ✅ | Product description (HTML supported) |
| vendor | ✅ | Brand/Supplier |
| product_type | ✅ | Product type |
| price | ✅ | Price |
| compare_at_price | ❌ | Original price (for showing discount) |
| sku | ✅ | SKU code |
| inventory_quantity | ❌ | Stock quantity |
| weight | ❌ | Weight (unit: kg) |
| weight_unit | ❌ | Weight unit: kg, g, lb, oz |
| status | ❌ | active, draft, archived |
| tags | ❌ | Tags (comma separated) |
| images | ❌ | Image URLs (comma separated, multiple) |
| variant_title | ❌ | Variant name (e.g., Color, Size) |
| option1_name | ❌ | Variant option 1 name (e.g., Color) |
| option1_value | ❌ | Variant option 1 value (e.g., Red) |
| option2_name | ❌ | Variant option 2 name (e.g., Size) |
| option2_value | ❌ | Variant option 2 value (e.g., M) |

### 2. Configure Shopify API

Configure in `.env` file:

```bash
SHOPIFY_STORE_URL=https://your-store.myshopify.com
SHOPIFY_ACCESS_TOKEN=your_access_token
SHOPIFY_API_VERSION=2024-01
```

To get Access Token:
1. Login to Shopify Admin
2. Go to Settings → Apps and sales channels → Develop apps
3. Create App → Configure Admin API scopes
4. Check `write_products`, `write_inventory` permissions
5. Install app → Get Access Token

### 3. Install Dependencies

```bash
cd scripts
pip install -r requirements.txt
```

### 4. Run Upload Script

```bash
python shopify_bulk_upload.py
```

## Output Results

After completion:
- `logs/upload.log` - Upload log
- `logs/error.log` - Error details
- `output/products_created.json` - Successfully created products
- `output/products_failed.json` - Failed products

## Configuration

Edit `scripts/config.py` to customize:

```python
CONFIG = {
    "batch_size": 10,           # Products per batch
    "retry_count": 3,           # Retry attempts on failure
    "retry_delay": 2,           # Retry interval (seconds)
    "image_timeout": 30,       # Image upload timeout (seconds)
    "default_status": "active" # Default product status
}
```

## Documentation

- Shopify Admin API: See [references/shopify-api.md](references/shopify-api.md)
- Template example: See [assets/products-template.csv](assets/products-template.csv)

## Requirements

- Python 3.8+
- pandas
- requests
- python-dotenv
- openpyxl
