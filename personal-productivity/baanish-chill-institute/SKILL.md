---
name: chill-institute
description: 使用 chill.institute（Web UI）搜索内容，然后单击“发送到 put.io”（最好与 putio 技能搭配）——起航，挑选最好的 1080p/x265 战利品，然后发货。
description_en: >-
  Search for content using chill.institute (Web UI) and click "Send to put.io" (best paired with putio Skill) - set sail, pick the best 1080p/x265 loot, and have it shipped.
description_ar: >-
  ابحث عن المحتوى باستخدام chill.institute (واجهة مستخدم الويب) وانقر على "إرسال إلى put.io" (أفضل إقران مع putio مهارة) - أبحر، واختر أفضل غنائم بدقة 1080p/x265، ثم قم بشحنها.
description_ms: >-
  Cari kandungan menggunakan chill.institute (Web UI), kemudian klik "Hantar ke put.io" (sebaiknya dengan putio Kemahiran) — belayar, pilih rampasan 1080p/x265 terbaik, kemudian hantar.
description_vi: "Tìm kiếm nội dung bằng chill.institute (Web UI), sau đó nhấp “Gửi tới put.io” (tốt nhất là kết hợp với putio Kỹ năng) — ra khơi, chọn chiến lợi phẩm 1080p/x265 tốt nhất rồi gửi đi."

---

# chill.institute

Use **chill.institute** via an interactive browser session to find an item and send it to put.io.

If you have both skills installed (**chill-institute** + **putio**), the workflow is much smoother: chill.institute launches the transfer, and putio verifies/monitors it from the CLI.

## Prereqs

- User must be logged in to **chill.institute** (put.io OAuth in the browser).
- The `putio` skill should be available to verify the transfer in put.io.

## End-to-end workflow

1. Open the site:
   - Start at: `https://chill.institute/sign-in`
2. If prompted, click **authenticate at put.io** and ask the USER to complete login.
3. Search for the title (include season/quality keywords if relevant).
4. Use quick filters (e.g. check **1080p**, **x265**) if available.
5. Pick the best result (prefer healthy seeders, reasonable size, and expected naming).
6. Click **send to put.io**.
7. Confirm it changed to **see in put.io**.
8. Verify on put.io:
   ```bash
   bash skills/putio/scripts/list_transfers.sh
   ```

## Browser automation notes

- Prefer `browser` tool with the isolated profile (`profile="clawd"`).
- If clicks time out, re-snapshot (`refs="aria"`) and retry on the new ref.

## Safety / policy

- Don’t ask users for their put.io password in chat.
- Don’t scrape or store cookies/session tokens in files.
- Only use this workflow for content the user has rights/permission to access.

---

## 中文说明

# chill.institute

通过交互式浏览器会话使用 **chill.institute** 查找条目并将其发送到 put.io。

如果你同时安装了这两个技能（**chill-institute** + **putio**），工作流会顺畅得多：chill.institute 发起传输，putio 则从命令行（CLI）验证/监控该传输。

## 前置条件

- 用户必须已登录 **chill.institute**（在浏览器中通过 put.io OAuth 登录）。
- 应可使用 `putio` 技能，以便在 put.io 中验证传输。

## 端到端工作流

1. 打开网站：
   - 从此处开始：`https://chill.institute/sign-in`
2. 如出现提示，点击 **authenticate at put.io**，并让用户完成登录。
3. 搜索标题（如相关，包含季数/画质关键词）。
4. 如有可用的快速筛选器（例如勾选 **1080p**、**x265**），请使用它们。
5. 挑选最佳结果（优先选择做种（seeders）健康、大小合理且命名符合预期的结果）。
6. 点击 **send to put.io**。
7. 确认其状态变为 **see in put.io**。
8. 在 put.io 上验证：
   ```bash
   bash skills/putio/scripts/list_transfers.sh
   ```

## 浏览器自动化说明

- 优先使用带隔离配置文件（`profile="clawd"`）的 `browser` 工具。
- 如果点击超时，请重新快照（`refs="aria"`）并在新的 ref 上重试。

## 安全 / 策略

- 不要在聊天中向用户索要其 put.io 密码。
- 不要抓取或在文件中存储 cookie/会话令牌。
- 仅将此工作流用于用户拥有访问权限/许可的内容。
