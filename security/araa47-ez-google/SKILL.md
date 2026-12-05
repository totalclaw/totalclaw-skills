---
name: ez-google
description: |
  当要求发送电子邮件、检查收件箱、阅读电子邮件、检查日历、安排会议、创建活动、搜索 Google 云端硬盘、创建 Google 文档、读取或编写电子表格、查找联系人或涉及 Gmail、Google 日历、云端硬盘、文档、表格、幻灯片或联系人的任何任务时使用。代理友好，具有托管 OAuth - 无需 API 密钥。
description_en: "Use when asked to send email, check the inbox, read email, check the calendar, schedule meetings, create events, search Google Drive, create Google Docs, read or write spreadsheets, find contacts, or any task involving Gmail, Google Calendar, Drive, Docs, Sheets, Slides, or Contacts. Agent-friendly, with managed OAuth — no API keys needed."
description_ar: "يُستخدم عند طلب إرسال بريد إلكتروني أو فحص صندوق الوارد أو قراءة البريد الإلكتروني أو فحص التقويم أو جدولة اجتماع أو إنشاء حدث أو البحث في Google Drive أو إنشاء مستند Google أو قراءة أو كتابة جدول بيانات أو العثور على جهات اتصال أو أي مهمة تتعلق بـ Gmail أو Google Calendar أو Drive أو Docs أو Sheets أو Slides أو جهات الاتصال. صديق للوكيل، مع OAuth مُدار - لا حاجة لمفتاح API."
description_ms: "Digunakan apabila diminta menghantar e-mel, menyemak peti masuk, membaca e-mel, menyemak kalendar, menjadualkan mesyuarat, mencipta acara, mencari Google Drive, mencipta Google Docs, membaca atau menulis hamparan, mencari kenalan atau sebarang tugas yang melibatkan Gmail, Google Calendar, Drive, Docs, Sheets, Slides atau Contacts. Mesra ejen, dengan OAuth terurus - tidak perlu kunci API."
description_vi: "Dùng khi được yêu cầu gửi email, kiểm tra hộp thư đến, đọc email, kiểm tra lịch, sắp xếp cuộc họp, tạo sự kiện, tìm kiếm Google Drive, tạo Google Docs, đọc hoặc ghi bảng tính, tìm liên hệ hoặc bất kỳ tác vụ nào liên quan đến Gmail, Google Calendar, Drive, Docs, Sheets, Slides hoặc Danh bạ. Thân thiện với tác nhân, có OAuth được quản lý - không cần khóa API."
metadata: {"openclaw":{"emoji":"📧"}}
---

# ez-google

Agent-friendly Google Workspace tools. Simple CLI scripts with hosted OAuth - users just click a link and paste back a token. No API keys or credentials needed.

**Run all commands with:** `uv run scripts/<script>.py <command> [args]`

## Auth (do this first)

```bash
auth.py status        # Check: AUTHENTICATED or NOT_AUTHENTICATED
auth.py login         # Get URL → send to user
auth.py save '<TOKEN>'  # Save token from hosted OAuth
```

**Auth flow:** `status` → if not authenticated → `login` → user clicks link, copies token → `save '<TOKEN>'`

---

## Gmail

```bash
gmail.py list [-n 10] [-q "query"]   # List emails
gmail.py search "query"              # Search emails
gmail.py get MESSAGE_ID              # Read email
gmail.py send "to" "subject" "body"  # Send email
gmail.py draft "to" "subject" "body" # Create draft
gmail.py labels                      # List labels

# Bulk operations (up to 1000 messages per API call)
gmail.py bulk-label "query" --add LABEL --remove LABEL  # Add/remove labels
gmail.py bulk-trash "query" [-y]     # Move to trash (use -y to skip confirmation)
```

**Bulk examples:**
```bash
gmail.py bulk-label "from:newsletter@example.com" --add ARCHIVE --remove INBOX
gmail.py bulk-trash "subject:alert older_than:30d" -y
gmail.py bulk-label "category:promotions" --add Label_3  # Use label IDs from `labels`
```

## Calendar

```bash
gcal.py list [DATE]                  # List events (DATE: YYYY-MM-DD or "today")
gcal.py create "title" "START" "END" # Create event (START/END: YYYY-MM-DDTHH:MM)
gcal.py get EVENT_ID                 # Event details
gcal.py delete EVENT_ID              # Delete event
gcal.py calendars                    # List calendars
```

## Drive

```bash
drive.py list [-n 20]                # List files
drive.py search "query"              # Search by name
drive.py get FILE_ID                 # File metadata
drive.py download FILE_ID            # File content
drive.py create-folder "name"        # Create folder
```

## Docs

```bash
docs.py create "title"               # Create doc
docs.py get DOC_ID                   # Read content
docs.py find "query"                 # Find by title
docs.py append DOC_ID "text"         # Append text
docs.py insert DOC_ID "text"         # Insert at start
docs.py replace DOC_ID "old" "new"   # Replace text
```

## Sheets

```bash
sheets.py create "title"             # Create spreadsheet
sheets.py get ID "Sheet!A1:D10"      # Read data
sheets.py info ID                    # Sheet metadata
sheets.py find "query"               # Find by name
sheets.py write ID "Sheet!A1" "a,b;c,d"   # Write (rows separated by ;)
sheets.py append ID "Sheet!A:B" "a,b;c,d" # Append rows
```

## Slides

```bash
slides.py find "query"               # Find presentations
slides.py get PRESENTATION_ID        # Get slides info
slides.py text PRESENTATION_ID       # Extract all text
slides.py create "title"             # Create presentation
```

## People/Contacts

```bash
people.py me                         # Current user profile
people.py contacts [-n 100]          # List contacts
people.py search "name"              # Search contacts
people.py get CONTACT_ID             # Contact details
```

## Chat (Workspace only)

```bash
chat.py spaces                       # List spaces
chat.py messages SPACE_ID [-n 20]    # List messages
chat.py send SPACE_ID "text"         # Send message
chat.py get SPACE_ID                 # Space details
```

---

Note: After adding new services, run `auth.py logout` then `login` again to grant new permissions.
