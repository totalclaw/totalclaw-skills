#!/usr/bin/env python3
"""
统一上传：小红书 / 抖音 / 视频号。

每个平台用一个持久化 Chrome profile（登录一次终身），Selenium 自动填字 + 上传文件，
浏览器保持打开等用户检查后点最终发布。

用法:
    # 单平台
    python3 upload.py --platform redbook \\
        --title "标题" --content "正文" --tags "标签1,标签2" \\
        --media video.mp4

    # 多平台串行（同一份内容发到三个平台）
    python3 upload.py --platform redbook,douyin,wxchannels \\
        --title "..." --content "..." --tags "..." --media video.mp4

    # 仅打印手动指引（不自动）
    python3 upload.py --platform redbook --manual \\
        --title "..." --content "..." --media v.mp4

依赖: pip install selenium  +  Google Chrome 浏览器
"""

import argparse
import json
import os
import sys
import time
from pathlib import Path

# Chrome 持久 profile 根目录：优先 totalclaw home，跨平台
# 登录态固定存到 ~/.totalclaw/video-studio-profiles（与本 SKILL.md 文档一致）。
# 不再跟随共享的 TOTALCLAW_HOME —— agent 跑时 TOTALCLAW_HOME=<userData>/totalclaw-agent，
# 会落到另一个 profile 目录，跟用户手动登录的目录对不上，导致「有的平台登录了有的没有」。
# 需要自定义就用专用的 VIDEO_STUDIO_PROFILE_ROOT。
PROFILE_ROOT = Path(
    os.environ.get(
        "VIDEO_STUDIO_PROFILE_ROOT",
        str(Path.home() / ".totalclaw" / "video-studio-profiles"),
    )
)

# 平台字符上限（含 emoji，按 Unicode 字符数算）
PLATFORM_LIMITS = {
    "redbook": {"title": 20, "content": 1000},
    "douyin":  {"title": 30, "content": 1000},
    "wxchannels": {"title": 22, "content": 1000},
}

PLATFORMS = {
    "redbook": {
        "name": "小红书",
        "url": "https://creator.xiaohongshu.com/publish/publish",
        "profile": "redbook",
        # 图文模式：URL 不变，点「上传图文」tab 切换
        "image_tab_texts": ["上传图文"],
        "title_selector": (
            "input[placeholder*='标题'], input[placeholder*='填写标题'], "
            "input[class*='title']"
        ),
        # 发布按钮：xhs-publish-btn 是 closed shadow DOM web component
        # 必须先注入 attachShadow override（force open）才能用普通 selector 找
        # 参考 totalclaw bundled-skills/marketing-sales/totalclaw-xhs-publisher
        "publish_xpaths": [
            "//xhs-publish-btn//button[contains(.,'发布')]",
            "//xhs-publish-btn//button[contains(.,'立即发布')]",
        ],
        "publish_host_selectors": ["xhs-publish-btn"],
        "manual_steps": [
            "1. 打开 https://creator.xiaohongshu.com",
            "2. 登录 → 「发布笔记」",
            "3. 上传视频/图片素材",
            "4. 粘贴标题（emoji 支持）",
            "5. 粘贴正文 + 标签（#xxx 格式）",
            "6. 点击发布",
        ],
    },
    "douyin": {
        "name": "抖音",
        "url": "https://creator.douyin.com/creator-micro/content/upload",
        "profile": "douyin",
        "image_tab_texts": ["发布图文"],
        "title_selector": (
            "input[placeholder*='标题'], input[class*='title-input'], "
            ".title-area input"
        ),
        # 抖音正文编辑器 selector 候选（按优先级试）
        "content_selectors": [
            "div[contenteditable='true'][data-placeholder]",
            "div.editor-kit-container [contenteditable='true']",
            ".zone-container [contenteditable='true']",
            ".notranslate[contenteditable='true']",
            "[contenteditable='true']",
        ],
        "publish_xpaths": [
            "//button[normalize-space(text())='发布']",
            "//button[contains(@class,'publish-btn')]",
            "//div[contains(@class,'button-container')]//button[contains(.,'发布')]",
        ],
        "manual_steps": [
            "1. 打开 https://creator.douyin.com",
            "2. 登录（扫码或账号）→ 「发布作品」",
            "3. 上传视频",
            "4. 填写标题（30 字内）",
            "5. 填写描述 + #话题",
            "6. 点击发布",
        ],
    },
    "wxchannels": {
        "name": "视频号",
        "url": "https://channels.weixin.qq.com/platform/post/create",
        "profile": "wxchannels",
        # 视频号图文入口：左侧「图文」→ 跳到图文管理 →「发表图文」按钮
        "image_tab_texts": ["图文"],
        "image_tab_second_step_texts": ["发表图文"],
        "title_selector": (
            "input[placeholder*='标题'], input[placeholder*='概括视频'], "
            ".post-title-content input"
        ),
        # 视频号正文：「添加描述」textarea / contenteditable，可能在 shadow root
        "content_selectors": [
            "textarea[placeholder*='添加描述']",
            "div[data-placeholder*='添加描述']",
            "div[contenteditable='true'][data-placeholder]",
            ".input-editor [contenteditable='true']",
            "[contenteditable='true']",
            "textarea",
        ],
        "publish_xpaths": [
            "//button[normalize-space(text())='发表']",
            "//button[contains(@class,'weui-desktop-btn_primary') and contains(.,'发表')]",
            "//div[contains(@class,'btn')]/button[contains(.,'发表')]",
        ],
        "manual_steps": [
            "1. 打开 https://channels.weixin.qq.com",
            "2. 用微信扫码登录（首次必须）",
            "3. 「发表视频」",
            "4. 上传视频",
            "5. 填短标题 + 描述",
            "6. 添加话题（#xxx）",
            "7. 点击发表",
        ],
    },
}


def check_selenium():
    try:
        import selenium  # noqa: F401
        return True
    except ImportError:
        return False


def wait_for_login(driver, platform_cfg: dict, max_minutes: int = 30) -> bool:
    """阻塞等待扫码登录成功。**没登录成功之前绝不返回 True，绝不往下走。**

    判定登录成功 = 同时满足：
      (1) URL 不再是登录/扫码页
      (2) 页面里出现 input[type=file]（发布页特征元素，只有登录后才渲染）

    异常情况：
      - 用户关闭浏览器 → 返回 False
      - Ctrl+C → 抛 KeyboardInterrupt，调用方决定
      - 超过 max_minutes 没登录 → 提示并返回 False（默认 30 分钟，给充分时间）
    """
    from selenium.webdriver.common.by import By
    from selenium.common.exceptions import (
        WebDriverException, NoSuchWindowException,
    )

    login_kws = ("login", "signin", "passport", "/auth")
    name = platform_cfg["name"]

    def has_login_url() -> bool:
        try:
            cur = driver.current_url.lower()
        except (WebDriverException, NoSuchWindowException):
            raise
        return any(kw in cur for kw in login_kws)

    def has_publish_element() -> bool:
        """登录后的发布页一定有 input[type=file]。
        必须穿透 shadow DOM 和 iframe — 视频号的 file input 在 shadow root 里。
        """
        try:
            count = driver.execute_script(r"""
                var total = 0;
                function walk(root) {
                    try {
                        total += root.querySelectorAll('input[type="file"]').length;
                        root.querySelectorAll('*').forEach(function(e){
                            if (e.shadowRoot) walk(e.shadowRoot);
                        });
                    } catch (err) {}
                }
                walk(document);
                return total;
            """)
            return (count or 0) > 0
        except WebDriverException:
            return False

    start = time.time()
    last_msg_at = 0.0
    elapsed_print_every = 5  # 每 5 秒刷一行
    last_url = ""

    print(f"\n{'━' * 50}")
    print(f"📱 {name} 等待扫码登录")
    print(f"{'━' * 50}")
    print(f"  浏览器已打开 {platform_cfg['url']}")
    print(f"  请在浏览器里完成扫码登录，登录成功之前不会上传任何内容")
    print(f"  最长等待 {max_minutes} 分钟，期间随时 Ctrl+C 中止\n")

    try:
        while True:
            elapsed = time.time() - start

            # 超时保护
            if elapsed > max_minutes * 60:
                print(f"\n[!] 等待登录超过 {max_minutes} 分钟，放弃")
                return False

            # 检查浏览器是否还活着
            try:
                cur_url = driver.current_url
            except (WebDriverException, NoSuchWindowException):
                print(f"\n[!] 浏览器已关闭")
                return False

            # 判定：URL 不在登录页 AND 有上传元素
            try:
                on_login = has_login_url()
            except (WebDriverException, NoSuchWindowException):
                print(f"\n[!] 浏览器已关闭")
                return False

            if not on_login and has_publish_element():
                print(f"\n[✓] 登录成功（{elapsed:.0f}s）→ 准备填字+上传")
                return True

            # URL 变化时立刻打印一次（用户感知"我刚跳转了"）
            if cur_url != last_url:
                print(f"  [{elapsed:.0f}s] 当前页面: {cur_url[:70]}...")
                last_url = cur_url
                last_msg_at = elapsed
                # 此处不 break：URL 跳转后仍要等 publish_element 出现

            # 周期性打印 "still waiting"
            if elapsed - last_msg_at >= elapsed_print_every:
                state = "在登录/扫码页" if on_login else "已离开登录页，等发布页加载"
                print(f"  [{elapsed:.0f}s] {state}…")
                last_msg_at = elapsed

            time.sleep(1)
    except KeyboardInterrupt:
        print(f"\n[!] 用户 Ctrl+C 中止登录等待")
        return False


def print_manual_guide(plat: str, title: str, content: str, tags: list, media: list):
    p = PLATFORMS[plat]
    print(f"\n{'=' * 50}")
    print(f"📱 {p['name']} 手动上传指引")
    print(f"{'=' * 50}")
    for step in p["manual_steps"]:
        print(f"  {step}")
    print(f"\n📌 标题:\n  {title}")
    print(f"\n📝 正文:")
    for line in content.split("\n"):
        print(f"  {line}")
    if tags:
        print(f"\n🏷️  标签:")
        print(f"  {' '.join(f'#{t}' for t in tags)}")
    if media:
        print(f"\n📁 素材:")
        for m in media:
            print(f"  {m}")
    print(f"\n🔗 直达: {p['url']}\n")


def wait_for_toast_dismissed(driver, kws=("页面初始化中", "加载中", "loading"),
                              max_seconds: int = 30):
    """轮询 toast / loading 提示消失。视频号有「页面初始化中」toast，没消失前任何操作都白做。"""
    from selenium.common.exceptions import WebDriverException
    import time as _t
    start = _t.time()
    js = (
        "var t = document.body && document.body.innerText || '';"
        "return " + " || ".join(f"t.indexOf({k!r}) !== -1" for k in kws) + ";"
    )
    while _t.time() - start < max_seconds:
        try:
            still = driver.execute_script(js)
        except WebDriverException:
            return
        if not still:
            return
        _t.sleep(0.4)


def wait_for_video_uploaded(driver, max_seconds: int = 240) -> bool:
    """等视频真上传 + 处理完成。多信号 ANY-ONE 即可：
      - 「删除」/「重新上传」/「替换」按钮可见（含 shadow DOM）
      - <video> 元素 currentSrc / src 非空（用户上传的视频预览）
      - 「发表」按钮 enabled
    至少满足"视频可见"+「发表」二者之一，才算处理完。
    """
    from selenium.common.exceptions import WebDriverException
    import time as _t
    start = _t.time()
    last_log = 0.0
    js_btn = find_publish_button_js()
    while _t.time() - start < max_seconds:
        elapsed = _t.time() - start
        try:
            state = driver.execute_script(
                r"""
                // 走 shadow DOM 找 「删除」/「重新上传」/「替换」 + <video src>
                var hasDelete = false, hasReupload = false, hasVideoSrc = false;
                function walk(root) {
                  try {
                    root.querySelectorAll('button, div, span, a').forEach(function(el){
                      var t = ((el.innerText || el.textContent || '').replace(/\s+/g,'')).trim();
                      if (t === '删除' && el.getBoundingClientRect().width > 10) hasDelete = true;
                      if ((t === '重新上传' || t === '替换') && el.getBoundingClientRect().width > 10) hasReupload = true;
                    });
                    root.querySelectorAll('video').forEach(function(v){
                      var src = v.currentSrc || v.src || '';
                      if (src && src.indexOf('blob:') === 0) hasVideoSrc = true;  // 用户上传的 blob URL
                      if (src && src.indexOf('http') === 0 && src.indexOf('static') === -1) hasVideoSrc = true;
                    });
                    root.querySelectorAll('*').forEach(function(e){
                      if (e.shadowRoot) walk(e.shadowRoot);
                    });
                  } catch(e){}
                }
                walk(document);
                var btn = (function(){""" + js_btn + r"""})();
                return {
                  hasDelete: hasDelete,
                  hasReupload: hasReupload,
                  hasVideoSrc: hasVideoSrc,
                  publishReady: btn !== null,
                };
                """
            )
        except WebDriverException:
            return False
        # 视频真挂上 = 删除/重新上传 按钮（视频号原生页面有装饰 <video>，videoSrc 不可靠）
        videoAttached = state.get("hasDelete") or state.get("hasReupload")
        if videoAttached and state.get("publishReady"):
            print(f"[✓] 视频处理完成（{elapsed:.0f}s）: "
                  f"delete={state.get('hasDelete')} reupload={state.get('hasReupload')} "
                  f"videoSrc={state.get('hasVideoSrc')} pubReady={state.get('publishReady')}")
            return True
        if elapsed - last_log >= 5:
            print(f"  [{elapsed:.0f}s] 等上传... "
                  f"delete={state.get('hasDelete')} reupload={state.get('hasReupload')} "
                  f"videoSrc={state.get('hasVideoSrc')} pubReady={state.get('publishReady')}")
            last_log = elapsed
        _t.sleep(1.0)
    print(f"[!] 视频处理超时（{max_seconds}s）")
    return False


def wait_for_page_ready(driver, max_seconds: int = 30):
    """主动轮询 document.readyState === 'complete'。替代 time.sleep(N)。"""
    from selenium.common.exceptions import WebDriverException
    import time as _t
    start = _t.time()
    while _t.time() - start < max_seconds:
        try:
            state = driver.execute_script("return document.readyState;")
        except WebDriverException:
            return
        if state == "complete":
            return
        _t.sleep(0.2)


def wait_for_title_filled(driver, title_selector: str, expected: str,
                          max_seconds: int = 5) -> bool:
    """轮询标题 input 的 value，确认是预期值。"""
    from selenium.common.exceptions import WebDriverException
    import time as _t
    start = _t.time()
    while _t.time() - start < max_seconds:
        try:
            v = driver.execute_script(
                "var el = document.querySelector(arguments[0]);"
                "return el ? (el.value || '') : '__NO_EL__';",
                title_selector,
            )
        except WebDriverException:
            return False
        if v != "__NO_EL__" and expected[:8] in (v or ""):
            return True
        _t.sleep(0.2)
    return False


def has_captcha(driver) -> bool:
    """检测页面是否当前显示验证码 / 滑块 / 行为验证 / 风控弹窗。"""
    from selenium.common.exceptions import WebDriverException
    try:
        return driver.execute_script(r"""
            // 1. 常见 captcha class/id 名（抖音、微信、阿里、腾讯、reCAPTCHA、hCaptcha 通杀）
            var patterns = [
                'captcha', 'verify-bar', 'verify-image', 'verify-mask',
                'slide-verify', 'slider-verify', 'puzzle-verify',
                'nc-container', 'nc_wrapper',   // 阿里云盾
                'tcaptcha', 'TCaptcha',          // 腾讯
                'geetest', 'gt_box',             // 极验
                'rc-anchor', 'g-recaptcha',      // Google reCAPTCHA
                'hcaptcha', 'h-captcha',         // hCaptcha
                'risk-modal', 'risk_modal',      // 风控
                'security-verify', 'verify-modal'
            ];
            function walk(root) {
                for (var i=0; i<patterns.length; i++) {
                    var p = patterns[i];
                    if (root.querySelector('[class*="' + p + '"]')) return true;
                    if (root.querySelector('[id*="' + p + '"]')) return true;
                }
                // 也看 iframe 的 src
                var iframes = root.querySelectorAll('iframe');
                for (var j=0; j<iframes.length; j++) {
                    var src = iframes[j].src || '';
                    if (/captcha|verify|recaptcha|geetest|hcaptcha|tcaptcha/i.test(src)) return true;
                }
                // shadowRoot 递归
                var allEls = root.querySelectorAll('*');
                for (var k=0; k<allEls.length; k++) {
                    if (allEls[k].shadowRoot) {
                        if (walk(allEls[k].shadowRoot)) return true;
                    }
                }
                return false;
            }
            return walk(document);
        """) is True
    except WebDriverException:
        return False


def wait_for_captcha_resolved(driver, max_minutes: int = 5):
    """如果检测到验证码，阻塞等用户解完。最长 max_minutes 分钟。

    判定解完 = 验证码元素消失（连续 3 次检测都 no captcha）。
    """
    from selenium.common.exceptions import WebDriverException

    if not has_captcha(driver):
        return  # 没验证码，秒返回

    print("\n" + "━" * 50)
    print("🚨 检测到验证码 / 滑块 / 风控 — 请在浏览器里手动解决")
    print(f"   脚本会一直等到验证码消失（最长 {max_minutes} 分钟），不会往下走")
    print("━" * 50)

    start = time.time()
    clean_streak = 0
    last_log = 0.0
    while time.time() - start < max_minutes * 60:
        elapsed = time.time() - start
        try:
            still = has_captcha(driver)
        except WebDriverException:
            print("[!] 浏览器已关闭")
            return
        if not still:
            clean_streak += 1
            if clean_streak >= 3:
                print(f"[✓] 验证码已解（{elapsed:.0f}s），继续...")
                return
        else:
            clean_streak = 0
            if elapsed - last_log >= 5:
                print(f"  [{elapsed:.0f}s] 还在等验证码...")
                last_log = elapsed
        time.sleep(1.5)
    print(f"[!] 等验证码超时（{max_minutes} 分钟），继续往下试")


def find_publish_button_js() -> str:
    """JS：找真发布按钮 + 严格 enabled 判定（cursor: pointer + 红/橙 CTA 背景）。
    返回 element 或 null。
    """
    return r"""
    function isCtaColor(rgbStr) {
      var m = /rgba?\(([\d.,\s]+)\)/.exec(rgbStr || '');
      if (!m) return 0;
      var parts = m[1].split(',').map(function(s){ return parseFloat(s.trim()); });
      if (parts.length < 3) return 0;
      if (parts.length >= 4 && parts[3] < 0.3) return 0;
      // 红色 OR 橙色：R 主导，且 R-B 显著大
      return (parts[0] > 180 && parts[0] - parts[2] > 50) ? 1 : 0;
    }
    function walk(root, out) {
      try {
        root.querySelectorAll('*').forEach(function(el){
          var t = (el.innerText || el.textContent || '').trim();
          if (t === '发布' || t === '立即发布' || t === '发表') {
            var r = el.getBoundingClientRect();
            if (r.width < 40 || r.height < 18) return;
            var cs = getComputedStyle(el);
            if (cs.visibility === 'hidden' || cs.display === 'none') return;
            if (cs.pointerEvents === 'none') return;
            if (parseFloat(cs.opacity || '1') < 0.5) return;
            // 排除「发布笔记」左导航
            if (el.innerText && el.innerText.indexOf('笔记') !== -1 && t !== '发布') return;
            if (r.left < window.innerWidth * 0.15) return;
            // 严格 enabled
            if (el.disabled || el.hasAttribute('disabled')) return;
            if (el.getAttribute('aria-disabled') === 'true') return;
            // 视频号特有：class 名带 _disabled / disabled 但 prop 是 false
            var clsStr = (el.className || '').toString();
            if (/_disabled\b|\bdisabled\b/.test(clsStr)) return;
            // cursor 必须是 pointer（not-allowed = disabled 视觉态）
            if (cs.cursor === 'not-allowed') return;
            // 父级也不能 disabled / not-allowed
            var par = el.parentElement;
            for (var k=0; k<3 && par; k++) {
              if (par.disabled || par.hasAttribute('disabled')) return;
              if (par.getAttribute && par.getAttribute('aria-disabled') === 'true') return;
              var pcls = (par.className || '').toString();
              if (/_disabled\b|\bdisabled\b/.test(pcls)) return;
              var pcs = getComputedStyle(par);
              if (pcs.cursor === 'not-allowed') return;
              par = par.parentElement;
            }
            // CTA 色（红/橙/绿都算 — 三平台不同主题色）
            var ctaSelf = isCtaColor(cs.backgroundColor);
            var ctaPar = el.parentElement ? isCtaColor(getComputedStyle(el.parentElement).backgroundColor) : 0;
            // 视频号「发表」按钮可能是 primary class 但不一定红色
            var hasPrimary = /weui-desktop-btn_primary|btn-primary|primary-btn/.test(clsStr);
            var isCta = ctaSelf || ctaPar || hasPrimary;
            out.push({ el: el, rect: r, text: t, isCta: isCta });
          }
          if (el.shadowRoot) walk(el.shadowRoot, out);
        });
      } catch (e) {}
    }
    var out = [];
    walk(document, out);
    out.sort(function(a,b){
      if (a.isCta !== b.isCta) return b.isCta - a.isCta;
      return b.rect.top - a.rect.top;
    });
    return out.length ? out[0].el : null;
    """


def wait_for_publish_ready(driver, timeout_min: int = 15) -> bool:
    """轮询直到「真发布按钮」出现且可点。**只返回 True/False**，不传 element 跨 Python 边界。

    避免 stale element：发布按钮在 shadow root 里，跨 JS 调用 reference 会失效。
    """
    from selenium.common.exceptions import WebDriverException

    start = time.time()
    last_log = 0.0
    js = find_publish_button_js()
    while True:
        elapsed = time.time() - start
        if elapsed > timeout_min * 60:
            print(f"[!] 等发布按钮超时（{timeout_min} 分钟）")
            return False
        try:
            # 只问"按钮存在吗"，不返回 element
            found = driver.execute_script(
                "var fn=function(){" + js + "}; return fn() !== null;"
            )
        except WebDriverException as e:
            print(f"[!] 浏览器异常: {e}")
            return False
        if found is True:
            print(f"[✓] 发布按钮已出现（{elapsed:.0f}s）")
            return True
        if elapsed - last_log >= 4:
            print(f"  [{elapsed:.0f}s] 等表单 + 上传 + 发布按钮渲染...")
            last_log = elapsed
        time.sleep(1.5)


def click_publish_button_in_js(driver) -> bool:
    """在 JS 里现场定位 + 点击发布按钮。
    用 native MouseEvent 序列（mousedown/mouseup/click），避免 Vue 不响应 .click() 的问题。
    """
    from selenium.common.exceptions import WebDriverException
    js = find_publish_button_js()
    try:
        return driver.execute_script(
            "var fn=function(){" + js + "}; "
            "var btn=fn(); "
            "if (!btn) return false; "
            "try { btn.scrollIntoView({block:'center'}); } catch(e){} "
            "var r = btn.getBoundingClientRect(); "
            "var cx = r.left + r.width/2, cy = r.top + r.height/2; "
            "['mousedown','mouseup','click'].forEach(function(type){ "
            "  btn.dispatchEvent(new MouseEvent(type, {view: window, bubbles: true, "
            "    cancelable: true, button: 0, clientX: cx, clientY: cy})); "
            "}); "
            "return true;"
        ) is True
    except WebDriverException as e:
        print(f"[!] JS 点击发布异常: {e}")
        return False


def wait_for_upload_complete(driver, platform_cfg: dict, timeout_min: int = 15) -> bool:
    """主动轮询视频上传完成（不用死等，应对网络慢/抖动）。

    判定上传完成 = 满足以下两条之一：
      A. 视频预览 <video> 元素已在 DOM 中可见
      B. 发布按钮（含 shadow DOM 内部）变成 enabled / 非 disabled / pointer-events:auto

    同时确认上传进度指示器（progress / loading）已消失。

    timeout_min: 最长等待分钟数（默认 15 分钟，覆盖 100MB 慢网场景）
    """
    from selenium.common.exceptions import WebDriverException
    from selenium.webdriver.common.by import By

    host_sels = platform_cfg.get("publish_host_selectors", [])

    def upload_state() -> dict:
        """读取一帧状态：是否在传、预览是否在、按钮是否可点。"""
        return driver.execute_script(
            r"""
            // 1. 是否有进度指示器（含 shadow DOM 内）
            function findInAllShadows(selector) {
                const out = [];
                function walk(root) {
                    root.querySelectorAll(selector).forEach(e => out.push(e));
                    root.querySelectorAll('*').forEach(e => {
                        if (e.shadowRoot) walk(e.shadowRoot);
                    });
                }
                walk(document);
                return out;
            }
            const progressEls = [
              ...findInAllShadows('[class*="progress"]'),
              ...findInAllShadows('[class*="upload"][class*="ing"]'),
              ...findInAllShadows('[class*="loading"]'),
            ];
            const visibleProgress = progressEls.filter(el => {
                const r = el.getBoundingClientRect();
                if (r.width < 8 || r.height < 8) return false;
                const cs = getComputedStyle(el);
                return cs.display !== 'none' && cs.visibility !== 'hidden' && parseFloat(cs.opacity) > 0.1;
            }).length;

            // 2. 是否有预览 video 元素
            const videos = findInAllShadows('video');
            const hasVideo = videos.some(v => v.readyState >= 1 || v.videoWidth > 0);

            // 3. 发布按钮（host 候选）是否 enabled
            let btnState = 'no-btn';
            for (const hostSel of arguments[0]) {
                const host = document.querySelector(hostSel);
                if (!host) continue;
                const root = host.shadowRoot || host;
                const btn = root.querySelector('button') || host;
                if (btn.disabled === true) { btnState = 'disabled'; break; }
                const cs = getComputedStyle(btn);
                if (cs.pointerEvents === 'none') { btnState = 'pointer-none'; break; }
                if (cs.opacity && parseFloat(cs.opacity) < 0.4) { btnState = 'faded'; break; }
                btnState = 'enabled';
                break;
            }
            return { visibleProgress, hasVideo, btnState };
            """,
            host_sels,
        )

    start = time.time()
    last_log = 0.0
    print(f"[i] 主动等视频上传完成（最长 {timeout_min} 分钟，网络越差等越久）...")
    while True:
        elapsed = time.time() - start
        if elapsed > timeout_min * 60:
            print(f"[!] 等上传超时（{timeout_min} 分钟）")
            return False
        try:
            st = upload_state()
        except WebDriverException as e:
            print(f"[!] 浏览器异常: {e}")
            return False

        ready = (
            st.get("visibleProgress", 99) == 0
            and (st.get("hasVideo") or st.get("btnState") == "enabled")
        )
        if ready:
            print(f"[✓] 上传完成（{elapsed:.0f}s）: video={st.get('hasVideo')}, btn={st.get('btnState')}")
            return True
        if elapsed - last_log >= 4:
            print(f"  [{elapsed:.0f}s] 上传中… progress_elem={st.get('visibleProgress')}, "
                  f"video={st.get('hasVideo')}, btn={st.get('btnState')}")
            last_log = elapsed
        time.sleep(1.5)


def try_click_publish(driver, platform_cfg: dict, wait_before_sec: float = 0,
                      verify_after_sec: float = 8.0) -> bool:
    """尝试自动点「发布 / 发表」按钮。

    流程：
      1. wait_for_upload_complete 主动等上传完成（不用死等）
      2. 按 platform_cfg['publish_host_selectors'] 走 shadow DOM 找按钮
      3. 兜底 publish_xpaths
      4. 等 verify_after_sec 看 URL 变化 / 发布成功提示
    """
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.common.exceptions import (
        WebDriverException, ElementClickInterceptedException,
        TimeoutException, NoSuchElementException,
    )

    # 直接等真发布按钮出现 — 这同时验证了上传完成 + 表单 ready
    if not wait_for_publish_ready(driver):
        print(f"[!] 未找到发布按钮，放弃自动发布")
        return False

    before_url = driver.current_url

    # 多次点击发布 + 期间验证 — 视频号可能弹"请上传视频"提示，要继续重试
    max_click_attempts = 24
    click_interval = 5  # 秒
    publish_kws = ("发布成功", "已发布", "发布中", "上传成功", "已发表", "正在发布")
    error_kws = ("请上传视频", "请先上传", "上传中", "正在上传", "处理中", "请稍候")
    try:
        was_clicked_before = False
        for attempt in range(1, max_click_attempts + 1):
            # 等验证码
            wait_for_captcha_resolved(driver)
            # 点击
            ok = click_publish_button_in_js(driver)
            if not ok:
                # 如果之前点过：按钮 enabled → 不可点 = 发布已触发，平台 disable 按钮防重复
                if was_clicked_before:
                    print(f"[✓] attempt {attempt}: 按钮已变 disabled → 判定发布已触发（防重复机制）")
                    return True
                print(f"[~] attempt {attempt}: 发布按钮不可点，等 {click_interval}s 重试")
                time.sleep(click_interval)
                continue
            was_clicked_before = True
            print(f"[i] attempt {attempt}: 已点发布 → 等 {click_interval}s 看反馈")

            # 等一会儿看反馈
            start_w = time.time()
            while time.time() - start_w < click_interval:
                time.sleep(1)
                try:
                    cur_url = driver.current_url
                    if cur_url != before_url and "captcha" not in cur_url.lower():
                        if any(k in cur_url for k in ("success", "manage", "post/list", "/posts")):
                            print(f"[✓] URL 跳转 → 发布完成: {cur_url[:80]}")
                            return True
                    body_text = driver.execute_script("return document.body.innerText || '';")
                    for kw in publish_kws:
                        if kw in body_text:
                            print(f"[✓] 检测到「{kw}」")
                            return True
                    # 检测到 "请上传视频" 之类 → 不退出，继续下一次重试
                    saw_error = None
                    for kw in error_kws:
                        if kw in body_text:
                            saw_error = kw
                            break
                    if saw_error:
                        print(f"[~] 检测到「{saw_error}」toast → 等待视频准备好后再点")
                        break
                    if has_captcha(driver):
                        print("[i] 又出验证码，等用户解...")
                        wait_for_captcha_resolved(driver)
                        break
                    # 确认对话框
                    cf = driver.find_elements(
                        By.XPATH,
                        "//*[normalize-space(text())='确认' or normalize-space(text())='继续发布' "
                        "or normalize-space(text())='确定' or normalize-space(text())='发表']",
                    )
                    for c in cf:
                        try:
                            if c.is_displayed():
                                c.click()
                                print("[i] 已点确认/发表对话框")
                                time.sleep(2)
                                break
                        except Exception:
                            continue
                except Exception:
                    pass
        print(f"[!] 点了 {max_click_attempts} 次发布都没成功反馈，请到浏览器确认")
        return False
    except Exception as e:
        print(f"[!] 点击发布异常: {e}")
        return False

    # 以下旧策略保留兜底（理论上 wait_for_publish_ready 已 100% 拿到按钮）
    xpaths = platform_cfg.get("publish_xpaths", [])
    host_selectors = platform_cfg.get("publish_host_selectors", [])

    # 策略 0: 通过 shadowRoot 找按钮（最可靠，需要 shadow 已被 force-open）
    for host_sel in host_selectors:
        try:
            btn_el = driver.execute_script(
                """
                const host = document.querySelector(arguments[0]);
                if (!host) return null;
                const root = host.shadowRoot || host;
                const btn = root.querySelector('button') || host;
                btn.scrollIntoView({block:'center'});
                return btn;
                """,
                host_sel,
            )
            if btn_el:
                try:
                    btn_el.click()
                except (ElementClickInterceptedException, WebDriverException):
                    driver.execute_script("arguments[0].click();", btn_el)
                print(f"[i] 已点 shadow DOM 内部按钮（host: {host_sel}）")
                time.sleep(verify_after_sec)
                if driver.current_url != before_url:
                    print(f"[✓] URL 已变 → 发布完成: {driver.current_url[:80]}")
                    return True
                # URL 没变也可能是 toast 模式（小红书发布完成不一定跳转）
                try:
                    toast = driver.execute_script(
                        "return (document.body.innerText || '').includes('发布成功') "
                        "|| (document.body.innerText || '').includes('已发布') "
                        "|| (document.body.innerText || '').includes('发布中');"
                    )
                    if toast:
                        print(f"[✓] 检测到「发布成功/已发布/发布中」提示")
                        return True
                except Exception:
                    pass
                # 也许出现确认对话框，再点
                try:
                    cf_btns = driver.find_elements(
                        By.XPATH,
                        "//*[normalize-space(text())='确认' or normalize-space(text())='继续发布' "
                        "or normalize-space(text())='确定']",
                    )
                    if cf_btns:
                        for cf in cf_btns:
                            try:
                                cf.click()
                                print("[i] 已点确认对话框")
                                time.sleep(verify_after_sec)
                                if driver.current_url != before_url:
                                    return True
                                break
                            except Exception:
                                continue
                except Exception:
                    pass
        except WebDriverException as e:
            print(f"[!] shadow click 失败（{host_sel}）: {e}")
            continue

    # 策略 1: 普通 XPath 找（shadow 已 force-open 的情况下也能命中）
    for xp in xpaths:
        try:
            btn = WebDriverWait(driver, 6).until(
                EC.element_to_be_clickable((By.XPATH, xp))
            )
            try:
                driver.execute_script("arguments[0].scrollIntoView({block:'center'});", btn)
            except Exception:
                pass
            time.sleep(0.4)
            try:
                btn.click()
            except ElementClickInterceptedException:
                # 用 JS 点击兜底（被弹窗遮挡时）
                driver.execute_script("arguments[0].click();", btn)

            print(f"[i] 已点击「发布」按钮（xpath: {xp[:50]}...）")
            time.sleep(verify_after_sec)

            after_url = driver.current_url
            redirected = after_url != before_url
            # 检查是否还在发布页（说明可能弹了确认框）
            try:
                els = driver.find_elements(By.XPATH, "//*[contains(text(), '确认') or contains(text(), '继续发布')]")
                has_confirm = len(els) > 0
            except WebDriverException:
                has_confirm = False

            if has_confirm:
                print(f"[i] 发现确认对话框，再点一次...")
                for el in els:
                    try:
                        el.click()
                        break
                    except Exception:
                        continue
                time.sleep(verify_after_sec)
                after_url = driver.current_url
                redirected = after_url != before_url

            if redirected:
                print(f"[✓] 已离开发布页 → 发布完成")
                print(f"    新 URL: {after_url[:80]}")
                return True
            print(f"[!] 点击后 URL 未变化（可能未真正发布）：{after_url[:60]}")
            print(f"    请到浏览器手动确认")
            return False
        except (TimeoutException, NoSuchElementException):
            continue
        except WebDriverException as e:
            print(f"[!] 点击发布异常: {e}")
            continue

    print(f"[!] 找不到「发布」按钮（尝试 {len(xpaths)} 个选择器都失败）")
    print(f"    请到浏览器手动点发布")
    return False


def sanitize_wxchannels_title(title: str) -> str:
    """视频号短标题：去掉不允许的特殊字符（·｜—破折号等），逗号转空格。

    允许的：中文/英文/数字/空格/书名号《》/引号/冒号/加号/问号/百分号/摄氏度
    """
    import re
    # 逗号/顿号 → 空格（按平台提示）
    title = re.sub(r"[,、，]", " ", title)
    # 干掉不允许的：中点、竖线、破折号、句号、斜杠、尖括号
    title = re.sub(r"[·•・\|｜—–。．\\/<>＜＞~～]", " ", title)
    # 折叠空格
    title = re.sub(r"\s+", " ", title).strip()
    return title


def _zh_char_width(ch: str) -> int:
    """按小红书/抖音「字」口径：基本字符算 1，emoji / 非 BMP（代理对）算 2。
    这就是为什么 len()==20 的标题仍被小红书判『超过20字』——它把 emoji 当 2 字。"""
    o = ord(ch)
    if o > 0xFFFF:
        return 2
    if (0x2600 <= o <= 0x27BF) or (0x1F300 <= o <= 0x1FAFF) or (0xFE00 <= o <= 0xFE0F) or (0x2190 <= o <= 0x21FF):
        return 2
    return 1


def _zh_width(s: str) -> int:
    return sum(_zh_char_width(c) for c in s)


def _zh_truncate(s: str, limit: int) -> str:
    out, w = [], 0
    for ch in s:
        cw = _zh_char_width(ch)
        if w + cw > limit:
            break
        out.append(ch)
        w += cw
    return "".join(out)


def enforce_length_limits(plat: str, title: str, content: str) -> tuple:
    """按平台「字」口径(emoji 算 2 字)检查并截断 title / content，避免『标题最多20字』被拒。"""
    lim = PLATFORM_LIMITS.get(plat, {"title": 30, "content": 1000})
    if _zh_width(title) > lim["title"]:
        print(f"[!] 标题 {_zh_width(title)} 字(emoji算2)超 {plat} 上限 {lim['title']}，截断")
        title = _zh_truncate(title, lim["title"])
    if _zh_width(content) > lim["content"]:
        print(f"[!] 正文超 {plat} 上限 {lim['content']}，截断")
        content = _zh_truncate(content, lim["content"])
    return title, content


def click_image_tab(driver, platform_cfg: dict) -> bool:
    """图文模式：点击「上传图文 / 发布图文 / 图文」tab，切换到图片上传 UI。

    某些平台（视频号）需要两步：先点导航 → 再点「发表图文」按钮。
    JS 端 walk + click，绕开 Selenium is_displayed 的判定怪异。
    """
    from selenium.common.exceptions import WebDriverException

    def click_by_text_js(target_text: str, prefer_classes: list = None,
                         label: str = "") -> bool:
        """JS 端走 shadow DOM 找文本匹配的可点元素并 click。
        prefer_classes: 优先匹配 className 含其中之一的元素。
        """
        prefer = json.dumps(prefer_classes or [])
        js = r"""
        var TARGET = arguments[0], PREFER = arguments[1];
        var found = [];
        function walk(root){
          try {
            root.querySelectorAll('*').forEach(function(el){
              var t = ((el.innerText || el.textContent || '').replace(/\s+/g,'')).trim();
              if (t === TARGET) {
                var r = el.getBoundingClientRect();
                if (r.width < 10 || r.height < 10) return;
                found.push(el);
              }
              if (el.shadowRoot) walk(el.shadowRoot);
            });
          } catch(e){}
        }
        walk(document);
        if (found.length === 0) return false;
        // 优先 prefer class
        var best = null;
        for (var i = 0; i < PREFER.length; i++) {
          for (var j = 0; j < found.length; j++) {
            var cls = (found[j].className || '').toString();
            if (cls.indexOf(PREFER[i]) !== -1) { best = found[j]; break; }
          }
          if (best) break;
        }
        // 没 prefer 命中就选 rect 最小的（最具体的按钮，不是包装容器）
        if (!best) {
          best = found.reduce(function(a, b){
            var ra = a.getBoundingClientRect(), rb = b.getBoundingClientRect();
            return (ra.width * ra.height < rb.width * rb.height) ? a : b;
          });
        }
        try { best.scrollIntoView({block: 'center'}); } catch(e){}
        // Vue 不响应 .click()，必须 dispatch native MouseEvent 序列
        try {
          var r = best.getBoundingClientRect();
          var cx = r.left + r.width/2, cy = r.top + r.height/2;
          ['mousedown','mouseup','click'].forEach(function(type){
            best.dispatchEvent(new MouseEvent(type, {
              view: window, bubbles: true, cancelable: true,
              button: 0, clientX: cx, clientY: cy
            }));
          });
          return true;
        } catch(e){ return false; }
        """
        try:
            ok = driver.execute_script(js, target_text, prefer_classes or [])
            if ok:
                print(f"[i] 已点击 {label}: text='{target_text}'")
                return True
        except WebDriverException as e:
            print(f"[!] {label} click 异常: {e}")
        return False

    # 第一步：点导航/tab
    targets_step1 = platform_cfg.get("image_tab_texts", ["上传图文", "发布图文", "图文"])
    clicked_step1 = False
    for txt in targets_step1:
        if click_by_text_js(txt, prefer_classes=["sub-menu__item", "tab", "publish"],
                            label=f"图文导航 '{txt}'"):
            clicked_step1 = True
            break
    if not clicked_step1:
        print(f"[!] 找不到图文 tab（试了 {targets_step1}）")
        return False
    time.sleep(2)

    # 第二步：某些平台需要
    targets_step2 = platform_cfg.get("image_tab_second_step_texts", [])
    if not targets_step2:
        return True
    # 视频号 finder 页面慢，最多 20s 轮询
    for _ in range(40):
        for txt in targets_step2:
            if click_by_text_js(txt, prefer_classes=["weui-desktop-btn_primary", "btn", "option"],
                                label=f"图文二步 '{txt}'"):
                time.sleep(3)
                return True
        time.sleep(0.5)
    print(f"[!] 20s 内找不到二步图文按钮（试了 {targets_step2}）")
    return False


def upload_one(plat: str, title: str, content: str, tags: list, media: list,
               manual_only: bool = False, auto_publish: bool = False,
               media_type: str = "video") -> bool:
    p = PLATFORMS[plat]

    # 平台字符上限前置检查
    title, content = enforce_length_limits(plat, title, content)

    # 视频号短标题特殊字符清洗
    if plat == "wxchannels":
        cleaned = sanitize_wxchannels_title(title)
        if cleaned != title:
            print(f"[!] 视频号清洗特殊字符: {title!r} → {cleaned!r}")
            title = cleaned

    if manual_only or not check_selenium():
        if not check_selenium():
            print(f"[!] selenium 未安装，输出手动指引", file=sys.stderr)
        print_manual_guide(plat, title, content, tags, media)
        return True

    from selenium import webdriver
    from selenium.webdriver.common.by import By
    from selenium.webdriver.support.ui import WebDriverWait
    from selenium.webdriver.support import expected_conditions as EC
    from selenium.webdriver.chrome.options import Options

    profile_dir = PROFILE_ROOT / p["profile"]
    profile_dir.mkdir(parents=True, exist_ok=True)

    options = Options()
    options.add_argument(f"--user-data-dir={profile_dir}")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--window-size=1280,900")
    options.add_experimental_option("detach", True)  # 浏览器保持打开

    print(f"\n[i] 启动 Chrome (profile: {p['profile']})...")
    driver = None
    try:
        driver = webdriver.Chrome(options=options)
        # 关键：注入 attachShadow override，让 closed shadow DOM (web components) 变成 open
        # 这样 selenium 才能用普通 selector 进入 xhs-publish-btn 内部
        try:
            driver.execute_cdp_cmd(
                "Page.addScriptToEvaluateOnNewDocument",
                {"source": (
                    "(() => { const o = Element.prototype.attachShadow; "
                    "Element.prototype.attachShadow = function(opts) "
                    "{ return o.call(this, { ...(opts||{}), mode: 'open' }); }; })();"
                )},
            )
        except Exception as e:
            print(f"[!] 注入 shadow open 失败（不致命）: {e}", file=sys.stderr)
        driver.get(p["url"])
        wait_for_page_ready(driver)

        # 等扫码登录：阻塞直到检测到登录成功，纯事件轮询
        if not wait_for_login(driver, p):
            return False
        # 登录成功后回到发布页（有些平台 OAuth 完会跳别处）
        if driver.current_url != p["url"]:
            driver.get(p["url"])
            wait_for_page_ready(driver)

        # 等待平台初始化 toast 消失（视频号「页面初始化中」典型）
        wait_for_toast_dismissed(driver)

        # 图文模式：先切到图文 tab
        if media_type == "images":
            click_image_tab(driver, p)
            wait_for_toast_dismissed(driver)

        # 上传媒体：穿透 shadow DOM + 优先 accept video，stale 自动重试
        if media:
            print(f"[i] 上传 {len(media)} 个素材...")
            abs_paths = "\n".join(
                str(Path(m).resolve()) for m in media
                if Path(m).resolve().exists()
            )
            if not abs_paths:
                print(f"[!] 没找到有效素材文件")
            else:
                # 1) 先等 shadow DOM 里出现 input[type=file accept*=video]，不返回 element
                exists = False
                wait_start = time.time()
                while time.time() - wait_start < 30:
                    exists = driver.execute_script(r"""
                        function walk(root, all) {
                          try {
                            root.querySelectorAll('input[type="file"]').forEach(function(e){ all.push(e); });
                            root.querySelectorAll('*').forEach(function(e){
                              if (e.shadowRoot) walk(e.shadowRoot, all);
                            });
                          } catch(e){}
                        }
                        var all = []; walk(document, all);
                        return all.some(function(e){
                            var a = (e.accept || '').toLowerCase();
                            // 小红书把 accept 从 video/* 改成扩展名列表(.mp4,.mov,...)，只匹配 'video' 字样会漏
                            return a.indexOf('video') !== -1
                                || /\.(mp4|mov|mkv|flv|m4v|f4v|rm|rmvb|mpg|mpeg|ts|webm|avi|wmv|3gp)\b/.test(a)
                                || (e.className || '').indexOf('upload-input') !== -1;
                        });
                    """) is True
                    if exists:
                        break
                    time.sleep(0.5)
                # 图文模式：找 accept 含 image 的 input
                if media_type == "images":
                    exists_img = False
                    wait_start = time.time()
                    while time.time() - wait_start < 30:
                        exists_img = driver.execute_script(r"""
                            function walk(root, all) {
                              try {
                                root.querySelectorAll('input[type="file"]').forEach(function(e){ all.push(e); });
                                root.querySelectorAll('*').forEach(function(e){
                                  if (e.shadowRoot) walk(e.shadowRoot, all);
                                });
                              } catch(e){}
                            }
                            var all = []; walk(document, all);
                            return all.some(function(e){
                                var a = (e.accept || '').toLowerCase();
                                return a.indexOf('image') !== -1 || a === '' || a.indexOf('.jpg') !== -1 || a.indexOf('.png') !== -1;
                            });
                        """) is True
                        if exists_img: break
                        time.sleep(0.5)
                    exists = exists_img

                if not exists:
                    print(f"[!] 30s 内找不到 {media_type} 类型的 input[type=file]，跳过上传")
                else:
                    # 用 CDP DOM.setFileInputFiles 直接给 input 设 files，绕开 shadow DOM stale
                    uploaded = False
                    for attempt in range(5):
                        try:
                            # 1) 在 window 上挂载 input 引用 + 标记到 attribute（让 CDP 能找到）
                            ok = driver.execute_script(r"""
                                var target_accept = arguments[0];  // 'video' or 'image'
                                function walk(root){
                                  var els = root.querySelectorAll('input[type="file"]');
                                  for (var i=0; i<els.length; i++) {
                                    var a = (els[i].accept || '').toLowerCase();
                                    if (target_accept === 'image') {
                                      if (a.indexOf('image') !== -1 || a.indexOf('.jpg') !== -1
                                          || a.indexOf('.png') !== -1 || a === '') {
                                        return els[i];
                                      }
                                    } else {
                                      if (a.indexOf('video') !== -1
                                          || /\.(mp4|mov|mkv|flv|m4v|f4v|rm|rmvb|mpg|mpeg|ts|webm|avi|wmv|3gp)\b/.test(a)
                                          || (els[i].className || '').indexOf('upload-input') !== -1) return els[i];
                                    }
                                  }
                                  var all = root.querySelectorAll('*');
                                  for (var j=0; j<all.length; j++) {
                                    if (all[j].shadowRoot) {
                                      var f = walk(all[j].shadowRoot);
                                      if (f) return f;
                                    }
                                  }
                                  return null;
                                }
                                var inp = walk(document);
                                if (!inp) return false;
                                window.__videoFileInput = inp;
                                return true;
                            """, "image" if media_type == "images" else "video")
                            if not ok:
                                print(f"[!] attempt {attempt+1}: video input 不存在")
                                time.sleep(0.5)
                                continue

                            # 2) 通过 CDP Runtime.evaluate 拿 objectId
                            node = driver.execute_cdp_cmd(
                                "Runtime.evaluate",
                                {"expression": "window.__videoFileInput", "returnByValue": False},
                            )
                            object_id = node.get("result", {}).get("objectId")
                            if not object_id:
                                print(f"[!] attempt {attempt+1}: 没拿到 objectId")
                                time.sleep(0.5)
                                continue

                            # 3) objectId → backendNodeId
                            desc = driver.execute_cdp_cmd(
                                "DOM.describeNode", {"objectId": object_id},
                            )
                            backend_node_id = desc.get("node", {}).get("backendNodeId")
                            if not backend_node_id:
                                print(f"[!] attempt {attempt+1}: 没拿到 backendNodeId")
                                time.sleep(0.5)
                                continue

                            # 4) CDP DOM.setFileInputFiles — 直接给 input 设 files
                            files = [p_abs for p_abs in abs_paths.split("\n") if p_abs]
                            driver.execute_cdp_cmd(
                                "DOM.setFileInputFiles",
                                {"files": files, "backendNodeId": backend_node_id},
                            )

                            # 5) 手动 fire change / input（CDP 设 files 不一定自动触发）
                            try:
                                driver.execute_script("""
                                    var inp = window.__videoFileInput;
                                    if (inp) {
                                      inp.dispatchEvent(new Event('change', {bubbles:true}));
                                      inp.dispatchEvent(new Event('input', {bubbles:true}));
                                    }
                                """)
                            except Exception:
                                pass

                            print(f"[✓] CDP 已设 {media_type} 文件 {len(files)} 个 (attempt {attempt+1})")
                            uploaded = True
                            # 视频号视频模式专属：等视频真处理完
                            if media_type == "video":
                                # 所有平台的视频都要等真上传+处理完再继续——否则填完字去点发布时
                                # 视频还在传 → 小红书/抖音 报错「视频上传中」发布失败（"上传视频总是失败"根因）。
                                # 之前只给 wxchannels 等，小红书/抖音漏了；小视频凑巧传得快没暴露，30s 真片必现。
                                wait_for_video_uploaded(driver, max_seconds=300)
                            elif media_type == "images":
                                # 图文：等几秒让缩略图渲染（图片上传一般 <5s）
                                time.sleep(5)
                            break
                        except Exception as e:
                            msg = str(e)[:120]
                            print(f"[!] attempt {attempt+1} CDP 上传异常: {msg}")
                            time.sleep(0.5)
                    if not uploaded:
                        print(f"[!] 5 次重试后仍无法上传文件")

        # 填标题 — 路径 A: CDP Input.insertText (trusted keyboard, Vue 必认)
        # 路径 B: Selenium send_keys 兜底
        # 路径 C: JS setter（Vue 可能不认，但 read-back 能验证 value）
        if title:
            print(f"[i] 填标题...")
            filled_ok = False
            # 路径 A：CDP Input.insertText — 必须先 focus input
            try:
                # focus 第一个可见的 title input
                focused = driver.execute_script(r"""
                    var sel = arguments[0];
                    function findAll(root, out){ try{
                      root.querySelectorAll(sel).forEach(function(e){ out.push(e); });
                      root.querySelectorAll('*').forEach(function(e){ if(e.shadowRoot) findAll(e.shadowRoot, out); });
                    }catch(e){} }
                    var els = []; findAll(document, els);
                    for (var i=0; i<els.length; i++) {
                      var r = els[i].getBoundingClientRect();
                      if (r.width >= 50 && r.height >= 15) {
                        els[i].scrollIntoView({block:'center'});
                        els[i].focus();
                        // 清空原值（CDP insertText 是追加）
                        var proto = els[i].tagName === 'TEXTAREA'
                            ? window.HTMLTextAreaElement.prototype
                            : window.HTMLInputElement.prototype;
                        Object.getOwnPropertyDescriptor(proto, 'value').set.call(els[i], '');
                        els[i].dispatchEvent(new InputEvent('input', {bubbles:true, data:'', inputType:'deleteContentBackward'}));
                        return true;
                      }
                    }
                    return false;
                """, p["title_selector"])
                if focused:
                    time.sleep(0.3)
                    driver.execute_cdp_cmd("Input.insertText", {"text": title})
                    time.sleep(0.4)
                    # 读回
                    cur_len = driver.execute_script(
                        r"""
                        var sel = arguments[0];
                        function findAll(root, out){ try{
                          root.querySelectorAll(sel).forEach(function(e){ out.push(e); });
                          root.querySelectorAll('*').forEach(function(e){ if(e.shadowRoot) findAll(e.shadowRoot, out); });
                        }catch(e){} }
                        var els = []; findAll(document, els);
                        for (var i=0; i<els.length; i++) { var r=els[i].getBoundingClientRect();
                          if (r.width >= 50 && r.height >= 15) return (els[i].value || '').length;
                        }
                        return 0;
                        """,
                        p["title_selector"],
                    )
                    if cur_len > 0:
                        print(f"[✓] 标题已填(CDP insertText)，read-back={cur_len} 字")
                        filled_ok = True
            except Exception as e:
                print(f"[!] CDP insertText 失败: {str(e)[:80]}")

            # 路径 B（兜底）：JS setter + InputEvent
            wait_start = time.time()
            while time.time() - wait_start < 12 and not filled_ok:
                try:
                    actual_len = driver.execute_script(r"""
                        var sel = arguments[0];
                        var value = arguments[1];
                        function findAll(root, out){
                          try {
                            root.querySelectorAll(sel).forEach(function(e){ out.push(e); });
                            root.querySelectorAll('*').forEach(function(e){
                              if (e.shadowRoot) findAll(e.shadowRoot, out);
                            });
                          } catch(e){}
                        }
                        var els = []; findAll(document, els);
                        var target = null;
                        for (var i=0; i<els.length; i++) {
                          var r = els[i].getBoundingClientRect();
                          if (r.width >= 50 && r.height >= 15) { target = els[i]; break; }
                        }
                        if (!target) return -1;
                        try { target.focus(); } catch(e){}
                        if (target.tagName === 'INPUT' || target.tagName === 'TEXTAREA') {
                          var proto = target.tagName === 'TEXTAREA'
                              ? window.HTMLTextAreaElement.prototype
                              : window.HTMLInputElement.prototype;
                          var setter = Object.getOwnPropertyDescriptor(proto, 'value').set;
                          setter.call(target, value);
                          // Vue v-model 必须 InputEvent + inputType，普通 Event('input') 不触发响应
                          target.dispatchEvent(new InputEvent('input', {bubbles:true, data:value, inputType:'insertText'}));
                          target.dispatchEvent(new Event('change', {bubbles:true}));
                          return (target.value || '').length;
                        } else {
                          target.innerHTML = '<p>' + value + '</p>';
                          target.dispatchEvent(new InputEvent('input', {bubbles:true, data:value, inputType:'insertText'}));
                          return (target.textContent || '').length;
                        }
                    """, p["title_selector"], title)
                    if actual_len > 0:
                        print(f"[✓] 标题已填，read-back={actual_len} 字")
                        filled_ok = True
                        break
                except Exception as e:
                    pass
                time.sleep(0.5)
            if not filled_ok:
                print(f"[!] 12s 内未能填标题（{p['title_selector']} 没找到元素）— 视频号无独立标题字段可忽略")

        # 填正文 — 平台特定 selector + shadow piercing + 读回校验
        if content:
            print(f"[i] 填正文...")
            full = content
            if tags:
                full += "\n\n" + " ".join(f"#{t}" for t in tags)
            content_sels = p.get("content_selectors") or [
                "[contenteditable=true]", ".ql-editor", ".ProseMirror",
                "[data-placeholder]", "textarea",
            ]
            filled_ok = False
            for sel in content_sels:
                try:
                    actual_len = driver.execute_script(r"""
                        var sel = arguments[0];
                        var value = arguments[1];
                        // 穿透 shadow DOM 找所有匹配的元素
                        function findAll(root, results) {
                          try {
                            root.querySelectorAll(sel).forEach(function(e){ results.push(e); });
                            root.querySelectorAll('*').forEach(function(e){
                              if (e.shadowRoot) findAll(e.shadowRoot, results);
                            });
                          } catch (e) {}
                        }
                        var els = [];
                        findAll(document, els);
                        var target = null;
                        for (var i=0; i<els.length; i++) {
                            var e = els[i];
                            var r = e.getBoundingClientRect();
                            // 视频号正文区在 shadow root 里，offsetParent 可能为 null
                            if (r.width >= 100 && r.height >= 30) {
                                target = e; break;
                            }
                        }
                        if (!target) return -1;
                        target.focus();
                        try { target.scrollIntoView({block:'center'}); } catch(e){}
                        if (target.tagName === 'TEXTAREA' || target.tagName === 'INPUT') {
                            var proto = target.tagName === 'TEXTAREA'
                                ? window.HTMLTextAreaElement.prototype
                                : window.HTMLInputElement.prototype;
                            var setter = Object.getOwnPropertyDescriptor(proto, 'value').set;
                            setter.call(target, value);
                        } else {
                            // contenteditable / Quill / Slate / Lexical
                            var lines = value.split('\n');
                            target.innerHTML = lines.map(function(l){
                                return '<p>' + (l || '<br>') + '</p>';
                            }).join('');
                        }
                        target.dispatchEvent(new InputEvent('input', {bubbles:true, data:value, inputType:'insertText'}));
                        target.dispatchEvent(new Event('change', {bubbles:true}));
                        return Math.max((target.textContent || '').length,
                                         (target.value || '').length);
                    """, sel, full)
                    if actual_len >= len(content) * 0.6:
                        print(f"[✓] 正文已填，read-back={actual_len} 字 (selector={sel})")
                        filled_ok = True
                        break
                    elif actual_len > 0:
                        print(f"[!] selector {sel} 读回长度 {actual_len} < 期望 {len(content)}，试下一个")
                    else:
                        print(f"[!] selector {sel} 未命中（read-back=-1 或 0）")
                except Exception as e:
                    print(f"[!] selector {sel} 异常: {e}")
            if not filled_ok:
                print(f"[!] 所有 content selector 都没成功填入，浏览器自己看下原因")
                # 修：正文一个字都没填进去 = 没成功，别再误报「发布成功」误导用户。
                # 多半是视频没上传成功 → 小红书不渲染标题/正文表单，自然填不进去。
                print(f"\n[✗] {p['name']} 自动填写失败：正文没能填入（多半是素材未上传成功，导致发布表单未出现）。", file=sys.stderr)
                print_manual_guide(plat, title, content, tags, media)
                if driver:
                    try: driver.quit()
                    except Exception: pass
                return False

        print(f"\n{'=' * 50}")
        print(f"✅ {p['name']} 自动填写完成")
        if auto_publish:
            print(f"⚡ --auto-publish: 自动点发布")
            print(f"{'=' * 50}")
            ok = try_click_publish(driver, p)
            return ok
        print(f"👀 请在浏览器中检查内容")
        print(f"📌 确认无误后手动点「发布」按钮")
        print(f"{'=' * 50}")
        return True

    except Exception as e:
        print(f"\n[!] {p['name']} 自动上传失败: {e}", file=sys.stderr)
        print_manual_guide(plat, title, content, tags, media)
        if driver:
            try:
                driver.quit()
            except Exception:
                pass
        return False


def _kill_profile_chrome(profile_name: str):
    """杀掉某个 profile 名下的 Chrome 进程，避免 user-data-dir 锁。"""
    import subprocess as _sp
    try:
        _sp.run(["pkill", "-9", "-f", f"video-studio-profiles/{profile_name}"],
                check=False, capture_output=True)
        time.sleep(1.5)
    except Exception:
        pass


def uniquify_video(path):
    """重编码出一个内容指纹唯一的临时副本，绕开小红书/抖音「重复内容」(HTTP 409) 拦截。
    每次按当前时间派生不同的亮度/饱和度/裁剪 → 视觉指纹也变，不只是文件 hash。
    无 ffmpeg 或失败时回退原片。"""
    import subprocess as _sp, tempfile as _tf, time as _t, shutil as _sh
    src = Path(path)
    if not src.exists():
        return path
    if not _sh.which("ffmpeg"):
        print("[!] 未找到 ffmpeg，跳过视频唯一化（可能触发重复内容拦截）")
        return path
    t = int(_t.time())
    b = (t % 7 + 1) / 100.0
    s = 1.0 + (t % 5 + 1) / 100.0
    crop = 2 * (t % 4 + 1)
    out = Path(_tf.gettempdir()) / f"tc_{t}_{os.urandom(4).hex()}.mp4"  # 随机文件名 + 唯一内容
    cmd = ["ffmpeg", "-y", "-i", str(src),
           "-vf", f"eq=brightness={b}:saturation={s},crop=in_w-{crop}:in_h-{crop}",
           "-c:v", "libx264", "-preset", "veryfast", "-pix_fmt", "yuv420p",
           "-c:a", "copy", "-metadata", f"comment=tc-uniq-{t}", str(out)]
    print(f"[i] 唯一化视频(避重复内容拦截): brightness={b} sat={s} crop={crop}px -> {out.name}")
    try:
        _sp.run(cmd, check=True, capture_output=True, timeout=180)
        if out.exists() and out.stat().st_size > 0:
            return str(out)
        print("[!] 唯一化输出为空，用原片")
    except Exception as e:
        print(f"[!] 唯一化失败({str(e)[:80]})，用原片")
    return path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--platform", required=True,
                        help="redbook / douyin / wxchannels，逗号分隔可多选")
    parser.add_argument("--title", required=True)
    parser.add_argument("--content", required=True)
    parser.add_argument("--tags", default="", help="逗号分隔")
    parser.add_argument("--media", required=True, help="视频/图片文件，逗号分隔")
    parser.add_argument("--manual", action="store_true",
                        help="只输出手动指引，不开浏览器")
    parser.add_argument("--auto-publish", action="store_true",
                        help="填好后自动点「发布」/「发表」按钮（小心使用！）")
    parser.add_argument("--retry", type=int, default=1,
                        help="失败时自动重试次数（默认 1=不重试；写 5 = 最多重启 5 次直到发布成功）")
    parser.add_argument("--media-type", default="video",
                        choices=["video", "images"],
                        help="video=视频模式（默认）; images=图文模式（多图笔记），--media 传逗号分隔图片路径")
    parser.add_argument("--uniquify", action="store_true",
                        help="(默认已开) 发布前把视频重编码成唯一副本+随机文件名，绕开平台『重复内容』(409)拦截")
    parser.add_argument("--no-uniquify", action="store_true",
                        help="关闭视频唯一化（默认开）——只有确定要传原片不怕重复内容拦截时才用")
    args = parser.parse_args()

    platforms = [p.strip() for p in args.platform.split(",") if p.strip()]
    for p in platforms:
        if p not in PLATFORMS:
            print(f"未知平台: {p}（可选: {list(PLATFORMS)}）", file=sys.stderr)
            sys.exit(1)

    tags = [t.strip() for t in args.tags.split(",") if t.strip()] if args.tags else []
    media = [m.strip() for m in args.media.split(",") if m.strip()]
    # 视频默认就唯一化（重编码改内容指纹 + 随机文件名），绕开平台「重复内容/网络异常」(409) 拦截。
    # 不再依赖调用方记得加 --uniquify；真要原片可加 --no-uniquify。
    if args.media_type == "video" and not getattr(args, "no_uniquify", False):
        media = [uniquify_video(m) for m in media]

    content = args.content.replace("\\n", "\n")

    overall_ok = True
    for p in platforms:
        attempt = 0
        success = False
        while attempt < max(1, args.retry):
            attempt += 1
            if attempt > 1:
                profile = PLATFORMS[p]["profile"]
                print(f"\n[i] {PLATFORMS[p]['name']} 第 {attempt}/{args.retry} 次重试...")
                _kill_profile_chrome(profile)
            try:
                ok = upload_one(p, args.title, content, tags, media,
                                manual_only=args.manual, auto_publish=args.auto_publish,
                                media_type=args.media_type)
            except KeyboardInterrupt:
                print(f"\n[!] 用户中断")
                sys.exit(130)
            except Exception as e:
                print(f"[!] upload_one 抛错: {e}")
                ok = False
            if ok:
                success = True
                print(f"\n✅ {PLATFORMS[p]['name']} 发布成功（attempt {attempt}）")
                break
            # 失败：杀 chrome 准备重试
            _kill_profile_chrome(PLATFORMS[p]["profile"])
        if not success:
            print(f"\n❌ {PLATFORMS[p]['name']} {args.retry} 次重试后仍未成功")
            overall_ok = False
        # 多平台之间
        if len(platforms) > 1 and p != platforms[-1] and not args.manual:
            try:
                input(f"\n按回车继续到下一个平台 ({platforms[platforms.index(p)+1]})...")
            except EOFError:
                pass

    sys.exit(0 if overall_ok else 1)


if __name__ == "__main__":
    main()
