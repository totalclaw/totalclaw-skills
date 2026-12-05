---
name: chrome-devtools
description: 通过 MCP 使用 Chrome DevTools 进行高效调试、故障排除和浏览器自动化。在调试网页、自动化浏览器交互、分析性能或检查网络请求时使用。
description_en: "Use Chrome DevTools for efficient debugging, troubleshooting, and browser automation with MCP. Use when debugging web pages, automating browser interactions, analyzing performance, or inspecting network requests."
description_ar: "استخدم Chrome DevTools لتصحيح الأخطاء واستكشاف الأخطاء وإصلاحها وأتمتة المتصفح بكفاءة باستخدام MCP. يُستخدم عند تصحيح أخطاء صفحات الويب، أو أتمتة تفاعلات المتصفح، أو تحليل الأداء، أو فحص طلبات الشبكة."
description_ms: "Gunakan Chrome DevTools melalui MCP untuk nyahpepijat, penyelesaian masalah dan automasi pelayar yang cekap. Gunakan semasa menyahpepijat halaman web, mengautomasikan interaksi pelayar, menganalisis prestasi atau memeriksa permintaan rangkaian."
description_vi: "Sử dụng Chrome DevTools thông qua MCP để gỡ lỗi, khắc phục sự cố và tự động hóa trình duyệt hiệu quả. Sử dụng khi gỡ lỗi trang web, tự động hóa tương tác trình duyệt, phân tích hiệu suất hoặc kiểm tra yêu cầu mạng."

---

## Core Concepts

**Browser lifecycle**: Browser starts automatically on first tool call using a persistent Chrome profile. Configure via CLI args in the MCP server configuration: `npx chrome-devtools-mcp@latest --help`.

**Page selection**: Tools operate on the currently selected page. Use `list_pages` to see available pages, then `select_page` to switch context.

**Element interaction**: Use `take_snapshot` to get page structure with element `uid`s. Each element has a unique `uid` for interaction. If an element isn't found, take a fresh snapshot - the element may have been removed or the page changed.

## Workflow Patterns

### Before interacting with a page

1. Navigate: `navigate_page` or `new_page`
2. Wait: `wait_for` to ensure content is loaded if you know what you look for.
3. Snapshot: `take_snapshot` to understand page structure
4. Interact: Use element `uid`s from snapshot for `click`, `fill`, etc.

### Efficient data retrieval

- Use `filePath` parameter for large outputs (screenshots, snapshots, traces)
- Use pagination (`pageIdx`, `pageSize`) and filtering (`types`) to minimize data
- Set `includeSnapshot: false` on input actions unless you need updated page state

### Tool selection

- **Automation/interaction**: `take_snapshot` (text-based, faster, better for automation)
- **Visual inspection**: `take_screenshot` (when user needs to see visual state)
- **Additional details**: `evaluate_script` for data not in accessibility tree

### Parallel execution

You can send multiple tool calls in parallel, but maintain correct order: navigate → wait → snapshot → interact.

## Troubleshooting

If `chrome-devtools-mcp` is insufficient, guide users to use Chrome DevTools UI:

- https://developer.chrome.com/docs/devtools
- https://developer.chrome.com/docs/devtools/ai-assistance

If there are errors launching `chrome-devtools-mcp` or Chrome, refer to https://github.com/ChromeDevTools/chrome-devtools-mcp/blob/main/docs/troubleshooting.md.
