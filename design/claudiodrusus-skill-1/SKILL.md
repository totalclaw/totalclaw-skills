---
name: qr-gen
description: |
  从文本、URL、WiFi 凭证、vCard 或任何数据生成 QR 码。当用户想要创建 QR 码、将链接共享为可扫描代码、生成 WiFi 登录 QR 代码、创建联系人/vCard QR 代码或生成任何可扫描条形码图像时使用。输出 PNG、SVG 或 ASCII 艺术作品。
description_en: "Generate QR codes from text, URL, WiFi credentials, vCards, or any data. Use when the user wants to create a QR code, share a link as a scannable code, generate a WiFi login QR code, create a contact/vCard QR code, or generate any scannable barcode image. Outputs PNG, SVG, or ASCII art."
description_ar: "إنشاء رموز QR من النص أو URL أو بيانات اعتماد WiFi أو vCard أو أي بيانات. يُستخدم عندما يريد المستخدم إنشاء رمز QR، مشاركة رابط كرمز قابل للمسح، إنشاء رمز QR لتسجيل الدخول إلى WiFi، إنشاء رمز QR لجهة اتصال/vCard أو إنشاء أي صورة باركود قابلة للمسح. المخرجات PNG أو SVG أو فن ASCII."
description_ms: "Jana kod QR daripada teks, URL, kelayakan WiFi, vCard atau sebarang data. Gunakan apabila pengguna ingin mencipta kod QR, berkongsi pautan sebagai kod boleh imbas, menjana kod QR log masuk WiFi, mencipta kod QR kenalan/vCard atau menjana sebarang imej kod bar boleh imbas. Output PNG, SVG atau karya seni ASCII."
description_vi: "Tạo mã QR từ văn bản, URL, thông tin WiFi, vCard hoặc bất kỳ dữ liệu nào. Dùng khi người dùng muốn tạo mã QR, chia sẻ liên kết dưới dạng mã có thể quét, tạo mã QR đăng nhập WiFi, tạo mã QR liên hệ/vCard hoặc tạo bất kỳ hình ảnh mã vạch có thể quét nào. Xuất PNG, SVG hoặc tác phẩm nghệ thuật ASCII."

---

# QR Code Generator

Generate QR codes via the bundled Python script.

## Quick Start

```bash
python3 scripts/generate_qr.py "https://example.com" -o qr.png
```

## Common Patterns

### URL or text
```bash
python3 scripts/generate_qr.py "https://example.com" -o link.png
```

### WiFi network (scannable by phones)
```bash
python3 scripts/generate_qr.py "wifi" --wifi-ssid "MyNetwork" --wifi-pass "secret123" -o wifi.png
```

### vCard contact
Generate the vCard string and pipe it:
```bash
python3 scripts/generate_qr.py "BEGIN:VCARD
VERSION:3.0
FN:Jane Smith
TEL:+1234567890
EMAIL:jane@example.com
END:VCARD" -o contact.png
```

### ASCII art (terminal preview)
```bash
python3 scripts/generate_qr.py "hello" --format ascii
```

### SVG (scalable, web-friendly)
```bash
python3 scripts/generate_qr.py "data" -o code.svg
```

## Options

- `-o FILE` — output path (default: qr.png)
- `-s N` — box size in pixels (default: 10)
- `--border N` — border width (default: 4)
- `--format png|svg|ascii` — force format (auto-detected from extension)
- `--error-correction L|M|Q|H` — error correction level (default: M; use H for logos/damage tolerance)

## Dependencies

The script auto-installs `qrcode[pil]` via pip if missing. No manual setup needed.
