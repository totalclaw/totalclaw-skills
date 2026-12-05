---
name: book-fetch
description: 从 Anna's Archive 下载电子书 (epub/pdf) 并自动上传到 MEGA。当用户要求下载书籍、查找电子书、在 Anna's Archive/libgen 上搜索标题或将书籍添加到其 MEGA 图书馆时使用。
description_en: "Download e-books (epub/pdf) from Anna's Archive and automatically upload to MEGA. Used when a user asks to download a book, find an e-book, search for a title on Anna's Archive/libgen, or add a book to their MEGA library."
description_ar: "قم بتنزيل الكتب الإلكترونية (epub/pdf) من أرشيف Anna's Archive وقم بتحميلها تلقائيًا إلى MEGA. يُستخدم عندما يطلب المستخدم تنزيل كتاب، أو العثور على كتاب إلكتروني، أو البحث عن عنوان في Anna's Archive/libgen، أو إضافة كتاب إلى مكتبة MEGA الخاصة به."
description_ms: "Muat turun e-buku (epub/pdf) daripada Anna's Archive dan muat naik secara automatik ke MEGA. Gunakan apabila pengguna meminta memuat turun buku, mencari e-buku, mencari tajuk di Anna's Archive/libgen atau menambah buku ke pustaka MEGA mereka."
description_vi: "Tải sách điện tử (epub/pdf) từ Anna's Archive và tự động tải lên MEGA. Dùng khi người dùng yêu cầu tải sách, tìm sách điện tử, tìm kiếm tiêu đề trên Anna's Archive/libgen hoặc thêm sách vào thư viện MEGA của họ."

---

# book-fetch

Search Anna's Archive, download epub/pdf, upload to `mega:/Books/`.

## Setup (one-time)

Anna's Archive is DNS-blocked on the VPS. The `/etc/hosts` override is already in place:
```
186.2.165.77 annas-archive.li
```
MEGA is configured via rclone (`rclone ls mega:/` to verify).

## Usage

```bash
cd ~/clawd
.venv-books/bin/python3 skills/book-fetch/scripts/book_fetch.py "TITLE AUTHOR"
```

Options:
- `--format pdf` — prefer PDF over epub
- `--dry-run` — search only, no download
- `--pick -1` — interactive result picker
- `--pick N` — pick result index N (default: 0)

## Download Pipeline

1. Search `annas-archive.li` → parse `data-content` attributes for title/author/md5
2. Fetch `annas-archive.li/md5/<md5>` → find `libgen.li/ads.php` link
3. Fetch `libgen.li/ads.php` → extract `get.php?md5=...&key=...` direct link
4. Download file with progress bar
5. Upload via `rclone copy ... mega:/Books/`

**Fallback:** If no libgen.li mirror exists (newer books), tries Anna's Archive fast/slow download links.

## Notes

- New books (2023+) may lack libgen mirrors; fast_download requires AA membership; slow_download is rate-limited
- venv: `~/clawd/.venv-books/` (requests, beautifulsoup4, lxml)
- Files cached at `/tmp/books/` after download
- GitHub: <https://github.com/zerone0x/book-fetch>
