---
name: anyone-proxy
homepage: https://anyone.io
description: 此技能可以实现 IP 地址屏蔽并访问任何人网络上的隐藏服务。使用本地 SOCKS5 代理通过任何人协议 VPN 网络路由请求。
description_en: "This Skill enables IP address masking and access to hidden services on anyone’s network. Use a local SOCKS5 proxy to route requests through the Anyone Protocol VPN network."
description_ar: "يتيح مهارة إخفاء عنوان IP والوصول إلى الخدمات المخفية على شبكة أي شخص. استخدم وكيل SOCKS5 المحلي لتوجيه الطلبات عبر شبكة Any Protocol VPN."
description_ms: "Kemahiran ini boleh melaksanakan penyekatan alamat IP dan mengakses perkhidmatan tersembunyi pada rangkaian sesiapa. Gunakan proksi SOCKS5 tempatan untuk menghalakan permintaan melalui rangkaian VPN protokol sesiapa."
description_vi: "Kỹ năng này có thể chặn địa chỉ IP và truy cập dịch vụ ẩn trên mạng của bất kỳ ai. Sử dụng proxy SOCKS5 cục bộ để định tuyến yêu cầu qua mạng VPN giao thức của bất kỳ ai."
metadata:
  clawdbot:
    requires:
      packages:
        - "@anyone-protocol/anyone-client"
---

# Anyone Protocol Proxy

This skill enables Clawdbot to route requests through the Anyone Protocol network.

## How It Works

The skill uses the `@anyone-protocol/anyone-client` NPM package to:
1. Start a local SOCKS5 proxy server (default port: 9050)
2. Create encrypted circuits through the Anyone Network
3. Route traffic through these circuits
4. Return responses while keeping the origin IP hidden

# Setup

## Install anyone-client
```bash
npm install -g @anyone-protocol/anyone-client
```

## Start the proxy
```bash
npx @anyone-protocol/anyone-client -s 9050
```

## Usage
Once the proxy is running, route requests through it:
```bash
# Using curl to verify IP
curl --socks5-hostname localhost:9050 https://check.en.anyone.tech/api/ip
```
```javascript
import { Anon } from "@anyone-protocol/anyone-client";
import { AnonSocksClient } from "@anyone-protocol/anyone-client";

async function main() {
    const anon = new Anon();
    const anonSocksClient = new AnonSocksClient(anon);

    try {
        await anon.start();
        // Wait for circuits to establish
        await new Promise(resolve => setTimeout(resolve, 15000));
        
        const response = await anonSocksClient.get('https://check.en.anyone.tech/api/ip');
        console.log('Response:', response.data);
        
    } catch(error) {
        console.error('Error:', error);
    } finally {
        await anon.stop();
    }
}

main();
```

## Notes

- First connection may take up to 30 seconds while circuits are established
- The proxy persists across requests once started