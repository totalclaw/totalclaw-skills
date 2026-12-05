---
name: idrac
description: |
  通过 iDRAC Redfish API (iDRAC 8/9) 监控和管理 Dell PowerEdge 服务器。
  当要求时使用：
  - 检查服务器硬件状态、运行状况或温度
  - 查询CPU、内存、存储/RAID详细信息
  - 监控系统传感器（风扇、电压、热量）
  - 执行电源操作（状态、打开、关闭、正常关闭、强制重启）
  - 检查 BIOS/固件版本或系统清单
  - 查看系统事件日志 (SEL) 或生命周期控制器日志
  - 获取硬件库存或序列号
  需要：curl、jq。可选：1Password CLI (op) 用于凭证水合作用。
  写入：~/.config/idrac-skill/config（用户创建）、~/.idrac-credentials（缓存凭据，模式 600）。
  网络：仅连接到用户配置的 iDRAC IP（对于自签名证书禁用 HTTPS、TLS 验证）。
  Helper脚本：scripts/idrac.sh（与此技能相关）
  配置：~/.config/idrac-skill/config
description_en: "Monitor and manage Dell PowerEdge servers via iDRAC Redfish API (iDRAC 8/9). Use when asked to: - check server hardware status, health or temperature - query CPU, memory, storage/RAID details - monitor system sensors (fans, voltage, thermal) - perform power operations (status, on, off, graceful shutdown, hard reset) - check BIOS/firmware versions or system inventory - view system event log (SEL) or lifecycle controller logs - get hardware inventory or serial numbers Requires: curl, jq. Optional: 1Password CLI (op) for credential hydration. Writes: ~/.config/idrac-skill/config (user-created), ~/.idrac-credentials (cached credentials, mode 600). Network: connects only to user-configured iDRAC IPs (disables HTTPS, TLS verification for self-signed certs). Helper script: scripts/idrac.sh (related to this skill) Config: ~/.config/idrac-skill/config"
description_ar: "مراقبة وإدارة خوادم Dell PowerEdge عبر iDRAC Redfish API (iDRAC 8/9). استخدمها عند الطلب لـ: - فحص حالة العتاد أو الصحة أو الحرارة - الاستعلام عن تفاصيل CPU والذاكرة والتخزين/RAID - مراقبة مستشعرات النظام (المراوح والجهد والحرارة) - تنفيذ عمليات الطاقة (الحالة، التشغيل، الإيقاف، الإيقاف الآمن، إعادة التشغيل القسرية) - فحص إصدار BIOS/البرنامج الثابت أو جرد النظام - عرض سجل أحداث النظام (SEL) أو سجلات Lifecycle Controller - الحصول على جرد العتاد أو الرقم التسلسلي يتطلب: curl وjq. اختياري: 1Password CLI (op) لترطيب بيانات الاعتماد. يكتب إلى: ~/.config/idrac-skill/config (ينشئه المستخدم)، ~/.idrac-credentials (بيانات اعتماد مخزنة مؤقتًا، الوضع 600). الشبكة: الاتصال فقط بعنوان IP الخاص بـ iDRAC الذي يضبطه المستخدم (تعطيل HTTPS والتحقق من TLS للشهادات الموقعة ذاتيًا). سكربت مساعد: scripts/idrac.sh (مرتبط بهذه المهارة) الإعداد: ~/.config/idrac-skill/config"
description_ms: "Pantau dan urus pelayan Dell PowerEdge melalui iDRAC Redfish API (iDRAC 8/9). Gunakan apabila diminta: - Semak status perkakasan pelayan, kesihatan atau suhu - Pertanyaan butiran CPU, memori, storan/RAID - Pantau penderia sistem (kipas, voltan, haba) - Lakukan operasi kuasa (status, hidup, mati, mati normal, mula semula paksa) - Semak versi BIOS/firmware atau inventori sistem - Lihat log peristiwa sistem (SEL) atau log pengawal kitaran hayat - Dapatkan inventori perkakasan atau nombor siri Perlu: curl, jq. Pilihan: 1Password CLI (op) untuk penghidratan kelayakan. Tulis: ~/.config/idrac-skill/config (dicipta pengguna), ~/.idrac-credentials (kelayakan cache, mod 600). Rangkaian: hanya sambung ke IP iDRAC yang dikonfigurasikan pengguna (nyahdayakan HTTPS, pengesahan TLS untuk sijil tandatangan sendiri). Skrip pembantu: scripts/idrac.sh (berkaitan dengan Kemahiran ini) Konfigurasi: ~/.config/idrac-skill/config"
description_vi: "Giám sát và quản lý máy chủ Dell PowerEdge qua iDRAC Redfish API (iDRAC 8/9). Sử dụng khi được yêu cầu: - Kiểm tra trạng thái phần cứng, tình trạng hoạt động hoặc nhiệt độ máy chủ - Truy vấn thông tin chi tiết CPU, bộ nhớ, lưu trữ/RAID - Giám sát cảm biến hệ thống (quạt, điện áp, nhiệt) - Thực hiện thao tác nguồn (trạng thái, bật, tắt, tắt an toàn, khởi động lại cưỡng bức) - Kiểm tra phiên bản BIOS/phần mềm hoặc kiểm kê hệ thống - Xem nhật ký sự kiện hệ thống (SEL) hoặc nhật ký Lifecycle Controller - Lấy kiểm kê phần cứng hoặc số sê-ri Cần: curl, jq. Tùy chọn: 1Password CLI (op) để nạp thông tin xác thực. Ghi: ~/.config/idrac-skill/config (do người dùng tạo), ~/.idrac-credentials (thông tin xác thực được lưu đệm, chế độ 600). Mạng: chỉ kết nối tới IP iDRAC do người dùng cấu hình (tắt HTTPS, xác minh TLS cho chứng chỉ tự ký). Script trợ giúp: scripts/idrac.sh (liên quan đến Kỹ năng này) Cấu hình: ~/.config/idrac-skill/config"
metadata: { "openclaw": { "emoji": "🖥️", "requires": { "bins": ["curl", "jq"] }, "os": ["darwin", "linux"] } }
---

# iDRAC Skill

Monitor and manage Dell PowerEdge servers via iDRAC Redfish API.

## First-Time Setup

Create a config file at `~/.config/idrac-skill/config`:

```bash
mkdir -p ~/.config/idrac-skill
cat > ~/.config/idrac-skill/config <<'EOF'
# iDRAC connection settings
IDRAC_IP="<your-idrac-ip>"

# Credential source: "1password" | "file" | "env"
CREDS_SOURCE="file"

# For CREDS_SOURCE="1password":
#   OP_ITEM="<1password-item-name>"
#
# For CREDS_SOURCE="file":
#   Create ~/.idrac-credentials with contents: username:password
#   chmod 600 ~/.idrac-credentials
#
# For CREDS_SOURCE="env":
#   Export IDRAC_USER and IDRAC_PASS
EOF
```

## Authentication

The helper script supports three credential sources:

| Source | Config | How It Works |
|--------|--------|--------------|
| **1password** | `OP_ITEM="item-name"` | Pulls username:password via `op` CLI, caches to `~/.idrac-credentials` |
| **file** | (default) | Reads `~/.idrac-credentials` (format: `user:pass`, mode 600) |
| **env** | — | Uses `$IDRAC_USER` and `$IDRAC_PASS` environment variables |

## Helper Script

Location: `scripts/idrac.sh` (relative to this skill directory)

```bash
idrac.sh test            # Test connectivity and authentication
idrac.sh status          # System summary (model, power, CPU, memory)
idrac.sh health          # Health checks (temps, fans, power)
idrac.sh power           # Current power state
idrac.sh inventory       # Full hardware inventory
idrac.sh logs            # Recent system event log entries (last 10)
idrac.sh thermal         # Detailed temperature and fan status
idrac.sh storage         # RAID/disk status
idrac.sh reset-types     # Available power reset types
```

## Workflow

1. **Load config** from `~/.config/idrac-skill/config`
2. **Hydrate credentials** (JIT pattern) if needed
3. **Determine operation type:**
   - **Read-only** (status, health, logs, inventory) → Execute directly
   - **Destructive** (power off, restart, BIOS changes) → Confirm with user first
4. **Query Redfish API** via curl + Basic Auth (or session token for batch ops)
5. **Parse JSON** with jq
6. **Surface findings** to user in natural language
7. **Never expose credentials** in responses

## Endpoint Reference

For raw Redfish API endpoints (system info, thermal, storage, network, logs, power ops, BIOS, firmware, session auth, Dell OEM attributes):

→ See [references/endpoints.md](references/endpoints.md)

## Security Notes

- **Never log or display credentials** — use `--silent` and pipe to jq
- **Credential file** must be mode 600 (`chmod 600 ~/.idrac-credentials`)
- **TLS verification disabled** (`-k`) — iDRAC uses self-signed certs (acceptable for private networks)
- **Power operations are destructive** — confirm with user before executing shutdown/restart

## Compatibility

Works with Dell iDRAC 8 (Redfish 1.0–1.4) and iDRAC 9 (Redfish 1.6+). Covers PowerEdge 13th gen (R630/R730) through current gen. See endpoints reference for version-specific notes.

**Note:** iDRAC 8 API responses can take 5–10s per call. The `test` command makes 4 sequential calls (~30–40s total). Set exec timeouts accordingly. iDRAC 9 is significantly faster.
