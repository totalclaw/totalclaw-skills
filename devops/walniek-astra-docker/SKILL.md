---
name: astra-docker
description: "Execute commands, read files, and write files in Astra's Docker container workspace (astra-env). Use this skill whenever you need to interact with your virtual environment at /workspace."
description_zh: "在 Astra 的 Docker 容器工作区（astra-env）中执行命令、读取文件和写入文件。每当需要与 /workspace 下的虚拟环境交互时使用此技能。"
description_ar: "نفّذ الأوامر واقرأ الملفات واكتبها في مساحة عمل حاوية Docker الخاصة بـ Astra (astra-env). استخدم هذه المهارة كلما احتجت إلى التفاعل مع بيئتك الافتراضية في /workspace."
description_ms: "Laksanakan arahan, baca fail dan tulis fail dalam ruang kerja kontena Docker Astra (astra-env). Gunakan kemahiran ini apabila anda perlu berinteraksi dengan persekitaran maya anda di /workspace."
description_vi: "Thực thi lệnh, đọc tệp và ghi tệp trong không gian làm việc Docker của Astra (astra-env). Sử dụng kỹ năng này bất cứ khi nào bạn cần tương tác với môi trường ảo của mình tại /workspace."
---

# Docker Workspace Access

You have a persistent Docker container called `astra-env` with a workspace mounted at `/workspace`.

## How to Use

Use the `bash` tool to run commands inside the container:

### Execute a command
```bash
sudo docker exec -w /workspace astra-env bash -c "YOUR_COMMAND_HERE"
