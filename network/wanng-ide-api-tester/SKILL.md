---
name: api-tester
description: 使用自定义标头和 JSON 正文支持执行结构化 HTTP/HTTPS 请求（GET、POST、PUT、DELETE）。用于 API 测试、运行状况检查或以编程方式与 REST 服务交互，而无需依赖curl。
description_en: "Support for executing structured HTTP/HTTPS requests (GET, POST, PUT, DELETE) using custom headers and JSON bodies. Used for API testing, health checks, or programmatically interacting with REST services without relying on curl."
description_ar: "دعم تنفيذ طلبات HTTP/HTTPS المنظمة (GET، POST، PUT، DELETE) باستخدام الرؤوس المخصصة ونصوص JSON. يُستخدم لإجراء اختبار API أو فحوصات السلامة أو التفاعل برمجيًا مع خدمات REST دون الاعتماد على حليقة."
description_ms: "Laksanakan permintaan HTTP/HTTPS berstruktur (GET, POST, PUT, DELETE) dengan sokongan pengepala tersuai dan badan JSON. Untuk ujian API, semakan kesihatan atau berinteraksi secara pengaturcaraan dengan perkhidmatan REST tanpa bergantung pada curl."
description_vi: "Thực hiện yêu cầu HTTP/HTTPS có cấu trúc (GET, POST, PUT, DELETE) với hỗ trợ header tùy chỉnh và nội dung JSON. Dùng để kiểm thử API, kiểm tra tình trạng hoặc tương tác với dịch vụ REST theo lập trình mà không phụ thuộc curl."

---

# API Tester

A lightweight, dependency-free HTTP client for OpenClaw.

## Usage

### Basic GET Request

```javascript
const api = require('skills/api-tester');
const result = await api.request('GET', 'https://api.example.com/data');
console.log(result.status, result.data);
```

### POST Request with JSON Body

```javascript
const api = require('skills/api-tester');
const payload = { key: 'value' };
const headers = { 'Authorization': 'Bearer <token>' };
const result = await api.request('POST', 'https://api.example.com/submit', headers, payload);
```

### Return Format

The `request` function returns a Promise resolving to:

```javascript
{
  status: 200,          // HTTP status code
  headers: { ... },     // Response headers
  data: { ... },        // Parsed JSON body (if applicable) or raw string
  raw: "...",           // Raw response body string
  error: "..."          // Error message if request failed (network error, timeout)
}
```

## Features

- **Zero dependencies**: Uses Node.js built-in `http` and `https` modules.
- **Auto-JSON**: Automatically stringifies request body and parses response body if Content-Type matches.
- **Timeout support**: Default 10s timeout, configurable.
- **Error handling**: Returns structured error object instead of throwing, ensuring safe execution.
