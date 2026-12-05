---
name: axe-accessibility
description: |
  使用 axe MCP 服务器进行可访问性测试和修复。在创建或修改 UI 代码（HTML、JSX、TSX、Vue、Svelte、CSS）时使用，以确保可访问性合规性。触发涉及网页、组件、表单、导航、模式、表格、图像或任何面向用户的标记的任务。当明确要求检查可访问性或运行斧头扫描时也可使用。
description_en: "Use the axe MCP server for accessibility testing and remediation. Use when creating or modifying UI code (HTML, JSX, TSX, Vue, Svelte, CSS) to ensure accessibility compliance. Triggers on tasks involving web pages, components, forms, navigation, modals, tables, images, or any user-facing markup. Also use when explicitly asked to check accessibility or run an axe scan."
description_ar: "استخدم خادم axe MCP لاختبار إمكانية الوصول وإصلاحها. استخدمه عند إنشاء أو تعديل شيفرة واجهة المستخدم (HTML، JSX، TSX، Vue، Svelte، CSS) لضمان الامتثال لإمكانية الوصول. يُشغّل في المهام المتعلقة بصفحات الويب أو المكونات أو النماذج أو التنقل أو النوافذ المنبثقة أو الجداول أو الصور أو أي ترميز موجه للمستخدم. استخدمه أيضًا عند الطلب صراحةً فحص إمكانية الوصول أو تشغيل فحص axe."
description_ms: "Gunakan pelayan axe MCP untuk ujian dan pembaikan kebolehcapaian. Gunakan semasa mencipta atau mengubah kod UI (HTML, JSX, TSX, Vue, Svelte, CSS) untuk memastikan pematuhan kebolehcapaian. Dicetuskan oleh tugas yang melibatkan halaman web, komponen, borang, navigasi, modal, jadual, imej atau mana-mana penanda berorientasikan pengguna. Juga digunakan apabila diminta secara jelas untuk menyemak kebolehcapaian atau menjalankan imbasan axe."
description_vi: "Sử dụng máy chủ axe MCP để kiểm thử và khắc phục khả năng truy cập. Dùng khi tạo hoặc sửa mã UI (HTML, JSX, TSX, Vue, Svelte, CSS) để đảm bảo tuân thủ khả năng truy cập. Kích hoạt cho các tác vụ liên quan đến trang web, thành phần, biểu mẫu, điều hướng, hộp thoại, bảng, hình ảnh hoặc bất kỳ đánh dấu nào hướng tới người dùng. Cũng dùng khi được yêu cầu rõ ràng kiểm tra khả năng truy cập hoặc chạy quét axe."

---

# axe Accessibility Skill

Test web pages for accessibility violations and get AI-powered remediation guidance using the axe DevTools MCP Server.

## Prerequisites

- Docker running locally
- `AXE_API_KEY` environment variable set
- Docker image pulled: `dequesystems/axe-mcp-server:latest`

## Tools

The wrapper script at `scripts/axe-mcp.js` (Node.js — no extra dependencies) provides two tools:

### analyze

Scan a live web page for accessibility violations. Requires a URL (works with localhost).

```bash
node scripts/axe-mcp.js analyze <url>
```

Returns JSON-RPC response. The violations are in `result.content[0].text` (JSON string) under the `data` array. Each violation has: `rule`, `impact`, `description`, `selector`, `source`, `helpUrl`.

### remediate

Get AI-powered fix guidance for a specific violation. Handles HTML with quotes/brackets safely.

```bash
node scripts/axe-mcp.js remediate <ruleId> <elementHtml> <issueRemediation> [pageUrl]
```

Returns `general_description`, `remediation`, and `code_fix` in `result.content[0].text`.

### tools-list

List available MCP tools.

```bash
node scripts/axe-mcp.js tools-list
```

## Workflow

When modifying UI code and a live page is available:

1. **Analyze** — `node scripts/axe-mcp.js analyze <url>`
2. **Parse** — extract violations from the JSON response
3. **Remediate** — for each unique rule violation, call remediate with ruleId, element HTML, and issue description
4. **Apply** — implement the recommended code fixes in source
5. **Verify** — re-run analyze to confirm zero violations

When no live page is available (static code review), apply accessibility best practices directly:
- Images: `alt` text (or `alt=""` for decorative)
- Forms: inputs need associated `<label>` elements
- Interactive elements: keyboard accessible, visible focus
- Color contrast: WCAG AA (4.5:1 normal text, 3:1 large text)
- ARIA: valid, complete, not redundant with native semantics
- Headings: proper hierarchy (h1 → h2 → h3)
- Dynamic content: focus management for modals, SPAs, live regions

## Notes

- Each `remediate` call uses AI credits from your organization's allocation
- The analyze tool spins up a real browser in Docker — allow ~30s for results
- Works with localhost URLs for local development testing
> **Note**: Requires a paid Axe DevTools for Web subscription.

## Support

For technical support, bug reports, and feature requests:

- **Email**: [helpdesk@deque.com](mailto:helpdesk@deque.com)
- **Support Portal**: [support.deque.com](https://support.deque.com)
- **[Support Guide](.github/SUPPORT.md)**

## Pricing & Sales

- **Product Page**: [deque.com/axe/mcp-server](https://www.deque.com/axe/mcp-server/)
- **Contact Sales**: [deque.com/contact](https://www.deque.com/contact)

## About Deque

[Deque Systems](https://www.deque.com) is the trusted leader in digital accessibility.

- **LinkedIn**: [Deque Systems](https://www.linkedin.com/company/deque-systems/)
