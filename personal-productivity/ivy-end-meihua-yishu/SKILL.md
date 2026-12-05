---
name: meihua-yishu
description: 传统中国“梅花易数”（梅花占卜）基于特定时间计算（小时/分钟）。当用户特别要求梅花占卜或提供时/分计算时使用。
description_en: >-
  Traditional Chinese "Plum Blossom Yi Shu" (Plum Blossom Divination) is based on a specific time calculation (hours/minutes). Used when the user specifically requests a quincunx fortune telling or provides hour/minute calculations.
description_ar: >-
  تعتمد "زهرة البرقوق يي شو" الصينية التقليدية (عرافة زهرة البرقوق) على حساب وقت محدد (ساعات/دقائق). يتم استخدامه عندما يطلب المستخدم على وجه التحديد الكهانة التخمسية المربعة أو يقدم حسابات الساعة/الدقيقة.
description_ms: >-
  Kaedah tradisional Cina "Plum Blossom Numerology" (ramalan Plum Blossom) berdasarkan pengiraan masa tertentu (jam/minit). Digunakan apabila pengguna secara khusus meminta ramalan Plum Blossom atau memberikan pengiraan jam/minit.
description_vi: >-
  Phương pháp "Mai Hoa Dịch Số" truyền thống của Trung Quốc (bói Mai Hoa) dựa trên tính toán thời gian cụ thể (giờ/phút). Sử dụng khi người dùng đặc biệt yêu cầu bói Mai Hoa hoặc cung cấp giờ/phút để tính toán.

---

# 梅花易数 (Mei Hua Yi Shu) 🌸

基于时间（时、分）的精细起卦工具。

## 算法逻辑 (Logic)
1. **上卦**：小时 % 8 (余数为 0 则取 8)
2. **下卦**：分钟 % 8 (余数为 0 则取 8)
3. **动爻**：(小时 + 分钟) % 6 (余数为 0 则取 6)

## 使用方法 (Usage)
直接调用脚本获取起卦结果：
`node /root/clawd/skills/meihua-yishu/scripts/meihua.js [YYYY-MM-DD HH:MM]`

## 卦象解析建议
- **本卦**：当前的处境与状态。
- **互卦**：事情发展的中间过程与隐藏因素。
- **变卦**：事情的最终结果。
- **错卦**：从反面（立场）观察。
- **综卦**：换位思考（反转）观察。
- **动爻**：变动的关键点，参考周易爻辞。
