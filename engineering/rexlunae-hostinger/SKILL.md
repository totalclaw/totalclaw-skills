---
name: hostinger
description: |
  通过 API 管理 Hostinger 帐户 — VPS 管理（启动/停止/重新启动、快照、备份、防火墙、Docker）、DNS 区域管理、域名组合、网站托管和计费。当要求部署、发布、管理服务器、配置 DNS 或控制任何 Hostinger 服务时使用。
description_en: "Manage Hostinger accounts via API — VPS management (start/stop/restart, snapshots, backups, firewall, Docker), DNS zone management, domain portfolio, website hosting and billing. Use when asked to deploy, publish, manage servers, configure DNS or control any Hostinger service."
description_ar: "إدارة حساب Hostinger عبر API — إدارة VPS (تشغيل/إيقاف/إعادة تشغيل، لقطات، نسخ احتياطي، جدار حماية، Docker)، إدارة مناطق DNS، محفظة النطاقات، استضافة المواقع والفواتير. استخدمها عند طلب النشر أو الإصدار أو إدارة الخادم أو تكوين DNS أو التحكم في أي خدمة من خدمات Hostinger."
description_ms: "Urus akaun Hostinger melalui API — pengurusan VPS (mula/henti/mulakan semula, syot kilat, sandaran, firewall, Docker), pengurusan zon DNS, portfolio domain, pengehosan laman web dan bil. Gunakan apabila diminta untuk menggunakan, menerbitkan, mengurus pelayan, mengkonfigurasi DNS atau mengawal mana-mana perkhidmatan Hostinger."
description_vi: "Quản lý tài khoản Hostinger qua API — quản lý VPS (khởi động/dừng/khởi động lại, ảnh chụp nhanh, sao lưu, tường lửa, Docker), quản lý vùng DNS, danh mục tên miền, lưu trữ website và thanh toán. Dùng khi được yêu cầu triển khai, phát hành, quản lý máy chủ, cấu hình DNS hoặc điều khiển bất kỳ dịch vụ Hostinger nào."

---

# Hostinger API Skill

Control Hostinger services programmatically: VPS instances, DNS records, domains, websites, hosting.

## Authentication

API token required. Get one from: https://hpanel.hostinger.com/profile/api

Store in `~/.config/hostinger/token` (just the token, no newline):
```bash
mkdir -p ~/.config/hostinger
echo -n "YOUR_API_TOKEN" > ~/.config/hostinger/token
chmod 600 ~/.config/hostinger/token
```

## Quick Reference

### VPS Operations

```bash
# List all VPS instances
python3 scripts/hostinger.py vps list

# Get VPS details
python3 scripts/hostinger.py vps get <vm_id>

# Start/stop/restart VPS
python3 scripts/hostinger.py vps start <vm_id>
python3 scripts/hostinger.py vps stop <vm_id>
python3 scripts/hostinger.py vps restart <vm_id>

# Create/restore snapshots
python3 scripts/hostinger.py vps snapshot-create <vm_id>
python3 scripts/hostinger.py vps snapshot-restore <vm_id>

# View backups
python3 scripts/hostinger.py vps backups <vm_id>
```

### DNS Management

```bash
# Get DNS records for domain
python3 scripts/hostinger.py dns get <domain>

# Update DNS records (JSON file with records array)
python3 scripts/hostinger.py dns update <domain> <records.json>

# Reset DNS to defaults
python3 scripts/hostinger.py dns reset <domain>

# DNS snapshots
python3 scripts/hostinger.py dns snapshots <domain>
python3 scripts/hostinger.py dns snapshot-restore <domain> <snapshot_id>
```

### Domain Portfolio

```bash
# List all domains
python3 scripts/hostinger.py domains list

# Get domain details
python3 scripts/hostinger.py domains get <domain>

# Update nameservers
python3 scripts/hostinger.py domains nameservers <domain> ns1.example.com ns2.example.com

# Check availability
python3 scripts/hostinger.py domains check example.com example.org
```

### Hosting/Websites

```bash
# List websites
python3 scripts/hostinger.py hosting websites

# List datacenters
python3 scripts/hostinger.py hosting datacenters
```

### Billing

```bash
# View subscriptions
python3 scripts/hostinger.py billing subscriptions

# View payment methods
python3 scripts/hostinger.py billing payment-methods

# View catalog
python3 scripts/hostinger.py billing catalog
```

## DNS Record Format

When updating DNS records, provide a JSON file:
```json
{
  "records": [
    {"type": "A", "name": "@", "value": "1.2.3.4", "ttl": 300},
    {"type": "A", "name": "www", "value": "1.2.3.4", "ttl": 300},
    {"type": "MX", "name": "@", "value": "mail.example.com", "priority": 10, "ttl": 300},
    {"type": "TXT", "name": "@", "value": "v=spf1 include:_spf.google.com ~all", "ttl": 300}
  ]
}
```

## VPS Docker Management

For VPS with Docker OS templates:
```bash
# List Docker projects
python3 scripts/hostinger.py docker list <vm_id>

# Deploy from docker-compose.yml URL
python3 scripts/hostinger.py docker deploy <vm_id> <project_name> --url <compose_url>

# Or from local file
python3 scripts/hostinger.py docker deploy <vm_id> <project_name> --file <compose.yml>

# Start/stop/restart project
python3 scripts/hostinger.py docker start <vm_id> <project_name>
python3 scripts/hostinger.py docker stop <vm_id> <project_name>
python3 scripts/hostinger.py docker restart <vm_id> <project_name>

# View logs
python3 scripts/hostinger.py docker logs <vm_id> <project_name>

# Delete project
python3 scripts/hostinger.py docker down <vm_id> <project_name>
```

## VPS Firewall

```bash
# List firewalls
python3 scripts/hostinger.py firewall list

# Create firewall
python3 scripts/hostinger.py firewall create <name>

# Add rule
python3 scripts/hostinger.py firewall add-rule <firewall_id> --protocol tcp --port 443 --source 0.0.0.0/0

# Activate on VM
python3 scripts/hostinger.py firewall activate <firewall_id> <vm_id>
```

## Direct API Access

For operations not covered by the script, use curl:
```bash
TOKEN=$(cat ~/.config/hostinger/token)
curl -H "Authorization: Bearer $TOKEN" \
     -H "Content-Type: application/json" \
     https://developers.hostinger.com/api/vps/v1/virtual-machines
```

## API Documentation

- Full API reference: https://developers.hostinger.com
- OpenAPI spec: https://github.com/hostinger/api/blob/main/openapi.json
- Python SDK: https://github.com/hostinger/api-python-sdk
- CLI tool: https://github.com/hostinger/api-cli

## Common Workflows

### Deploy a Website

1. Get VPS ID: `python3 scripts/hostinger.py vps list`
2. Update DNS to point to VPS: `python3 scripts/hostinger.py dns update domain.com records.json`
3. SSH to VPS and deploy, OR use Docker: `python3 scripts/hostinger.py docker deploy <vm_id> mysite --file docker-compose.yml`

### Secure a VPS

1. Create firewall: `python3 scripts/hostinger.py firewall create "web-server"`
2. Add rules for SSH, HTTP, HTTPS
3. Activate: `python3 scripts/hostinger.py firewall activate <fw_id> <vm_id>`

### Backup Before Changes

1. Create snapshot: `python3 scripts/hostinger.py vps snapshot-create <vm_id>`
2. Make changes
3. If needed, restore: `python3 scripts/hostinger.py vps snapshot-restore <vm_id>`
