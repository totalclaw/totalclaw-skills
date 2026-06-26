# 配方：探店视频 → 三平台发布（真实成功流程）

以「花涤·诚」茶馆为例，端到端跑通的完整流程。两条出片路线，发布相同。

## A. 出片（二选一）

### A1. Seedance AI 动态版（吸引眼球首选）
```bash
# agent 写 spec.json（素材图 + 运镜/魔幻 prompt + caption），见 seedance-guide.md
python3 "${SKILL_DIR}/scripts/make_video_seedance.py" \
  --spec spec.json --output final.mp4 --model fast
```
真实案例：`examples/seedance_trial/FINAL_seedance_30s.mp4`（6 镜头魔幻版）。

### A2. Remotion 幻灯片版（无 AI 预算时）
```bash
python3 "${SKILL_DIR}/scripts/fetch_bgm.py" --mood chill --duration 35 --output /tmp/bgm.mp3
python3 "${SKILL_DIR}/scripts/slideshow_remotion.py" --spec spec.json --output final.mp4 --beat-snap --bpm 90
```
真实案例：`examples/mode_a_v6/final.mp4`。

## B. 写三平台文案
按 `creative-guide.md` 第 8-9 节。三份分别存 `post_redbook.txt` / `post_douyin.txt` / `post_wxchannels.txt`。
- 小红书 600-1000 字长正文
- 抖音 50-150 字
- 视频号 50-100 字 + 标题不含 `·｜`

## C. 一键发三平台
```bash
python3 "${SKILL_DIR}/scripts/upload.py" --platform redbook --auto-publish --retry 3 \
  --title "$T_XHS" --content "$(cat post_redbook.txt)" --tags "$TAGS_XHS" --media final.mp4
python3 "${SKILL_DIR}/scripts/upload.py" --platform douyin --auto-publish --retry 3 \
  --title "$T_DOU" --content "$(cat post_douyin.txt)" --tags "$TAGS_DOU" --media final.mp4
python3 "${SKILL_DIR}/scripts/upload.py" --platform wxchannels --auto-publish --retry 3 \
  --title "$T_WX" --content "$(cat post_wxchannels.txt)" --tags "$TAGS_WX" --media final.mp4
```

图文模式（多图笔记）加 `--media-type images --media img1.jpg,img2.jpg,...`。

## 关键踩坑（已在 upload.py 内置处理）
- 三平台首发都要扫码（视频号微信扫码，profile 留 2-4 周）
- 视频上传在 shadow DOM → CDP `DOM.setFileInputFiles`
- 视频号发布按钮是 Vue → native MouseEvent dispatch；标题 Vue v-model → CDP `Input.insertText`
- 视频号短标题 `·｜` 自动清洗；小红书正文 1000 字硬上限自动截断
- 视频还在传时弹「请上传视频」→ 循环点发布最多 24×5s
- 发布成功后按钮 disable 防重复 → 识别为成功

## 三平台验证 URL（成功标志）
- 小红书 `/publish/success`
- 抖音 `/creator-micro/content/manage`
- 视频号 `/platform/post/list`（视频）/ 图文管理列表出现新条目（图文）
