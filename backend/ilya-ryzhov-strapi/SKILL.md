---
name: strapi
description: |
  通过官方 @strapi/client SDK 管理 Strapi CMS 内容。对集合类型、单一类型和媒体文件进行 CRUD。将文件上传到媒体库。内省内容类型架构、关系和组件。管理国际化语言环境和本地化内容（翻译）。草稿/发布工作流程。配置编辑表单布局（字段顺序、大小、标签）。管理最终用户、角色和身份验证。当用户询问 Strapi、无头 CMS、内容管理、管理文章、博客文章、页面、条目、媒体文件、上传图像、从 URL 上传、下载和上传、翻译、本地化、发布、草稿、内容类型、架构、表单布局、编辑视图、用户、角色、权限、身份验证、登录、注册、REST API 或创建/更新/删除 CMS 内容时使用。
description_en: "Manage Strapi CMS content via the official @strapi/client SDK. CRUD for collection types, single types, and media files. Upload files to the media library. Introspect content type schemas, relations, and components. Manage internationalization locales and localized content (translations). Draft/publish workflows. Configure edit form layouts (field order, size, label). Manage end users, roles, and authentication. Use when the user asks about Strapi, headless CMS, content management, managing articles, blog posts, pages, entries, media files, uploading images, uploading from URL, downloading and uploading, translations, localization, publishing, drafts, content types, schemas, form layouts, edit views, users, roles, permissions, authentication, login, registration, REST API, or creating/updating/deleting CMS content."
description_ar: "إدارة محتوى Strapi CMS عبر @strapi/client SDK الرسمي. نفّذ عمليات CRUD على أنواع المجموعات والأنواع المفردة وملفات الوسائط. ارفع الملفات إلى مكتبة الوسائط. استكشف مخططات أنواع المحتوى والعلاقات والمكوّنات. أدر لغات التدويل والمحتوى المترجم (الترجمة). سير عمل المسودات/النشر. اضبط تخطيط نموذج التحرير (ترتيب الحقول، الأحجام، التسميات). أدر المستخدمين النهائيين والأدوار والمصادقة. استخدمه عندما يسأل المستخدم عن Strapi أو نظام إدارة محتوى بلا واجهة أو إدارة المحتوى أو إدارة المقالات أو منشورات المدونات أو الصفحات أو العناصر أو ملفات الوسائط أو رفع الصور أو الرفع من URL أو التنزيل والرفع أو الترجمة أو التوطين أو النشر أو المسودات أو أنواع المحتوى أو المخططات أو تخطيط النماذج أو عرض التحرير أو المستخدمين أو الأدوار أو الأذونات أو المصادقة أو تسجيل الدخول أو التسجيل أو REST API أو إنشاء/تحديث/حذف محتوى CMS."
description_ms: "Urus kandungan Strapi CMS melalui SDK @strapi/client rasmi. CRUD untuk jenis koleksi, jenis tunggal dan fail media. Muat naik fail ke pustaka media. Introspeksi skema jenis kandungan, hubungan dan komponen. Urus lokasi antarabangsa dan kandungan setempat (terjemahan). Aliran draf/terbit. Konfigurasi susun atur borang edit (susunan medan, saiz, label). Urus pengguna akhir, Peranan dan pengesahan. Gunakan apabila pengguna bertanya tentang Strapi, CMS tanpa kepala, pengurusan kandungan, mengurus artikel, catatan blog, halaman, entri, fail media, memuat naik imej, memuat naik dari URL, muat turun dan muat naik, terjemahan, penyetempatan, terbitan, draf, jenis kandungan, skema, susun atur borang, paparan edit, pengguna, Peranan, kebenaran, pengesahan, log masuk, pendaftaran, API REST atau mencipta/mengemas kini/memadam kandungan CMS."
description_vi: "Quản lý nội dung Strapi CMS thông qua SDK @strapi/client chính thức. CRUD đối với loại bộ sưu tập, loại đơn và tệp phương tiện. Tải tệp lên thư viện phương tiện. Xem xét cấu trúc loại nội dung, quan hệ và thành phần. Quản lý ngôn ngữ quốc tế hóa và nội dung bản địa hóa (bản dịch). Quy trình nháp/xuất bản Quy trình. Cấu hình bố cục biểu mẫu chỉnh sửa (thứ tự trường, kích thước, nhãn). Quản lý người dùng cuối, Vai trò và xác thực. Sử dụng khi người dùng hỏi về Strapi, CMS không đầu, quản lý nội dung, quản lý bài viết, bài đăng blog, trang, mục, tệp phương tiện, tải lên hình ảnh, tải lên từ URL, tải xuống và tải lên, bản dịch, bản địa hóa, xuất bản, nháp, loại nội dung, cấu trúc, bố cục biểu mẫu, chế độ xem chỉnh sửa, người dùng, Vai trò, quyền, xác thực, đăng nhập, đăng ký, API REST hoặc tạo/cập nhật/xóa nội dung CMS."
metadata: {"openclaw": {"emoji": "🔵", "requires": {"bins": ["node"], "env": ["STRAPI_API_TOKEN", "STRAPI_BASE_URL"]}, "primaryEnv": "STRAPI_API_TOKEN", "install": [{"id": "node", "kind": "node", "package": ".", "bins": ["node"], "label": "Install Strapi skill dependencies"}]}}
---

# Strapi CMS Skill

Manage content in a Strapi headless CMS instance via the official `@strapi/client` SDK.

## Setup

During installation, enter your **Strapi API Token** in the API Key field.
Then add `STRAPI_BASE_URL` to the `env` section:

```json5
{
  skills: {
    entries: {
      strapi: {
        enabled: true,
        apiKey: "your-strapi-api-token",     // → STRAPI_API_TOKEN
        env: {
          STRAPI_BASE_URL: "http://localhost:1337/api"
        }
      }
    }
  }
}
```

## Capabilities

- **Collection types**: find, findOne, create, update, delete entries
- **Single types**: find, update, delete the document
- **Content introspection**: discover types, schemas, components, relations, inspect real data
- **Schema management**: create/update/delete content types, components, fields (destructive)
- **Form layout**: configure edit form field order, sizes, labels, descriptions (local/dev only)
- **Draft & publish**: list drafts, publish, unpublish, create as draft or published
- **Files**: list, get, upload (local path or URL), update metadata, delete media files
- **Users & Permissions**: list, create, update, delete end users; view roles; login, register, password reset
- **Locales (i18n)**: list, create, delete locales
- **Localized content**: CRUD per locale, translation status, fetch all locales at once
- **Raw fetch**: direct HTTP to any Strapi endpoint

## Usage

See [instructions.md](instructions.md) for full agent instructions.
See [examples/usage.md](examples/usage.md) for conversation examples.
