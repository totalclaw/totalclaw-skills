---
name: mobilerun
description: |
  每当用户想要控制、自动化或与手机交互时加载此技能
  或移动设备。这包括：点击、滑动、打字、截屏、阅读
  屏幕、管理应用程序、在手机或任何形式的手机/移动设备上运行 AI 代理任务
  自动化。当用户提到 Mobilerun、Droidrun 或电话控制时也会加载。
  需要 Mobilerun API 密钥（前缀为 dr_sk_）和连接的设备。
description_en: "Load this skill whenever the user wants to control, automate, or interact with a phone or mobile device. This includes: tapping, swiping, typing, taking screenshots, reading the screen, managing apps, running AI agent tasks on a phone or any form of phone/mobile device automation. Also loads when the user mentions Mobilerun, Droidrun, or phone control. Requires a Mobilerun API key (prefix dr_sk_) and a connected device."
description_ar: "حمّل هذه المهارة كلما أراد المستخدم التحكم في هاتف أو جهاز محمول أو أتمتته أو التفاعل معه. يشمل ذلك: النقر، والتمرير، والكتابة، ولقطات الشاشة، وقراءة الشاشة، وإدارة التطبيقات، وتشغيل مهام وكيل الذكاء الاصطناعي على هاتف أو أي شكل من أشكال أتمتة الهاتف/الجهاز المحمول. تُحمَّل أيضًا عندما يذكر المستخدم Mobilerun أو Droidrun أو التحكم بالهاتف. يتطلب مفتاح Mobilerun API (بادئته dr_sk_) وجهازًا متصلًا."
description_ms: "Muatkan Kemahiran ini atau peranti mudah alih setiap kali pengguna ingin mengawal, mengautomasikan atau berinteraksi dengan telefon. Ini termasuk: mengetik, meleret, menaip, tangkapan skrin, membaca skrin, mengurus aplikasi, menjalankan tugasan ejen AI pada telefon atau mana-mana bentuk telefon/peranti mudah alih automasi. Juga dimuatkan apabila pengguna menyebut Mobilerun, Droidrun atau kawalan telefon. Memerlukan kunci API Mobilerun (berprefiks dr_sk_) dan peranti yang disambungkan."
description_vi: "Tải Kỹ năng này hoặc thiết bị di động bất cứ khi nào người dùng muốn điều khiển, tự động hóa hoặc tương tác với điện thoại. Bao gồm: nhấn, vuốt, gõ, chụp màn hình, đọc màn hình, quản lý ứng dụng, chạy tác vụ đại lý AI trên điện thoại hoặc bất kỳ dạng điện thoại/thiết bị di động nào. Cũng tải khi người dùng nhắc đến Mobilerun, Droidrun hoặc điều khiển điện thoại. Cần khóa API Mobilerun (tiền tố dr_sk_) và thiết bị đã kết nối."
metadata: { "openclaw": { "emoji": "📱", "primaryEnv": "MOBILERUN_API_KEY", "requires": { "env": ["MOBILERUN_API_KEY"], "bins": ["curl"] } } }
---

# Mobilerun

Mobilerun turns your Android phone into a tool that AI can control. Instead of manually tapping through apps, you connect your phone and let an AI agent do it for you -- navigate apps, fill out forms, extract information, automate repetitive tasks, or anything else you'd normally do by hand. It works with your own personal device through a simple app called Droidrun Portal, and everything happens through a straightforward API: take screenshots to see the screen, read the UI tree to understand what's on it, then tap, swipe, and type to interact. No rooting, no emulators, just your real phone controlled remotely.

Base URL: `https://api.mobilerun.ai/v1`
Auth: `Authorization: Bearer <MOBILERUN_API_KEY>`

**Important:** The base domain (`https://api.mobilerun.ai/`) returns 404. You must always include `/v1` in the path. All API calls should be made via `curl`. Example:

```bash
curl -s https://api.mobilerun.ai/v1/devices \
  -H "Authorization: Bearer $MOBILERUN_API_KEY"
```

## Before You Start

The API key (`MOBILERUN_API_KEY`) is already available -- OpenClaw handles credential setup before this skill loads. Do NOT ask the user for an API key. Just use it.

1. **Check for devices:**
   ```bash
   curl -s https://api.mobilerun.ai/v1/devices \
     -H "Authorization: Bearer $MOBILERUN_API_KEY"
   ```
   - `200` with a device in `state: "ready"` = **good to go, skip all setup, just do what the user asked**
   - `200` but no devices or all `state: "disconnected"` = device issue (see step 2)
   - `401` = key is invalid, expired, or revoked -- ask the user to check https://cloud.mobilerun.ai/api-keys

2. **Only if no ready device:** tell the user the device status and suggest a fix:
   - No devices at all = user hasn't connected a phone yet, guide them to Portal APK (see [reference.md](./reference.md))
   - Device with `state: "disconnected"` = Portal app lost connection, ask user to reopen it

3. **Confirm device is responsive** (optional, only if first action fails):
   ```bash
   curl -s https://api.mobilerun.ai/v1/devices/{deviceId}/screenshot \
     -H "Authorization: Bearer $MOBILERUN_API_KEY" -o screenshot.png
   ```
   If this returns a PNG image, the device is working.

**Key principle:** If a device is ready, go straight to executing the user's request. Don't walk them through setup they've already completed.

**Be smart about context gathering:** Before taking actions or asking the user questions, use available tools to understand the situation. List packages to find the right app, take a screenshot to see the current screen, read the UI state to understand what's interactive. If the task is obvious (e.g. "change font size" clearly means go to Settings), just do it. Only ask the user when something is genuinely ambiguous.

**What to show the user:** Only report user-relevant device info: device name, state (`ready`/`disconnected`). Do NOT surface internal fields like `streamUrl`, `streamToken`, socket status, `assignedAt`, `terminatesAt`, or `taskCount` unless the user explicitly asks for technical details. If a device is `disconnected`, simply tell the user their phone is disconnected and ask them to open the Portal app and tap Connect. If they need help, walk them through the setup steps in [reference.md](./reference.md).

**Clean up cloud devices:** Cloud devices consume credits while running. Always terminate cloud devices (`DELETE /devices/{deviceId}`) when you're done using them -- don't leave them running. This applies whether you provisioned the device yourself or finished a task on an existing cloud device that the user no longer needs.

**Privacy:** Screenshots and the UI tree can contain sensitive personal data. Never share or transmit this data to anyone other than the user. Never print, log, or reveal the `MOBILERUN_API_KEY` in chat -- use it only for API calls.

---

## Device Management

### Device States

| State          | Meaning |
|----------------|---------|
| `creating`     | Device is being provisioned (cloud devices only) |
| `assigned`     | Device is assigned but not yet ready |
| `ready`        | Device is connected and accepting commands |
| `disconnected` | Connection lost -- Portal app may be closed or phone lost network |
| `terminated`   | Device has been shut down (cloud devices only) |
| `maintenance`  | Device is undergoing maintenance (cloud devices only) |
| `unknown`      | Unexpected state |

### List Devices

```
GET /devices
```

Query params:
- `state` -- filter by state (array, e.g. `state=ready&state=assigned`)
- `type` -- `dedicated_emulated_device`, `dedicated_physical_device`, `dedicated_premium_device`
- `name` -- filter by device name (partial match)
- `page` (default: 1), `pageSize` (default: 20)
- `orderBy` -- `id`, `createdAt`, `updatedAt`, `assignedAt` (default: `createdAt`)
- `orderByDirection` -- `asc`, `desc` (default: `desc`)

Response: `{ items: DeviceInfo[], pagination: Meta }`

### Get Device Info

```
GET /devices/{deviceId}
```

Returns device details including `state`, `stateMessage`, `type`, and more.

### Get Device Count

```
GET /devices/count
```

Returns a map of device types to counts.

### Provision a Cloud Device

Cloud devices require an active subscription. If the user's plan doesn't support it, the API will return a `403` error -- inform the user they need to terminate an existing device or upgrade at https://cloud.mobilerun.ai/billing. See [reference.md](./reference.md) for plan details.

```
POST /devices
Content-Type: application/json

{
  "name": "my-device",
  "apps": ["com.example.app"]
}
```

Query param:
- `deviceType` -- `dedicated_emulated_device`, `dedicated_physical_device`, `dedicated_premium_device`

After provisioning, wait for it to become ready:

```
GET /devices/{deviceId}/wait
```

This blocks until the device state transitions to `ready`.

**Cloud device workflow:**
1. `POST /devices?deviceType=dedicated_emulated_device` -- provision, returns device in `creating` state
2. `GET /devices/{deviceId}/wait` -- blocks until `ready`
3. Use the `deviceId` for phone control or tasks

**Temporary device for a task:**
When the user wants to run a task but has no ready device, provision a temporary cloud device, run the task on it, then clean up:
1. `POST /devices?deviceType=dedicated_emulated_device` with `{"name": "temp-task-device", "apps": [...]}` -- include any apps the task needs
2. `GET /devices/{deviceId}/wait` -- wait until ready
3. `POST /tasks` with the new `deviceId` -- run the task
4. Monitor via `GET /tasks/{taskId}/status` until the task finishes
5. `DELETE /devices/{deviceId}` -- terminate the device after the task completes (or fails)

Always terminate temporary devices after use -- they consume credits while running.

### Terminate a Cloud Device

```
DELETE /devices/{deviceId}
Content-Type: application/json

{}
```

> Personal devices cannot be terminated via the API. They disconnect when the Portal app is closed.

### Get Device Time

```
GET /devices/{deviceId}/time
```

Returns the current time on the device as a string.

---

## Screen Observation

### Take Screenshot

```
GET /devices/{deviceId}/screenshot
```

Query param: `hideOverlay` (default: `false`)

Returns a **PNG image** as binary data. Use this to see what's currently displayed on screen.

### Get UI State (Accessibility Tree)

```
GET /devices/{deviceId}/ui-state
```

Query param: `filter` (default: `false`) -- set to `true` to filter out non-interactive elements.

Returns an `AndroidState` object with three sections:

#### phone_state

```json
{
  "keyboardVisible": false,
  "packageName": "app.lawnchair",
  "currentApp": "Lawnchair",
  "isEditable": false,
  "focusedElement": {
    "className": "string",
    "resourceId": "string",
    "text": "string"
  }
}
```

- `currentApp` -- human-readable name of the foreground app
- `packageName` -- Android package name of the foreground app
- `keyboardVisible` -- whether the soft keyboard is showing
- `isEditable` -- whether the currently focused element accepts text input
- `focusedElement` -- details about the focused UI element (if any)

#### device_context

```json
{
  "screen_bounds": { "width": 720, "height": 1616 },
  "display_metrics": {
    "density": 1.75,
    "densityDpi": 280,
    "scaledDensity": 1.75,
    "widthPixels": 720,
    "heightPixels": 1616
  },
  "filtering_params": {
    "min_element_size": 5,
    "overlay_offset": 0
  }
}
```

- `screen_bounds` -- the actual screen resolution in pixels. All tap/swipe coordinates use this coordinate space.
- `display_metrics` -- physical display properties (density, DPI)

#### a11y_tree (Accessibility Tree)

A recursive tree of UI elements. Each node has:

```json
{
  "className": "android.widget.TextView",
  "packageName": "app.lawnchair",
  "resourceId": "app.lawnchair:id/search_container",
  "text": "Search",
  "contentDescription": "",
  "boundsInScreen": { "left": 48, "top": 1420, "right": 671, "bottom": 1532 },
  "isClickable": true,
  "isLongClickable": false,
  "isEditable": false,
  "isScrollable": false,
  "isEnabled": true,
  "isVisibleToUser": true,
  "isCheckable": false,
  "isChecked": false,
  "isFocusable": false,
  "isFocused": false,
  "isSelected": false,
  "isPassword": false,
  "hint": "",
  "childCount": 0,
  "children": []
}
```

**Key node fields:**
- `text` -- the visible text on the element
- `contentDescription` -- accessibility label (useful when `text` is empty, e.g. icon buttons)
- `resourceId` -- Android resource ID (e.g. `com.app:id/button_ok`) -- useful for identifying elements
- `boundsInScreen` -- pixel coordinates as `{left, top, right, bottom}`. To tap an element, calculate its center: `x = (left + right) / 2`, `y = (top + bottom) / 2`
- `isClickable` -- whether the element responds to taps
- `isEditable` -- whether the element is a text input field
- `isScrollable` -- whether the element supports scrolling (swipe gestures)
- `children` -- nested child elements (the tree is recursive)

**Example: reading a home screen**
```
FrameLayout (0,0,720,1616)
  ScrollView (0,0,720,1616) [scrollable]
    FrameLayout (14,113,706,326)
      LinearLayout (42,128,706,310) [clickable]
        TextView (42,156,706,198) "Tap to set up"
  View (0,94,720,1574) "Home"
  TextView (14,1222,187,1422) "Phone" [clickable]
  TextView (187,1222,360,1422) "Contacts" [clickable]
  TextView (360,1222,533,1422) "Files" [clickable]
  TextView (533,1222,706,1422) "Chrome" [clickable]
  FrameLayout (48,1420,671,1532) "Search" [clickable]
```

To tap "Chrome": bounds are (533,1222,706,1422), so tap at x=(533+706)/2=619, y=(1222+1422)/2=1322.

Use `filter=true` for a cleaner tree focused on actionable elements (filters out non-interactive containers).

---

## Device Actions

All action endpoints take a `deviceId` path parameter.

### Tap

```
POST /devices/{deviceId}/tap
Content-Type: application/json

{ "x": 540, "y": 960 }
```

Taps at pixel coordinates. Use the `screen_bounds` from UI state and element bounds from the a11y tree to calculate where to tap.

### Swipe

```
POST /devices/{deviceId}/swipe
Content-Type: application/json

{
  "startX": 540,
  "startY": 1200,
  "endX": 540,
  "endY": 400,
  "duration": 300
}
```

`duration` is in milliseconds (minimum: 10). Common patterns:
- **Scroll down**: swipe from bottom to top (high startY -> low endY)
- **Scroll up**: swipe from top to bottom
- **Swipe left/right**: adjust X coordinates, keep Y similar

### Global Actions

```
POST /devices/{deviceId}/global
Content-Type: application/json

{ "action": 2 }
```

| Action code | Button  |
|-------------|---------|
| `1`         | BACK    |
| `2`         | HOME    |
| `3`         | RECENT  |

### Type Text

```
POST /devices/{deviceId}/keyboard
Content-Type: application/json

{ "text": "Hello world", "clear": false }
```

Types text into the currently focused input field.
- `clear: true` -- clears the field before typing
- Make sure an input field is focused first (check `phone_state.isEditable`)
- If the keyboard isn't visible, you may need to tap on an input field first

### Press Key

```
PUT /devices/{deviceId}/keyboard
Content-Type: application/json

{ "key": 66 }
```

Sends an Android keycode. Only text-input-related keycodes are supported.

| Keycode | Key |
|---------|-----|
| `4`   | BACK |
| `61`  | TAB |
| `66`  | ENTER |
| `67`  | DEL (backspace) |
| `112` | FORWARD_DEL (delete) |

For system navigation (home, back, recent), use `POST /devices/{id}/global` instead.

### Clear Input

```
DELETE /devices/{deviceId}/keyboard
```

Clears the currently focused input field.

---

## App Management

### List Installed Apps

```
GET /devices/{deviceId}/apps
```

Query param: `includeSystemApps` (default: `false`)

Returns an array of `AppInfo`:
```json
{
  "packageName": "com.example.app",
  "label": "Example App",
  "versionName": "1.2.3",
  "versionCode": 123,
  "isSystemApp": false
}
```

### List Package Names

```
GET /devices/{deviceId}/packages
```

Query param: `includeSystemPackages` (default: `false`)

Returns a string array of package names. Lighter than the full app list.

### Install App

```
POST /devices/{deviceId}/apps
Content-Type: application/json

{ "packageName": "com.example.app" }
```

Installs an app from the Mobilerun app library (not the Play Store directly).
Takes a couple of minutes and there's no status endpoint -- you'd have to poll `GET /devices/{id}/apps` to confirm.

**Prefer manually installing via Play Store instead.** Open the Play Store app on the device, search for the app, and tap install -- this is faster and more reliable. Only use this API endpoint if the user explicitly asks for it.

> On personal devices, this endpoint may fail because Android blocks app installations from unknown sources by default.

### Start App

```
PUT /devices/{deviceId}/apps/{packageName}
Content-Type: application/json

{}
```

Optional body: `{ "activity": "com.example.app.MainActivity" }` -- to launch a specific activity.
Usually omitting activity is fine; it launches the default/main activity.

### Stop App

```
PATCH /devices/{deviceId}/apps/{packageName}
Content-Type: application/json

{}
```

### Uninstall App

```
DELETE /devices/{deviceId}/apps/{packageName}
Content-Type: application/json

{}
```

---

## App Library (Upload & Manage APKs)

The app library stores APKs that can be pre-installed on cloud devices. Only one app per package name is allowed -- to update an app, delete the existing one first, then re-upload.

### List Apps in Library

```
GET /apps
```

Query params:
- `page` (default: 1), `pageSize` (default: 10)
- `source` -- `all`, `uploaded`, `store`, `queued` (default: `all`)
- `query` -- search by name
- `sortBy` -- `createdAt`, `name` (default: `createdAt`)
- `order` -- `asc`, `desc` (default: `desc`)

### Get App by ID

```
GET /apps/{id}
```

### Upload an APK

Uploading is a 3-step process:

**Step 1: Create signed upload URL**

```
POST /apps/create-signed-upload-url
Content-Type: application/json

{
  "displayName": "My App",
  "packageName": "com.example.myapp",
  "versionName": "1.0.0",
  "versionCode": 1,
  "targetSdk": 34,
  "sizeBytes": 5242880,
  "files": [
    { "fileName": "base.apk", "contentType": "application/vnd.android.package-archive" }
  ],
  "country": "US"
}
```

Required: `displayName`, `packageName`, `versionName`, `versionCode`, `targetSdk`, `sizeBytes`, `files`
Optional: `description`, `iconURL`, `developerName`, `categoryName`, `ratingScore`, `ratingCount`

Returns the app `id` and pre-signed R2 upload URLs for each file.

**Step 2: Upload the APK file(s)**

Upload each file directly to its pre-signed R2 URL using a PUT request.

**Step 3: Confirm the upload**

```
POST /apps/{id}/confirm-upload
```

Verifies the file exists in R2 and sets the app status to `available`.

If the upload failed, mark it:

```
POST /apps/{id}/mark-failed
```

### Delete an App

```
DELETE /apps/{id}
```

Removes the app from R2 storage and the database. Use this before re-uploading an app with the same package name.

### Re-uploading an App

Only one app per package name is allowed. To update:
1. Find the existing app: `GET /apps?query=com.example.myapp`
2. Delete it: `DELETE /apps/{id}`
3. Upload the new version using the 3-step upload flow above

---

## Tasks (AI Agent)

Instead of controlling a phone step-by-step, you can submit a natural language goal and let Mobilerun's AI agent execute it autonomously on the device with its own screen analysis, observe-act loop, and error recovery.

Tasks require a paid subscription with credits. If the user doesn't have an active plan, the API will return an error -- let them know they need a subscription at https://cloud.mobilerun.ai/billing. See [reference.md](./reference.md) for plan and credit details.

### Run a Task

```
POST /tasks
Content-Type: application/json

{
  "task": "Open Chrome and search for weather",
  "deviceId": "uuid-of-device",
  "llmModel": "google/gemini-3.1-flash-lite-preview"
}
```

**Required fields:**
- `task` -- natural language description of what to do (min 1 char)
- `deviceId` -- UUID of the device to run on. Must be a device in `ready` state.

**Optional fields:**
- `llmModel` -- which model to use (default: `google/gemini-3.1-flash-lite-preview`, see `GET /models` for available models)
- `apps` -- list of app package names to pre-install
- `credentials` -- list of `{ packageName, credentialNames[] }` for app logins
- `maxSteps` -- max agent steps (default: 100)
- `reasoning` -- enable reasoning/thinking (default: true). **Always set to `false`** unless the user explicitly requests it.
- `vision` -- enable vision/screenshot analysis (default: false)
- `temperature` -- LLM temperature (default: 0.5)
- `executionTimeout` -- timeout in seconds (default: 1000)
- `outputSchema` -- JSON schema for structured output (nullable). Only use when the user explicitly asks for structured/formatted data. When set, the agent returns its result as a JSON object matching the schema in the task's `output` field.
- `vpnCountry` -- route through VPN in a specific country: `US`, `BR`, `FR`, `DE`, `IN`, `JP`, `KR`, `ZA`. Only use if the task specifically requires a certain region. VPN adds latency -- avoid unless needed.

Returns:
```json
{
  "id": "uuid",
  "streamUrl": "string"
}
```

### Writing Task Prompts

You don't see the phone screen -- the agent on the device does. Write prompts that describe **what to achieve**, not how to navigate the UI. The on-device agent will figure out the taps, swipes, and navigation itself.

**Don't assume the UI -- describe the goal:**
- Bad: `"Tap the three dots menu in the top right, then tap Settings, scroll down and tap the Dark Mode toggle"`
- Good: `"Open Settings in the Chrome app and enable Dark Mode"`
- You don't know what the screen looks like. The on-device agent can see it -- let it handle the navigation.

**Be specific about the important details:**
- Name the exact app (not "the browser" -- say "Chrome")
- Specify exact text to type or send
- Say what counts as success
- Name the person, contact, or item to find

**Examples by task type:**

Simple action:
```
"Open the Settings app, go to Display, and enable Dark Mode"
```

Multi-step with messaging:
```
"Open WhatsApp, find the conversation with John Smith, and send: Running 10 minutes late, sorry!"
```

Information extraction:
```
"Open Chrome, go to amazon.com, search for 'wireless headphones', and report back the name and price of the top 3 results"
```

Form filling:
```
"Open Chrome, go to docs.google.com/forms/d/abc123, and fill in the form with: Name = Sarah Connor, Email = sarah@example.com, Department = Engineering. Then submit the form."
```

App configuration:
```
"Open Spotify, go to Settings, turn off Autoplay, set Audio Quality to Very High, and disable Canvas"
```

Verification / checking:
```
"Open Gmail, check if there are any unread emails from support@stripe.com in the last 24 hours, and tell me the subject lines"
```

Multi-app workflow:
```
"Open Google Maps, search for 'Italian restaurants near me', find the highest rated one that's currently open, then open Chrome and search for that restaurant's menu"
```

**Break down complex goals -- tell the agent what you want, not the steps:**
- Bad: `"Order me an Uber to work"`
- Good: `"Open the Uber app, set the destination to 123 Main Street, select UberX, and stop before confirming the ride so I can review the price"`

**Include safety conditions when appropriate:**
- `"If the app asks for login, stop and tell me"`
- `"If the price is over $50, don't purchase -- just report the price"`

### Check Task Status

```
GET /tasks/{task_id}/status
```

Use this to monitor task progress:

```json
{
  "status": "running",
  "succeeded": null,
  "message": null,
  "output": null,
  "steps": 5,
  "lastResponse": { "event": "ManagerPlanEvent", "data": { ... } }
}
```

- **While running:** `lastResponse` contains the agent's latest thinking, plan, and actions. Check this to understand what the agent is doing and where it's up to.
- **When finished:** `status` is `completed` or `failed`, `message` has the final answer or failure reason, `succeeded` is `true`/`false`, `lastResponse` is `null`.
- **Statuses:** `created`, `running`, `paused`, `completed`, `failed`, `cancelled`

### Monitoring a Running Task

After creating a task, follow this pattern:

1. **Immediately** tell the user the task is running (task ID, what it's doing).
2. **After 5 seconds** -- do the first status check. This catches quick tasks and confirms the agent started.
3. **After 30 seconds** -- check again if still running.
4. **Subsequent checks** -- use your judgement on the interval based on:
   - **Task complexity** -- a simple "open Chrome" task finishes fast; a multi-app workflow takes longer, so space out checks accordingly.
   - **Progress** -- if steps are increasing and `lastResponse` is changing, the agent is working well; you can wait longer between checks. If the step count and `lastResponse` haven't changed, the agent may be stuck; check sooner and consider warning the user.
   - **Time elapsed** -- the longer a task has been running successfully, the more you can trust it and wait between checks.

**At each check:**
- Report to the user what the agent is doing (from `lastResponse` -- its current plan, thinking, what step it's on).
- Optionally take a screenshot (`GET /devices/{id}/screenshot`) to show the user what's on screen.
- Optionally read the UI state (`GET /devices/{id}/ui-state`) for more context.
- Give the user a meaningful update, not just "still running" -- e.g. "The agent is on step 8, currently in the Settings app looking for display options."

**When the task finishes:**
- Report the result (`message`, `succeeded`, `output`).
- If the task failed unexpectedly, auto-submit feedback (see Feedback section).

**If the agent seems stuck:**
- Send a message via `POST /tasks/{id}/message` to nudge it in the right direction.
- Let the user know and ask if they want to steer it or cancel.

### Send Message to Task

```
POST /tasks/{task_id}/message
Content-Type: application/json

{ "message": "Actually, search for 'weather in London' instead" }
```

Send instructions to steer a running agent task. Use this to correct the agent, provide additional context, or change direction mid-task. The message is queued and delivered to the agent at the next step.

### Cancel Task

```
POST /tasks/{task_id}/cancel
```

### Get Task Details

```
GET /tasks/{task_id}
```

Returns the full task object including configuration, status, and trajectory.

### List Tasks

```
GET /tasks
```

Query params:
- `status` -- `created`, `running`, `paused`, `completed`, `failed`, `cancelled`
- `orderBy` -- `id`, `createdAt`, `finishedAt`, `status` (default: `createdAt`)
- `orderByDirection` -- `asc`, `desc` (default: `desc`)
- `query` -- search in task description (max 128 chars)
- `page` (default: 1), `pageSize` (default: 20, max: 100)

### Task Screenshots & UI States

```
GET /tasks/{task_id}/screenshots         -- list all screenshot URLs
GET /tasks/{task_id}/screenshots/{index}  -- get screenshot at index
GET /tasks/{task_id}/ui_states            -- list all UI state URLs
GET /tasks/{task_id}/ui_states/{index}    -- get UI state at index
```

### Get Task Trajectory

```
GET /tasks/{task_id}/trajectory
```

Returns the full history of events from the task execution.

### Available LLM Models

```
GET /models
```

Returns the list of models available for tasks. Default: `google/gemini-3.1-flash-lite-preview`.

### List Tasks for a Device

```
GET /devices/{deviceId}/tasks
```

Query params: `page`, `pageSize`, `orderBy`, `orderByDirection`

---

## Feedback

Submit feedback to help improve the Mobilerun platform. This is important for identifying bugs and improving agent performance.

**When to auto-submit feedback:**
- When a task fails unexpectedly
- When the agent behaves incorrectly or produces wrong results
- When API errors occur that seem like platform bugs
- Include the `taskId`, error details, and what happened

**When the user asks to submit feedback:**
- Ask for a few details (what happened, what they expected) but don't push hard
- If they don't want to elaborate, just submit with whatever details you have

```
POST /feedback
Content-Type: application/json

{
  "title": "Task failed unexpectedly",
  "feedback": "The agent got stuck on the login screen and timed out after 50 steps.",
  "rating": 2,
  "taskId": "uuid-of-related-task"
}
```

**Required fields:**
- `title` -- short summary (3-100 chars)
- `feedback` -- detailed description (10-4000 chars)
- `rating` -- 1 to 5

**Optional fields:**
- `taskId` -- UUID of a related task

| Status | Meaning |
|--------|---------|
| `201` | Feedback submitted |
| `400` | Validation error |
| `401` | Invalid or missing API key |
| `429` | Rate limited -- 15/day cap reached |

---

## Common Patterns

**Observe-Act Loop:**
Most phone control tasks follow this cycle:
1. Take a screenshot and/or read the UI state
2. Decide what action to perform
3. Execute the action (tap, type, swipe, etc.)
4. Observe again to verify the result
5. Repeat

**Finding tap coordinates:**
Use `GET /devices/{id}/ui-state?filter=true` to get the accessibility tree with element bounds, then calculate the center of the target element: `x = (left + right) / 2`, `y = (top + bottom) / 2`.

**When an action doesn't work:**
- Take a screenshot and re-read the UI state -- the screen may have changed or your tap coordinates may have been off.
- If an element isn't visible, try scrolling (swipe up/down) to reveal it.
- If a tap didn't register, recalculate coordinates from the latest UI state and try again.
- If the app is unresponsive, try pressing HOME and reopening the app.
- If you're stuck after 2-3 attempts, tell the user what's happening and ask how to proceed.

**Typing into a field:**
1. Check `phone_state.isEditable` -- if false, tap the input field first
2. Optionally clear existing text with `clear: true`
3. Send the text via `POST /devices/{id}/keyboard`

## Two Ways to Control a Device

You have **two approaches** -- choose based on the task:

1. **Direct control** -- You drive the device step-by-step: screenshot, tap, swipe, type. Best for simple, quick actions on a single device.

2. **Mobilerun Agent** -- Submit a natural language goal via `POST /tasks` and the agent executes it autonomously. Best for complex or multi-step tasks. Monitor progress with `GET /tasks/{id}/status` and steer with `POST /tasks/{id}/message`. Requires credits (paid plan).

**When to use the Mobilerun Agent:**
- When the task is complex or spans multiple screens/apps
- When the user asks about approaches or alternatives
- When direct control isn't producing good results
- **When managing multiple devices** -- always use tasks for multi-device scenarios. Direct control is sequential (one action at a time on one device), so controlling multiple devices by hand is too slow. Submit a task to each device and monitor them in parallel.

**Breaking big goals into sub-tasks:**
If a goal is too complex for a single task (many steps, multiple apps, high chance of failure), break it into smaller sequential sub-tasks:
1. Split the goal into clear, self-contained sub-goals
2. Submit the first sub-task via `POST /tasks`
3. Wait for it to complete, check the result
4. If it succeeded, submit the next sub-task (the device is already in the right state from the previous task)
5. Repeat until done

Example: "Order groceries from the Instacart app" could be:
1. `"Open Instacart and search for 'organic bananas', add the first result to cart"`
2. `"Search for 'whole milk', add the first result to cart"`
3. `"Go to cart and report back the total price -- do not checkout"`

This gives you checkpoints between steps, lets you steer or abort early, and keeps each task focused so the agent is less likely to get lost.

**Combining both approaches:**
You can mix direct control and tasks in the same workflow:
- Use direct control to quickly set something up (open the right app, navigate to a screen), then launch a task for the complex part.
- Let a task do the heavy lifting, then use direct control for a precise final action (e.g. verify a specific element on screen).
- Use direct control for a quick check (screenshot to see what's on screen), then decide whether to handle it manually or submit a task.

Only suggest tools and approaches available through this skill -- do not recommend external tools like ADB, scrcpy, Appium, Tasker, etc.

---

## Error Handling

All API errors follow this format:

```json
{
  "title": "Unauthorized",
  "status": 401,
  "detail": "Invalid API key.",
  "errors": []
}
```

| Error | Likely cause | What to do |
|-------|-------------|------------|
| `401` | Invalid or expired API key | Ask user to verify key at https://cloud.mobilerun.ai/api-keys |
| `402` on `POST /tasks` | Insufficient credits | User needs to add credits or upgrade plan |
| `403` with "limit reached" | Plan limit hit (max concurrent devices) | User needs to terminate a device or upgrade |
| `404` / `500` on device action | Device not found or invalid ID | Verify device ID, re-list devices |
| Empty device list | No device connected | Guide user to connect via Portal APK (see [reference.md](./reference.md)) |
| Device `disconnected` | Portal app closed or phone lost network | Ask user to check phone and reopen Portal |
| Billing/plan error on `POST /devices` | Free plan, cloud devices need subscription | Tell user to check plans at https://cloud.mobilerun.ai/billing |
| Action fails on valid device | Device may be busy, locked, or unresponsive | Try taking a screenshot first to check state |

---

## 中文说明

# Mobilerun

Mobilerun 将你的 Android 手机变成一个可由 AI 控制的工具。无需手动在各个应用之间点击，你只需连接手机，让 AI 代理替你操作——导航应用、填写表单、提取信息、自动化重复性任务，或任何你平常会手动完成的事情。它通过一个名为 Droidrun Portal 的简单应用在你自己的个人设备上工作，一切都通过一套直观的 API 进行：截屏以查看屏幕、读取 UI 树以理解屏幕上的内容，然后通过点击、滑动和打字进行交互。无需 root、无需模拟器，只需远程控制你真实的手机。

Base URL：`https://api.mobilerun.ai/v1`
Auth：`Authorization: Bearer <MOBILERUN_API_KEY>`

**重要：** 基础域名（`https://api.mobilerun.ai/`）返回 404。你必须始终在路径中包含 `/v1`。所有 API 调用都应通过 `curl` 发起。示例：

```bash
curl -s https://api.mobilerun.ai/v1/devices \
  -H "Authorization: Bearer $MOBILERUN_API_KEY"
```

## 开始之前

API 密钥（`MOBILERUN_API_KEY`）已经可用——OpenClaw 会在此技能加载之前处理好凭据设置。不要向用户索要 API 密钥。直接使用即可。

1. **检查设备：**
   ```bash
   curl -s https://api.mobilerun.ai/v1/devices \
     -H "Authorization: Bearer $MOBILERUN_API_KEY"
   ```
   - `200` 且有设备处于 `state: "ready"` = **可以开始，跳过所有设置，直接执行用户要求的操作**
   - `200` 但没有设备或全部为 `state: "disconnected"` = 设备问题（见步骤 2）
   - `401` = 密钥无效、已过期或已撤销——请用户在 https://cloud.mobilerun.ai/api-keys 检查

2. **仅当没有 ready 设备时：** 告知用户设备状态并建议修复方法：
   - 完全没有设备 = 用户尚未连接手机，引导他们使用 Portal APK（见 [reference.md](./reference.md)）
   - 设备处于 `state: "disconnected"` = Portal 应用失去连接，请用户重新打开它

3. **确认设备有响应**（可选，仅当首次操作失败时）：
   ```bash
   curl -s https://api.mobilerun.ai/v1/devices/{deviceId}/screenshot \
     -H "Authorization: Bearer $MOBILERUN_API_KEY" -o screenshot.png
   ```
   如果返回 PNG 图像，则设备正常工作。

**关键原则：** 如果设备处于 ready 状态，直接执行用户的请求。不要带用户重复他们已经完成的设置步骤。

**聪明地收集上下文：** 在采取行动或向用户提问之前，使用可用工具理解当前情况。列出软件包以找到合适的应用、截屏以查看当前屏幕、读取 UI 状态以了解哪些元素可交互。如果任务显而易见（例如"更改字体大小"显然意味着进入设置），就直接去做。只在确实存在歧义时才询问用户。

**向用户展示什么：** 只报告与用户相关的设备信息：设备名称、状态（`ready`/`disconnected`）。不要暴露内部字段，如 `streamUrl`、`streamToken`、socket 状态、`assignedAt`、`terminatesAt` 或 `taskCount`，除非用户明确要求技术细节。如果设备处于 `disconnected` 状态，只需告诉用户他们的手机已断开连接，并请他们打开 Portal 应用并点击 Connect。如果他们需要帮助，按照 [reference.md](./reference.md) 中的设置步骤引导他们。

**清理云设备：** 云设备在运行时会消耗积分。使用完后务必终止云设备（`DELETE /devices/{deviceId}`）——不要让它们一直运行。无论是你自己预配的设备，还是在用户不再需要的现有云设备上完成了任务，都适用此规则。

**隐私：** 截图和 UI 树可能包含敏感的个人数据。切勿将这些数据分享或传输给用户以外的任何人。切勿在聊天中打印、记录或泄露 `MOBILERUN_API_KEY`——仅将其用于 API 调用。

---

## 设备管理

### 设备状态

| 状态           | 含义 |
|----------------|---------|
| `creating`     | 设备正在预配中（仅限云设备） |
| `assigned`     | 设备已分配但尚未就绪 |
| `ready`        | 设备已连接并接受命令 |
| `disconnected` | 连接丢失——Portal 应用可能已关闭或手机失去网络 |
| `terminated`   | 设备已关闭（仅限云设备） |
| `maintenance`  | 设备正在维护中（仅限云设备） |
| `unknown`      | 意外状态 |

### 列出设备

```
GET /devices
```

查询参数：
- `state` -- 按状态过滤（数组，例如 `state=ready&state=assigned`）
- `type` -- `dedicated_emulated_device`、`dedicated_physical_device`、`dedicated_premium_device`
- `name` -- 按设备名称过滤（部分匹配）
- `page`（默认：1）、`pageSize`（默认：20）
- `orderBy` -- `id`、`createdAt`、`updatedAt`、`assignedAt`（默认：`createdAt`）
- `orderByDirection` -- `asc`、`desc`（默认：`desc`）

响应：`{ items: DeviceInfo[], pagination: Meta }`

### 获取设备信息

```
GET /devices/{deviceId}
```

返回设备详情，包括 `state`、`stateMessage`、`type` 等。

### 获取设备数量

```
GET /devices/count
```

返回设备类型到数量的映射。

### 预配云设备

云设备需要有效订阅。如果用户的套餐不支持，API 将返回 `403` 错误——告知用户他们需要终止现有设备或在 https://cloud.mobilerun.ai/billing 升级。套餐详情见 [reference.md](./reference.md)。

```
POST /devices
Content-Type: application/json

{
  "name": "my-device",
  "apps": ["com.example.app"]
}
```

查询参数：
- `deviceType` -- `dedicated_emulated_device`、`dedicated_physical_device`、`dedicated_premium_device`

预配后，等待其变为就绪：

```
GET /devices/{deviceId}/wait
```

这会一直阻塞，直到设备状态转换为 `ready`。

**云设备工作流程：**
1. `POST /devices?deviceType=dedicated_emulated_device` -- 预配，返回处于 `creating` 状态的设备
2. `GET /devices/{deviceId}/wait` -- 阻塞直到 `ready`
3. 使用 `deviceId` 进行手机控制或任务

**用于任务的临时设备：**
当用户想运行任务但没有 ready 设备时，预配一个临时云设备，在其上运行任务，然后清理：
1. `POST /devices?deviceType=dedicated_emulated_device`，带 `{"name": "temp-task-device", "apps": [...]}` -- 包含任务所需的任何应用
2. `GET /devices/{deviceId}/wait` -- 等待直到就绪
3. `POST /tasks`，使用新的 `deviceId` -- 运行任务
4. 通过 `GET /tasks/{taskId}/status` 监控，直到任务完成
5. `DELETE /devices/{deviceId}` -- 任务完成（或失败）后终止设备

使用后务必终止临时设备——它们在运行时会消耗积分。

### 终止云设备

```
DELETE /devices/{deviceId}
Content-Type: application/json

{}
```

> 个人设备无法通过 API 终止。它们会在 Portal 应用关闭时断开连接。

### 获取设备时间

```
GET /devices/{deviceId}/time
```

以字符串形式返回设备上的当前时间。

---

## 屏幕观察

### 截屏

```
GET /devices/{deviceId}/screenshot
```

查询参数：`hideOverlay`（默认：`false`）

以二进制数据形式返回 **PNG 图像**。用它查看当前屏幕上显示的内容。

### 获取 UI 状态（无障碍树）

```
GET /devices/{deviceId}/ui-state
```

查询参数：`filter`（默认：`false`）-- 设为 `true` 可过滤掉非交互元素。

返回一个包含三个部分的 `AndroidState` 对象：

#### phone_state

```json
{
  "keyboardVisible": false,
  "packageName": "app.lawnchair",
  "currentApp": "Lawnchair",
  "isEditable": false,
  "focusedElement": {
    "className": "string",
    "resourceId": "string",
    "text": "string"
  }
}
```

- `currentApp` -- 前台应用的可读名称
- `packageName` -- 前台应用的 Android 包名
- `keyboardVisible` -- 软键盘是否正在显示
- `isEditable` -- 当前聚焦的元素是否接受文本输入
- `focusedElement` -- 聚焦的 UI 元素的详情（如有）

#### device_context

```json
{
  "screen_bounds": { "width": 720, "height": 1616 },
  "display_metrics": {
    "density": 1.75,
    "densityDpi": 280,
    "scaledDensity": 1.75,
    "widthPixels": 720,
    "heightPixels": 1616
  },
  "filtering_params": {
    "min_element_size": 5,
    "overlay_offset": 0
  }
}
```

- `screen_bounds` -- 以像素为单位的实际屏幕分辨率。所有点击/滑动坐标都使用此坐标空间。
- `display_metrics` -- 物理显示属性（密度、DPI）

#### a11y_tree（无障碍树）

UI 元素的递归树。每个节点包含：

```json
{
  "className": "android.widget.TextView",
  "packageName": "app.lawnchair",
  "resourceId": "app.lawnchair:id/search_container",
  "text": "Search",
  "contentDescription": "",
  "boundsInScreen": { "left": 48, "top": 1420, "right": 671, "bottom": 1532 },
  "isClickable": true,
  "isLongClickable": false,
  "isEditable": false,
  "isScrollable": false,
  "isEnabled": true,
  "isVisibleToUser": true,
  "isCheckable": false,
  "isChecked": false,
  "isFocusable": false,
  "isFocused": false,
  "isSelected": false,
  "isPassword": false,
  "hint": "",
  "childCount": 0,
  "children": []
}
```

**关键节点字段：**
- `text` -- 元素上的可见文本
- `contentDescription` -- 无障碍标签（当 `text` 为空时有用，例如图标按钮）
- `resourceId` -- Android 资源 ID（例如 `com.app:id/button_ok`）-- 用于识别元素
- `boundsInScreen` -- 以 `{left, top, right, bottom}` 表示的像素坐标。要点击某个元素，计算其中心：`x = (left + right) / 2`，`y = (top + bottom) / 2`
- `isClickable` -- 元素是否响应点击
- `isEditable` -- 元素是否为文本输入框
- `isScrollable` -- 元素是否支持滚动（滑动手势）
- `children` -- 嵌套的子元素（树是递归的）

**示例：读取主屏幕**
```
FrameLayout (0,0,720,1616)
  ScrollView (0,0,720,1616) [scrollable]
    FrameLayout (14,113,706,326)
      LinearLayout (42,128,706,310) [clickable]
        TextView (42,156,706,198) "Tap to set up"
  View (0,94,720,1574) "Home"
  TextView (14,1222,187,1422) "Phone" [clickable]
  TextView (187,1222,360,1422) "Contacts" [clickable]
  TextView (360,1222,533,1422) "Files" [clickable]
  TextView (533,1222,706,1422) "Chrome" [clickable]
  FrameLayout (48,1420,671,1532) "Search" [clickable]
```

要点击 "Chrome"：bounds 为 (533,1222,706,1422)，因此点击 x=(533+706)/2=619，y=(1222+1422)/2=1322。

使用 `filter=true` 可获得更简洁、聚焦于可操作元素的树（过滤掉非交互容器）。

---

## 设备操作

所有操作端点都接受一个 `deviceId` 路径参数。

### 点击

```
POST /devices/{deviceId}/tap
Content-Type: application/json

{ "x": 540, "y": 960 }
```

在像素坐标处点击。使用 UI 状态中的 `screen_bounds` 和 a11y 树中的元素 bounds 来计算点击位置。

### 滑动

```
POST /devices/{deviceId}/swipe
Content-Type: application/json

{
  "startX": 540,
  "startY": 1200,
  "endX": 540,
  "endY": 400,
  "duration": 300
}
```

`duration` 以毫秒为单位（最小：10）。常见模式：
- **向下滚动**：从底部滑到顶部（高 startY -> 低 endY）
- **向上滚动**：从顶部滑到底部
- **左/右滑动**：调整 X 坐标，保持 Y 相近

### 全局操作

```
POST /devices/{deviceId}/global
Content-Type: application/json

{ "action": 2 }
```

| 操作码 | 按钮  |
|-------------|---------|
| `1`         | BACK    |
| `2`         | HOME    |
| `3`         | RECENT  |

### 输入文本

```
POST /devices/{deviceId}/keyboard
Content-Type: application/json

{ "text": "Hello world", "clear": false }
```

将文本输入到当前聚焦的输入框中。
- `clear: true` -- 在输入前清空字段
- 确保先聚焦某个输入框（检查 `phone_state.isEditable`）
- 如果键盘不可见，你可能需要先点击输入框

### 按键

```
PUT /devices/{deviceId}/keyboard
Content-Type: application/json

{ "key": 66 }
```

发送 Android 键码。仅支持与文本输入相关的键码。

| 键码 | 按键 |
|---------|-----|
| `4`   | BACK |
| `61`  | TAB |
| `66`  | ENTER |
| `67`  | DEL (backspace) |
| `112` | FORWARD_DEL (delete) |

对于系统导航（home、back、recent），请改用 `POST /devices/{id}/global`。

### 清空输入

```
DELETE /devices/{deviceId}/keyboard
```

清空当前聚焦的输入框。

---

## 应用管理

### 列出已安装的应用

```
GET /devices/{deviceId}/apps
```

查询参数：`includeSystemApps`（默认：`false`）

返回 `AppInfo` 数组：
```json
{
  "packageName": "com.example.app",
  "label": "Example App",
  "versionName": "1.2.3",
  "versionCode": 123,
  "isSystemApp": false
}
```

### 列出包名

```
GET /devices/{deviceId}/packages
```

查询参数：`includeSystemPackages`（默认：`false`）

返回包名的字符串数组。比完整应用列表更轻量。

### 安装应用

```
POST /devices/{deviceId}/apps
Content-Type: application/json

{ "packageName": "com.example.app" }
```

从 Mobilerun 应用库安装应用（不是直接从 Play Store）。
需要几分钟，且没有状态端点——你必须轮询 `GET /devices/{id}/apps` 来确认。

**建议改为通过 Play Store 手动安装。** 在设备上打开 Play Store 应用，搜索该应用，然后点击安装——这样更快更可靠。仅在用户明确要求时才使用此 API 端点。

> 在个人设备上，此端点可能会失败，因为 Android 默认阻止从未知来源安装应用。

### 启动应用

```
PUT /devices/{deviceId}/apps/{packageName}
Content-Type: application/json

{}
```

可选请求体：`{ "activity": "com.example.app.MainActivity" }` -- 用于启动特定的 activity。
通常省略 activity 即可；它会启动默认/主 activity。

### 停止应用

```
PATCH /devices/{deviceId}/apps/{packageName}
Content-Type: application/json

{}
```

### 卸载应用

```
DELETE /devices/{deviceId}/apps/{packageName}
Content-Type: application/json

{}
```

---

## 应用库（上传与管理 APK）

应用库存储可预装到云设备上的 APK。每个包名只允许一个应用——要更新应用，请先删除现有的，然后重新上传。

### 列出库中的应用

```
GET /apps
```

查询参数：
- `page`（默认：1）、`pageSize`（默认：10）
- `source` -- `all`、`uploaded`、`store`、`queued`（默认：`all`）
- `query` -- 按名称搜索
- `sortBy` -- `createdAt`、`name`（默认：`createdAt`）
- `order` -- `asc`、`desc`（默认：`desc`）

### 按 ID 获取应用

```
GET /apps/{id}
```

### 上传 APK

上传是一个 3 步流程：

**步骤 1：创建签名上传 URL**

```
POST /apps/create-signed-upload-url
Content-Type: application/json

{
  "displayName": "My App",
  "packageName": "com.example.myapp",
  "versionName": "1.0.0",
  "versionCode": 1,
  "targetSdk": 34,
  "sizeBytes": 5242880,
  "files": [
    { "fileName": "base.apk", "contentType": "application/vnd.android.package-archive" }
  ],
  "country": "US"
}
```

必填：`displayName`、`packageName`、`versionName`、`versionCode`、`targetSdk`、`sizeBytes`、`files`
可选：`description`、`iconURL`、`developerName`、`categoryName`、`ratingScore`、`ratingCount`

返回应用 `id` 和每个文件的预签名 R2 上传 URL。

**步骤 2：上传 APK 文件**

使用 PUT 请求将每个文件直接上传到其预签名的 R2 URL。

**步骤 3：确认上传**

```
POST /apps/{id}/confirm-upload
```

验证文件已存在于 R2 中，并将应用状态设为 `available`。

如果上传失败，标记它：

```
POST /apps/{id}/mark-failed
```

### 删除应用

```
DELETE /apps/{id}
```

从 R2 存储和数据库中移除应用。在用相同包名重新上传应用之前使用此操作。

### 重新上传应用

每个包名只允许一个应用。要更新：
1. 找到现有应用：`GET /apps?query=com.example.myapp`
2. 删除它：`DELETE /apps/{id}`
3. 使用上述 3 步上传流程上传新版本

---

## 任务（AI 代理）

你可以提交一个自然语言目标，让 Mobilerun 的 AI 代理在设备上自主执行，而无需逐步控制手机。它有自己的屏幕分析、观察-行动循环和错误恢复机制。

任务需要带积分的付费订阅。如果用户没有有效套餐，API 将返回错误——告知他们需要在 https://cloud.mobilerun.ai/billing 订阅。套餐和积分详情见 [reference.md](./reference.md)。

### 运行任务

```
POST /tasks
Content-Type: application/json

{
  "task": "Open Chrome and search for weather",
  "deviceId": "uuid-of-device",
  "llmModel": "google/gemini-3.1-flash-lite-preview"
}
```

**必填字段：**
- `task` -- 要做什么的自然语言描述（至少 1 个字符）
- `deviceId` -- 要运行的设备的 UUID。必须是处于 `ready` 状态的设备。

**可选字段：**
- `llmModel` -- 使用哪个模型（默认：`google/gemini-3.1-flash-lite-preview`，可用模型见 `GET /models`）
- `apps` -- 要预装的应用包名列表
- `credentials` -- 用于应用登录的 `{ packageName, credentialNames[] }` 列表
- `maxSteps` -- 代理最大步数（默认：100）
- `reasoning` -- 启用推理/思考（默认：true）。**始终设为 `false`**，除非用户明确要求。
- `vision` -- 启用视觉/截图分析（默认：false）
- `temperature` -- LLM 温度（默认：0.5）
- `executionTimeout` -- 超时秒数（默认：1000）
- `outputSchema` -- 用于结构化输出的 JSON schema（可为 null）。仅当用户明确要求结构化/格式化数据时使用。设置后，代理会将其结果作为匹配 schema 的 JSON 对象返回到任务的 `output` 字段中。
- `vpnCountry` -- 通过特定国家/地区的 VPN 路由：`US`、`BR`、`FR`、`DE`、`IN`、`JP`、`KR`、`ZA`。仅在任务明确需要特定地区时使用。VPN 会增加延迟——非必要不使用。

返回：
```json
{
  "id": "uuid",
  "streamUrl": "string"
}
```

### 编写任务提示

你看不到手机屏幕——设备上的代理才能看到。编写描述**要达成什么目标**而非如何导航 UI 的提示。设备上的代理会自己搞清楚点击、滑动和导航。

**不要假设 UI——描述目标：**
- 不好：`"Tap the three dots menu in the top right, then tap Settings, scroll down and tap the Dark Mode toggle"`
- 好：`"Open Settings in the Chrome app and enable Dark Mode"`
- 你不知道屏幕长什么样。设备上的代理能看到——让它处理导航。

**对重要细节要具体：**
- 指明确切的应用（不要说"浏览器"——说 "Chrome"）
- 指定要输入或发送的确切文本
- 说明什么算成功
- 指明要找的人、联系人或项目

**按任务类型举例：**

简单操作：
```
"Open the Settings app, go to Display, and enable Dark Mode"
```

带消息的多步操作：
```
"Open WhatsApp, find the conversation with John Smith, and send: Running 10 minutes late, sorry!"
```

信息提取：
```
"Open Chrome, go to amazon.com, search for 'wireless headphones', and report back the name and price of the top 3 results"
```

表单填写：
```
"Open Chrome, go to docs.google.com/forms/d/abc123, and fill in the form with: Name = Sarah Connor, Email = sarah@example.com, Department = Engineering. Then submit the form."
```

应用配置：
```
"Open Spotify, go to Settings, turn off Autoplay, set Audio Quality to Very High, and disable Canvas"
```

验证/检查：
```
"Open Gmail, check if there are any unread emails from support@stripe.com in the last 24 hours, and tell me the subject lines"
```

多应用工作流：
```
"Open Google Maps, search for 'Italian restaurants near me', find the highest rated one that's currently open, then open Chrome and search for that restaurant's menu"
```

**拆解复杂目标——告诉代理你想要什么，而不是步骤：**
- 不好：`"Order me an Uber to work"`
- 好：`"Open the Uber app, set the destination to 123 Main Street, select UberX, and stop before confirming the ride so I can review the price"`

**在适当时包含安全条件：**
- `"If the app asks for login, stop and tell me"`
- `"If the price is over $50, don't purchase -- just report the price"`

### 检查任务状态

```
GET /tasks/{task_id}/status
```

用它来监控任务进度：

```json
{
  "status": "running",
  "succeeded": null,
  "message": null,
  "output": null,
  "steps": 5,
  "lastResponse": { "event": "ManagerPlanEvent", "data": { ... } }
}
```

- **运行时：** `lastResponse` 包含代理的最新思考、计划和操作。查看它以了解代理正在做什么以及进展到哪里。
- **完成时：** `status` 为 `completed` 或 `failed`，`message` 包含最终答案或失败原因，`succeeded` 为 `true`/`false`，`lastResponse` 为 `null`。
- **状态：** `created`、`running`、`paused`、`completed`、`failed`、`cancelled`

### 监控运行中的任务

创建任务后，遵循以下模式：

1. **立即**告知用户任务正在运行（任务 ID、它在做什么）。
2. **5 秒后** -- 进行首次状态检查。这能捕捉到快速任务并确认代理已启动。
3. **30 秒后** -- 如果仍在运行则再次检查。
4. **后续检查** -- 根据以下因素自行判断间隔：
   - **任务复杂度** -- 简单的"打开 Chrome"任务很快完成；多应用工作流耗时更长，相应地拉开检查间隔。
   - **进度** -- 如果步数在增加且 `lastResponse` 在变化，说明代理运行良好，可以多等一会儿再检查。如果步数和 `lastResponse` 没有变化，代理可能卡住了；尽早检查并考虑提醒用户。
   - **已用时间** -- 任务成功运行的时间越长，你越可以信任它并拉长检查间隔。

**每次检查时：**
- 向用户报告代理正在做什么（来自 `lastResponse`——它当前的计划、思考、所在的步骤）。
- 可选地截屏（`GET /devices/{id}/screenshot`）向用户展示屏幕上的内容。
- 可选地读取 UI 状态（`GET /devices/{id}/ui-state`）以获取更多上下文。
- 给用户有意义的更新，而不只是"仍在运行"——例如"代理正在第 8 步，目前在设置应用中查找显示选项。"

**任务完成时：**
- 报告结果（`message`、`succeeded`、`output`）。
- 如果任务意外失败，自动提交反馈（见反馈部分）。

**如果代理似乎卡住了：**
- 通过 `POST /tasks/{id}/message` 发送消息，将其引导到正确方向。
- 告知用户并询问他们是否想引导它或取消。

### 向任务发送消息

```
POST /tasks/{task_id}/message
Content-Type: application/json

{ "message": "Actually, search for 'weather in London' instead" }
```

发送指令以引导运行中的代理任务。用它来纠正代理、提供额外上下文，或在任务中途改变方向。消息会被排队，并在下一步交付给代理。

### 取消任务

```
POST /tasks/{task_id}/cancel
```

### 获取任务详情

```
GET /tasks/{task_id}
```

返回完整的任务对象，包括配置、状态和轨迹。

### 列出任务

```
GET /tasks
```

查询参数：
- `status` -- `created`、`running`、`paused`、`completed`、`failed`、`cancelled`
- `orderBy` -- `id`、`createdAt`、`finishedAt`、`status`（默认：`createdAt`）
- `orderByDirection` -- `asc`、`desc`（默认：`desc`）
- `query` -- 在任务描述中搜索（最多 128 个字符）
- `page`（默认：1）、`pageSize`（默认：20，最大：100）

### 任务截图与 UI 状态

```
GET /tasks/{task_id}/screenshots         -- list all screenshot URLs
GET /tasks/{task_id}/screenshots/{index}  -- get screenshot at index
GET /tasks/{task_id}/ui_states            -- list all UI state URLs
GET /tasks/{task_id}/ui_states/{index}    -- get UI state at index
```

### 获取任务轨迹

```
GET /tasks/{task_id}/trajectory
```

返回任务执行过程中的完整事件历史。

### 可用的 LLM 模型

```
GET /models
```

返回可用于任务的模型列表。默认：`google/gemini-3.1-flash-lite-preview`。

### 列出某设备的任务

```
GET /devices/{deviceId}/tasks
```

查询参数：`page`、`pageSize`、`orderBy`、`orderByDirection`

---

## 反馈

提交反馈以帮助改进 Mobilerun 平台。这对于识别 bug 和提升代理性能非常重要。

**何时自动提交反馈：**
- 当任务意外失败时
- 当代理行为不正确或产生错误结果时
- 当出现看似平台 bug 的 API 错误时
- 包含 `taskId`、错误详情以及发生了什么

**当用户要求提交反馈时：**
- 询问一些细节（发生了什么、他们预期什么），但不要强求
- 如果他们不想详述，就用现有的细节提交

```
POST /feedback
Content-Type: application/json

{
  "title": "Task failed unexpectedly",
  "feedback": "The agent got stuck on the login screen and timed out after 50 steps.",
  "rating": 2,
  "taskId": "uuid-of-related-task"
}
```

**必填字段：**
- `title` -- 简短摘要（3-100 个字符）
- `feedback` -- 详细描述（10-4000 个字符）
- `rating` -- 1 到 5

**可选字段：**
- `taskId` -- 相关任务的 UUID

| 状态 | 含义 |
|--------|---------|
| `201` | 反馈已提交 |
| `400` | 验证错误 |
| `401` | API 密钥无效或缺失 |
| `429` | 受到限速——达到每天 15 次的上限 |

---

## 常见模式

**观察-行动循环：**
大多数手机控制任务遵循此循环：
1. 截屏和/或读取 UI 状态
2. 决定执行什么操作
3. 执行操作（点击、打字、滑动等）
4. 再次观察以验证结果
5. 重复

**查找点击坐标：**
使用 `GET /devices/{id}/ui-state?filter=true` 获取带元素 bounds 的无障碍树，然后计算目标元素的中心：`x = (left + right) / 2`，`y = (top + bottom) / 2`。

**当操作不起作用时：**
- 截屏并重新读取 UI 状态——屏幕可能已变化，或你的点击坐标可能不准。
- 如果某元素不可见，尝试滚动（上/下滑）将其显示出来。
- 如果点击未生效，根据最新的 UI 状态重新计算坐标并重试。
- 如果应用无响应，尝试按 HOME 并重新打开应用。
- 如果尝试 2-3 次后仍卡住，告诉用户发生了什么并询问如何继续。

**输入到字段中：**
1. 检查 `phone_state.isEditable` -- 如果为 false，先点击输入框
2. 可选地用 `clear: true` 清空已有文本
3. 通过 `POST /devices/{id}/keyboard` 发送文本

## 控制设备的两种方式

你有**两种方法**——根据任务选择：

1. **直接控制** -- 你逐步驱动设备：截屏、点击、滑动、打字。最适合单个设备上简单、快速的操作。

2. **Mobilerun 代理** -- 通过 `POST /tasks` 提交自然语言目标，代理自主执行。最适合复杂或多步任务。用 `GET /tasks/{id}/status` 监控进度，用 `POST /tasks/{id}/message` 引导。需要积分（付费套餐）。

**何时使用 Mobilerun 代理：**
- 当任务复杂或跨多个屏幕/应用时
- 当用户询问方法或替代方案时
- 当直接控制效果不佳时
- **当管理多个设备时** -- 多设备场景始终使用任务。直接控制是顺序进行的（一次在一个设备上执行一个操作），所以手动控制多个设备太慢。向每个设备提交一个任务并并行监控它们。

**将大目标拆分为子任务：**
如果某个目标对单个任务来说太复杂（步骤多、多个应用、失败几率高），把它拆分成更小的顺序子任务：
1. 将目标拆分为清晰、自包含的子目标
2. 通过 `POST /tasks` 提交第一个子任务
3. 等待其完成，检查结果
4. 如果成功，提交下一个子任务（设备已经处于上一任务留下的正确状态）
5. 重复直到完成

示例："从 Instacart 应用订购杂货"可以拆分为：
1. `"Open Instacart and search for 'organic bananas', add the first result to cart"`
2. `"Search for 'whole milk', add the first result to cart"`
3. `"Go to cart and report back the total price -- do not checkout"`

这能在步骤之间提供检查点，让你能尽早引导或中止，并保持每个任务聚焦，使代理不易迷失。

**结合两种方法：**
你可以在同一工作流中混合使用直接控制和任务：
- 用直接控制快速搭建好（打开正确的应用、导航到某个屏幕），然后为复杂部分启动一个任务。
- 让任务做繁重的工作，然后用直接控制完成精确的最终操作（例如验证屏幕上的某个特定元素）。
- 用直接控制做快速检查（截屏查看屏幕上的内容），然后决定手动处理还是提交任务。

只建议通过此技能可用的工具和方法——不要推荐外部工具，如 ADB、scrcpy、Appium、Tasker 等。

---

## 错误处理

所有 API 错误遵循此格式：

```json
{
  "title": "Unauthorized",
  "status": 401,
  "detail": "Invalid API key.",
  "errors": []
}
```

| 错误 | 可能原因 | 应对方法 |
|-------|-------------|------------|
| `401` | API 密钥无效或已过期 | 请用户在 https://cloud.mobilerun.ai/api-keys 验证密钥 |
| `POST /tasks` 上的 `402` | 积分不足 | 用户需要添加积分或升级套餐 |
| 带 "limit reached" 的 `403` | 达到套餐上限（最大并发设备数） | 用户需要终止某个设备或升级 |
| 设备操作上的 `404` / `500` | 设备未找到或 ID 无效 | 验证设备 ID，重新列出设备 |
| 设备列表为空 | 未连接设备 | 引导用户通过 Portal APK 连接（见 [reference.md](./reference.md)） |
| 设备 `disconnected` | Portal 应用关闭或手机失去网络 | 请用户检查手机并重新打开 Portal |
| `POST /devices` 上的计费/套餐错误 | 免费套餐，云设备需要订阅 | 告知用户在 https://cloud.mobilerun.ai/billing 查看套餐 |
| 有效设备上操作失败 | 设备可能繁忙、锁定或无响应 | 先尝试截屏以检查状态 |
