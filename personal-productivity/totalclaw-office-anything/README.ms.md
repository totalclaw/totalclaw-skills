# TotalClaw Office Anything — Panduan Pengguna

[中文](README.md) · [English](README.en.md) · [العربية](README.ar.md) · **Bahasa Melayu** · [Tiếng Việt](README.vi.md)

Membolehkan pembantu TotalClaw menulis laporan Word, menyediakan hamparan Excel dan membuat slaid pembentangan untuk anda, kemudian mengeksportnya ke PDF menggunakan perisian pejabat pada komputer anda (Microsoft Office atau WPS).

## Apa yang boleh dilakukan

| Anda mahu | Contoh |
|---|---|
| Menulis dokumen Word | Laporan kerja, surat rasmi, notis, minit mesyuarat, dengan aras tajuk, senarai, jadual, imej dan isi kandungan |
| Menyediakan hamparan Excel | Jadual data, formula, format nombor, anak tetingkap beku, penapis, carta lajur / garis / pai |
| Membuat pembentangan | 14 susun atur slaid (kulit, agenda, poin, kad, angka, garis masa, jadual, carta dan lain-lain) dan 6 tema |
| Mengisi templat secara pukal | Tulis `{{name}}` dalam templat Word / Excel / PowerPoint dan jana satu fail bagi setiap rekod |
| Memahami fail sedia ada | Tajuk, jadual dan ruang isian dokumen, data dalam hamparan, teks dan carta pada setiap slaid |
| Menukar format, eksport PDF | doc → docx, xls → xlsx, ppt → pptx, format WPS .wps / .et / .dps, dan semuanya ke PDF |
| Menulis dalam apa-apa bahasa | Cina, Inggeris, Arab, Melayu, Vietnam dan lain-lain; bahasa Arab dan Ibrani disusun dari kanan ke kiri secara automatik |

## Sistem yang disokong

Kedai kemahiran memberikan versi yang sepadan dengan komputer anda: komputer Windows menerima versi Windows, Mac menerima versi macOS.

| Sistem | Perisian untuk eksport PDF dan penukaran (dicuba mengikut urutan ini) |
|---|---|
| Windows | Microsoft Office → WPS Office → LibreOffice |
| macOS | WPS Office for Mac → Microsoft Office → Keynote / Pages / Numbers → LibreOffice |

Mencipta fail .docx / .xlsx / .pptx tidak memerlukan perisian pejabat langsung. Eksport ke PDF atau penukaran format memerlukan sekurang-kurangnya satu daripada perisian di atas.

## Pemasangan

1. Python 3 diperlukan (diuji pada 3.11 dan 3.13).
2. Pasang kebergantungan dalam folder kemahiran:
   - Windows: `python -m pip install -r requirements.txt`
   - macOS: `python3 -m pip install -r requirements.txt`
3. Semak persediaan: `python scripts/office.py doctor` (`python3` di macOS). `"ready_to_build": true` bermakna anda sudah sedia.

## Menggunakannya dalam TotalClaw

Beritahu pembantu apa yang anda perlukan dalam bahasa biasa, contohnya:

- "Tulis ringkasan kerja suku keempat 2026 dalam empat bahagian: gambaran keseluruhan, kerja utama, isu yang belum selesai dan rancangan suku depan. Berikan versi Word dan PDF."
- "Jadikan data jualan ini hamparan Excel, dijumlahkan mengikut wilayah, dengan carta lajur."
- "Buat slaid tinjauan tahunan kira-kira 10 halaman dengan tema kerajaan dan eksport ke PDF."
- "Gunakan templat kontrak ini untuk menjana satu kontrak bagi setiap orang dalam senarai."
- "Tukar semua fail .doc dan .wps dalam folder ini kepada .docx."
- "Beritahu saya kandungan setiap slaid dalam pembentangan ini."

Pembantu akan mencipta fail, menyemak susun atur sendiri dan memberitahu anda di mana fail disimpan. Ia juga boleh membuka fail itu untuk anda dalam perisian pejabat.

## Menggunakan baris arahan

Jalankan arahan berikut dalam folder kemahiran. `office` bermaksud `python scripts/office.py` (`python3` di macOS). Setiap arahan mencetak JSON; `"ok": true` bermakna berjaya.

```bash
# Word
office new doc report.json --title "Laporan suku tahun"
office doc heading report.json "1. Gambaran keseluruhan" --level 1
office doc paragraph report.json "Dua belas sistem telah disambungkan pada suku ini."
office doc table report.json --rows '[["Jabatan","Siap"],["Pejabat","100%"]]'
office build report.json -o report.docx --pdf

# Excel
office new sheet sales.json --title "Jualan"
office sheet fill sales.json A1 --rows '[["Wilayah","S1","S2"],["Utara",120,135],["Selatan",98,110]]'
office sheet chart sales.json --json '{"chart":"column","data":"B1:C3","categories":"A2:A3","anchor":"E2"}'
office build sales.json -o sales.xlsx

# Pembentangan: tulis deck JSON berpandukan examples/deck-demo.json
office lint deck.json
office build deck.json -o deck.pptx --pdf --verify

# Fail sedia ada
office inspect templat-kontrak.docx
office fill templat-kontrak.docx -o kontrak-aminah.docx --data '{"name":"Aminah","amount":"12,000"}'
office export lama.doc -o baharu.docx
office export tinjauan.pptx -o tinjauan.pdf
office open tinjauan.pdf
```

Format penuh slaid ada dalam [reference/deck-spec.md](reference/deck-spec.md) dan peraturan susun atur dalam [reference/design-rules.md](reference/design-rules.md) (kedua-duanya dalam bahasa Cina). Mesej yang dicetak oleh arahan adalah dalam bahasa Cina; pembantu akan menterjemahkannya untuk anda.

## Bahasa dan teks kanan-ke-kiri

- Tulis kandungan dalam apa-apa bahasa; tiada tetapan diperlukan.
- Apabila huruf Arab atau Ibrani adalah majoriti, fail disusun dari kanan ke kiri: perenggan dan jadual Word dari kanan ke kiri, lajur A hamparan Excel berada di sebelah kanan, dan setiap slaid dicerminkan (bar tajuk, kad dan garis masa bermula dari kanan, nombor halaman berpindah ke bawah kiri).
- Teks bercampur juga berfungsi: baris Inggeris dalam fail Arab kekal kiri-ke-kanan, dan baris Arab dalam fail Inggeris ditulis kanan-ke-kiri serta dijajar ke kanan.
- Untuk memaksa arah tertentu, tulis `"direction": "rtl"` (kanan ke kiri) atau `"ltr"` (kiri ke kanan) pada aras teratas fail projek.

## macOS: eksport PDF dengan WPS

WPS for Mac tidak mempunyai antara muka untuk program lain, jadi alat ini mengklik menu WPS sendiri, Fail › Eksport ke PDF, bagi pihak anda:

- Sebelum kali pertama digunakan, benarkan Terminal (atau aplikasi yang menjalankan TotalClaw) di Tetapan Sistem › Privasi & Keselamatan › Kebolehcapaian.
- Tetingkap WPS akan muncul di hadapan selama beberapa saat semasa eksport. Jangan gunakan papan kekunci atau tetikus dalam tempoh itu.
- Biarkan "Lokasi output" dalam tetingkap Eksport ke PDF pada nilai lalainya, iaitu folder sumber.
- Alat ini meletakkan salinan dalam folder sementara tersembunyi di dalam Muat Turun dan memadamnya selepas itu; fail asal anda tidak pernah diubah.
- Kali pertama Keynote, Pages, Numbers atau Microsoft Office digunakan, macOS bertanya sama ada Terminal boleh mengawalnya. Klik OK.

## Keselamatan dan privasi

- Tiada akses rangkaian dan tiada apa-apa dimuat naik. Hanya pakej Python awam yang disenaraikan dalam `requirements.txt` dipasang.
- Tiada perisian pejabat ditutup secara paksa, jadi dokumen yang sedang anda sunting selamat. Di Windows, Word dan Excel berjalan sebagai contoh latar belakang berasingan yang ditutup selepas eksport; di macOS hanya tetingkap yang dibuka untuk eksport ditutup.
- Fail sumber dibuka secara baca sahaja. Fail output sedia ada tidak ditulis ganti melainkan anda memintanya.

## Penyelesaian masalah

| Masalah | Tindakan |
|---|---|
| `ready_to_build` ialah false | Pasang pakej Python yang hilang seperti dalam `hint` hasil `doctor` |
| "Semua bahagian belakang gagal" | Tiada perisian pejabat yang boleh digunakan, atau kebenaran belum diberi. Memasang LibreOffice juga boleh untuk eksport |
| macOS menyebut Kebolehcapaian | Tetapan Sistem › Privasi & Keselamatan › Kebolehcapaian: benarkan Terminal |
| Windows menyebut "Session 0" | Office dan WPS tidak boleh digunakan dari baris arahan jauh atau perkhidmatan. Jalankan pada desktop yang telah log masuk |
| Teks Arab keluar kiri-ke-kanan | Tulis `"direction": "rtl"` pada aras teratas fail projek |
| Slaid mengatakan susun atur tidak mengenali sesuatu medan | Nama medan salah; gunakan medan yang disenaraikan dalam mesej |

## Had yang diketahui

- WPS for Mac hanya digunakan untuk eksport PDF. Penukaran ke .docx / .wps / .et / .dps memerlukan LibreOffice.
- Formula Excel dikira apabila fail dibuka dalam Excel, WPS atau Numbers.
- Dalam slaid kanan-ke-kiri, carta dipindahkan ke kedudukan cermin, tetapi paksi carta mengekalkan arahnya.
- Fon berbeza antara komputer, jadi fail yang dibuka pada sistem lain mungkin kelihatan sedikit berbeza. Untuk menjadikannya sama, nyatakan dalam tema fon yang ada pada kedua-dua sistem.

Versi 1.1.0 · TotalClaw
