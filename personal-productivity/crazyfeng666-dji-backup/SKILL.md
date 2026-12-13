---
name: "crazyfeng666-dji-backup"
description: "This skill automates backing up DJI camera footage from an SD card (or USB share) to a NAS archive folder."
description_zh: "此技能可自动将 DJI 相机素材从 SD 卡（或 USB 共享）备份到 NAS 归档文件夹。"
description_ar: "تؤتمت هذه المهارة نسخ لقطات كاميرا DJI احتياطيًا من بطاقة SD (أو مشاركة USB) إلى مجلد أرشيف على NAS."
description_ms: "Kemahiran ini mengautomasikan sandaran rakaman kamera DJI daripada kad SD (atau perkongsian USB) ke folder arkib NAS."
description_vi: "Kỹ năng này tự động sao lưu cảnh quay từ camera DJI từ thẻ SD (hoặc chia sẻ USB) vào thư mục lưu trữ trên NAS."
---

# SKILL: DJI Video Backup

This skill automates backing up DJI camera footage from an SD card (or USB share) to a NAS archive folder.

## Description
Use when the user asks to "copy DJI videos", "backup camera", or similar requests involving DJI footage and the NAS. It detects the source SD card, finds the next available destination folder (incrementing from DJI_001, DJI_002...), and copies the files.

## Usage
1.  **Check Source**: Verify `/Volumes/SD_Card/DCIM` (or similar) exists.
2.  **Check Destination**: Look at `/Volumes/File/DJI_Video/` to find the highest numbered folder (e.g., `DJI_005`).
3.  **Create New Folder**: Create the next number (e.g., `DJI_006`).
4.  **Copy**: Copy the contents of the source `DCIM` subfolder (e.g., `100MEDIA` or `DJI_001`) into the new destination folder.
5.  **Notify**: Tell the user when started and when finished.

## Paths
- **Source**: `/Volumes/SD_Card/DCIM` (Look for subfolders like `DJI_xxx` or `100MEDIA`)
- **Destination**: `/Volumes/File/DJI_Video`

## Example Logic
```bash
# Find next folder index
last_dir=$(ls -d /Volumes/File/DJI_Video/DJI_* | sort | tail -1)
# extract number, add 1, mkdir new_dir
# cp -R /source/* /new_dir/
```

---

## 中文说明

# SKILL: DJI 视频备份

本技能可自动将 DJI 相机的录像从 SD 卡（或 USB 共享）备份到 NAS 归档文件夹。

## 描述
当用户要求“拷贝 DJI 视频”“备份相机”或涉及 DJI 录像与 NAS 的类似请求时使用。它会检测源 SD 卡，找到下一个可用的目标文件夹（从 DJI_001、DJI_002…… 递增），并拷贝文件。

## 用法
1.  **检查源**：确认 `/Volumes/SD_Card/DCIM`（或类似路径）存在。
2.  **检查目标**：查看 `/Volumes/File/DJI_Video/` 以找到编号最大的文件夹（例如 `DJI_005`）。
3.  **创建新文件夹**：创建下一个编号（例如 `DJI_006`）。
4.  **拷贝**：将源 `DCIM` 子文件夹（例如 `100MEDIA` 或 `DJI_001`）的内容拷贝到新的目标文件夹中。
5.  **通知**：在开始和完成时告知用户。

## 路径
- **源**：`/Volumes/SD_Card/DCIM`（查找诸如 `DJI_xxx` 或 `100MEDIA` 的子文件夹）
- **目标**：`/Volumes/File/DJI_Video`

## 示例逻辑
```bash
# Find next folder index
last_dir=$(ls -d /Volumes/File/DJI_Video/DJI_* | sort | tail -1)
# extract number, add 1, mkdir new_dir
# cp -R /source/* /new_dir/
```
