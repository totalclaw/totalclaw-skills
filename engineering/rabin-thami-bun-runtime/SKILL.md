---
name: bun-runtime
description: |
  Bun 运行时功能用于文件系统、进程和网络操作。当您需要执行 Bun 特定的操作（例如 Bun.file()、Bun.write() 或 Bun.glob() 来优化文件处理时，或者在使用 Bun 的本机进程/网络 API 时使用。由对 Bun 运行时功能、Bun 的文件操作或高性能 I/O 任务的请求触发。
description_en: "Bun runtime features for filesystem, process, and network operations. Use when you need to perform Bun-specific operations such as Bun.file(), Bun.write(), or Bun.glob() to optimize file handling, or when using Bun's native process/network API. Triggered by requests for Bun runtime features, Bun file operations, or high-performance I/O tasks."
description_ar: "ميزات وقت تشغيل Bun لعمليات نظام الملفات والعمليات والشبكة. استخدمه عندما تحتاج إلى تنفيذ عمليات خاصة بـ Bun (مثل Bun.file() أو Bun.write() أو Bun.glob() لتحسين معالجة الملفات، أو عند استخدام API الأصلية للعمليات/الشبكة في Bun. يُفعّل بطلبات ميزات وقت تشغيل Bun أو عمليات ملفات Bun أو مهام الإدخال/الإخراج عالية الأداء."
description_ms: "Ciri masa jalan Bun untuk operasi sistem fail, proses dan rangkaian. Gunakan apabila anda perlu melaksanakan operasi khusus Bun (seperti Bun.file(), Bun.write() atau Bun.glob() untuk mengoptimumkan pengendalian fail, atau apabila menggunakan API proses/rangkaian asli Bun. Dicetuskan oleh permintaan untuk ciri masa jalan Bun, operasi fail Bun atau tugas I/O berprestasi tinggi."
description_vi: "Tính năng runtime Bun cho các thao tác hệ thống tệp, tiến trình và mạng. Sử dụng khi bạn cần thực hiện các thao tác dành riêng cho Bun (như Bun.file(), Bun.write() hoặc Bun.glob() để tối ưu hóa xử lý tệp, hoặc khi sử dụng API tiến trình/mạng gốc của Bun. Được kích hoạt bởi các yêu cầu về tính năng runtime Bun, thao tác tệp của Bun hoặc tác vụ I/O hiệu suất cao."

---

# Bun Runtime

Native Bun runtime operations for filesystem, process, and network tasks.

## When to Use

Use this skill when:
- Working with Bun's native file APIs (`Bun.file()`, `Bun.write()`, `Bun.glob()`)
- Need optimized I/O operations in Bun environment
- Running Bun-specific process commands
- Making network requests with Bun's fetch

## Filesystem Operations

### Read File

```bash
scripts/bun-fs.sh read /path/to/file.txt
```

Returns JSON: `{"content": "file contents"}`

### Write File

```bash
scripts/bun-fs.sh write /path/to/file.txt "content here"
```

Creates parent directories automatically.
Returns JSON: `{"written": true, "path": "/path/to/file.txt"}`

### Glob Files

```bash
scripts/bun-glob.sh "/tmp/*.txt"
```

Returns JSON: `{"files": ["/tmp/file1.txt", "/tmp/file2.txt"], "count": 2}`

## Process Operations

### Execute Command

```bash
scripts/bun-process.sh "ls -la"
```

Runs shell command and returns output.

## Network Operations

### HTTP Request

```bash
scripts/bun-fetch.sh "https://api.example.com" "GET"
```

Makes HTTP request using Bun's native fetch.

## Notes

- All scripts use Bun's native APIs for better performance
- File operations automatically handle encoding
- Errors are returned with clear messages
