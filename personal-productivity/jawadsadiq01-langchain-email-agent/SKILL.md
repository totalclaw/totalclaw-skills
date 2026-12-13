---
name: "jawadsadiq01-langchain-email-agent"
description: "The EmailAgent class provides an AI-powered email composition and sending capability using LangChain with OpenAI's GPT model. It includes human-in-the-loop middleware that requires approval before emails are sent."
description_zh: "EmailAgent 类利用 LangChain 和 OpenAI 的 GPT 模型，提供 AI 驱动的邮件撰写和发送能力。它包含人在回路中间件，在发送邮件前需要审批。"
description_ar: "توفر فئة EmailAgent قدرة على تأليف رسائل البريد الإلكتروني وإرسالها بالذكاء الاصطناعي باستخدام LangChain مع نموذج GPT من OpenAI. وتتضمن برمجية وسيطة تتطلب موافقة بشرية قبل إرسال الرسائل."
description_ms: "Kelas EmailAgent menyediakan keupayaan penyusunan dan penghantaran e-mel berkuasa AI menggunakan LangChain dengan model GPT OpenAI. Ia merangkumi middleware manusia-dalam-gelung yang memerlukan kelulusan sebelum e-mel dihantar."
description_vi: "Lớp EmailAgent cung cấp khả năng soạn và gửi email hỗ trợ AI dùng LangChain với mô hình GPT của OpenAI. Nó bao gồm middleware có con người trong vòng lặp yêu cầu phê duyệt trước khi gửi email."
---

# EmailAgent README

## Overview

The `EmailAgent` class provides an AI-powered email composition and sending capability using LangChain with OpenAI's GPT model. It includes human-in-the-loop middleware that requires approval before emails are sent.

## Configuration

### Environment Variables

| Variable | Default | Description |
|----------|---------|-------------|
| `OPENAI_MODEL` | `gpt-4o-mini` | OpenAI model to use |

## Usage

```typescript
import { EmailAgent } from './email.agent';
import { SendEmailDto } from '../dto/send-email.dto';

const agent = new EmailAgent();

const dto: SendEmailDto = {
  email: 'recipient@example.com',
  name: 'John Doe',
  subject: 'Meeting Request',      // optional
  body: 'Initial email content',   // optional
  instructions: 'Keep it formal'   // optional
};

const result = await agent.sendEmail(dto);
```

## Human-in-the-Loop Middleware

The agent uses `humanInTheLoopMiddleware` which interrupts execution on the `EmailTool` before sending emails. This allows for:

- **approve** - Send the email as composed
- **edit** - Modify the email before sending
- **reject** - Cancel the email operation

The `readEmailTool` is excluded from interruption (`false`), allowing read operations to proceed without approval.

## Parameters

| Parameter | Type | Required | Description |
|-----------|------|----------|-------------|
| `email` | string | Yes | Recipient email address |
| `name` | string | Yes | Recipient name |
| `subject` | string | No | Email subject line |
| `body` | string | No | Initial email body content |
| `instructions` | string | No | AI instructions for composing the email |

## Return Value

Returns the final message content from the agent as a string.
