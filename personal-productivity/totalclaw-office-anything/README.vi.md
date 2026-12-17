# TotalClaw Office Anything — Hướng dẫn sử dụng

[中文](README.md) · [English](README.en.md) · [العربية](README.ar.md) · [Bahasa Melayu](README.ms.md) · **Tiếng Việt**

Giúp trợ lý TotalClaw viết báo cáo Word, lập bảng tính Excel và làm slide thuyết trình cho bạn, rồi xuất sang PDF bằng phần mềm văn phòng trên máy tính của bạn (Microsoft Office hoặc WPS).

## Có thể làm gì

| Bạn muốn | Ví dụ |
|---|---|
| Viết tài liệu Word | Báo cáo công việc, công văn, thông báo, biên bản họp, có các cấp tiêu đề, danh sách, bảng, hình ảnh và mục lục |
| Lập bảng tính Excel | Bảng dữ liệu, công thức, định dạng số, cố định ngăn, bộ lọc, biểu đồ cột / đường / tròn |
| Làm slide thuyết trình | 14 bố cục slide (bìa, mục lục, gạch đầu dòng, thẻ, số liệu, dòng thời gian, bảng, biểu đồ…) và 6 chủ đề |
| Điền mẫu hàng loạt | Ghi `{{name}}` trong mẫu Word / Excel / PowerPoint và tạo một tệp cho mỗi bản ghi |
| Đọc hiểu tệp có sẵn | Tiêu đề, bảng và chỗ điền của tài liệu, dữ liệu trong bảng tính, chữ và biểu đồ trên từng slide |
| Chuyển định dạng, xuất PDF | doc → docx, xls → xlsx, ppt → pptx, định dạng WPS .wps / .et / .dps, và tất cả sang PDF |
| Viết bằng mọi ngôn ngữ | Tiếng Trung, tiếng Anh, tiếng Ả Rập, tiếng Mã Lai, tiếng Việt…; tiếng Ả Rập và tiếng Do Thái tự động trình bày từ phải sang trái |

## Hệ điều hành được hỗ trợ

Cửa hàng kỹ năng tự cung cấp phiên bản phù hợp với máy của bạn: máy Windows nhận bản Windows, máy Mac nhận bản macOS.

| Hệ điều hành | Phần mềm dùng để xuất PDF và chuyển đổi (thử theo thứ tự này) |
|---|---|
| Windows | Microsoft Office → WPS Office → LibreOffice |
| macOS | WPS Office for Mac → Microsoft Office → Keynote / Pages / Numbers → LibreOffice |

Tạo tệp .docx / .xlsx / .pptx không cần phần mềm văn phòng nào. Xuất PDF hoặc chuyển định dạng cần ít nhất một trong các phần mềm trên.

## Cài đặt

1. Cần Python 3 (đã thử nghiệm trên 3.11 và 3.13).
2. Cài các gói phụ thuộc trong thư mục kỹ năng:
   - Windows: `python -m pip install -r requirements.txt`
   - macOS: `python3 -m pip install -r requirements.txt`
3. Kiểm tra môi trường: `python scripts/office.py doctor` (trên macOS dùng `python3`). Thấy `"ready_to_build": true` là đã sẵn sàng.

## Sử dụng trong TotalClaw

Nói với trợ lý điều bạn cần bằng ngôn ngữ thông thường, ví dụ:

- "Viết bản tổng kết công việc quý 4 năm 2026 gồm bốn phần: tổng quan, công việc trọng tâm, vấn đề tồn tại và kế hoạch quý tới. Cho tôi bản Word và PDF."
- "Chuyển dữ liệu bán hàng này thành bảng Excel, tổng hợp theo khu vực, kèm biểu đồ cột."
- "Làm bộ slide tổng kết năm khoảng 10 trang với chủ đề cơ quan nhà nước, rồi xuất sang PDF."
- "Dùng mẫu hợp đồng này để tạo một hợp đồng cho mỗi người trong danh sách."
- "Chuyển tất cả tệp .doc và .wps trong thư mục này sang .docx."
- "Cho tôi biết mỗi slide trong bài thuyết trình này nói gì."

Trợ lý sẽ tạo tệp, tự kiểm tra bố cục và cho bạn biết tệp được lưu ở đâu. Trợ lý cũng có thể mở tệp bằng phần mềm văn phòng cho bạn xem.

## Dùng dòng lệnh

Chạy các lệnh sau trong thư mục kỹ năng. `office` nghĩa là `python scripts/office.py` (trên macOS dùng `python3`). Mỗi lệnh in ra JSON; `"ok": true` nghĩa là thành công.

```bash
# Word
office new doc report.json --title "Báo cáo quý"
office doc heading report.json "1. Tổng quan" --level 1
office doc paragraph report.json "Quý này đã kết nối 12 hệ thống."
office doc table report.json --rows '[["Phòng ban","Hoàn thành"],["Văn phòng","100%"]]'
office build report.json -o report.docx --pdf

# Excel
office new sheet sales.json --title "Doanh số"
office sheet fill sales.json A1 --rows '[["Khu vực","Q1","Q2"],["Miền Bắc",120,135],["Miền Nam",98,110]]'
office sheet chart sales.json --json '{"chart":"column","data":"B1:C3","categories":"A2:A3","anchor":"E2"}'
office build sales.json -o sales.xlsx

# Slide: viết một deck JSON, lấy examples/deck-demo.json làm mẫu
office lint deck.json
office build deck.json -o deck.pptx --pdf --verify

# Tệp có sẵn
office inspect mau-hop-dong.docx
office fill mau-hop-dong.docx -o hop-dong-lan.docx --data '{"name":"Nguyễn Thị Lan","amount":"12.000"}'
office export cu.doc -o moi.docx
office export tong-ket.pptx -o tong-ket.pdf
office open tong-ket.pdf
```

Đặc tả đầy đủ của slide nằm trong [reference/deck-spec.md](reference/deck-spec.md), quy tắc bố cục trong [reference/design-rules.md](reference/design-rules.md) (cả hai bằng tiếng Trung). Thông báo do các lệnh in ra bằng tiếng Trung; trợ lý sẽ dịch cho bạn.

## Ngôn ngữ và văn bản từ phải sang trái

- Viết nội dung bằng bất kỳ ngôn ngữ nào; không cần thiết lập gì thêm.
- Khi chữ Ả Rập hoặc Do Thái chiếm đa số, tệp được trình bày từ phải sang trái: đoạn văn và bảng trong Word từ phải sang trái, cột A của bảng tính Excel nằm bên phải, mỗi slide được lật đối xứng (thanh tiêu đề, thẻ và dòng thời gian bắt đầu từ bên phải, số trang chuyển xuống góc dưới bên trái).
- Văn bản trộn lẫn cũng hoạt động: dòng tiếng Anh trong tệp tiếng Ả Rập vẫn từ trái sang phải, dòng tiếng Ả Rập trong tệp tiếng Anh viết từ phải sang trái và căn phải.
- Muốn cố định hướng, ghi `"direction": "rtl"` (phải sang trái) hoặc `"ltr"` (trái sang phải) ở cấp cao nhất của tệp dự án.

## macOS: xuất PDF bằng WPS

WPS for Mac không có giao diện cho chương trình khác điều khiển, nên công cụ sẽ thay bạn bấm vào menu của chính WPS là Tệp › Xuất sang PDF:

- Trước lần dùng đầu tiên, cho phép Terminal (hoặc ứng dụng chạy TotalClaw) trong Cài đặt hệ thống › Quyền riêng tư & Bảo mật › Trợ năng.
- Cửa sổ WPS sẽ hiện lên phía trước vài giây khi xuất. Vui lòng không dùng bàn phím hoặc chuột trong lúc đó.
- Giữ "Vị trí xuất" trong cửa sổ Xuất sang PDF của WPS ở mặc định, tức thư mục nguồn.
- Công cụ đặt một bản sao trong thư mục tạm ẩn bên trong thư mục Tải về và xóa nó sau khi xong; tệp gốc của bạn không bao giờ bị thay đổi.
- Lần đầu dùng Keynote, Pages, Numbers hoặc Microsoft Office, macOS sẽ hỏi có cho phép Terminal điều khiển ứng dụng đó không. Bấm OK.

## An toàn và quyền riêng tư

- Không truy cập mạng, không tải lên bất cứ thứ gì. Chỉ cài các gói Python công khai có trong `requirements.txt`.
- Không bao giờ buộc đóng phần mềm văn phòng, nên tài liệu bạn đang sửa luôn an toàn. Trên Windows, Word và Excel chạy thành một phiên nền riêng và được đóng sau khi xuất; trên macOS chỉ đóng cửa sổ được mở để xuất.
- Tệp nguồn được mở ở chế độ chỉ đọc. Tệp đầu ra đã có sẽ không bị ghi đè trừ khi bạn yêu cầu.

## Xử lý sự cố

| Hiện tượng | Cách xử lý |
|---|---|
| `ready_to_build` là false | Cài các gói Python còn thiếu theo `hint` trong kết quả `doctor` |
| Báo "tất cả backend đều thất bại" | Không tìm thấy phần mềm văn phòng dùng được, hoặc thiếu quyền. Cài LibreOffice cũng xuất được |
| macOS nhắc tới Trợ năng | Cài đặt hệ thống › Quyền riêng tư & Bảo mật › Trợ năng: cho phép Terminal |
| Windows nhắc tới "Session 0" | Không thể dùng Office và WPS từ dòng lệnh từ xa hoặc từ dịch vụ. Hãy chạy trên màn hình đã đăng nhập |
| Chữ Ả Rập bị trình bày từ trái sang phải | Ghi `"direction": "rtl"` ở cấp cao nhất của tệp dự án |
| Slide báo bố cục không nhận một trường nào đó | Tên trường bị sai; dùng các trường được liệt kê trong thông báo |

## Giới hạn đã biết

- WPS for Mac chỉ dùng để xuất PDF. Chuyển sang .docx / .wps / .et / .dps cần LibreOffice.
- Công thức Excel được tính khi mở tệp bằng Excel, WPS hoặc Numbers.
- Trong slide từ phải sang trái, biểu đồ được chuyển sang vị trí đối xứng, nhưng trục biểu đồ giữ nguyên hướng.
- Phông chữ khác nhau giữa các máy, nên tệp mở trên hệ điều hành khác có thể trông hơi khác. Muốn giống hệt, hãy chỉ định trong chủ đề những phông có trên cả hai hệ điều hành.

Phiên bản 1.1.0 · TotalClaw
