# Scrapling Examples

These examples scrape [quotes.toscrape.com](https://quotes.toscrape.com) — a safe, purpose-built scraping sandbox — and demonstrate every tool available in Scrapling, from plain HTTP to full browser automation and spiders.

All examples collect **all 100 quotes across 10 pages**.

## Quick Start

Make sure Scrapling is installed:

```bash
pip install "scrapling[all]>=0.4.2"
scrapling install --force
```

## Examples

| File                     | Tool              | Type                        | Best For                              |
|--------------------------|-------------------|-----------------------------|---------------------------------------|
| `01_fetcher_session.py`  | `FetcherSession`  | Python — persistent HTTP    | APIs, fast multi-page scraping        |
| `02_dynamic_session.py`  | `DynamicSession`  | Python — browser automation | Dynamic/SPA pages                     |
| `03_stealthy_session.py` | `StealthySession` | Python — stealth browser    | Cloudflare, fingerprint bypass        |
| `04_spider.py`           | `Spider`          | Python — auto-crawling      | Multi-page crawls, full-site scraping |

## Running

**Python scripts:**

```bash
python examples/01_fetcher_session.py
python examples/02_dynamic_session.py  # Opens a visible browser
python examples/03_stealthy_session.py # Opens a visible stealth browser
python examples/04_spider.py           # Auto-crawls all pages, exports quotes.json
```

## Escalation Guide

Start with the fastest, lightest option and escalate only if needed:

```
get / FetcherSession
  └─ If JS required → fetch / DynamicSession
       └─ If blocked → stealthy-fetch / StealthySession
            └─ If multi-page → Spider
```

---

## 中文说明

# Scrapling 示例

这些示例抓取 [quotes.toscrape.com](https://quotes.toscrape.com) —— 一个安全的、专门用于抓取的沙盒 —— 并演示 Scrapling 中可用的每一种工具，从纯 HTTP 到完整的浏览器自动化和蜘蛛（spider）。

所有示例都会采集**跨 10 个页面的全部 100 条引言**。

## 快速开始

确保已安装 Scrapling：

```bash
pip install "scrapling[all]>=0.4.2"
scrapling install --force
```

## 示例

| 文件                     | 工具              | 类型                        | 最适用于                              |
|--------------------------|-------------------|-----------------------------|---------------------------------------|
| `01_fetcher_session.py`  | `FetcherSession`  | Python —— 持久化 HTTP    | API、快速多页抓取        |
| `02_dynamic_session.py`  | `DynamicSession`  | Python —— 浏览器自动化 | 动态/SPA 页面                     |
| `03_stealthy_session.py` | `StealthySession` | Python —— 隐形浏览器    | Cloudflare、指纹绕过        |
| `04_spider.py`           | `Spider`          | Python —— 自动爬取      | 多页爬取、全站抓取 |

## 运行

**Python 脚本：**

```bash
python examples/01_fetcher_session.py
python examples/02_dynamic_session.py  # Opens a visible browser
python examples/03_stealthy_session.py # Opens a visible stealth browser
python examples/04_spider.py           # Auto-crawls all pages, exports quotes.json
```

## 升级指南

从最快、最轻量的选项开始，仅在需要时升级：

```
get / FetcherSession
  └─ If JS required → fetch / DynamicSession
       └─ If blocked → stealthy-fetch / StealthySession
            └─ If multi-page → Spider
```
