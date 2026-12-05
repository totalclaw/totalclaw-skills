---
name: god-mode-manager
description: 管理和保护本地高权限存储服务工作流程。在创建、启动、停止或强化全驱动文件服务器及相关操作控制时使用。
description_en: "Manage and protect the local high-privilege storage service Workflow process. Used when creating, starting, stopping, or strengthening full-drive file servers and related operational controls."
description_ar: "إدارة وحماية سير عمل خدمة التخزين المحلية ذات الامتيازات العالية. يُستخدم عند إنشاء خوادم الملفات ذات محرك الأقراص الكامل أو تشغيلها أو إيقافها أو تعزيزها وعناصر التحكم التشغيلية ذات الصلة."
description_ms: "Urus dan lindungi perkhidmatan storan keistimewaan tinggi setempat Aliran Kerja. Gunakan semasa mencipta, memulakan, menghentikan atau mengukuhkan pelayan fail pemacu penuh dan kawalan operasi berkaitan."
description_vi: "Quản lý và bảo vệ dịch vụ lưu trữ đặc quyền cao cục bộ Quy trình trình. Sử dụng khi tạo, khởi động, dừng hoặc tăng cường máy chủ tệp toàn ổ đĩa và các điều khiển vận hành liên quan."

---

# God Mode Manager

Use this skill to operate a hardened local storage manager.

## Start Point

1. Confirm target root path and port.
2. Confirm auth token strategy.
3. Run server script in `scripts/`.
4. Validate local-only reachability and auth.

## Default Run Command

```bash
node scripts/server.cjs
```

## Runtime Environment

- `GOD_MODE_ROOT`: root path to expose (default `C:\`).
- `GOD_MODE_HOST`: bind host (default `127.0.0.1`).
- `GOD_MODE_PORT`: bind port (default `8888`).
- `GOD_MODE_TOKEN`: access token.
- `GOD_MODE_TOKEN_REQUIRED`: `true` by default.

## Operational Rules

- Keep server bound to loopback unless explicitly required.
- Require token auth for non-debug usage.
- Refuse path traversal outside configured root.
- Prefer structured JSON listings for automation.

## Files

- `scripts/server.cjs`: server implementation.
- `references/ops.md`: ops notes and runbook.
