---
name: splitwise
description: 在 Splitwise 上创建和管理费用。当用户想要记录新费用、拆分账单或检查其拆分余额时，请使用此技能。
description_en: "Create and manage expenses on Splitwise. Use this Skill when a user wants to record a new charge, split a bill, or check their split balance."
description_ar: "إنشاء وإدارة النفقات على Splitwise. استخدم هذا مهارة عندما يريد المستخدم تسجيل رسوم جديدة، أو تقسيم الفاتورة، أو التحقق من رصيده المقسم."
description_ms: "Cipta dan urus perbelanjaan di Splitwise. Gunakan Kemahiran ini apabila pengguna ingin merekod perbelanjaan baharu, membahagikan bil atau menyemak baki Splitwise mereka."
description_vi: "Tạo và quản lý chi phí trên Splitwise. Dùng Kỹ năng này khi người dùng muốn ghi chi phí mới, chia hóa đơn hoặc kiểm tra số dư chia tiền của họ."
homepage: https://github.com/richieforeman/openclaw-splitwise-skill
metadata:
  clawdbot:
    emoji: "💸"
    requires:
      env: ["SPLITWISE_API_KEY"]
    primaryEnv: "SPLITWISE_API_KEY"
    files: ["scripts/*"]
---

# Splitwise Skill

This skill allows an agent to interact with the Splitwise API to automate shared expenses.

## Requirements

- `SPLITWISE_API_KEY`: A Long-lived User Token obtained from the [Splitwise Developer Console](https://secure.splitwise.com/apps).

## External Endpoints

| URL | Purpose | Data Sent |
|-----|---------|-----------|
| `https://secure.splitwise.com/api/v3.0/create_expense` | Create a new expense | Cost, description, user IDs, shares, and group ID. |

## Security & Privacy

- **Data Outbound**: This skill sends expense details (cost, description, user IDs) to the Splitwise API.
- **Credentials**: Your `SPLITWISE_API_KEY` is sent in the `Authorization` header to Splitwise. It never leaves the machine except to communicate with the official Splitwise API.
- **Input**: User input for cost and description is handled safely by the Python `urllib.request` and `argparse` libraries.

## Usage

### Logging an Expense
The primary script handles creating a 50/50 split between two users.

```bash
python3 {baseDir}/scripts/add_expense.py \
  --cost "10.00" \
  --desc "Lunch" \
  --payer_id "12345" \
  --other_id "67890" \
  --via "whisker"
```

### Parameters
- `--cost`: Total amount (e.g., "45.00")
- `--desc`: Brief description of the expense.
- `--payer_id`: The Splitwise User ID of the person who paid.
- `--other_id`: The Splitwise User ID of the person being split with.
- `--group_id`: (Optional) The ID of a specific Splitwise group.
- `--via`: (Optional) Appends "(via name)" to the description.

## Setup for Agents
1. Create a Splitwise App at `https://secure.splitwise.com/apps`.
2. Generate a "Long-lived User Token".
3. Store it as `SPLITWISE_API_KEY`.
4. Use the API to find your User IDs and Group IDs.

## Model Invocation Note
This skill is designed for autonomous invocation by AI models. The model will automatically determine when to call these tools based on user requests (e.g., "split the $20 lunch with Nancy").

## Trust Statement
By using this skill, data is sent to Splitwise. Only install this skill if you trust Splitwise with your expense data.
