# Feishu Minutes (妙记) Skill

Fetch info, stats, transcript, and media from Feishu Minutes.

## Usage

```bash
node skills/feishu-minutes/index.js process <minutes_token> --out <output_dir>
```

- `<minutes_token>`: The token from the Minutes URL (e.g., `mmcn...`).
- `--out`: Optional output directory (defaults to `memory/feishu_minutes/<token>`).

## Output
- `info.json`: Basic metadata.
- `stats.json`: View/Comment stats.
- `subtitle.json`: Raw transcript data.
- `transcript.md`: Readable transcript.
- `media.mp4`: Video/Audio recording.

---

## 中文说明

# Feishu Minutes (妙记) Skill

从飞书妙记获取信息、统计数据、转录文本和媒体。

## 用法

```bash
node skills/feishu-minutes/index.js process <minutes_token> --out <output_dir>
```

- `<minutes_token>`：妙记 URL 中的 token（例如 `mmcn...`）。
- `--out`：可选的输出目录（默认为 `memory/feishu_minutes/<token>`）。

## 输出
- `info.json`：基本元数据。
- `stats.json`：浏览/评论统计数据。
- `subtitle.json`：原始转录数据。
- `transcript.md`：可读的转录文本。
- `media.mp4`：视频/音频录制文件。
