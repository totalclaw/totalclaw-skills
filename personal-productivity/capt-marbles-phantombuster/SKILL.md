---
name: phantombuster
description: |
  通过 API 控制 PhantomBuster 自动化代理。列出代理、启动自动化、获取输出/结果、检查状态以及中止正在运行的代理。当用户需要运行 LinkedIn 抓取、Twitter 自动化、潜在客户生成幻象或任何 PhantomBuster 工作流程时使用。
description_en: "Control PhantomBuster automation agents via API. List agents, launch automations, get output/results, check status and abort running agents. Use when users need to run LinkedIn scraping, Twitter automation, lead generation phantoms or any PhantomBuster workflow."
description_ar: "التحكم في وكلاء أتمتة PhantomBuster عبر API. عرض الوكلاء، بدء الأتمتة، الحصول على المخرجات/النتائج، فحص الحالة، وإيقاف الوكلاء قيد التشغيل. استخدمها عندما يحتاج المستخدم إلى تشغيل كشط LinkedIn، أو أتمتة Twitter، أو إنشاء عملاء محتملين، أو أي سير عمل PhantomBuster."
description_ms: "Kawal agen automasi PhantomBuster melalui API. Senaraikan agen, mulakan automasi, dapatkan output/keputusan, semak status dan hentikan agen yang sedang berjalan. Gunakan apabila pengguna perlu menjalankan pengikisan LinkedIn, automasi Twitter, phantom penjanaan prospek atau mana-mana Aliran Kerja PhantomBuster."
description_vi: "Điều khiển agent tự động hóa PhantomBuster qua API. Liệt kê agent, khởi chạy tự động hóa, lấy đầu ra/kết quả, kiểm tra trạng thái và hủy agent đang chạy. Dùng khi người dùng cần chạy thu thập dữ liệu LinkedIn, tự động hóa Twitter, phantom tạo khách hàng tiềm năng hoặc bất kỳ quy trình PhantomBuster Quy trình nào."
version: 1.0.0
author: captmarbles
---

# PhantomBuster Skill

Control your [PhantomBuster](https://phantombuster.com) automation agents from the command line.

## Setup

1. Get your API key from [Workspace Settings](https://phantombuster.com/workspace-settings)
2. Set the environment variable:
   ```bash
   export PHANTOMBUSTER_API_KEY=your-api-key-here
   ```

## Usage

All commands use the bundled `pb.py` script in this skill's directory.

### List Agents

See all your configured PhantomBuster agents.

```bash
python3 pb.py list
python3 pb.py list --json  # JSON output
```

### Launch an Agent

Start a phantom by ID or name.

```bash
python3 pb.py launch <agent-id>
python3 pb.py launch <agent-id> --argument '{"search": "CEO fintech"}'
```

### Get Agent Output

Fetch the results/output from the most recent run.

```bash
python3 pb.py output <agent-id>
python3 pb.py output <agent-id> --json  # Raw JSON
```

### Check Agent Status

See if an agent is running, finished, or errored.

```bash
python3 pb.py status <agent-id>
```

### Abort Running Agent

Stop an agent that's currently running.

```bash
python3 pb.py abort <agent-id>
```

### Get Agent Details

Full details about a specific agent.

```bash
python3 pb.py get <agent-id>
```

### Fetch Result Data

Download the actual result data (CSV) from an agent's latest run.

```bash
python3 pb.py fetch-result <agent-id>
python3 pb.py fetch-result <agent-id> > output.csv
```

This downloads the `result.csv` file from the agent's S3 storage, perfect for integrating PhantomBuster data into your workflows.

## Example Prompts

- *"List my PhantomBuster agents"*
- *"Launch my LinkedIn Sales Navigator scraper"*
- *"Get the output from agent 12345"*
- *"Check if my Twitter follower phantom is still running"*
- *"Abort the currently running agent"*

## Common Phantoms

PhantomBuster offers many pre-built automations:
- **LinkedIn Sales Navigator Search** — Extract leads from searches
- **LinkedIn Profile Scraper** — Get profile data
- **Twitter Follower Collector** — Scrape followers
- **Instagram Profile Scraper** — Get IG profile data
- **Google Maps Search Export** — Extract business listings

## Rate Limits

PhantomBuster has execution time limits based on your plan. The API itself is not heavily rate-limited, but agent execution consumes your plan's minutes.
