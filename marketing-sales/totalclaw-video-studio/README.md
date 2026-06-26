# Video Studio

通用视频创作 + 三平台一键发布 Claude Code skill。

## 能做什么

1. **图片 → 幻灯片视频**（配音 + BGM + 字幕，Ken Burns 缓推 + 转场 / Remotion 爆款动态合成）
2. 🔥 **Seedance AI 图生视频**（素材图 + 运镜/魔幻提示词 → 真·电影级动态 clip → 拼接 + BGM + 字幕。商业宣发首选）
3. **视频自动剪辑**（whisper 转写 + Claude 选段 + 重组 + 配音 + BGM）
4. **一键发布**到小红书 / 抖音 / 视频号

## 安装

```bash
git clone <repo> ~/Desktop/totalclaw-video-studio
python3 ~/Desktop/totalclaw-video-studio/scripts/setup.py
python3 ~/Desktop/totalclaw-video-studio/install.py   # 同步到 ~/.totalclaw/skills/
```

setup.py 会自动检测/安装：
- ffmpeg-full（含 libass 字幕引擎）
- Python 3.10+
- whisper.cpp
- Index-TTS-2 + ChatTTS 模型（按需下载）
- Selenium + Chrome driver

**Seedance 需要火山引擎 ARK key**（可选；用 AI 生成视频时必备）：
```bash
echo 'ARK_API_KEY=ark-...' >> ~/Desktop/totalclaw-video-studio/.env
```

## 在 Claude Code 中使用

把 SKILL.md 软链到 `~/.claude/skills/totalclaw-video-studio/`：
```bash
mkdir -p ~/.claude/skills
ln -s ~/Desktop/totalclaw-video-studio ~/.claude/skills/totalclaw-video-studio
```

然后说：
- "做个小红书探店视频，素材在 ~/Desktop/photos/"
- **"用 AI 生成一段吸引眼球的探店视频"** → 走 Seedance 模式
- "把这个视频剪成 60 秒抖音"
- "三张图配上文案生成视频号"

## 模式速查

| 模式 | 出片脚本 | 适合 |
|---|---|---|
| A 幻灯片 | `scripts/slideshow_remotion.py` / `slideshow.py` | 日常 / 个人 / 无 AI 预算 |
| **B Seedance AI** 🔥 | `scripts/make_video_seedance.py` | **商业宣发，要吸引眼球** |
| C 自动剪辑 | `scripts/auto_edit.py` | 有现成视频素材 |

发布统一：`scripts/upload.py --platform redbook,douyin,wxchannels --auto-publish ...`

## 技术栈

| 模块 | 选型 | 备注 |
|---|---|---|
| 剪辑 | FFmpeg + libass | 烧字幕、混音、concat |
| 🔥 AI 图生视频 | 火山引擎 ARK / 豆包 Seedance 2.0 | image-to-video，9:16/16:9 |
| TTS | Index-TTS-2 / ChatTTS | 本地，Mac M 系列 |
| ASR | whisper.cpp | 本地，多模型可选 |
| BGM | Pixabay Music + FMA | 在线下载缓存 |
| 动态合成 | Remotion | 爆款字幕动画，节拍卡 BGM |
| 视觉理解 | Claude 多模态 | 调用方提供 |
| 上传 | Selenium 持久化 Chrome profile | 三平台合一，含登录/验证码/上传完整性等待 |

## 文档

- `SKILL.md` — agent 调用入口（必看）
- `references/seedance-guide.md` — 🔥 Seedance 运镜+魔幻提示词铁律
- `references/creative-guide.md` — 爆款探店 9 条铁律
- `references/recipes/dianpu-3platforms.md` — 端到端配方（真实成功流程）
- `references/plan-schema.md` — auto_edit plan.json schema
- `docs/BUILD_LOG.md` — 开发日志
