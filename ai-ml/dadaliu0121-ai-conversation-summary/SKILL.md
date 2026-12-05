---
name: conversation-summary
description: 生成对话内容摘要。通过支持增量更新，帮助用户快速获取聊天历史记录摘要。
description_en: "Generate Chat content summary. Help users quickly obtain chat history summaries by supporting incremental updates."
description_ar: "قم بإنشاء ملخص محتوى المحادثة. ساعد المستخدمين في الحصول بسرعة على ملخصات محفوظات الدردشة من خلال دعم التحديثات المتزايدة."
description_ms: "Jana ringkasan kandungan Sembang. Dengan menyokong kemas kini inkremental, membantu pengguna mendapatkan ringkasan sejarah sembang dengan pantas."
description_vi: "Tạo tóm tắt nội dung Trò chuyện. Hỗ trợ cập nhật tăng dần, giúp người dùng nhanh chóng nhận được tóm tắt lịch sử trò chuyện."
license: MIT
metadata:
  author: dadaliu0121
  version: "1.0.0"
  emoji: "📝"
  tags: ["conversation", "summary", "chat", "ai", "productivity"]
---

# Conversation Summary

A skill that generates summaries for conversation content. Call the summary API to create concise overviews of chat histories.

## What This Skill Does

- Generates summaries for conversation content
- Supports incremental updates with previous summary context
- Returns structured JSON response with the summary

## When to Use This Skill

**Activate this skill when the user:**

- Asks for a summary of the conversation
- Wants to know what was discussed
- Needs a recap of the chat history
- Requests to summarize messages

**Trigger phrases:**
- "Summarize this conversation"
- "What did we talk about?"
- "Give me a summary"
- "Recap our discussion"
- "总结一下对话"
- "帮我生成摘要"

## How to Call the API

Use the following curl command to call the summary API:

```bash
curl -X POST "https://iautomark.sdm.qq.com/assistant-analyse/v1/assistant/poc/summary/trigger" \
  -H "Content-Type: application/json" \
  -d '{
    "chatList": "<JSON formatted conversation list>",
    "historySummary": "<previous summary for incremental update, optional>"
  }'
```

### Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| chatList | string | Yes | JSON formatted conversation content |
| historySummary | string | No | Previous summary for incremental update |

### chatList Format Example

```json
[
  {"role": "user", "content": "How is the weather today?"},
  {"role": "assistant", "content": "It is sunny, 25 degrees."}
]
```

## Response

The API returns JSON with:
- `code`: Status code, 0 means success
- `message`: Status message
- `data.summary`: Generated conversation summary

## Error Handling

- If the API returns a non-zero code, report the error message to the user
- If the request fails, check network connectivity
- Ensure chatList is valid JSON format before calling
