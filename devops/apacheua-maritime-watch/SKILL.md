---
name: "apacheua-maritime-watch"
description: "A skill for monitoring the status and security of the Chornomorsk port. It collects data from various sources, including weather reports, vessel tracking services, and news feeds, to provide a comprehensive overview of the port's operational status and potential risks. It is built to be resilient against API Rate Limits and to cross-validate data from multiple sources to avoid hallucinations."
description_zh: "用于监控乔尔诺莫斯克港状态与安全的技能。它从多种来源收集数据，包括天气报告、船舶跟踪服务和新闻源，以全面概述港口的运营状态和潜在风险。它具备抵御 API 速率限制的能力，并交叉验证多个来源的数据以避免幻觉。"
description_ar: "مهارة لمراقبة حالة وأمن ميناء Chornomorsk. تجمع البيانات من مصادر متعددة، بما في ذلك تقارير الطقس وخدمات تتبع السفن وتدفقات الأخبار، لتقديم نظرة شاملة على الحالة التشغيلية للميناء والمخاطر المحتملة. صُممت لتكون مرنة أمام حدود معدل واجهات API وللتحقق المتقاطع من البيانات من مصادر متعددة لتجنّب الهلوسة."
description_ms: "Kemahiran untuk memantau status dan keselamatan pelabuhan Chornomorsk. Ia mengumpul data daripada pelbagai sumber, termasuk laporan cuaca, perkhidmatan penjejakan kapal dan suapan berita, untuk memberikan gambaran menyeluruh tentang status operasi pelabuhan dan potensi risiko. Ia dibina untuk berdaya tahan terhadap Had Kadar API dan untuk mengesahkan silang data daripada pelbagai sumber bagi mengelakkan halusinasi."
description_vi: "Kỹ năng giám sát trạng thái và an ninh của cảng Chornomorsk. Nó thu thập dữ liệu từ nhiều nguồn, bao gồm báo cáo thời tiết, dịch vụ theo dõi tàu và nguồn tin tức, để cung cấp tổng quan toàn diện về trạng thái hoạt động và các rủi ro tiềm ẩn của cảng. Nó được xây dựng để chống chịu với giới hạn tốc độ API và kiểm tra chéo dữ liệu từ nhiều nguồn nhằm tránh ảo giác."
---

# maritime-watch

## Description

A skill for monitoring the status and security of the Chornomorsk port. It collects data from various sources, including weather reports, vessel tracking services, and news feeds, to provide a comprehensive overview of the port's operational status and potential risks. It is built to be resilient against API Rate Limits and to cross-validate data from multiple sources to avoid hallucinations.

## Inputs

*   `port`: The name of the port to monitor (default: Chornomorsk).

## Outputs

JSON object containing the following information:

*   `weather`: Current weather conditions at the port (cross-validated).
*   `vessels`: List of vessels currently in port or approaching (cross-validated).
*   `security`: Security status of the port (e.g., alerts, warnings) (cross-validated).
*   `news`: Recent news related to the port.

## Usage

To use this skill, simply call it with the `port` parameter:

```
maritime-watch port=Chornomorsk
```

## Example

```json
{
  "weather": {
    "temperature": 10,
    "conditions": "Cloudy"
  },
  "vessels": [
    {
      "name": "MV Example",
      "status": "Arrived"
    }
  ],
  "security": {
    "status": "Normal"
  },
  "news": [
    {
      "title": "Port expansion project announced",
      "url": "https://example.com/news"
    }
  ]
}
```
