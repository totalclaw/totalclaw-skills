---
name: security-scanner
description: 针对 Web 应用程序、API 和基础设施的自动安全扫描和漏洞检测。当您需要扫描目标漏洞、检查 SSL 证书、查找开放端口、检测错误配置或执行安全审核时使用。与 nmap、nuclei 和其他安全工具集成。
description_en: "Automated security scanning and vulnerability detection for web applications, API and infrastructure. Use when you need to scan for target vulnerabilities, check SSL certificates, find open ports, detect misconfigurations, or perform security audits. Integrate with nmap, nuclei and other security tools."
description_ar: "الفحص الأمني الآلي واكتشاف الثغرات الأمنية لتطبيقات الويب، API والبنية التحتية. يُستخدم عندما تحتاج إلى البحث عن ثغرات أمنية مستهدفة، أو التحقق من شهادات SSL، أو العثور على منافذ مفتوحة، أو اكتشاف التكوينات الخاطئة، أو إجراء عمليات تدقيق الأمان. التكامل مع nmap وnuclei وأدوات الأمان الأخرى."
description_ms: "Pengimbasan keselamatan automatik dan pengesanan kerentanan untuk aplikasi web, API dan infrastruktur. Gunakan apabila anda perlu mengimbas kerentanan sasaran, menyemak sijil SSL, mencari port terbuka, mengesan salah konfigurasi atau menjalankan audit keselamatan. Bersepadu dengan nmap, nuclei dan alat keselamatan lain."
description_vi: "Quét bảo mật tự động và phát hiện lỗ hổng cho ứng dụng web, API và hạ tầng. Sử dụng khi bạn cần quét lỗ hổng mục tiêu, kiểm tra chứng chỉ SSL, tìm cổng mở, phát hiện cấu hình sai hoặc thực hiện kiểm toán bảo mật. Tích hợp với nmap, nuclei và các công cụ bảo mật khác."

---

# Security Scanner

Automated security scanning toolkit for penetration testing and vulnerability assessment.

## Quick Start

### Port Scan
```bash
nmap -sV -sC -oN scan.txt TARGET
```

### Vulnerability Scan
```bash
nuclei -u TARGET -o results.txt
```

### SSL Check
```bash
sslscan TARGET
```

## Scan Types

### 1. Quick Recon
Fast initial scan for live hosts and open ports:
```bash
nmap -sn -T4 SUBNET  # Host discovery
nmap -F TARGET       # Fast port scan (top 100)
```

### 2. Full Port Scan
Comprehensive port and service detection:
```bash
nmap -p- -sV -sC -A TARGET -oN full_scan.txt
```

### 3. Web Application Scan
```bash
nuclei -u https://TARGET -t cves/ -t vulnerabilities/ -o web_vulns.txt
nikto -h TARGET -o nikto_report.txt
```

### 4. SSL/TLS Analysis
```bash
sslscan TARGET
testssl.sh TARGET
```

## Output

Save reports to `reports/security-scan-YYYY-MM-DD.md` with:
- Target information
- Open ports and services
- Vulnerabilities found (severity rated)
- Recommendations

## Ethics

- Only scan authorized targets
- Get written permission before testing
- Report vulnerabilities responsibly
- Never exploit without authorization
