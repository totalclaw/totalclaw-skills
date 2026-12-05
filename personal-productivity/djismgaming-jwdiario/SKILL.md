---
name: jwdiario
description: 从耶和华见证人官方网站《守望台书店》的西班牙语版中搜索并获取每日文本 (wol.jw.org/es/)。使用 web_fetch 访问内容并提取当天的文本。当从 JW 来源请求每日 JW 文本或每日圣经内容时使用。
description_en: "Search and get daily texts from the Spanish version of The Watchtower Bookstore, the official website of Jehovah’s Witnesses (wol.jw.org/es/). Use web_fetch to access content and extract the current day's text. Used when requesting daily JW text or daily Bible content from a JW source."
description_ar: "ابحث واحصل على نصوص يومية من النسخة الاسبانية من مكتبة برج المراقبة، الموقع الرسمي لشهود يهوه (wol.jw.org/es/). استخدم web_fetch للوصول إلى المحتوى واستخراج نص اليوم الحالي. يُستخدم عند طلب نص JW يوميًا أو محتوى الكتاب المقدس اليومي من مصدر JW."
description_ms: "Cari dan dapatkan teks harian daripada laman rasmi Saksi-Saksi Yehuwa 'Watchtower Online Library' versi Sepanyol (wol.jw.org/es/). Gunakan web_fetch untuk mengakses kandungan dan mengekstrak teks hari itu. Gunakan apabila diminta teks JW harian atau kandungan Bible harian daripada sumber JW."
description_vi: "Tìm kiếm và lấy văn bản hằng ngày từ phiên bản tiếng Tây Ban Nha của «Thư viện Tháp Canh» trên trang web chính thức của Nhân Chứng Giê-hô-va (wol.jw.org/es/). Dùng web_fetch để truy cập nội dung và trích xuất văn bản của ngày. Dùng khi được yêu cầu văn bản JW hằng ngày hoặc nội dung Kinh Thánh hằng ngày từ nguồn JW."

---

# Habilidad JWDiario

Esta habilidad permite obtener el texto diario de la página oficial de los Testigos de Jehová en español ([wol.jw.org/es/](https://wol.jw.org/es/wol/h/r4/lp-s)).

## Funcionalidad principal

La habilidad realiza lo siguiente:
1. Accede a la página de la Biblioteca en Línea de los Testigos de Jehová
2. Extrae el texto diario correspondiente a la fecha actual
3. Presenta el texto con contexto bíblico y explicación pertinente

## Uso típico

Cuando se solicita:
- "Texto diario de JW"
- "Texto de hoy de JW"
- "Buscar texto del día en JW"
- "Mostrar lectura diaria de JW"

## Flujo de trabajo

1. Usa `web_fetch` para acceder a https://wol.jw.org/es/wol/h/r4/lp-s/AÑO/MES/DIA (por ejemplo: https://wol.jw.org/es/wol/h/r4/lp-s/2026/2/8 para el 8 de febrero de 2026)
2. Extrae el contenido del día actual
3. Incluye el encabezado del día con la cita bíblica correspondiente y la explicación sin cambiar su texto de ninguna forma.
4. Incluye el enlace `https://wol.jw.org/es/` al final del mensaje

## Nota importante

- **Siempre usar la versión en español** de la página (wol.jw.org/es/).
- **No traducir el texto**. El contenido debe extraerse directamente de la fuente en español, tal como aparece en la página oficial.

## Ejemplo de uso

```
Usuario: "Texto diario de JW por favor"
Habilidad: Obtiene el texto del día desde `https://wol.jw.org/es/wol/h/r4/lp-s` y lo presenta con el versículo bíblico y explicación correspondiente. No cambia el texto original. Añade el enlace al final.
```

## Recursos necesarios

- `web_fetch` para acceder al sitio web
- Capacidad de procesamiento de texto para formatear correctamente la salida