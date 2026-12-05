---
name: moodle-ws
description: |
  使用 REST Web 服务与 Moodle 4.x 集成。当用户要求创建课程时使用此技能，
  注册或取消订阅用户、创建或更新活动（测验、作业、论坛）、
  在启用了 Web 服务的 Moodle 校园中提交成绩或列出课程/学生。
description_en: "Integrate with Moodle 4.x using REST web services. Use this skill when the user asks to create courses, enroll or unenroll users, create or update activities (quizzes, assignments, forums), submit grades, or list courses/students in a Moodle campus with web services enabled."
description_ar: "استخدم خدمة REST Web للتكامل مع Moodle 4.x. استخدم هذه المهارة عندما يطلب المستخدم إنشاء دورة، أو تسجيل مستخدمين أو إلغاء تسجيلهم، أو إنشاء أنشطة أو تحديثها (اختبارات، واجبات، منتديات)، أو إرسال درجات أو سرد الدورات/الطلاب في حرم Moodle المفعّل فيه Web services."
description_ms: "Integrasi dengan Moodle 4.x menggunakan perkhidmatan web REST. Gunakan Kemahiran ini apabila pengguna meminta untuk mencipta kursus, mendaftar atau menyahdaftar pengguna, mencipta atau mengemas kini aktiviti (kuiz, tugasan, forum), menyerahkan gred atau menyenaraikan kursus/pelajar dalam kampus Moodle yang mengaktifkan perkhidmatan web."
description_vi: "Tích hợp với Moodle 4.x bằng dịch vụ web REST. Dùng Kỹ năng này khi người dùng yêu cầu tạo khóa học, ghi danh hoặc hủy ghi danh người dùng, tạo hoặc cập nhật hoạt động (bài kiểm tra, bài tập, diễn đàn), gửi điểm hoặc liệt kê khóa học/sinh viên trong khuôn viên Moodle đã bật dịch vụ web."

---

# Moodle Web Services (REST) – Skill

## 1. Contexto y requisitos

Esta skill sirve para trabajar con **Moodle 4.x** mediante **Web Services (REST)**.

Funcionalidades principales:

- Crear curso
- Inscribir / desinscribir usuarios
- Crear / actualizar actividades:
  - Quiz (cuestionarios)
  - Assignment (tareas / entregas)
  - Forum (foros)
- Enviar calificaciones
- Obtener listas de cursos y estudiantes

Requisitos:

- URL base de Moodle (por ejemplo: `https://moodle.ejemplo.com`)
- Token de Web Service con los permisos adecuados (role con capabilities para:
  - crear cursos,
  - gestionar matriculaciones,
  - gestionar actividades,
  - gestionar notas).

**Importante:** nunca guardar el token en el chat. Pedirle al usuario que lo configure en un archivo local o variable de entorno.

Sugerencia: guardar en un archivo de config no versionado, por ejemplo:

```bash
~/.openclaw/workspace/secrets/moodle-ws.json

## 7. Autoría y uso

Skill **moodle-ws** diseñada por **Exe Andino**.

Pensada para:
- integrar Moodle 4.x con asistentes OpenClaw,
- automatizar tareas docentes y administrativas (creación de cursos, matriculaciones, actividades, notas),
- siempre usando tokens de Web Services con permisos limitados y entornos controlados.

Se recomienda:
- usar tokens específicos para este tipo de integración,
- no versionar ni exponer la configuración de URL + token,
- probar primero en entornos de prueba antes de producción.
