---
name: wol-sleep-pc
description: 为特定 PC 发送 LAN 唤醒（魔术数据包）和 LAN 睡眠（反转 MAC）数据包。当用户要求唤醒、检查或让本地 LAN 上的 PC 进入睡眠状态时使用。默认值归零；通过命令行标志或配置文件配置目标 IP、MAC 和反向 MAC。
description_en: "Sends LAN wake (magic packet) and LAN sleep (reverse MAC) packets for a specific PC. Used when the user requests to wake, check, or put the PC on local LAN to sleep. Default is zero; destination IP, MAC, and reverse MAC are configured via command line flags or configuration files."
description_ar: "يرسل LAN حزم التنبيه (الحزمة السحرية) و LAN حزم السكون (MAC العكسي) لجهاز كمبيوتر معين. يُستخدم عندما يطلب المستخدم تنبيه الكمبيوتر أو فحصه أو وضعه على LAN المحلي لينام. الافتراضي هو صفر؛ يتم تكوين عنوان IP الوجهة، وMAC، وMAC العكسي عبر علامات سطر الأوامر أو ملفات التكوين."
description_ms: "Hantar paket bangun (magic packet) LAN dan paket tidur (MAC terbalik) LAN ke PC tertentu. Gunakan apabila pengguna meminta untuk membangunkan, menyemak atau menidurkan PC pada LAN setempat. Nilai lalai sifar; konfigurasikan IP sasaran, MAC dan MAC terbalik melalui bendera baris arahan atau fail konfigurasi."
description_vi: "Gửi gói đánh thức LAN (magic packet) và gói ngủ LAN (đảo ngược MAC) đến PC cụ thể. Dùng khi người dùng yêu cầu đánh thức, kiểm tra hoặc đưa PC trên LAN cục bộ vào trạng thái ngủ. Giá trị mặc định là 0; cấu hình IP đích, MAC và MAC đảo ngược qua cờ dòng lệnh hoặc tệp cấu hình."

---

# wol-sleep-pc

This skill provides two small, well-tested scripts to send Wake-on-LAN (WOL) and Sleep-on-LAN (SOL) magic packets to a target machine on the same LAN. The skill is intentionally configurable and does not ship with any real MAC/IP defaults — defaults are zeroed and must be provided via CLI flags or a local config file.

Files provided:
- scripts/send_wol.py — Send a standard WOL magic packet.
- scripts/send_sleep.py — Send a SOL (inverted-MAC) magic packet.
- README.md — Usage examples and install notes.
- .gitignore — Ensures local config is not committed.

Quick usage
- From the repository root:
  python3 scripts/send_wol.py --mac 24:4B:FE:CA:90:99 --broadcast 192.168.1.255

- Send SOL (inverted MAC):
  python3 scripts/send_sleep.py --mac 99:90:CA:FE:4B:24 --broadcast 192.168.1.255

Config file (recommended)
- Path: ~/.config/wol-sleep-pc/config.json
- Example content:
  {
    "mac": "24:4B:FE:CA:90:99",
    "sleep_mac": "99:90:CA:FE:4B:24",
    "broadcast": "192.168.1.255",
    "port": 9
  }
- Behavior: scripts load values from this file if present; any CLI flags override the config file values.
- The repository .gitignore ignores config files so secrets remain local.

Agent usage patterns
- "wake PC" — run send_wol.py with configured values.
- "sleep PC" — run send_sleep.py with configured inverted MAC.
- "send WOL now" / "send SOL now" — immediate send.

Design notes and safety
- Scripts require Python 3 and permission to send UDP broadcast packets from the runtime host.
- The skill assumes L2 connectivity to the target LAN; if running from a different network segment, configure the correct broadcast address or run the script from a host on the same LAN.
- Defaults are intentionally zeroed to avoid leaking sensitive addresses when the skill is published.

Publishing guidance
- The repo is safe to publish to ClawHub as-is because it contains no real MAC/IP values and ignores local config.
- Add a LICENSE if you want to publish under a specific license.

When to trigger this skill
- Trigger when the user explicitly requests waking or sleeping a machine on their LAN, or asks to save or update local WOL/SOL config. The scripts are small and deterministic; prefer executing the scripts rather than re-generating the packet code each time.
