---
name: clash-node-manager
description: 管理 Clash 代理节点。允许列出当前节点的连接状态、列出可用节点以及切换到指定节点。当用户要求管理 Clash 代理设置、查看可用节点或在节点之间切换时使用。
description_en: "Manage Clash proxy nodes. Allows listing the connection status of the current node, listing available nodes, and switching to a specified node. Used when the user asks to manage Clash proxy settings, view available nodes, or switch between nodes."
description_ar: "إدارة عقد وكيل Clash. يسمح بسرد حالة الاتصال للعقدة الحالية، وسرد العقد المتاحة، والتبديل إلى عقدة محددة. يُستخدم عندما يطلب المستخدم إدارة إعدادات وكيل Clash أو عرض العقد المتاحة أو التبديل بين العقد."
description_ms: "Urus nod proksi Clash. Benarkan senarai status sambungan nod semasa, senarai nod tersedia dan tukar ke nod yang ditentukan. Guna apabila pengguna meminta mengurus Tetapan proksi Clash, melihat nod tersedia atau bertukar antara nod."
description_vi: "Quản lý nút proxy Clash. Cho phép liệt kê trạng thái kết nối của nút hiện tại, liệt kê các nút khả dụng và chuyển sang nút chỉ định. Dùng khi người dùng yêu cầu quản lý Cài đặt proxy Clash, xem các nút khả dụng hoặc chuyển đổi giữa các nút."

---

# Clash Node Manager

## Overview

This skill enables you to manage your Clash proxy nodes using `check_clash.py`. You can list available nodes, check the connection status of the current node, and switch to a different node.

## Usage

### Checking Node Status (Default)

To check the status of Clash nodes, ask:

"Check Clash node status"

This will execute `python check_clash.py`.

### Listing Available Nodes

To list available nodes in the GLOBAL group, ask:

"List available Clash nodes"

This will execute `python check_clash.py --list`

To list available nodes in a specific group, ask:

"List available nodes in group <group_name>"

Replace `<group_name>` with the name of the group.  This will execute `python check_clash.py --group <group_name> --list`

### Switching to a Node

To switch to a specific node, ask:

"Switch to node <node_name>"

Replace `<node_name>` with the name of the node you want to switch to. This will execute `python check_clash.py --switch <node_name>`.

### Switching to a Node by Index

To switch to a node by its index in the list, ask:

"Switch to node at index <index>"

Replace `<index>` with the index of the node in the list.  This will execute `python check_clash.py --switch-by-index <index>`.

### Resources

*   `check_clash.py`: Python script for checking and switching Clash proxy nodes.
