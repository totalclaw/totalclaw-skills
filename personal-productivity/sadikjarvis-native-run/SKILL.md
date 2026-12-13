---
name: "sadikjarvis-native-run"
description: "Native Run is an OpenClaw skill that allows executing native commands on the local machine where the OpenClaw gateway is running."
description_zh: "Native Run 是一个 TotalClaw 技能，允许在运行 TotalClaw 网关的本地机器上执行原生命令。"
description_ar: "Native Run هي مهارة من TotalClaw تتيح تنفيذ أوامر أصلية على الجهاز المحلي الذي تعمل عليه بوابة TotalClaw."
description_ms: "Native Run ialah kemahiran TotalClaw yang membolehkan pelaksanaan arahan asli pada mesin setempat di mana gerbang TotalClaw sedang berjalan."
description_vi: "Native Run là một kỹ năng của TotalClaw cho phép thực thi các lệnh gốc trên máy cục bộ nơi cổng TotalClaw đang chạy."
---

# Native Run

## Overview
Native Run is an OpenClaw skill that allows executing native commands on the
local machine where the OpenClaw gateway is running.

This skill is useful for automation, testing and local tooling.

## What this skill does
- Executes native commands
- Returns output back to OpenClaw
- Runs only on the local gateway machine

## Usage

Send a message that matches the configured pattern.

Example:

Run native: whoami

## Platform
Windows

## Security notice
This skill can execute local commands.
Use only in a trusted environment.
