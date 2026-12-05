---
name: accessibility
description: |
  使用语义化 HTML、正确的 ARIA、焦点管理和屏幕阅读器支持，构建符合 WCAG 2.1 AA 标准的网站。涵盖颜色对比度（文本 4.5:1）、键盘导航、表单标签和实时区域（live regions）。

  适用于实现无障碍界面、修复屏幕阅读器问题、键盘导航，或排查"焦点轮廓缺失"、"需要 aria-label"、"对比度不足"等问题。
description_en: >-
  Build WCAG 2.1 AA compliant websites using semantic HTML, correct ARIA, focus management, and screen reader support. Covers color contrast (4.5:1 for text), keyboard navigation, form labels, and live regions. Use when implementing accessible interfaces, fixing screen reader issues, keyboard navigation, or troubleshooting "missing focus outline", "needs aria-label", or "insufficient contrast".
description_ar: >-
  ابنِ مواقع مطابقة لمعيار WCAG 2.1 AA باستخدام HTML الدلالي وARIA الصحيح وإدارة التركيز ودعم قارئات الشاشة. يغطي تباين الألوان (النص 4.5:1) والتنقل بلوحة المفاتيح وتسميات النماذج والمناطق الحية (live regions). مناسب لتنفيذ واجهات يمكن الوصول إليها، أو إصلاح مشكلات قارئات الشاشة، أو التنقل بلوحة المفاتيح، أو تشخيص مشكلات مثل "غياب مخطط التركيز" و"الحاجة إلى aria-label" و"تباين غير كافٍ".
description_ms: >-
  Bina laman web yang mematuhi piawaian WCAG 2.1 AA menggunakan HTML semantik, ARIA yang betul, pengurusan fokus dan sokongan pembaca skrin. Merangkumi kontras warna (teks 4.5:1), navigasi papan kekunci, label borang dan kawasan langsung (live regions). Sesuai untuk melaksanakan antara muka boleh akses, membaiki isu pembaca skrin, navigasi papan kekunci, atau menyelesaikan masalah seperti "garis fokus hilang", "perlukan aria-label", "kontras tidak mencukupi".
description_vi: >-
  Xây dựng trang web đạt chuẩn WCAG 2.1 AA bằng HTML ngữ nghĩa, ARIA đúng, quản lý focus và hỗ trợ trình đọc màn hình. Bao gồm độ tương phản màu (văn bản 4.5:1), điều hướng bàn phím, nhãn biểu mẫu và vùng trực tiếp (live regions). Phù hợp để triển khai giao diện trợ năng, sửa lỗi trình đọc màn hình, điều hướng bàn phím, hoặc khắc phục các vấn đề như "thiếu viền focus", "cần aria-label", "độ tương phản không đủ".
---

# Web Accessibility (WCAG 2.1 AA)

**Status**: Production Ready ✅
**Last Updated**: 2026-01-14
**Dependencies**: None (framework-agnostic)
**Standards**: WCAG 2.1 Level AA

---

## Quick Start (5 Minutes)

### 1. Semantic HTML Foundation

Choose the right element - don't use `div` for everything:

```html
<!-- ❌ WRONG - divs with onClick -->
<div onclick="submit()">Submit</div>
<div onclick="navigate()">Next page</div>

<!-- ✅ CORRECT - semantic elements -->
<button type="submit">Submit</button>
<a href="/next">Next page</a>
```

**Why this matters:**
- Semantic elements have built-in keyboard support
- Screen readers announce role automatically
- Browser provides default accessible behaviors

### 2. Focus Management

Make interactive elements keyboard-accessible:

```css
/* ❌ WRONG - removes focus outline */
button:focus { outline: none; }

/* ✅ CORRECT - custom accessible outline */
button:focus-visible {
  outline: 2px solid var(--primary);
  outline-offset: 2px;
}
```

**CRITICAL:**
- Never remove focus outlines without replacement
- Use `:focus-visible` to show only on keyboard focus
- Ensure 3:1 contrast ratio for focus indicators

### 3. Text Alternatives

Every non-text element needs a text alternative:

```html
<!-- ❌ WRONG - no alt text -->
<img src="logo.png">
<button><svg>...</svg></button>

<!-- ✅ CORRECT - proper alternatives -->
<img src="logo.png" alt="Company Name">
<button aria-label="Close dialog"><svg>...</svg></button>
```

---

## The 5-Step Accessibility Process

### Step 1: Choose Semantic HTML

**Decision tree for element selection:**

```
Need clickable element?
├─ Navigates to another page? → <a href="...">
├─ Submits form? → <button type="submit">
├─ Opens dialog? → <button aria-haspopup="dialog">
└─ Other action? → <button type="button">

Grouping content?
├─ Self-contained article? → <article>
├─ Thematic section? → <section>
├─ Navigation links? → <nav>
└─ Supplementary info? → <aside>

Form element?
├─ Text input? → <input type="text">
├─ Multiple choice? → <select> or <input type="radio">
├─ Toggle? → <input type="checkbox"> or <button aria-pressed>
└─ Long text? → <textarea>
```

**See `references/semantic-html.md` for complete guide.**

### Step 2: Add ARIA When Needed

**Golden rule: Use ARIA only when HTML can't express the pattern.**

```html
<!-- ❌ WRONG - unnecessary ARIA -->
<button role="button">Click me</button>  <!-- Button already has role -->

<!-- ✅ CORRECT - ARIA fills semantic gap -->
<div role="dialog" aria-labelledby="title" aria-modal="true">
  <h2 id="title">Confirm action</h2>
  <!-- No HTML dialog yet, so role needed -->
</div>

<!-- ✅ BETTER - Use native HTML when available -->
<dialog aria-labelledby="title">
  <h2 id="title">Confirm action</h2>
</dialog>
```

**Common ARIA patterns:**
- `aria-label` - When visible label doesn't exist
- `aria-labelledby` - Reference existing text as label
- `aria-describedby` - Additional description
- `aria-live` - Announce dynamic updates
- `aria-expanded` - Collapsible/expandable state

**See `references/aria-patterns.md` for complete patterns.**

### Step 3: Implement Keyboard Navigation

**All interactive elements must be keyboard-accessible:**

```typescript
// Tab order management
function Dialog({ onClose }) {
  const dialogRef = useRef<HTMLDivElement>(null);
  const previousFocus = useRef<HTMLElement | null>(null);

  useEffect(() => {
    // Save previous focus
    previousFocus.current = document.activeElement as HTMLElement;

    // Focus first element in dialog
    const firstFocusable = dialogRef.current?.querySelector('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])');
    (firstFocusable as HTMLElement)?.focus();

    // Trap focus within dialog
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
      if (e.key === 'Tab') {
        // Focus trap logic here
      }
    };

    document.addEventListener('keydown', handleKeyDown);
    return () => {
      document.removeEventListener('keydown', handleKeyDown);
      // Restore focus on close
      previousFocus.current?.focus();
    };
  }, [onClose]);

  return <div ref={dialogRef} role="dialog">...</div>;
}
```

**Essential keyboard patterns:**
- Tab/Shift+Tab: Navigate between focusable elements
- Enter/Space: Activate buttons/links
- Arrow keys: Navigate within components (tabs, menus)
- Escape: Close dialogs/menus
- Home/End: Jump to first/last item

**See `references/focus-management.md` for complete patterns.**

### Step 4: Ensure Color Contrast

**WCAG AA requirements:**
- Normal text (under 18pt): 4.5:1 contrast ratio
- Large text (18pt+ or 14pt+ bold): 3:1 contrast ratio
- UI components (buttons, borders): 3:1 contrast ratio

```css
/* ❌ WRONG - insufficient contrast */
:root {
  --background: #ffffff;
  --text: #999999;  /* 2.8:1 - fails WCAG AA */
}

/* ✅ CORRECT - sufficient contrast */
:root {
  --background: #ffffff;
  --text: #595959;  /* 4.6:1 - passes WCAG AA */
}
```

**Testing tools:**
- Browser DevTools (Chrome/Firefox have built-in checkers)
- Contrast checker extensions
- axe DevTools extension

**See `references/color-contrast.md` for complete guide.**

### Step 5: Make Forms Accessible

**Every form input needs a visible label:**

```html
<!-- ❌ WRONG - placeholder is not a label -->
<input type="email" placeholder="Email address">

<!-- ✅ CORRECT - proper label -->
<label for="email">Email address</label>
<input type="email" id="email" name="email" required aria-required="true">
```

**Error handling:**

```html
<label for="email">Email address</label>
<input
  type="email"
  id="email"
  name="email"
  aria-invalid="true"
  aria-describedby="email-error"
>
<span id="email-error" role="alert">
  Please enter a valid email address
</span>
```

**Live regions for dynamic errors:**

```html
<div role="alert" aria-live="assertive" aria-atomic="true">
  Form submission failed. Please fix the errors above.
</div>
```

**See `references/forms-validation.md` for complete patterns.**

---

## Critical Rules

### Always Do

✅ Use semantic HTML elements first (button, a, nav, article, etc.)
✅ Provide text alternatives for all non-text content
✅ Ensure 4.5:1 contrast for normal text, 3:1 for large text/UI
✅ Make all functionality keyboard accessible
✅ Test with keyboard only (unplug mouse)
✅ Test with screen reader (NVDA on Windows, VoiceOver on Mac)
✅ Use proper heading hierarchy (h1 → h2 → h3, no skipping)
✅ Label all form inputs with visible labels
✅ Provide focus indicators (never just `outline: none`)
✅ Use `aria-live` for dynamic content updates

### Never Do

❌ Use `div` with `onClick` instead of `button`
❌ Remove focus outlines without replacement
❌ Use color alone to convey information
❌ Use placeholders as labels
❌ Skip heading levels (h1 → h3)
❌ Use `tabindex` > 0 (messes with natural order)
❌ Add ARIA when semantic HTML exists
❌ Forget to restore focus after closing dialogs
❌ Use `role="presentation"` on focusable elements
❌ Create keyboard traps (no way to escape)

---

## Known Issues Prevention

This skill prevents **12** documented accessibility issues:

### Issue #1: Missing Focus Indicators

**Error**: Interactive elements have no visible focus indicator
**Source**: WCAG 2.4.7 (Focus Visible)
**Why It Happens**: CSS reset removes default outline
**Prevention**: Always provide custom focus-visible styles

### Issue #2: Insufficient Color Contrast

**Error**: Text has less than 4.5:1 contrast ratio
**Source**: WCAG 1.4.3 (Contrast Minimum)
**Why It Happens**: Using light gray text on white background
**Prevention**: Test all text colors with contrast checker

### Issue #3: Missing Alt Text

**Error**: Images missing alt attributes
**Source**: WCAG 1.1.1 (Non-text Content)
**Why It Happens**: Forgot to add or thought it was optional
**Prevention**: Add alt="" for decorative, descriptive alt for meaningful images

### Issue #4: Keyboard Navigation Broken

**Error**: Interactive elements not reachable by keyboard
**Source**: WCAG 2.1.1 (Keyboard)
**Why It Happens**: Using div onClick instead of button
**Prevention**: Use semantic interactive elements (button, a)

### Issue #5: Form Inputs Without Labels

**Error**: Input fields missing associated labels
**Source**: WCAG 3.3.2 (Labels or Instructions)
**Why It Happens**: Using placeholder as label
**Prevention**: Always use `<label>` element with for/id association

### Issue #6: Skipped Heading Levels

**Error**: Heading hierarchy jumps from h1 to h3
**Source**: WCAG 1.3.1 (Info and Relationships)
**Why It Happens**: Using headings for visual styling instead of semantics
**Prevention**: Use headings in order, style with CSS

### Issue #7: No Focus Trap in Dialogs

**Error**: Tab key exits dialog to background content
**Source**: WCAG 2.4.3 (Focus Order)
**Why It Happens**: No focus trap implementation
**Prevention**: Implement focus trap for modal dialogs

### Issue #8: Missing aria-live for Dynamic Content

**Error**: Screen reader doesn't announce updates
**Source**: WCAG 4.1.3 (Status Messages)
**Why It Happens**: Dynamic content added without announcement
**Prevention**: Use aria-live="polite" or "assertive"

### Issue #9: Color-Only Information

**Error**: Using only color to convey status
**Source**: WCAG 1.4.1 (Use of Color)
**Why It Happens**: Red text for errors without icon/text
**Prevention**: Add icon + text label, not just color

### Issue #10: Non-descriptive Link Text

**Error**: Links with "click here" or "read more"
**Source**: WCAG 2.4.4 (Link Purpose)
**Why It Happens**: Generic link text without context
**Prevention**: Use descriptive link text or aria-label

### Issue #11: Auto-playing Media

**Error**: Video/audio auto-plays without user control
**Source**: WCAG 1.4.2 (Audio Control)
**Why It Happens**: Autoplay attribute without controls
**Prevention**: Require user interaction to start media

### Issue #12: Inaccessible Custom Controls

**Error**: Custom select/checkbox without keyboard support
**Source**: WCAG 4.1.2 (Name, Role, Value)
**Why It Happens**: Building from divs without ARIA
**Prevention**: Use native elements or implement full ARIA pattern

---

## WCAG 2.1 AA Quick Checklist

### Perceivable

- [ ] All images have alt text (or alt="" if decorative)
- [ ] Text contrast ≥ 4.5:1 (normal), ≥ 3:1 (large)
- [ ] Color not used alone to convey information
- [ ] Text can be resized to 200% without loss of content
- [ ] No auto-playing audio >3 seconds

### Operable

- [ ] All functionality keyboard accessible
- [ ] No keyboard traps
- [ ] Visible focus indicators
- [ ] Users can pause/stop/hide moving content
- [ ] Page titles describe purpose
- [ ] Focus order is logical
- [ ] Link purpose clear from text or context
- [ ] Multiple ways to find pages (menu, search, sitemap)
- [ ] Headings and labels describe purpose

### Understandable

- [ ] Page language specified (`<html lang="en">`)
- [ ] Language changes marked (`<span lang="es">`)
- [ ] No unexpected context changes on focus/input
- [ ] Consistent navigation across site
- [ ] Form labels/instructions provided
- [ ] Input errors identified and described
- [ ] Error prevention for legal/financial/data changes

### Robust

- [ ] Valid HTML (no parsing errors)
- [ ] Name, role, value available for all UI components
- [ ] Status messages identified (aria-live)

---

## Testing Workflow

### 1. Keyboard-Only Testing (5 minutes)

```
1. Unplug mouse or hide cursor
2. Tab through entire page
   - Can you reach all interactive elements?
   - Can you activate all buttons/links?
   - Is focus order logical?
3. Use Enter/Space to activate
4. Use Escape to close dialogs
5. Use arrow keys in menus/tabs
```

### 2. Screen Reader Testing (10 minutes)

**NVDA (Windows - Free)**:
- Download: https://www.nvaccess.org/download/
- Start: Ctrl+Alt+N
- Navigate: Arrow keys or Tab
- Read: NVDA+Down arrow
- Stop: NVDA+Q

**VoiceOver (Mac - Built-in)**:
- Start: Cmd+F5
- Navigate: VO+Right/Left arrow (VO = Ctrl+Option)
- Read: VO+A (read all)
- Stop: Cmd+F5

**What to test:**
- Are all interactive elements announced?
- Are images described properly?
- Are form labels read with inputs?
- Are dynamic updates announced?
- Is heading structure clear?

### 3. Automated Testing

**axe DevTools** (Browser extension - highly recommended):
- Install: Chrome/Firefox extension
- Run: F12 → axe DevTools tab → Scan
- Fix: Review violations, follow remediation
- Retest: Scan again after fixes

**Lighthouse** (Built into Chrome):
- Open DevTools (F12)
- Lighthouse tab
- Select "Accessibility" category
- Generate report
- Score 90+ is good, 100 is ideal

---

## Common Patterns

### Pattern 1: Accessible Dialog/Modal

```typescript
interface DialogProps {
  isOpen: boolean;
  onClose: () => void;
  title: string;
  children: React.ReactNode;
}

function Dialog({ isOpen, onClose, title, children }: DialogProps) {
  const dialogRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!isOpen) return;

    const previousFocus = document.activeElement as HTMLElement;

    // Focus first focusable element
    const firstFocusable = dialogRef.current?.querySelector(
      'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
    ) as HTMLElement;
    firstFocusable?.focus();

    // Focus trap
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        onClose();
      }
      if (e.key === 'Tab') {
        const focusableElements = dialogRef.current?.querySelectorAll(
          'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
        );
        if (!focusableElements?.length) return;

        const first = focusableElements[0] as HTMLElement;
        const last = focusableElements[focusableElements.length - 1] as HTMLElement;

        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
    };

    document.addEventListener('keydown', handleKeyDown);

    return () => {
      document.removeEventListener('keydown', handleKeyDown);
      previousFocus?.focus();
    };
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  return (
    <>
      {/* Backdrop */}
      <div
        className="dialog-backdrop"
        onClick={onClose}
        aria-hidden="true"
      />

      {/* Dialog */}
      <div
        ref={dialogRef}
        role="dialog"
        aria-modal="true"
        aria-labelledby="dialog-title"
        className="dialog"
      >
        <h2 id="dialog-title">{title}</h2>
        <div className="dialog-content">{children}</div>
        <button onClick={onClose} aria-label="Close dialog">×</button>
      </div>
    </>
  );
}
```

**When to use**: Any modal dialog or overlay that blocks interaction with background content.

### Pattern 2: Accessible Tabs

```typescript
function Tabs({ tabs }: { tabs: Array<{ label: string; content: React.ReactNode }> }) {
  const [activeIndex, setActiveIndex] = useState(0);

  const handleKeyDown = (e: React.KeyboardEvent, index: number) => {
    if (e.key === 'ArrowLeft') {
      e.preventDefault();
      const newIndex = index === 0 ? tabs.length - 1 : index - 1;
      setActiveIndex(newIndex);
    } else if (e.key === 'ArrowRight') {
      e.preventDefault();
      const newIndex = index === tabs.length - 1 ? 0 : index + 1;
      setActiveIndex(newIndex);
    } else if (e.key === 'Home') {
      e.preventDefault();
      setActiveIndex(0);
    } else if (e.key === 'End') {
      e.preventDefault();
      setActiveIndex(tabs.length - 1);
    }
  };

  return (
    <div>
      <div role="tablist" aria-label="Content tabs">
        {tabs.map((tab, index) => (
          <button
            key={index}
            role="tab"
            aria-selected={activeIndex === index}
            aria-controls={`panel-${index}`}
            id={`tab-${index}`}
            tabIndex={activeIndex === index ? 0 : -1}
            onClick={() => setActiveIndex(index)}
            onKeyDown={(e) => handleKeyDown(e, index)}
          >
            {tab.label}
          </button>
        ))}
      </div>
      {tabs.map((tab, index) => (
        <div
          key={index}
          role="tabpanel"
          id={`panel-${index}`}
          aria-labelledby={`tab-${index}`}
          hidden={activeIndex !== index}
          tabIndex={0}
        >
          {tab.content}
        </div>
      ))}
    </div>
  );
}
```

**When to use**: Tabbed interface with multiple panels.

### Pattern 3: Skip Links

```html
<!-- Place at very top of body -->
<a href="#main-content" class="skip-link">
  Skip to main content
</a>

<style>
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  background: var(--primary);
  color: white;
  padding: 8px 16px;
  z-index: 9999;
}

.skip-link:focus {
  top: 0;
}
</style>

<!-- Then in your layout -->
<main id="main-content" tabindex="-1">
  <!-- Page content -->
</main>
```

**When to use**: All multi-page websites with navigation/header before main content.

### Pattern 4: Accessible Form with Validation

```typescript
function ContactForm() {
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [touched, setTouched] = useState<Record<string, boolean>>({});

  const validateEmail = (email: string) => {
    if (!email) return 'Email is required';
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return 'Email is invalid';
    return '';
  };

  const handleBlur = (field: string, value: string) => {
    setTouched(prev => ({ ...prev, [field]: true }));
    const error = validateEmail(value);
    setErrors(prev => ({ ...prev, [field]: error }));
  };

  return (
    <form>
      <div>
        <label htmlFor="email">Email address *</label>
        <input
          type="email"
          id="email"
          name="email"
          required
          aria-required="true"
          aria-invalid={touched.email && !!errors.email}
          aria-describedby={errors.email ? 'email-error' : undefined}
          onBlur={(e) => handleBlur('email', e.target.value)}
        />
        {touched.email && errors.email && (
          <span id="email-error" role="alert" className="error">
            {errors.email}
          </span>
        )}
      </div>

      <button type="submit">Submit</button>

      {/* Global form error */}
      <div role="alert" aria-live="assertive" aria-atomic="true">
        {/* Dynamic error message appears here */}
      </div>
    </form>
  );
}
```

**When to use**: All forms with validation.

---

## Using Bundled Resources

### References (references/)

Detailed documentation for deep dives:

- **wcag-checklist.md** - Complete WCAG 2.1 Level A & AA requirements with examples
- **semantic-html.md** - Element selection guide, when to use which tag
- **aria-patterns.md** - ARIA roles, states, properties, and when to use them
- **focus-management.md** - Focus order, focus traps, focus restoration patterns
- **color-contrast.md** - Contrast requirements, testing tools, color palette tips
- **forms-validation.md** - Accessible form patterns, error handling, announcements

**When Claude should load these**:
- User asks for complete WCAG checklist
- Deep dive into specific pattern (tabs, accordions, etc.)
- Color contrast issues or palette design
- Complex form validation scenarios

### Agents (agents/)

- **a11y-auditor.md** - Automated accessibility auditor that checks pages for violations

**When to use**: Request accessibility audit of existing page/component.

---

## Advanced Topics

### ARIA Live Regions

Three politeness levels:

```html
<!-- Polite: Wait for screen reader to finish current announcement -->
<div aria-live="polite">New messages: 3</div>

<!-- Assertive: Interrupt immediately -->
<div aria-live="assertive" role="alert">
  Error: Form submission failed
</div>

<!-- Off: Don't announce (default) -->
<div aria-live="off">Loading...</div>
```

**Best practices:**
- Use `polite` for non-critical updates (notifications, counters)
- Use `assertive` for errors and critical alerts
- Use `aria-atomic="true"` to read entire region on change
- Keep messages concise and meaningful

### Focus Management in SPAs

React Router doesn't reset focus on navigation - you need to handle it:

```typescript
function App() {
  const location = useLocation();
  const mainRef = useRef<HTMLElement>(null);

  useEffect(() => {
    // Focus main content on route change
    mainRef.current?.focus();
    // Announce page title to screen readers
    const title = document.title;
    const announcement = document.createElement('div');
    announcement.setAttribute('role', 'status');
    announcement.setAttribute('aria-live', 'polite');
    announcement.textContent = `Navigated to ${title}`;
    document.body.appendChild(announcement);
    setTimeout(() => announcement.remove(), 1000);
  }, [location.pathname]);

  return <main ref={mainRef} tabIndex={-1} id="main-content">...</main>;
}
```

### Accessible Data Tables

```html
<table>
  <caption>Monthly sales by region</caption>
  <thead>
    <tr>
      <th scope="col">Region</th>
      <th scope="col">Q1</th>
      <th scope="col">Q2</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">North</th>
      <td>$10,000</td>
      <td>$12,000</td>
    </tr>
  </tbody>
</table>
```

**Key attributes:**
- `<caption>` - Describes table purpose
- `scope="col"` - Identifies column headers
- `scope="row"` - Identifies row headers
- Associates data cells with headers for screen readers

---

## Official Documentation

- **WCAG 2.1**: https://www.w3.org/WAI/WCAG21/quickref/
- **MDN Accessibility**: https://developer.mozilla.org/en-US/docs/Web/Accessibility
- **ARIA Authoring Practices**: https://www.w3.org/WAI/ARIA/apg/
- **WebAIM**: https://webaim.org/articles/
- **axe DevTools**: https://www.deque.com/axe/devtools/

---

## Troubleshooting

### Problem: Focus indicators not visible

**Symptoms**: Can tab through page but don't see where focus is
**Cause**: CSS removed outlines or insufficient contrast
**Solution**:
```css
*:focus-visible {
  outline: 2px solid var(--primary);
  outline-offset: 2px;
}
```

### Problem: Screen reader not announcing updates

**Symptoms**: Dynamic content changes but no announcement
**Cause**: No aria-live region
**Solution**: Wrap dynamic content in `<div aria-live="polite">` or use role="alert"

### Problem: Dialog focus escapes to background

**Symptoms**: Tab key navigates to elements behind dialog
**Cause**: No focus trap
**Solution**: Implement focus trap (see Pattern 1 above)

### Problem: Form errors not announced

**Symptoms**: Visual errors appear but screen reader doesn't notice
**Cause**: No aria-invalid or role="alert"
**Solution**: Use aria-invalid + aria-describedby pointing to error message with role="alert"

---

## Complete Setup Checklist

Use this for every page/component:

- [ ] All interactive elements are keyboard accessible
- [ ] Visible focus indicators on all focusable elements
- [ ] Images have alt text (or alt="" if decorative)
- [ ] Text contrast ≥ 4.5:1 (test with axe or Lighthouse)
- [ ] Form inputs have associated labels (not just placeholders)
- [ ] Heading hierarchy is logical (no skipped levels)
- [ ] Page has `<html lang="en">` or appropriate language
- [ ] Dialogs have focus trap and restore focus on close
- [ ] Dynamic content uses aria-live or role="alert"
- [ ] Color not used alone to convey information
- [ ] Tested with keyboard only (no mouse)
- [ ] Tested with screen reader (NVDA or VoiceOver)
- [ ] Ran axe DevTools scan (0 violations)
- [ ] Lighthouse accessibility score ≥ 90

---

**Questions? Issues?**

1. Check `references/wcag-checklist.md` for complete requirements
2. Use `/a11y-auditor` agent to scan your page
3. Run axe DevTools for automated testing
4. Test with actual keyboard + screen reader

---

**Standards**: WCAG 2.1 Level AA
**Testing Tools**: axe DevTools, Lighthouse, NVDA, VoiceOver
**Success Criteria**: 90+ Lighthouse score, 0 critical violations

---

## 中文说明

# Web 无障碍（WCAG 2.1 AA）

**状态**：生产就绪 ✅
**最后更新**：2026-01-14
**依赖项**：无（与框架无关）
**标准**：WCAG 2.1 Level AA

---

## 快速上手（5 分钟）

### 1. 语义化 HTML 基础

选择正确的元素——不要事事都用 `div`：

```html
<!-- ❌ WRONG - divs with onClick -->
<div onclick="submit()">Submit</div>
<div onclick="navigate()">Next page</div>

<!-- ✅ CORRECT - semantic elements -->
<button type="submit">Submit</button>
<a href="/next">Next page</a>
```

**为何重要：**
- 语义化元素内置键盘支持
- 屏幕阅读器会自动播报其角色
- 浏览器提供默认的无障碍行为

### 2. 焦点管理

让交互元素可通过键盘访问：

```css
/* ❌ WRONG - removes focus outline */
button:focus { outline: none; }

/* ✅ CORRECT - custom accessible outline */
button:focus-visible {
  outline: 2px solid var(--primary);
  outline-offset: 2px;
}
```

**关键：**
- 切勿在不提供替代方案的情况下移除焦点轮廓
- 使用 `:focus-visible` 仅在键盘聚焦时显示
- 确保焦点指示器达到 3:1 对比度

### 3. 文本替代

每个非文本元素都需要文本替代：

```html
<!-- ❌ WRONG - no alt text -->
<img src="logo.png">
<button><svg>...</svg></button>

<!-- ✅ CORRECT - proper alternatives -->
<img src="logo.png" alt="Company Name">
<button aria-label="Close dialog"><svg>...</svg></button>
```

---

## 五步无障碍流程

### 步骤 1：选择语义化 HTML

**元素选择决策树：**

```
Need clickable element?
├─ Navigates to another page? → <a href="...">
├─ Submits form? → <button type="submit">
├─ Opens dialog? → <button aria-haspopup="dialog">
└─ Other action? → <button type="button">

Grouping content?
├─ Self-contained article? → <article>
├─ Thematic section? → <section>
├─ Navigation links? → <nav>
└─ Supplementary info? → <aside>

Form element?
├─ Text input? → <input type="text">
├─ Multiple choice? → <select> or <input type="radio">
├─ Toggle? → <input type="checkbox"> or <button aria-pressed>
└─ Long text? → <textarea>
```

**完整指南见 `references/semantic-html.md`。**

### 步骤 2：必要时添加 ARIA

**黄金法则：仅当 HTML 无法表达该模式时才使用 ARIA。**

```html
<!-- ❌ WRONG - unnecessary ARIA -->
<button role="button">Click me</button>  <!-- Button already has role -->

<!-- ✅ CORRECT - ARIA fills semantic gap -->
<div role="dialog" aria-labelledby="title" aria-modal="true">
  <h2 id="title">Confirm action</h2>
  <!-- No HTML dialog yet, so role needed -->
</div>

<!-- ✅ BETTER - Use native HTML when available -->
<dialog aria-labelledby="title">
  <h2 id="title">Confirm action</h2>
</dialog>
```

**常见 ARIA 模式：**
- `aria-label` - 当不存在可见标签时
- `aria-labelledby` - 引用现有文本作为标签
- `aria-describedby` - 附加描述
- `aria-live` - 播报动态更新
- `aria-expanded` - 可折叠/可展开状态

**完整模式见 `references/aria-patterns.md`。**

### 步骤 3：实现键盘导航

**所有交互元素都必须可通过键盘访问：**

```typescript
// Tab order management
function Dialog({ onClose }) {
  const dialogRef = useRef<HTMLDivElement>(null);
  const previousFocus = useRef<HTMLElement | null>(null);

  useEffect(() => {
    // Save previous focus
    previousFocus.current = document.activeElement as HTMLElement;

    // Focus first element in dialog
    const firstFocusable = dialogRef.current?.querySelector('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])');
    (firstFocusable as HTMLElement)?.focus();

    // Trap focus within dialog
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') onClose();
      if (e.key === 'Tab') {
        // Focus trap logic here
      }
    };

    document.addEventListener('keydown', handleKeyDown);
    return () => {
      document.removeEventListener('keydown', handleKeyDown);
      // Restore focus on close
      previousFocus.current?.focus();
    };
  }, [onClose]);

  return <div ref={dialogRef} role="dialog">...</div>;
}
```

**必备键盘模式：**
- Tab/Shift+Tab：在可聚焦元素之间导航
- Enter/Space：激活按钮/链接
- 方向键：在组件内导航（标签页、菜单）
- Escape：关闭对话框/菜单
- Home/End：跳转到第一个/最后一个项目

**完整模式见 `references/focus-management.md`。**

### 步骤 4：确保颜色对比度

**WCAG AA 要求：**
- 普通文本（小于 18pt）：4.5:1 对比度
- 大号文本（18pt 以上或 14pt 以上加粗）：3:1 对比度
- UI 组件（按钮、边框）：3:1 对比度

```css
/* ❌ WRONG - insufficient contrast */
:root {
  --background: #ffffff;
  --text: #999999;  /* 2.8:1 - fails WCAG AA */
}

/* ✅ CORRECT - sufficient contrast */
:root {
  --background: #ffffff;
  --text: #595959;  /* 4.6:1 - passes WCAG AA */
}
```

**测试工具：**
- 浏览器 DevTools（Chrome/Firefox 内置检查器）
- 对比度检查器扩展
- axe DevTools 扩展

**完整指南见 `references/color-contrast.md`。**

### 步骤 5：让表单无障碍

**每个表单输入都需要可见标签：**

```html
<!-- ❌ WRONG - placeholder is not a label -->
<input type="email" placeholder="Email address">

<!-- ✅ CORRECT - proper label -->
<label for="email">Email address</label>
<input type="email" id="email" name="email" required aria-required="true">
```

**错误处理：**

```html
<label for="email">Email address</label>
<input
  type="email"
  id="email"
  name="email"
  aria-invalid="true"
  aria-describedby="email-error"
>
<span id="email-error" role="alert">
  Please enter a valid email address
</span>
```

**用于动态错误的实时区域：**

```html
<div role="alert" aria-live="assertive" aria-atomic="true">
  Form submission failed. Please fix the errors above.
</div>
```

**完整模式见 `references/forms-validation.md`。**

---

## 关键规则

### 始终要做

✅ 优先使用语义化 HTML 元素（button、a、nav、article 等）
✅ 为所有非文本内容提供文本替代
✅ 确保普通文本 4.5:1、大号文本/UI 3:1 的对比度
✅ 让所有功能可通过键盘访问
✅ 仅用键盘测试（拔掉鼠标）
✅ 用屏幕阅读器测试（Windows 上用 NVDA，Mac 上用 VoiceOver）
✅ 使用正确的标题层级（h1 → h2 → h3，不跳级）
✅ 用可见标签标注所有表单输入
✅ 提供焦点指示器（切勿只写 `outline: none`）
✅ 对动态内容更新使用 `aria-live`

### 切勿要做

❌ 用带 `onClick` 的 `div` 替代 `button`
❌ 在不提供替代方案的情况下移除焦点轮廓
❌ 仅用颜色传达信息
❌ 用占位符（placeholder）充当标签
❌ 跳过标题层级（h1 → h3）
❌ 使用 `tabindex` > 0（扰乱自然顺序）
❌ 在已有语义化 HTML 时添加 ARIA
❌ 关闭对话框后忘记恢复焦点
❌ 在可聚焦元素上使用 `role="presentation"`
❌ 制造键盘陷阱（无法退出）

---

## 已知问题预防

本技能可预防 **12** 个已记录的无障碍问题：

### 问题 #1：缺失焦点指示器

**错误**：交互元素没有可见的焦点指示器
**来源**：WCAG 2.4.7（Focus Visible）
**发生原因**：CSS reset 移除了默认轮廓
**预防**：始终提供自定义的 focus-visible 样式

### 问题 #2：颜色对比度不足

**错误**：文本对比度低于 4.5:1
**来源**：WCAG 1.4.3（Contrast Minimum）
**发生原因**：在白色背景上使用浅灰色文本
**预防**：用对比度检查器测试所有文本颜色

### 问题 #3：缺失 Alt 文本

**错误**：图片缺少 alt 属性
**来源**：WCAG 1.1.1（Non-text Content）
**发生原因**：忘记添加或以为是可选的
**预防**：装饰性图片用 alt=""，有意义的图片用描述性 alt

### 问题 #4：键盘导航损坏

**错误**：交互元素无法通过键盘到达
**来源**：WCAG 2.1.1（Keyboard）
**发生原因**：使用 div onClick 而非 button
**预防**：使用语义化交互元素（button、a）

### 问题 #5：表单输入无标签

**错误**：输入字段缺少关联标签
**来源**：WCAG 3.3.2（Labels or Instructions）
**发生原因**：用占位符充当标签
**预防**：始终使用带 for/id 关联的 `<label>` 元素

### 问题 #6：跳过标题层级

**错误**：标题层级从 h1 跳到 h3
**来源**：WCAG 1.3.1（Info and Relationships）
**发生原因**：将标题用于视觉样式而非语义
**预防**：按顺序使用标题，用 CSS 设置样式

### 问题 #7：对话框中无焦点陷阱

**错误**：Tab 键会退出对话框到背景内容
**来源**：WCAG 2.4.3（Focus Order）
**发生原因**：未实现焦点陷阱
**预防**：为模态对话框实现焦点陷阱

### 问题 #8：动态内容缺失 aria-live

**错误**：屏幕阅读器不播报更新
**来源**：WCAG 4.1.3（Status Messages）
**发生原因**：添加动态内容时未做播报
**预防**：使用 aria-live="polite" 或 "assertive"

### 问题 #9：仅靠颜色传达信息

**错误**：仅用颜色传达状态
**来源**：WCAG 1.4.1（Use of Color）
**发生原因**：用红色文本表示错误却无图标/文字
**预防**：添加图标 + 文字标签，而不仅仅是颜色

### 问题 #10：链接文本无描述性

**错误**：链接写"click here"或"read more"
**来源**：WCAG 2.4.4（Link Purpose）
**发生原因**：缺乏上下文的通用链接文本
**预防**：使用描述性链接文本或 aria-label

### 问题 #11：自动播放媒体

**错误**：视频/音频在用户无法控制的情况下自动播放
**来源**：WCAG 1.4.2（Audio Control）
**发生原因**：autoplay 属性未配合控件
**预防**：要求用户交互才开始播放媒体

### 问题 #12：不可访问的自定义控件

**错误**：自定义 select/checkbox 无键盘支持
**来源**：WCAG 4.1.2（Name, Role, Value）
**发生原因**：用 div 构建却无 ARIA
**预防**：使用原生元素或实现完整的 ARIA 模式

---

## WCAG 2.1 AA 快速检查清单

### 可感知（Perceivable）

- [ ] 所有图片都有 alt 文本（装饰性图片则为 alt=""）
- [ ] 文本对比度 ≥ 4.5:1（普通）、≥ 3:1（大号）
- [ ] 不单独使用颜色传达信息
- [ ] 文本可缩放至 200% 而不丢失内容
- [ ] 没有超过 3 秒的自动播放音频

### 可操作（Operable）

- [ ] 所有功能可通过键盘访问
- [ ] 无键盘陷阱
- [ ] 焦点指示器可见
- [ ] 用户可暂停/停止/隐藏移动内容
- [ ] 页面标题描述其用途
- [ ] 焦点顺序合乎逻辑
- [ ] 链接用途从文本或上下文中清晰可辨
- [ ] 有多种方式查找页面（菜单、搜索、站点地图）
- [ ] 标题和标签描述其用途

### 可理解（Understandable）

- [ ] 已指定页面语言（`<html lang="en">`）
- [ ] 标注了语言变化（`<span lang="es">`）
- [ ] 焦点/输入时无意外的上下文变化
- [ ] 全站导航一致
- [ ] 提供表单标签/说明
- [ ] 标识并描述输入错误
- [ ] 对法律/财务/数据变更提供错误预防

### 健壮（Robust）

- [ ] 有效的 HTML（无解析错误）
- [ ] 所有 UI 组件都有 Name、Role、Value
- [ ] 标识状态消息（aria-live）

---

## 测试工作流

### 1. 纯键盘测试（5 分钟）

```
1. Unplug mouse or hide cursor
2. Tab through entire page
   - Can you reach all interactive elements?
   - Can you activate all buttons/links?
   - Is focus order logical?
3. Use Enter/Space to activate
4. Use Escape to close dialogs
5. Use arrow keys in menus/tabs
```

### 2. 屏幕阅读器测试（10 分钟）

**NVDA（Windows - 免费）**：
- 下载：https://www.nvaccess.org/download/
- 启动：Ctrl+Alt+N
- 导航：方向键或 Tab
- 朗读：NVDA+下方向键
- 停止：NVDA+Q

**VoiceOver（Mac - 内置）**：
- 启动：Cmd+F5
- 导航：VO+右/左方向键（VO = Ctrl+Option）
- 朗读：VO+A（朗读全部）
- 停止：Cmd+F5

**需测试内容：**
- 是否所有交互元素都被播报？
- 图片是否被正确描述？
- 表单标签是否与输入一起朗读？
- 动态更新是否被播报？
- 标题结构是否清晰？

### 3. 自动化测试

**axe DevTools**（浏览器扩展 - 强烈推荐）：
- 安装：Chrome/Firefox 扩展
- 运行：F12 → axe DevTools 标签页 → Scan
- 修复：审查违规项，按修复建议处理
- 重测：修复后再次扫描

**Lighthouse**（Chrome 内置）：
- 打开 DevTools（F12）
- Lighthouse 标签页
- 选择 "Accessibility" 类别
- 生成报告
- 90 分以上为良好，100 分为理想

---

## 常见模式

### 模式 1：无障碍对话框/模态框

```typescript
interface DialogProps {
  isOpen: boolean;
  onClose: () => void;
  title: string;
  children: React.ReactNode;
}

function Dialog({ isOpen, onClose, title, children }: DialogProps) {
  const dialogRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    if (!isOpen) return;

    const previousFocus = document.activeElement as HTMLElement;

    // Focus first focusable element
    const firstFocusable = dialogRef.current?.querySelector(
      'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
    ) as HTMLElement;
    firstFocusable?.focus();

    // Focus trap
    const handleKeyDown = (e: KeyboardEvent) => {
      if (e.key === 'Escape') {
        onClose();
      }
      if (e.key === 'Tab') {
        const focusableElements = dialogRef.current?.querySelectorAll(
          'button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'
        );
        if (!focusableElements?.length) return;

        const first = focusableElements[0] as HTMLElement;
        const last = focusableElements[focusableElements.length - 1] as HTMLElement;

        if (e.shiftKey && document.activeElement === first) {
          e.preventDefault();
          last.focus();
        } else if (!e.shiftKey && document.activeElement === last) {
          e.preventDefault();
          first.focus();
        }
      }
    };

    document.addEventListener('keydown', handleKeyDown);

    return () => {
      document.removeEventListener('keydown', handleKeyDown);
      previousFocus?.focus();
    };
  }, [isOpen, onClose]);

  if (!isOpen) return null;

  return (
    <>
      {/* Backdrop */}
      <div
        className="dialog-backdrop"
        onClick={onClose}
        aria-hidden="true"
      />

      {/* Dialog */}
      <div
        ref={dialogRef}
        role="dialog"
        aria-modal="true"
        aria-labelledby="dialog-title"
        className="dialog"
      >
        <h2 id="dialog-title">{title}</h2>
        <div className="dialog-content">{children}</div>
        <button onClick={onClose} aria-label="Close dialog">×</button>
      </div>
    </>
  );
}
```

**何时使用**：任何会阻断与背景内容交互的模态对话框或浮层。

### 模式 2：无障碍标签页

```typescript
function Tabs({ tabs }: { tabs: Array<{ label: string; content: React.ReactNode }> }) {
  const [activeIndex, setActiveIndex] = useState(0);

  const handleKeyDown = (e: React.KeyboardEvent, index: number) => {
    if (e.key === 'ArrowLeft') {
      e.preventDefault();
      const newIndex = index === 0 ? tabs.length - 1 : index - 1;
      setActiveIndex(newIndex);
    } else if (e.key === 'ArrowRight') {
      e.preventDefault();
      const newIndex = index === tabs.length - 1 ? 0 : index + 1;
      setActiveIndex(newIndex);
    } else if (e.key === 'Home') {
      e.preventDefault();
      setActiveIndex(0);
    } else if (e.key === 'End') {
      e.preventDefault();
      setActiveIndex(tabs.length - 1);
    }
  };

  return (
    <div>
      <div role="tablist" aria-label="Content tabs">
        {tabs.map((tab, index) => (
          <button
            key={index}
            role="tab"
            aria-selected={activeIndex === index}
            aria-controls={`panel-${index}`}
            id={`tab-${index}`}
            tabIndex={activeIndex === index ? 0 : -1}
            onClick={() => setActiveIndex(index)}
            onKeyDown={(e) => handleKeyDown(e, index)}
          >
            {tab.label}
          </button>
        ))}
      </div>
      {tabs.map((tab, index) => (
        <div
          key={index}
          role="tabpanel"
          id={`panel-${index}`}
          aria-labelledby={`tab-${index}`}
          hidden={activeIndex !== index}
          tabIndex={0}
        >
          {tab.content}
        </div>
      ))}
    </div>
  );
}
```

**何时使用**：带多个面板的标签式界面。

### 模式 3：跳转链接（Skip Links）

```html
<!-- Place at very top of body -->
<a href="#main-content" class="skip-link">
  Skip to main content
</a>

<style>
.skip-link {
  position: absolute;
  top: -40px;
  left: 0;
  background: var(--primary);
  color: white;
  padding: 8px 16px;
  z-index: 9999;
}

.skip-link:focus {
  top: 0;
}
</style>

<!-- Then in your layout -->
<main id="main-content" tabindex="-1">
  <!-- Page content -->
</main>
```

**何时使用**：所有在主内容前带导航/页眉的多页网站。

### 模式 4：带验证的无障碍表单

```typescript
function ContactForm() {
  const [errors, setErrors] = useState<Record<string, string>>({});
  const [touched, setTouched] = useState<Record<string, boolean>>({});

  const validateEmail = (email: string) => {
    if (!email) return 'Email is required';
    if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(email)) return 'Email is invalid';
    return '';
  };

  const handleBlur = (field: string, value: string) => {
    setTouched(prev => ({ ...prev, [field]: true }));
    const error = validateEmail(value);
    setErrors(prev => ({ ...prev, [field]: error }));
  };

  return (
    <form>
      <div>
        <label htmlFor="email">Email address *</label>
        <input
          type="email"
          id="email"
          name="email"
          required
          aria-required="true"
          aria-invalid={touched.email && !!errors.email}
          aria-describedby={errors.email ? 'email-error' : undefined}
          onBlur={(e) => handleBlur('email', e.target.value)}
        />
        {touched.email && errors.email && (
          <span id="email-error" role="alert" className="error">
            {errors.email}
          </span>
        )}
      </div>

      <button type="submit">Submit</button>

      {/* Global form error */}
      <div role="alert" aria-live="assertive" aria-atomic="true">
        {/* Dynamic error message appears here */}
      </div>
    </form>
  );
}
```

**何时使用**：所有带验证的表单。

---

## 使用捆绑资源

### 参考文档（references/）

供深入研究的详细文档：

- **wcag-checklist.md** - 完整的 WCAG 2.1 Level A 与 AA 要求及示例
- **semantic-html.md** - 元素选择指南，何时使用哪个标签
- **aria-patterns.md** - ARIA 角色、状态、属性，以及何时使用
- **focus-management.md** - 焦点顺序、焦点陷阱、焦点恢复模式
- **color-contrast.md** - 对比度要求、测试工具、配色技巧
- **forms-validation.md** - 无障碍表单模式、错误处理、播报

**Claude 何时应加载这些**：
- 用户索取完整 WCAG 检查清单
- 深入某个特定模式（标签页、手风琴等）
- 颜色对比度问题或调色板设计
- 复杂的表单验证场景

### 智能体（agents/）

- **a11y-auditor.md** - 自动化无障碍审计器，检查页面违规项

**何时使用**：请求对现有页面/组件进行无障碍审计。

---

## 进阶主题

### ARIA 实时区域

三种礼貌级别：

```html
<!-- Polite: Wait for screen reader to finish current announcement -->
<div aria-live="polite">New messages: 3</div>

<!-- Assertive: Interrupt immediately -->
<div aria-live="assertive" role="alert">
  Error: Form submission failed
</div>

<!-- Off: Don't announce (default) -->
<div aria-live="off">Loading...</div>
```

**最佳实践：**
- 对非关键更新（通知、计数器）使用 `polite`
- 对错误和关键警报使用 `assertive`
- 使用 `aria-atomic="true"` 在变化时朗读整个区域
- 保持消息简洁且有意义

### SPA 中的焦点管理

React Router 在导航时不会重置焦点——你需要自行处理：

```typescript
function App() {
  const location = useLocation();
  const mainRef = useRef<HTMLElement>(null);

  useEffect(() => {
    // Focus main content on route change
    mainRef.current?.focus();
    // Announce page title to screen readers
    const title = document.title;
    const announcement = document.createElement('div');
    announcement.setAttribute('role', 'status');
    announcement.setAttribute('aria-live', 'polite');
    announcement.textContent = `Navigated to ${title}`;
    document.body.appendChild(announcement);
    setTimeout(() => announcement.remove(), 1000);
  }, [location.pathname]);

  return <main ref={mainRef} tabIndex={-1} id="main-content">...</main>;
}
```

### 无障碍数据表格

```html
<table>
  <caption>Monthly sales by region</caption>
  <thead>
    <tr>
      <th scope="col">Region</th>
      <th scope="col">Q1</th>
      <th scope="col">Q2</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <th scope="row">North</th>
      <td>$10,000</td>
      <td>$12,000</td>
    </tr>
  </tbody>
</table>
```

**关键属性：**
- `<caption>` - 描述表格用途
- `scope="col"` - 标识列标题
- `scope="row"` - 标识行标题
- 为屏幕阅读器将数据单元格与标题关联

---

## 官方文档

- **WCAG 2.1**: https://www.w3.org/WAI/WCAG21/quickref/
- **MDN Accessibility**: https://developer.mozilla.org/en-US/docs/Web/Accessibility
- **ARIA Authoring Practices**: https://www.w3.org/WAI/ARIA/apg/
- **WebAIM**: https://webaim.org/articles/
- **axe DevTools**: https://www.deque.com/axe/devtools/

---

## 故障排查

### 问题：焦点指示器不可见

**症状**：可以 Tab 遍历页面，但看不到焦点所在
**原因**：CSS 移除了轮廓或对比度不足
**解决方案**：
```css
*:focus-visible {
  outline: 2px solid var(--primary);
  outline-offset: 2px;
}
```

### 问题：屏幕阅读器不播报更新

**症状**：动态内容变化但无播报
**原因**：没有 aria-live 区域
**解决方案**：将动态内容包裹在 `<div aria-live="polite">` 中或使用 role="alert"

### 问题：对话框焦点逃逸到背景

**症状**：Tab 键导航到对话框后面的元素
**原因**：没有焦点陷阱
**解决方案**：实现焦点陷阱（见上方模式 1）

### 问题：表单错误未被播报

**症状**：出现可见错误但屏幕阅读器未察觉
**原因**：没有 aria-invalid 或 role="alert"
**解决方案**：使用 aria-invalid + aria-describedby 指向带 role="alert" 的错误消息

---

## 完整配置检查清单

每个页面/组件都使用此清单：

- [ ] 所有交互元素都可通过键盘访问
- [ ] 所有可聚焦元素都有可见焦点指示器
- [ ] 图片有 alt 文本（装饰性图片则为 alt=""）
- [ ] 文本对比度 ≥ 4.5:1（用 axe 或 Lighthouse 测试）
- [ ] 表单输入有关联标签（不仅是占位符）
- [ ] 标题层级合乎逻辑（无跳级）
- [ ] 页面有 `<html lang="en">` 或合适的语言
- [ ] 对话框有焦点陷阱并在关闭时恢复焦点
- [ ] 动态内容使用 aria-live 或 role="alert"
- [ ] 不单独使用颜色传达信息
- [ ] 仅用键盘测试过（无鼠标）
- [ ] 用屏幕阅读器测试过（NVDA 或 VoiceOver）
- [ ] 运行过 axe DevTools 扫描（0 违规）
- [ ] Lighthouse 无障碍评分 ≥ 90

---

**有疑问？遇到问题？**

1. 查看 `references/wcag-checklist.md` 了解完整要求
2. 使用 `/a11y-auditor` 智能体扫描你的页面
3. 运行 axe DevTools 进行自动化测试
4. 用真实的键盘 + 屏幕阅读器测试

---

**标准**：WCAG 2.1 Level AA
**测试工具**：axe DevTools、Lighthouse、NVDA、VoiceOver
**成功标准**：Lighthouse 评分 90 分以上，0 个严重违规
