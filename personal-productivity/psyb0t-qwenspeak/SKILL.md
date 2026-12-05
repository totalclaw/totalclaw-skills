---
name: qwenspeak
description: 通过 SSH 上的 Qwen3-TTS 生成文本到语音。预设声音、声音克隆、声音设计。当用户想要生成语音音频、克隆语音或使用 TTS 时使用。
description_en: "Generate text-to-speech via Qwen3-TTS over SSH. Preset sounds, sound clones, sound design. Used when the user wants to generate speech audio, clone speech, or use TTS."
description_ar: "قم بإنشاء تحويل النص إلى كلام عبر Qwen3-TTS عبر SSH. الأصوات المحددة مسبقًا واستنساخ الصوت وتصميم الصوت. يُستخدم عندما يريد المستخدم إنشاء صوت الكلام أو استنساخ الكلام أو استخدام تحويل النص إلى كلام (TTS)."
description_ms: "Jana teks ke pertuturan melalui Qwen3-TTS melalui SSH. Suara pratetap, pengklonan suara, reka bentuk suara. Gunakan apabila pengguna ingin menjana audio pertuturan, mengklon suara atau menggunakan TTS."
description_vi: "Tạo chuyển văn bản thành giọng nói qua Qwen3-TTS trên SSH. Giọng đặt trước, nhân bản giọng nói, thiết kế giọng nói. Dùng khi người dùng muốn tạo âm thanh giọng nói, nhân bản giọng nói hoặc dùng TTS."
compatibility: Requires ssh and a running qwenspeak instance. QWENSPEAK_HOST and QWENSPEAK_PORT env vars must be set.
metadata:
  author: psyb0t
  homepage: https://github.com/psyb0t/docker-qwenspeak
---

# qwenspeak

YAML-driven text-to-speech over SSH using Qwen3-TTS models.

For installation and deployment, see [references/setup.md](references/setup.md).

## SSH Wrapper

Use `scripts/qwenspeak.sh` for all commands. It handles host, port, and host key acceptance via `QWENSPEAK_HOST` and `QWENSPEAK_PORT` env vars.

```bash
scripts/qwenspeak.sh <command> [args]
scripts/qwenspeak.sh <command> < input_file
scripts/qwenspeak.sh <command> > output_file
```

## TTS Generation

Submit YAML, get a job UUID back immediately, poll for progress. Jobs run sequentially — one at a time, the rest queue up.

```bash
# Get the YAML template
scripts/qwenspeak.sh "tts print-yaml" > job.yaml

# Submit job
scripts/qwenspeak.sh "tts" < job.yaml
# {"id": "550e8400-...", "status": "queued", "total_steps": 3, "total_generations": 7}

# Check progress
scripts/qwenspeak.sh "tts get-job 550e8400"

# Follow job log
scripts/qwenspeak.sh "tts get-job-log 550e8400 -f"

# Download result
scripts/qwenspeak.sh "get hello.wav" > hello.wav
```

## YAML Structure

Global settings + list of steps. Each step loads a model, runs all its generations, then unloads. Settings cascade: global > step > generation.

```yaml
steps:
  - mode: custom-voice
    model_size: 1.7b
    speaker: Ryan
    language: English
    generate:
      - text: "Hello world"
        output: hello.wav
      - text: "I cannot believe this!"
        speaker: Vivian
        instruct: "Speak angrily"
        output: angry.wav

  - mode: voice-design
    generate:
      - text: "Welcome to our store."
        instruct: "A warm, friendly young female voice with a cheerful tone"
        output: welcome.wav

  - mode: voice-clone
    model_size: 1.7b
    ref_audio: ref.wav
    ref_text: "Transcript of reference"
    generate:
      - text: "First line in cloned voice"
        output: clone1.wav
      - text: "Second line"
        output: clone2.wav
```

## Modes

**custom-voice** — Pick from 9 preset speakers. 1.7B supports emotion/style via `instruct`.

**voice-design** — Describe the voice in natural language via `instruct`. 1.7B only.

**voice-clone** — Clone from reference audio. Set `ref_audio` and `ref_text` at step level to reuse across generations. `x_vector_only: true` skips transcript.

### Emotion trick for cloned voices

Upload references with different emotions, use separate steps:

```bash
scripts/qwenspeak.sh "create-dir refs"
scripts/qwenspeak.sh "put refs/happy.wav" < me_happy.wav
scripts/qwenspeak.sh "put refs/angry.wav" < me_angry.wav
```

```yaml
steps:
  - mode: voice-clone
    ref_audio: refs/happy.wav
    ref_text: "transcript of happy ref"
    generate:
      - text: "Great news everyone!"
        output: happy1.wav

  - mode: voice-clone
    ref_audio: refs/angry.wav
    ref_text: "transcript of angry ref"
    generate:
      - text: "This is unacceptable"
        output: angry1.wav
```

## Job Management

```bash
scripts/qwenspeak.sh "tts list-jobs"              # list all
scripts/qwenspeak.sh "tts list-jobs --json"        # JSON output
scripts/qwenspeak.sh "tts get-job <id>"            # job details
scripts/qwenspeak.sh "tts get-job-log <id>"        # view log
scripts/qwenspeak.sh "tts get-job-log <id> -f"     # follow log
scripts/qwenspeak.sh "tts cancel-job <id>"         # cancel
```

Statuses: `queued` → `running` → `completed` | `failed` | `cancelled`

Completed jobs auto-cleaned after 1 day, all jobs after 1 week. UUID prefixes work (e.g. first 8 chars).

## File Operations

All paths relative to the work directory. Traversal blocked.

| Command                | Description                        |
| ---------------------- | ---------------------------------- |
| `put <path>`           | Upload file from stdin             |
| `get <path>`           | Download file to stdout            |
| `list-files [--json]`  | List directory                     |
| `remove-file <path>`   | Delete a file                      |
| `create-dir <path>`    | Create directory                   |
| `remove-dir <path>`    | Remove empty directory             |
| `move-file <src> <dst>`| Move or rename                     |
| `copy-file <src> <dst>`| Copy a file                        |
| `file-exists <path>`   | Check if file exists (true/false)  |
| `search-files <glob>`  | Glob search (`**` recursive)       |

## Speakers

| Speaker  | Gender | Language | Description                                    |
| -------- | ------ | -------- | ---------------------------------------------- |
| Vivian   | Female | Chinese  | Bright, slightly edgy young voice              |
| Serena   | Female | Chinese  | Warm, gentle young voice                       |
| Uncle_Fu | Male   | Chinese  | Seasoned, low mellow timbre                    |
| Dylan    | Male   | Chinese  | Youthful Beijing dialect, clear natural timbre |
| Eric     | Male   | Chinese  | Lively Chengdu/Sichuan dialect, slightly husky |
| Ryan     | Male   | English  | Dynamic with strong rhythmic drive             |
| Aiden    | Male   | English  | Sunny American, clear midrange                 |
| Ono_Anna | Female | Japanese | Playful, light nimble timbre                   |
| Sohee    | Female | Korean   | Warm with rich emotion                         |

## YAML Options

All settings cascade: global > step > generation.

| Field                | Default   | Description                                                         |
| -------------------- | --------- | ------------------------------------------------------------------- |
| `dtype`              | `float32` | float32, float16, bfloat16 (float16/bfloat16 GPU only)             |
| `flash_attn`         | `auto`    | FlashAttention-2: auto-detects, auto-switches float32→bfloat16     |
| `temperature`        | `0.9`     | Sampling temperature                                                |
| `top_k`              | `50`      | Top-k sampling                                                      |
| `top_p`              | `1.0`     | Top-p / nucleus sampling                                            |
| `repetition_penalty` | `1.05`    | Repetition penalty                                                  |
| `max_new_tokens`     | `2048`    | Max codec tokens to generate                                        |
| `no_sample`          | `false`   | Greedy decoding                                                     |
| `streaming`          | `false`   | Streaming mode (lower latency)                                      |
| `mode`               | required  | Step only: `custom-voice`, `voice-design`, or `voice-clone`         |
| `model_size`         | `1.7b`    | Step only: `1.7b` or `0.6b`                                        |
| `text`               | required  | Text to synthesize                                                  |
| `output`             | required  | Output file path                                                    |
| `speaker`            | `Vivian`  | custom-voice: speaker name                                          |
| `language`           | `Auto`    | Language for synthesis                                               |
| `instruct`           | -         | custom-voice: emotion/style; voice-design: voice description        |
| `ref_audio`          | -         | voice-clone: reference audio file path                              |
| `ref_text`           | -         | voice-clone: transcript of reference audio                          |
| `x_vector_only`      | `false`   | voice-clone: use speaker embedding only                             |

---

## 中文说明

# qwenspeak

通过 SSH 使用 Qwen3-TTS 模型实现 YAML 驱动的文本转语音。

关于安装和部署，请参阅 [references/setup.md](references/setup.md)。

## SSH 封装脚本

所有命令均使用 `scripts/qwenspeak.sh`。它通过 `QWENSPEAK_HOST` 和 `QWENSPEAK_PORT` 环境变量处理主机、端口和主机密钥接受。

```bash
scripts/qwenspeak.sh <command> [args]
scripts/qwenspeak.sh <command> < input_file
scripts/qwenspeak.sh <command> > output_file
```

## TTS 生成

提交 YAML，立即返回一个作业 UUID，然后轮询进度。作业按顺序运行——一次一个，其余排队等待。

```bash
# Get the YAML template
scripts/qwenspeak.sh "tts print-yaml" > job.yaml

# Submit job
scripts/qwenspeak.sh "tts" < job.yaml
# {"id": "550e8400-...", "status": "queued", "total_steps": 3, "total_generations": 7}

# Check progress
scripts/qwenspeak.sh "tts get-job 550e8400"

# Follow job log
scripts/qwenspeak.sh "tts get-job-log 550e8400 -f"

# Download result
scripts/qwenspeak.sh "get hello.wav" > hello.wav
```

## YAML 结构

全局设置 + 步骤列表。每个步骤加载一个模型，运行其所有生成任务，然后卸载。设置按级联方式生效：全局 > 步骤 > 生成。

```yaml
steps:
  - mode: custom-voice
    model_size: 1.7b
    speaker: Ryan
    language: English
    generate:
      - text: "Hello world"
        output: hello.wav
      - text: "I cannot believe this!"
        speaker: Vivian
        instruct: "Speak angrily"
        output: angry.wav

  - mode: voice-design
    generate:
      - text: "Welcome to our store."
        instruct: "A warm, friendly young female voice with a cheerful tone"
        output: welcome.wav

  - mode: voice-clone
    model_size: 1.7b
    ref_audio: ref.wav
    ref_text: "Transcript of reference"
    generate:
      - text: "First line in cloned voice"
        output: clone1.wav
      - text: "Second line"
        output: clone2.wav
```

## 模式

**custom-voice** — 从 9 个预设说话人中选择。1.7B 通过 `instruct` 支持情感/风格。

**voice-design** — 通过 `instruct` 用自然语言描述声音。仅限 1.7B。

**voice-clone** — 从参考音频克隆。在步骤级别设置 `ref_audio` 和 `ref_text` 可在多次生成中复用。`x_vector_only: true` 会跳过转录文本。

### 克隆声音的情感技巧

上传带有不同情感的参考音频，使用各自独立的步骤：

```bash
scripts/qwenspeak.sh "create-dir refs"
scripts/qwenspeak.sh "put refs/happy.wav" < me_happy.wav
scripts/qwenspeak.sh "put refs/angry.wav" < me_angry.wav
```

```yaml
steps:
  - mode: voice-clone
    ref_audio: refs/happy.wav
    ref_text: "transcript of happy ref"
    generate:
      - text: "Great news everyone!"
        output: happy1.wav

  - mode: voice-clone
    ref_audio: refs/angry.wav
    ref_text: "transcript of angry ref"
    generate:
      - text: "This is unacceptable"
        output: angry1.wav
```

## 作业管理

```bash
scripts/qwenspeak.sh "tts list-jobs"              # list all
scripts/qwenspeak.sh "tts list-jobs --json"        # JSON output
scripts/qwenspeak.sh "tts get-job <id>"            # job details
scripts/qwenspeak.sh "tts get-job-log <id>"        # view log
scripts/qwenspeak.sh "tts get-job-log <id> -f"     # follow log
scripts/qwenspeak.sh "tts cancel-job <id>"         # cancel
```

状态：`queued` → `running` → `completed` | `failed` | `cancelled`

已完成的作业在 1 天后自动清理，所有作业在 1 周后清理。支持 UUID 前缀（例如前 8 个字符）。

## 文件操作

所有路径均相对于工作目录。目录穿越被阻止。

| 命令                    | 描述                               |
| ---------------------- | ---------------------------------- |
| `put <path>`           | 从标准输入上传文件                 |
| `get <path>`           | 下载文件到标准输出                 |
| `list-files [--json]`  | 列出目录                           |
| `remove-file <path>`   | 删除文件                           |
| `create-dir <path>`    | 创建目录                           |
| `remove-dir <path>`    | 删除空目录                         |
| `move-file <src> <dst>`| 移动或重命名                       |
| `copy-file <src> <dst>`| 复制文件                           |
| `file-exists <path>`   | 检查文件是否存在（true/false）     |
| `search-files <glob>`  | Glob 搜索（`**` 递归）             |

## 说话人

| 说话人   | 性别   | 语言     | 描述                                           |
| -------- | ------ | -------- | ---------------------------------------------- |
| Vivian   | 女     | 中文     | 明亮、略带锋芒的年轻嗓音                       |
| Serena   | 女     | 中文     | 温暖、温柔的年轻嗓音                           |
| Uncle_Fu | 男     | 中文     | 老练、低沉醇厚的音色                           |
| Dylan    | 男     | 中文     | 年轻的北京口音，清晰自然的音色                 |
| Eric     | 男     | 中文     | 活泼的成都/四川口音，略带沙哑                   |
| Ryan     | 男     | 英文     | 富有活力，节奏感强                             |
| Aiden    | 男     | 英文     | 阳光的美式口音，中音清晰                       |
| Ono_Anna | 女     | 日文     | 俏皮、轻盈灵动的音色                           |
| Sohee    | 女     | 韩文     | 温暖且情感丰富                                 |

## YAML 选项

所有设置均按级联方式生效：全局 > 步骤 > 生成。

| 字段                  | 默认值    | 描述                                                                |
| -------------------- | --------- | ------------------------------------------------------------------- |
| `dtype`              | `float32` | float32、float16、bfloat16（float16/bfloat16 仅限 GPU）            |
| `flash_attn`         | `auto`    | FlashAttention-2：自动检测，自动将 float32→bfloat16 切换           |
| `temperature`        | `0.9`     | 采样温度                                                            |
| `top_k`              | `50`      | Top-k 采样                                                          |
| `top_p`              | `1.0`     | Top-p / 核采样                                                      |
| `repetition_penalty` | `1.05`    | 重复惩罚                                                            |
| `max_new_tokens`     | `2048`    | 要生成的最大编解码 token 数                                         |
| `no_sample`          | `false`   | 贪婪解码                                                            |
| `streaming`          | `false`   | 流式模式（更低延迟）                                                |
| `mode`               | required  | 仅步骤级：`custom-voice`、`voice-design` 或 `voice-clone`            |
| `model_size`         | `1.7b`    | 仅步骤级：`1.7b` 或 `0.6b`                                         |
| `text`               | required  | 要合成的文本                                                        |
| `output`             | required  | 输出文件路径                                                        |
| `speaker`            | `Vivian`  | custom-voice：说话人名称                                            |
| `language`           | `Auto`    | 合成所用语言                                                        |
| `instruct`           | -         | custom-voice：情感/风格；voice-design：声音描述                     |
| `ref_audio`          | -         | voice-clone：参考音频文件路径                                       |
| `ref_text`           | -         | voice-clone：参考音频的转录文本                                     |
| `x_vector_only`      | `false`   | voice-clone：仅使用说话人嵌入                                       |
