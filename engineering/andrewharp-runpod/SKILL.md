---
name: runpod
description: |
  管理 RunPod GPU 云实例 - 通过 SSH 和 API 创建、启动、停止、连接到 Pod。在使用 RunPod 基础设施、GPU 实例或需要 SSH 访问远程 GPU 计算机时使用。处理 Pod 生命周期、SSH 代理连接、文件系统安装和 API 查询。需要 runpodctl（brew install runpod/runpodctl/runpodctl）。
description_en: "Manage RunPod GPU cloud instances — create, start, stop and connect to Pods via SSH and API. Use when working with RunPod infrastructure, GPU instances, or when SSH access to a remote GPU machine is needed. Handles Pod lifecycle, SSH proxy connections, filesystem mounts and API queries. Requires runpodctl (brew install runpod/runpodctl/runpodctl)."
description_ar: "إدارة مثيلات GPU السحابية على RunPod - إنشاء Pods وتشغيلها وإيقافها والاتصال بها عبر SSH و API. يُستخدم عند العمل مع بنية RunPod التحتية أو مثيلات GPU أو عند الحاجة إلى وصول SSH إلى حاسوب GPU بعيد. يتعامل مع دورة حياة Pod واتصالات وكيل SSH وتركيب أنظمة الملفات واستعلامات API. يتطلب runpodctl (brew install runpod/runpodctl/runpodctl)."
description_ms: "Urus instans awan GPU RunPod - cipta, mula, henti, sambung ke Pod melalui SSH dan API. Gunakan semasa menggunakan infrastruktur RunPod, instans GPU atau memerlukan akses SSH ke komputer GPU jauh. Kendalikan kitaran hayat Pod, sambungan proksi SSH, pemasangan sistem fail dan pertanyaan API. Memerlukan runpodctl (brew install runpod/runpodctl/runpodctl)."
description_vi: "Quản lý phiên bản GPU đám mây RunPod - tạo, khởi động, dừng, kết nối tới Pod qua SSH và API. Sử dụng khi làm việc với hạ tầng RunPod, phiên bản GPU hoặc cần truy cập SSH tới máy GPU từ xa. Xử lý vòng đời Pod, kết nối proxy SSH, gắn hệ thống tệp và truy vấn API. Yêu cầu runpodctl (brew install runpod/runpodctl/runpodctl)."

---

# RunPod Skill

Manage RunPod GPU cloud instances, SSH connections, and filesystem access.

## Prerequisites

```bash
brew install runpod/runpodctl/runpodctl
runpodctl config --apiKey "your-api-key"
```

**SSH Key:** runpodctl manages SSH keys in `~/.runpod/ssh/`:

```bash
runpodctl ssh add-key
```

View and manage keys at: https://console.runpod.io/user/settings

**Mount script configuration:**
The mount script checks `~/.ssh/runpod_key` first, then falls back to runpodctl's default key. Override with:
```bash
export RUNPOD_SSH_KEY="$HOME/.runpod/ssh/RunPod-Key"
```

Host keys are stored separately in `~/.runpod/ssh/known_hosts` (isolated from your main SSH config). Uses `StrictHostKeyChecking=accept-new` to verify hosts on reconnect while allowing new RunPod instances.

## Quick Reference

```bash
runpodctl get pod                    # List pods
runpodctl get pod <id>               # Get pod details
runpodctl start pod <id>             # Start pod
runpodctl stop pod <id>              # Stop pod
runpodctl ssh connect <id>           # Get SSH command
runpodctl send <file>                # Send file to pod
runpodctl receive <code>             # Receive file from pod
```

## Common Operations

### Create Pod

```bash
# Without volume
runpodctl create pod --name "my-pod" --gpuType "NVIDIA GeForce RTX 4090" --imageName "runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404"

# With volume (100GB at /workspace)
runpodctl create pod --name "my-pod" --gpuType "NVIDIA GeForce RTX 4090" --imageName "runpod/pytorch:1.0.2-cu1281-torch280-ubuntu2404" --volumeSize 100 --volumePath "/workspace"
```

**Important:** When using a volume (`--volumeSize`), always specify `--volumePath` too. Without it:
```
error creating container: ... invalid mount config for type "volume": field Target must not be empty
```

### SSH to Pod

```bash
# Get SSH command
runpodctl ssh connect <pod_id>

# Connect directly (copy command from above)
ssh -p <port> root@<ip> -i ~/.ssh/runpod_key
```

### Mount Pod Filesystem (SSHFS)

```bash
./scripts/mount_pod.sh <pod_id> [base_dir]
```

Mounts pod to `~/pods/<pod_id>` by default.

**Access files:**
```bash
ls ~/pods/<pod_id>/
cat ~/pods/<pod_id>/workspace/my-project/train.py
```

**Unmount:**
```bash
fusermount -u ~/pods/<pod_id>
```

## Helper Script

| Script | Purpose |
|--------|---------|
| `mount_pod.sh` | Mount pod filesystem via SSHFS (no runpodctl equivalent) |

## Web Service Access

Proxy URLs:
```
https://<pod_id>-<port>.proxy.runpod.net
```

Common ports:
- **8188**: ComfyUI
- **7860**: Gradio
- **8888**: Jupyter
- **8080**: Dev tools
