---
name: facebook-page
description: 通过 Meta Graph API 管理 Facebook 页面。发布内容（文本、照片、链接）、列出帖子、管理评论（列表/回复/隐藏/删除）。当用户想要发布到 Facebook 页面、检查页面帖子或处理评论时使用。
description_en: "Manage Facebook page via Meta Graph API. Post content (text, photos, links), list posts, manage comments (list/reply/hide/delete). Used when a user wants to post to a Facebook page, check page posts, or handle comments."
description_ar: "إدارة صفحة الفيسبوك عبر Meta Graph API. نشر المحتوى (نص، صور، روابط)، إدراج المشاركات، إدارة التعليقات (قائمة/رد/إخفاء/حذف). يُستخدم عندما يريد المستخدم النشر على صفحة فيسبوك، أو التحقق من منشورات الصفحة، أو التعامل مع التعليقات."
description_ms: "Urus Halaman Facebook melalui Meta Graph API. Terbitkan kandungan (teks, foto, pautan), senaraikan siaran, urus komen (senarai/balas/sembunyi/padam). Gunakan apabila pengguna ingin menyiarkan ke Halaman Facebook, menyemak siaran halaman atau mengendalikan komen."
description_vi: "Quản lý Trang Facebook qua Meta Graph API. Đăng nội dung (văn bản, ảnh, liên kết), liệt kê bài viết, quản lý bình luận (liệt kê/trả lời/ẩn/xóa). Sử dụng khi người dùng muốn đăng lên Trang Facebook, kiểm tra bài viết trên trang hoặc xử lý bình luận."

---

# Facebook Page

Skill để quản lý Facebook Page qua Meta Graph API.

## Chức năng
- List các Page mà user quản lý
- Đăng bài (text, ảnh, link)
- List bài đăng của Page
- List/reply/hide/delete comment

## Setup (một lần)

### 1. Tạo Meta App
1. Vào https://developers.facebook.com/apps/ → Create App
2. Chọn **"Other"** → **"Business"** (hoặc Consumer tuỳ use-case)
3. Điền tên app, email
4. Vào **App settings > Basic**: lấy **App ID** và **App Secret**

### 2. Cấu hình OAuth
1. Vào **Add Product** → thêm **Facebook Login**
2. Trong **Facebook Login > Settings**:
   - Valid OAuth Redirect URIs: để trống (dùng manual code flow)
3. Vào **App Roles > Roles** → thêm account làm Admin/Developer

### 3. Cấu hình .env
```bash
cd skills/facebook-page
cp .env.example .env
# Edit .env với App ID và Secret
```

### 4. Cài dependencies và lấy token
```bash
cd scripts
npm install
node auth.js login
```
Script sẽ:
1. In ra URL để user mở browser, đăng nhập, approve permissions
2. User copy URL sau khi approve (chứa `code=...`)
3. Paste URL vào terminal
4. Script exchange code → long-lived token → page tokens
5. Lưu tokens vào `~/.config/fbpage/tokens.json`

## Commands

### List pages
```bash
node cli.js pages
```

### Đăng bài text
```bash
node cli.js post create --page PAGE_ID --message "Hello world"
```

### Đăng bài có ảnh
```bash
node cli.js post create --page PAGE_ID --message "Caption" --photo /path/to/image.jpg
```

### Đăng bài có link
```bash
node cli.js post create --page PAGE_ID --message "Check this out" --link "https://example.com"
```

### List posts
```bash
node cli.js post list --page PAGE_ID --limit 10
```

### List comments của post
```bash
node cli.js comments list --post POST_ID
```

### Reply comment
```bash
node cli.js comments reply --comment COMMENT_ID --message "Thanks!"
```

### Hide comment
```bash
node cli.js comments hide --comment COMMENT_ID
```

### Delete comment
```bash
node cli.js comments delete --comment COMMENT_ID
```

## Permissions cần thiết
- `pages_show_list` - list pages
- `pages_read_engagement` - đọc posts/comments
- `pages_manage_posts` - đăng/sửa/xoá bài
- `pages_manage_engagement` - quản lý comments

## Lưu ý
- Token Page không hết hạn (nếu lấy từ long-lived user token)
- Không log/print token ra output
- App ở Testing mode chỉ hoạt động với accounts trong Roles
