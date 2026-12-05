---
name: agent-self-governance
description: |
  自治代理的自治协议：WAL（预写日志）、VBR（报告前验证）、ADL（反发散限制）、VFM（物有所值）和 IKL（基础设施知识日志记录）。在以下情况下使用：(1) 收到用户更正 - 在响应之前记录它，(2) 做出重要的决定或分析 - 在继续之前记录它，(3) 预压缩内存刷新 - 将工作缓冲区刷新到 WAL，(4) 会话启动 - 重播未应用的 WAL 条目以恢复丢失的上下文，(5) 任何时候你想确保某些内容在压缩中幸存下来，(6) 在声明任务完成之前 - 验证它，(7) 定期自检 - 我是否偏离了我的角色？ (8) 成本跟踪——昂贵的操作值得吗？ (9) 发现基础设施——立即记录硬件/服务规格。
description_en: "Autonomy protocols for autonomous agents: WAL (Write-Ahead Log), VBR (Verify Before Report), ADL (Anti-Divergence Limit), VFM (Value For Money), and IKL (Infrastructure Knowledge Logging). Use when: (1) receiving a user correction - log it before responding, (2) making an important decision or analysis - log it before continuing, (3) pre-compaction memory flush - flush the working buffer to WAL, (4) session start - replay unapplied WAL entries to recover lost context, (5) any time you want to ensure something survives compaction, (6) before declaring a task complete - verify it, (7) periodic self-check - have I drifted from my role? (8) cost tracking - are expensive operations worth it? (9) discovering infrastructure - log hardware/service specs immediately."
description_ar: "بروتوكول الحكم الذاتي للوكلاء المستقلين: WAL (سجل الكتابة المسبقة)، VBR (التحقق قبل الإبلاغ)، ADL (حدود مكافحة الانحراف)، VFM (القيمة مقابل التكلفة)، وIKL (تسجيل معرفة البنية التحتية). استخدمه عندما: (1) تتلقى تصحيحًا من المستخدم - سجّله قبل الرد، (2) تتخذ قرارًا أو تحليلًا مهمًا - سجّله قبل المتابعة، (3) تحديث الذاكرة قبل الضغط - افرغ مخزن العمل إلى WAL، (4) بدء الجلسة - أعد تشغيل إدخالات WAL غير المطبقة لاستعادة السياق المفقود، (5) كلما أردت ضمان بقاء شيء ما بعد الضغط، (6) قبل إعلان اكتمال المهمة - تحقق منها، (7) فحص ذاتي دوري - هل انحرفت عن دوري؟ (8) تتبع التكاليف - هل العمليات المكلفة تستحق؟ (9) اكتشاف البنية التحتية - سجّل مواصفات الأجهزة/الخدمات فورًا."
description_ms: "Protokol autonomi untuk ejen autonomi: WAL (log tulis awal), VBR (pengesahan sebelum laporan), ADL (had anti-pencapahan), VFM (nilai wang) dan IKL (log pengetahuan infrastruktur). Gunakan dalam situasi berikut: (1) menerima pembetulan pengguna - rekod sebelum bertindak balas, (2) membuat keputusan atau analisis penting - rekod sebelum meneruskan, (3) muat semula memori pra-mampat - muat semula penimbal kerja ke WAL, (4) Sesi dimulakan - main semula entri WAL yang belum digunakan untuk memulihkan konteks yang hilang, (5) bila-bila masa anda ingin memastikan sesuatu bertahan melalui pemampatan, (6) sebelum mengisytiharkan tugas selesai - sahkan, (7) semakan kendiri berkala - adakah saya menyimpang daripada Peranan saya? (8) penjejakan kos - adakah operasi mahal berbaloi? (9) menemui infrastruktur - rekod spesifikasi perkakasan/perkhidmatan dengan segera."
description_vi: "Giao thức tự trị của tác nhân tự trị: WAL (ghi nhật ký trước), VBR (xác minh trước báo cáo), ADL (giới hạn chống phân kỳ), VFM (giá trị đồng tiền) và IKL (ghi nhật ký tri thức hạ tầng). Sử dụng khi: (1) nhận được chỉnh sửa của người dùng - ghi lại trước khi phản hồi, (2) đưa ra quyết định hoặc phân tích quan trọng - ghi lại trước khi tiếp tục, (3) làm mới bộ nhớ trước nén - xả bộ đệm làm việc vào WAL, (4) Phiên khởi động - phát lại các mục WAL chưa áp dụng để khôi phục ngữ cảnh bị mất, (5) bất cứ khi nào bạn muốn đảm bảo nội dung nào đó sống sót qua nén, (6) trước khi tuyên bố hoàn thành nhiệm vụ - xác minh nó, (7) tự kiểm tra định kỳ - tôi có lệch khỏi Vai trò của mình không? (8) theo dõi chi phí — thao tác tốn kém có đáng không? (9) khám phá hạ tầng — ghi lại ngay thông số phần cứng/dịch vụ."

---

# Agent Self-Governance

Five protocols that prevent agent failure modes: losing context, false completion claims, persona drift, wasteful spending, and infrastructure amnesia.

## 1. WAL (Write-Ahead Log)

**Rule: Write before you respond.** If something is worth remembering, WAL it first.

| Trigger | Action Type | Example |
|---------|------------|---------|
| User corrects you | `correction` | "No, use Podman not Docker" |
| Key decision | `decision` | "Using CogVideoX-2B for text-to-video" |
| Important analysis | `analysis` | "WAL patterns should be core infra not skills" |
| State change | `state_change` | "GPU server SSH key auth configured" |

```bash
# Write before responding
python3 scripts/wal.py append <agent_id> correction "Use Podman not Docker"

# Working buffer (batch, flush before compaction)
python3 scripts/wal.py buffer-add <agent_id> decision "Some decision"
python3 scripts/wal.py flush-buffer <agent_id>

# Session start: replay lost context
python3 scripts/wal.py replay <agent_id>

# After incorporating a replayed entry
python3 scripts/wal.py mark-applied <agent_id> <entry_id>

# Maintenance
python3 scripts/wal.py status <agent_id>
python3 scripts/wal.py prune <agent_id> --keep 50
```

### Integration Points
- **Session start** → `replay` to recover lost context
- **User correction** → `append` BEFORE responding
- **Pre-compaction flush** → `flush-buffer` then write daily memory
- **During conversation** → `buffer-add` for less critical items

## 2. VBR (Verify Before Reporting)

**Rule: Don't say "done" until verified.** Run a check before claiming completion.

```bash
# Verify a file exists
python3 scripts/vbr.py check task123 file_exists /path/to/output.py

# Verify a file was recently modified
python3 scripts/vbr.py check task123 file_changed /path/to/file.go

# Verify a command succeeds
python3 scripts/vbr.py check task123 command "cd /tmp/repo && go test ./..."

# Verify git is pushed
python3 scripts/vbr.py check task123 git_pushed /tmp/repo

# Log verification result
python3 scripts/vbr.py log <agent_id> task123 true "All tests pass"

# View pass/fail stats
python3 scripts/vbr.py stats <agent_id>
```

### When to VBR
- After code changes → `check command "go test ./..."`
- After file creation → `check file_exists /path`
- After git push → `check git_pushed /repo`
- After sub-agent task → verify the claimed output exists

## 3. ADL (Anti-Divergence Limit)

**Rule: Stay true to your persona.** Track behavioral drift from SOUL.md.

```bash
# Analyze a response for anti-patterns
python3 scripts/adl.py analyze "Great question! I'd be happy to help you with that!"

# Log a behavioral observation
python3 scripts/adl.py log <agent_id> anti_sycophancy "Used 'Great question!' in response"
python3 scripts/adl.py log <agent_id> persona_direct "Shipped fix without asking permission"

# Calculate divergence score (0=aligned, 1=fully drifted)
python3 scripts/adl.py score <agent_id>

# Check against threshold
python3 scripts/adl.py check <agent_id> --threshold 0.7

# Reset after recalibration
python3 scripts/adl.py reset <agent_id>
```

### Anti-Patterns Tracked
- **Sycophancy** — "Great question!", "I'd be happy to help!"
- **Passivity** — "Would you like me to", "Shall I", "Let me know if"
- **Hedging** — "I think maybe", "It might be possible"
- **Verbosity** — Response length exceeding expected bounds

### Persona Signals (Positive)
- **Direct** — "Done", "Fixed", "Ship", "Built"
- **Opinionated** — "I'd argue", "Better to", "The right call"
- **Action-oriented** — "Spawning", "On it", "Kicking off"

## 4. VFM (Value-For-Money)

**Rule: Track cost vs value.** Don't burn premium tokens on budget tasks.

```bash
# Log a completed task with cost
python3 scripts/vfm.py log <agent_id> monitoring glm-4.7 37000 0.03 0.8

# Calculate VFM scores
python3 scripts/vfm.py score <agent_id>

# Cost breakdown by model and task
python3 scripts/vfm.py report <agent_id>

# Get optimization suggestions
python3 scripts/vfm.py suggest <agent_id>
```

### Task → Tier Guidelines
| Task Type | Recommended Tier | Models |
|-----------|-----------------|--------|
| Monitoring, formatting, summarization | Budget | GLM, DeepSeek, Haiku |
| Code generation, debugging, creative | Standard | Sonnet, Gemini Pro |
| Architecture, complex analysis | Premium | Opus, Sonnet+thinking |

### When to Check VFM
- After spawning sub-agents → log cost and outcome
- During heartbeat → run `suggest` for optimization tips
- Weekly review → run `report` for cost breakdown

## 5. IKL (Infrastructure Knowledge Logging)

**Rule: Log infrastructure facts immediately.** When you discover hardware specs, service configs, or network topology, write it down BEFORE continuing.

### Triggers
| Discovery Type | Log To | Example |
|----------------|--------|---------|
| Hardware specs | TOOLS.md | "GPU server has 3 GPUs: RTX 3090 + 3080 + 2070 SUPER" |
| Service configs | TOOLS.md | "ComfyUI runs on port 8188, uses /data/ai-stack" |
| Network topology | TOOLS.md | "Pi at 192.168.99.25, GPU server at 10.0.0.44" |
| Credentials/auth | memory/encrypted/ | "SSH key: ~/.ssh/id_ed25519_alexchen" |
| API endpoints | TOOLS.md or skill | "Moltbook API: POST /api/v1/posts" |

### Commands to Run on Discovery
```bash
# Hardware discovery
nvidia-smi --query-gpu=index,name,memory.total --format=csv
lscpu | grep -E "Model name|CPU\(s\)|Thread"
free -h
df -h

# Service discovery  
systemctl list-units --type=service --state=running
docker ps  # or podman ps
ss -tlnp | grep LISTEN

# Network discovery
ip addr show
cat /etc/hosts
```

### The IKL Protocol
1. **SSH to new server** → Run hardware/service discovery commands
2. **Before responding** → Update TOOLS.md with specs
3. **New service discovered** → Log port, path, config location
4. **Credentials obtained** → Encrypt and store in memory/encrypted/

### Anti-Pattern: "I'll Remember"
❌ "The GPU server has 3 GPUs" (only in conversation)
✅ "The GPU server has 3 GPUs" → Update TOOLS.md → then continue

**Memory is limited. Files are permanent. IKL before you forget.**
