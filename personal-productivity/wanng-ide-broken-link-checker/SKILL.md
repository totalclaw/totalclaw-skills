---
name: broken-link-checker
description: 验证外部 URL (http/https) 的可用性（200-399 状态代码）。
description_en: "Verify availability of external URL (http/https) (200-399 status codes)."
description_ar: "تحقق من توفر URL الخارجي (http/https) (200-399 رموز الحالة)."
description_ms: "Sahkan ketersediaan URL luaran (http/https) (kod status 200-399)."
description_vi: "Xác minh tính khả dụng của URL bên ngoài (http/https) (mã trạng thái 200-399)."

---

# Broken Link Checker

Verify external URLs for availability. Useful for checking documentation links or external references.

## Usage

```bash
node skills/broken-link-checker/index.js <url1> [url2...]
```

## Output

JSON array of results:
```json
[
  {
    "url": "https://example.com",
    "valid": true,
    "status": 200
  },
  {
    "url": "https://example.com/broken",
    "valid": false,
    "status": 404
  }
]
```

---

## 中文说明

# Broken Link Checker

验证外部 URL 的可用性。适用于检查文档链接或外部引用。

## 用法

```bash
node skills/broken-link-checker/index.js <url1> [url2...]
```

## 输出

结果的 JSON 数组：
```json
[
  {
    "url": "https://example.com",
    "valid": true,
    "status": 200
  },
  {
    "url": "https://example.com/broken",
    "valid": false,
    "status": 404
  }
]
```
