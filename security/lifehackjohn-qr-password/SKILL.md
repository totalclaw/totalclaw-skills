---
name: qr-password
description: 使用 QR 码的气隙凭证桥。通过 QR 码在联网设备和气隙设备之间传输凭据时使用。触发条件：从凭证生成 QR、读取包含凭证的 QR 码、气隙密码传输、凭证 QR 码、保险库到 QR、相机到凭证。
description_en: "Air-gapped credential bridge using QR codes. Used when transferring credentials between connected and air-gapped devices via QR codes. Triggers: QR generation from voucher, reading QR code containing voucher, air-gapped password transmission, voucher QR code, vault to QR, camera to voucher."
description_ar: "جسر بيانات الاعتماد الهوائي باستخدام رموز QR. يُستخدم عند نقل بيانات الاعتماد بين الأجهزة المتصلة والمفصولة بالهواء عبر رموز QR. المشغلات: إنشاء QR من القسيمة، وقراءة رمز الاستجابة السريعة الذي يحتوي على قسيمة، ونقل كلمة المرور المفجوة، ورمز الاستجابة السريعة للقسيمة، والقبو إلى QR، والكاميرا إلى القسيمة."
description_ms: "Jambatan kelayakan air-gap menggunakan kod QR. Gunakan semasa memindahkan kelayakan antara peranti berangkaian dan peranti air-gap melalui kod QR. Pencetus: menjana QR daripada kelayakan, membaca kod QR yang mengandungi kelayakan, pemindahan kata laluan air-gap, QR kelayakan, peti besi ke QR, kamera ke kelayakan."
description_vi: "Cầu nối thông tin xác thực air-gap bằng mã QR. Dùng khi truyền thông tin xác thực giữa thiết bị có mạng và thiết bị air-gap qua mã QR. Điều kiện kích hoạt: tạo QR từ thông tin xác thực, đọc mã QR chứa thông tin xác thực, truyền mật khẩu air-gap, mã QR thông tin xác thực, vault sang QR, camera sang thông tin xác thực."

---

# QR Password — Air-Gapped Credential Bridge

Bidirectional credential transfer using QR codes as an optical channel. No secret touches a network.

## Security Rules (MANDATORY)

- **Never log credentials to chat history or memory files**
- **Redact passwords from all conversation output** — show `****` instead
- **Auto-clear canvas display after 30 seconds** using timed canvas hide
- **QR images are ephemeral** — delete after use with `rm`
- **Never store decoded credentials in any file**

## Mode A: Vault → QR (Outbound)

Generate a QR code from a credential for an air-gapped device to scan.

```bash
echo '{"username":"USER","password":"PASS","domain":"DOMAIN"}' | \
  python3 skills/qr-password/scripts/generate-qr.py /tmp/qr-out.png
```

Then display via canvas and auto-clear:

```
canvas present /tmp/qr-out.png
# Wait 30s
canvas hide
rm /tmp/qr-out.png
```

When reporting to user, say "QR displayed" — never echo the password.

## Mode B: Camera → Credential (Inbound)

Read a QR code from a camera image to extract credentials.

1. Capture image: `nodes camera_snap` (or accept user-provided image)
2. Decode:

```bash
python3 skills/qr-password/scripts/read-qr.py /path/to/image.png
```

3. Output is JSON: `{"username":"...","password":"...","domain":"..."}`
4. Use the credential (fill, copy, deliver) — **never echo password to chat**
5. Delete the image: `rm /path/to/image.png`

## Offline QR Generator

For air-gapped devices, provide `assets/qr-generator.html` — a standalone offline HTML page that generates QR codes locally in-browser. No network required.

## Dependencies

Python 3 with: `qrcode`, `Pillow`, `opencv-python-headless`

Install: `python3 -m pip install --user qrcode Pillow opencv-python-headless`
