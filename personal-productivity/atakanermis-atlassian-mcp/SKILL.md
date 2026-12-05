---
name: mcp-atlassian
description: |
  在 Docker 中运行模型上下文协议 (MCP) Atlassian 服务器，从而实现与 Jira、Confluence 和其他 Atlassian 产品的集成。当您需要查询 Jira 问题、搜索 Confluence 或以编程方式与 Atlassian 服务交互时使用。需要 Docker 和有效的 Jira API 凭据。
description_en: "Run the Model Context Protocol (MCP) Atlassian server in Docker, enabling integration with Jira, Confluence, and other Atlassian products. Use when you need to query Jira issues, search Confluence, or interact with Atlassian services programmatically. Requires Docker and valid Jira API credentials."
description_ar: "شغّل خادم Atlassian لبروتوكول سياق النموذج (MCP) في Docker، مما يتيح التكامل مع Jira وConfluence ومنتجات Atlassian الأخرى. استخدمه عندما تحتاج للاستعلام عن مشكلات Jira، أو البحث في Confluence، أو التفاعل برمجيًا مع خدمات Atlassian. يتطلب Docker وبيانات اعتماد Jira API صالحة."
description_ms: "Jalankan pelayan Model Context Protocol (MCP) Atlassian dalam Docker, membolehkan integrasi dengan Jira, Confluence dan produk Atlassian lain. Gunakan apabila anda perlu membuat pertanyaan isu Jira, mencari Confluence atau berinteraksi dengan perkhidmatan Atlassian secara pengaturcaraan. Memerlukan Docker dan kelayakan Jira API yang sah."
description_vi: "Chạy máy chủ Atlassian Model Context Protocol (MCP) trong Docker, cho phép tích hợp với Jira, Confluence và các sản phẩm Atlassian khác. Dùng khi bạn cần truy vấn vấn đề Jira, tìm kiếm Confluence hoặc tương tác với dịch vụ Atlassian theo lập trình. Cần Docker và thông tin đăng nhập Jira API hợp lệ."

---

# MCP Atlassian

## Overview

The MCP Atlassian server provides programmatic access to Jira and other Atlassian services through the Model Context Protocol. Run it in Docker with your Jira credentials to query issues, manage projects, and interact with Atlassian tools.

## Quick Start

Pull and run the container with your Jira credentials:

```bash
docker pull ghcr.io/sooperset/mcp-atlassian:latest

docker run --rm -i \
  -e JIRA_URL=https://your-company.atlassian.net \
  -e JIRA_USERNAME=your.email@company.com \
  -e JIRA_API_TOKEN=your_api_token \
  ghcr.io/sooperset/mcp-atlassian:latest
```

**With script (faster):**

Run the bundled script with your API token:

```bash
JIRA_API_TOKEN=your_token bash scripts/run_mcp_atlassian.sh
```

## Environment Variables

- **JIRA_URL**: Your Atlassian instance URL (e.g., `https://company.atlassian.net`)
- **JIRA_USERNAME**: Your Jira email address
- **JIRA_API_TOKEN**: Your Jira API token (create in [Account Settings → Security](https://id.atlassian.com/manage-profile/security/api-tokens))

## Using MCP Atlassian with Clawdbot

Once running, the MCP server exposes Jira tools for use. Reference the container as an MCP source in your Clawdbot config to query issues, create tasks, or manage Jira directly from your agent.

## Resources

### scripts/
- **run_mcp_atlassian.sh** - Simplified runner script with credential handling
