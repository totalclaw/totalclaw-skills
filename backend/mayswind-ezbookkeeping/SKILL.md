---
name: ezbookkeeping
description: 使用 ezBookkeeping API 工具脚本在自托管个人财务应用程序 ezBookkeeping 中记录新交易、查询交易、检索帐户信息、检索类别、检索标签和检索汇率数据。
description_en: "Use the ezBookkeeping API tool script to log new transactions, query transactions, retrieve account information, retrieve categories, retrieve tags, and retrieve exchange rate data in the self-hosted personal finance application ezBookkeeping."
description_ar: "استخدم البرنامج النصي لأداة ezBookkeeping API لتسجيل المعاملات الجديدة، ومعاملات الاستعلام، واسترداد معلومات الحساب، واسترداد الفئات، واسترداد العلامات، واسترداد بيانات سعر الصرف في تطبيق التمويل الشخصي المستضاف ذاتيًا ezBookkeeping."
description_ms: "Gunakan skrip alat ezBookkeeping API untuk merekod transaksi baharu, menanyakan transaksi, mendapatkan maklumat akaun, mendapatkan kategori, mendapatkan tag dan mendapatkan data kadar pertukaran dalam aplikasi kewangan peribadi kendiri ezBookkeeping."
description_vi: "Sử dụng các script công cụ ezBookkeeping API để ghi giao dịch mới, truy vấn giao dịch, truy xuất thông tin tài khoản, danh mục, thẻ và dữ liệu tỷ giá hối đoái trong ứng dụng tài chính cá nhân tự lưu trữ ezBookkeeping."
metadata:
  {
    "openclaw":
      {
        "requires": { "env": ["EBKTOOL_SERVER_BASEURL", "EBKTOOL_TOKEN"] },
        "primaryEnv": "EBKTOOL_TOKEN"
      }
  }
---

# ezBookkeeping API Tools

## Usage

### List all supported commands

Linux / macOS

```bash
sh scripts/ebktools.sh list
```

Windows

```powershell
scripts\ebktools.ps1 list
```

### Show help for a specific command

Linux / macOS

```bash
sh scripts/ebktools.sh help <command>
```

Windows

```powershell
scripts\ebktools.ps1 help <command>
```

### Call API

Linux / macOS

```bash
sh scripts/ebktools.sh [global-options] <command> [command-options]
```

Windows

```powershell
scripts\ebktools.ps1 [global-options] <command> [command-options]
```

## Troubleshooting

If the script reports that the environment variable `EBKTOOL_SERVER_BASEURL` or `EBKTOOL_TOKEN` is not set, user can define them as system environment variables, or create a `.env` file in the user home directory that contains these two variables and place it there.

The meanings of these environment variables are as follows:

| Variable | Required | Description |
| --- | --- | --- |
| `EBKTOOL_SERVER_BASEURL` | Required | ezBookkeeping server base URL (e.g., `http://localhost:8080`) |
| `EBKTOOL_TOKEN` | Required | ezBookkeeping API token |

## Reference

ezBookkeeping: [https://ezbookkeeping.mayswind.net](https://ezbookkeeping.mayswind.net)