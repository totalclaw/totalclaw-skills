# Build Log

边做边验证的进展记录。

## 阶段 1：骨架 ✅ (2026-05-26)
- 目录结构、SKILL.md、README

## 阶段 2：setup.py 环境检测 ✅
- ffmpeg/ffmpeg-full、whisper.cpp、Python 3.10+、Selenium、TTS 包
- 验证：`python3 setup.py --check` 输出环境状态 JSON

## 阶段 3：单脚本逐个写 ✅
- ✅ `slideshow.py` — 用 4 张测试图，输出 720×1280 8.5s H.264 视频
- ✅ `tts.py` — Index-TTS-2/ChatTTS 双引擎；代码完成，待装 torch + 模型
- ✅ `transcribe.py` — whisper.cpp 封装；模型 tiny (74MB) 已下载
- ✅ `fetch_bgm.py` — Pixabay 网爬被 403 → 改 API + 本地兜底；7 个 procedural BGM 已 seed
- ✅ `generate_bgm.py` — 从 redbook-creator 移植
- ✅ `mix_audio.py` — 三轨混音 + 侧链 ducking；Python 3.9 兼容修复
- ✅ `burn_subtitles.py` — ASS 字幕烧录；初版用 force_style 失败 → 改 .ass 文件内嵌样式
- ✅ `auto_edit.py` — 三阶段：analyze / auto-plan / build
- ✅ `upload.py` — 三平台（小红书/抖音/视频号）合一
- ✅ `preview.py` — 手机框 HTML 预览
- ✅ `lib.py` — 共用 ffmpeg/ffprobe 定位

## 阶段 4：端到端验证

### 模式 C（视频自动剪辑）— ✅ 完全通过 2026-05-26
测试视频：`~/Desktop/skilltestpic/微信视频2026-05-26_162140_897.mp4` (24.97s)

1. `auto_edit.py analyze` → 14 转写段 + 2 场景切换 + 9 关键帧
2. `auto_edit.py auto-plan` → 10 个保留片段 / 10 条字幕 / 10 段旁白 (19.7s)
3. （手动清掉 narration 避免触发未装的 TTS）
4. `auto_edit.py build` → 720×1280 H.264 19.88s mp4，含 BGM + 10 条字幕
5. 抽帧目检：字幕渲染正确，竖屏比例正确，BGM 混入

### 模式 A（图片→幻灯片）— 🟡 部分验证
- ✅ slideshow.py 4 张图 → 8.5s 视频（带 Ken Burns + xfade）
- ✅ burn_subtitles 在该视频上烧 3 条字幕成功
- ⏸ TTS + 配音轨链路待装 torch 后验证

### 上传链路 — 🟡 仅 --manual 模式验证
- ✅ 三平台手动指引输出（含 emoji 标题）
- ⏸ selenium 自动模式待装包 + 用户登录后验证

## 阶段 5：关键发现 / 踩坑

1. **homebrew 精简 ffmpeg 没字幕/文字 filter**
   - 表现：`ffmpeg -filters` 看不到 subtitles/drawtext/ass
   - 解决：装 `ffmpeg-full`（keg-only，路径 `/opt/homebrew/opt/ffmpeg-full/bin/`）
   - lib.py 优先用 ffmpeg-full，降级 PATH 里的 ffmpeg

2. **ffmpeg-full 升级了 x265**
   - 装了 ffmpeg-full 之后系统 ffmpeg 因为 libx265.215 → 216 缺 dylib 跑不起来
   - 解决：所有脚本都用 lib.py 的 FFMPEG 常量，永远走 ffmpeg-full

3. **ffmpeg 8.1 subtitles filter 的 force_style 转义坑**
   - 表现：`subtitles=path:force_style='FontName=PingFang SC,...'` 报 No option name
   - 原因：filter 参数里再嵌单引号 + 空格 字体名解析炸
   - 解决：写 .ass 文件，样式包在 ASS 头部，filter 直接 `subtitles=file.ass`

4. **Pixabay 网爬被 403**
   - 改用官方 API（要 key，免费）+ 本地 procedural BGM 兜底
   - 兜底永远不失败（合成的、不好听但够用）

5. **Python 3.9 不支持 `str | None` 联合类型**
   - 系统 Python 是 3.9，写 3.10+ 语法会炸
   - 解决：mix_audio.py 改成无类型注解

6. **/Users/mac03/.local/bin/python3.12 是 x86_64**
   - uv 装的，跑在 Rosetta 下，没 MPS 加速
   - 影响 TTS 性能（torch MPS 不可用）
   - 建议：装 brew python@3.11（arm64 原生），后续 setup.py 应做架构检测

## 阶段 6：待办

- [ ] 安装 torch + Index-TTS-2，验证 TTS 一句话
- [ ] 端到端跑通模式 A（含 TTS）
- [ ] selenium 真上传到三平台一次（用户配合扫码）
- [ ] arm64 Python 检测 + 提示用户切换
- [ ] 准备 free music archive 兜底（Pixabay 没 key 时质量更好）
