---
name: agent-takeover
description: 如何对 Clawfinger 语音网关执行实时智能体接管——拨号、注入问候语、处理对话轮次、释放控制并观察交还。涵盖时序、端点、WebSocket 协议，并包含一个人工引导的测试用例。
description_en: "How to perform real-time agent takeover on the Clawfinger voice gateway—dial, inject a greeting, handle conversation turns, release control, and observe the handback. Covers timing, endpoints, the WebSocket protocol, and includes a human-guided test case."
description_ar: "كيفية تنفيذ تولي وكيل فوري لبوابة Clawfinger الصوتية — الاتصال، وحقن تحية، ومعالجة أدوار المحادثة، وتحرير التحكم، ومراقبة الإرجاع. يغطي التوقيت ونقاط النهاية وبروتوكول WebSocket، ويتضمن حالة اختبار بقيادة بشرية."
description_ms: "Cara melaksanakan pengambilalihan agen masa nyata pada gateway suara Clawfinger — dail, suntik ucapan alu-aluan, kendalikan pusingan perbualan, lepaskan kawalan dan perhatikan penyerahan semula. Merangkumi pemasaan, titik akhir, protokol WebSocket, dan termasuk satu kes ujian berpandu manusia."
description_vi: "Cách thực hiện tiếp quản tác nhân thời gian thực đối với cổng thoại Clawfinger — gọi điện, chèn lời chào, xử lý các lượt hội thoại, giải phóng quyền điều khiển và quan sát việc bàn giao lại. Bao gồm thời điểm, điểm cuối, giao thức WebSocket và một ca kiểm thử có hướng dẫn thủ công."
metadata:
  openclaw:
    emoji: "\U0001F3AF"
    skillKey: agent-takeover
    requires:
      - plugin:clawfinger
---

# Agent Takeover — Full Lifecycle Guide

How an external agent (OpenClaw plugin, custom script, or any WebSocket client) takes control of a live phone call, handles conversation turns directly, and hands back to the local LLM.

## Architecture Overview

```
Caller  <-->  Phone App  <-->  Gateway /api/turn  <-->  Local LLM
                                      |
                                      +-- (takeover) --> Agent WS
```

Normal flow: phone sends audio to `/api/turn`, gateway runs ASR → LLM → TTS, returns audio.

Takeover flow: after `takeover`, gateway sends `turn.request` to the agent WebSocket instead of calling the local LLM. The agent replies with text, gateway runs TTS, returns audio to phone.

## Endpoints Used

### WebSocket (primary — full bidirectional control)

**`WS /api/agent/ws`** — No authentication required on the WebSocket itself. Connects, receives all bus events, and sends commands.

| Send (agent → gateway) | Fields | Description |
|-------------------------|--------|-------------|
| `dial` | `number` | Dial outbound call via ADB |
| `inject` | `text`, `session_id` | Queue TTS message for next turn poll |
| `takeover` | `session_id` | Take over LLM for this session |
| `release` | `session_id` | Hand back to local LLM |
| `hangup` | `session_id` (optional) | Force hang up call + end session |
| `get_call_state` | `session_id` | Query conversation history and state |
| `end_session` | `session_id` | Mark session ended without phone hangup |
| `inject_context` | `session_id`, `context` | Push knowledge into LLM context |
| `clear_context` | `session_id` | Remove injected knowledge |
| `ping` | — | Heartbeat |

| Receive (gateway → agent) | Fields | Description |
|----------------------------|--------|-------------|
| `dial.ack` | `ok`, `detail` | Dial result |
| `takeover.ack` | `ok`, `session_id` | Takeover confirmed |
| `release.ack` | `ok`, `session_id` | Release confirmed |
| `hangup.ack` | `ok`, `detail`, `session_id` | Hangup result |
| `turn.request` | `session_id`, `transcript`, `request_id` | **Takeover only** — caller spoke, agent must reply |
| `turn.started` | `session_id` | Turn processing began |
| `turn.transcript` | `transcript` | ASR result |
| `turn.reply` | `reply` | LLM/agent reply text |
| `turn.complete` | `metrics`, `transcript`, `reply`, `model` | Turn finished |
| `session.ended` | `session_id` | Session ended (stale sweep, hangup, or explicit end) |

### REST (alternative — no persistent connection needed)

| Method | Path | Purpose |
|--------|------|---------|
| `POST` | `/api/call/dial` | `{"number": "+49..."}` — dial via ADB |
| `POST` | `/api/call/hangup` | `{"session_id": "..."}` — force hangup |
| `POST` | `/api/call/inject` | `{"text": "...", "session_id": "..."}` — inject TTS |
| `GET` | `/api/agent/sessions` | List active session IDs |
| `GET` | `/api/agent/call/{sid}` | Full call state (history, instructions, takeover) |
| `POST` | `/api/agent/context/{sid}` | `{"context": "..."}` — inject knowledge |

**REST cannot do takeover.** Takeover requires the WebSocket for real-time `turn.request` / reply exchange. REST is fine for dial, inject, hangup, and observation.

## Takeover Turn Protocol

During takeover, the gateway replaces the local LLM with the agent for response generation:

```
Phone → /api/turn (audio) → Gateway ASR → transcript
                                              ↓
                           Gateway sends to Agent WS:
                           {"type": "turn.request",
                            "session_id": "abc123",
                            "transcript": "what caller said",
                            "request_id": "unique-id"}
                                              ↓
                           Agent replies on same WS:
                           {"reply": "agent's response",
                            "request_id": "unique-id"}
                                              ↓
                           Gateway TTS → audio → Phone
```

### Critical: `request_id` correlation

The agent **must** echo back the `request_id` from the `turn.request`. Without it, the gateway cannot match the reply to the pending turn and the request times out.

```json
// Gateway sends:
{"type": "turn.request", "session_id": "abc", "transcript": "hello", "request_id": "a1b2c3"}

// Agent must reply:
{"reply": "Hi there!", "request_id": "a1b2c3"}
```

No `type` field needed in the reply — just `reply` + `request_id`.

### Timeout and fallback

If the agent doesn't reply within the timeout (default 60s, configurable via `agent_takeover_timeout` in config), the gateway falls back to the local LLM for **that single turn**. The takeover remains active — the next turn will try the agent again.

## Timing Model

Understanding timing is critical for a smooth takeover experience.

### Phone polling cadence

The phone app polls `/api/turn` in a tight loop:
1. Record audio chunk (~2-5s of speech)
2. POST to `/api/turn`
3. Wait for response (ASR + LLM/agent + TTS)
4. Play response audio
5. Go to step 1

The phone does NOT poll on a fixed interval — it sends the next turn as soon as playback finishes and new audio is captured. Typical turn cycle: 3-8 seconds.

### Inject timing

`inject` queues a pre-synthesized TTS message. It's delivered on the **next** `/api/turn` poll, **before** ASR/LLM processing:

```
Agent injects "Hello!" at T=0
  ↓
Phone polls /api/turn at T=3  (next natural poll)
  ↓
Gateway sees pending inject → returns inject audio immediately (skips ASR/LLM)
  ↓
Phone plays "Hello!" → polls again
```

**Key implications:**
- Inject is NOT instant — there's a delay of up to one poll cycle (3-8s)
- During takeover, the phone is usually waiting for the agent's reply, so the next poll happens quickly after the agent responds
- Multiple injects queue up — each delivered on successive polls
- Inject skips ASR entirely — the phone's recorded audio is ignored for that poll

### Takeover timing

```
T=0    Agent sends {"type": "takeover", "session_id": "..."}
T=0    Gateway immediately routes future turns to agent
T=0    Agent gets {"type": "takeover.ack", "ok": true}
T=3-8  Phone polls /api/turn → gateway ASR → turn.request sent to agent
T=3-8  Agent replies → gateway TTS → phone plays agent's response
```

Takeover takes effect instantly on the gateway side. The first `turn.request` arrives on the next phone poll.

### Release timing

```
T=0    Agent sends {"type": "release", "session_id": "..."}
T=0    Gateway removes takeover → local LLM handles future turns
T=0    Agent gets {"type": "release.ack", "ok": true}
T=3-8  Phone polls /api/turn → local LLM responds (no more turn.requests to agent)
```

Release is also instant. The agent continues receiving bus events (turn.complete, etc.) but no longer gets `turn.request` messages.

### Inject + Takeover ordering

When you inject a greeting AND takeover in quick succession:

```
T=0.0  Agent injects greeting text
T=0.5  Agent sends takeover
T=3    Phone polls → gets inject (greeting plays) — takeover is active but no turn.request yet
T=8    Phone polls again → NOW it's a takeover turn → turn.request sent to agent
```

The inject is consumed first (it takes priority in the turn endpoint), then takeover kicks in on the subsequent poll. This is the correct order for "inject greeting then take over."

### Dial-to-first-turn latency

```
T=0     Agent sends dial command
T=0     ADB broadcast sent to phone
T=1-3   Phone initiates outbound call
T=5-30  Callee picks up (depends on the person)
T=+1    Phone detects call connected, sends first /api/turn (greeting)
T=+2    Gateway processes greeting (forced_reply → TTS only, no ASR/LLM)
T=+5    Greeting plays, phone captures first real audio
T=+8    First real turn arrives at gateway
```

Total dial-to-first-real-turn: 10-40 seconds depending on pickup time.

## Session Lifecycle

Sessions have a TTL of **60 seconds** of inactivity (configurable via `session_ttl`). The phone polls every 3-8s during a call, so active calls never hit the TTL. But if:

- The phone crashes or loses USB connection
- The caller hangs up and the phone doesn't send `/api/session/end`

...the session auto-ends after 60s of no polls.

**Session detection after dial:** After dialing, the agent needs the session ID. Options:
1. **Watch bus events** — a `turn.started` event with `session_id` arrives when the call connects
2. **Poll `GET /api/agent/sessions`** — check for new session IDs
3. **Send `get_call_state`** — if you know the session ID

Option 1 (events) is most reliable and fastest.

## Complete Takeover Lifecycle

```
1. CONNECT     ws://gateway:8996/api/agent/ws
2. DIAL        {"type": "dial", "number": "+49..."}
   WAIT        for dial.ack (ok: true)
3. DISCOVER    watch events for session_id (turn.started or session.started)
4. INJECT      {"type": "inject", "session_id": "...", "text": "Custom greeting"}
5. TAKEOVER    {"type": "takeover", "session_id": "..."}
   WAIT        for takeover.ack (ok: true)
6. HANDLE      receive turn.request → reply with {reply, request_id}
   REPEAT      for N turns
7. RELEASE     {"type": "release", "session_id": "..."}
   WAIT        for release.ack (ok: true)
8. OBSERVE     watch turn.complete events → model != "agent" confirms local LLM resumed
9. HANGUP      {"type": "hangup", "session_id": "..."} (optional — end call)
```

## Error Handling

| Scenario | What happens |
|----------|-------------|
| Agent WS disconnects during takeover | All takeovers auto-released, local LLM resumes |
| Agent doesn't reply within 60s | That turn falls back to local LLM; takeover stays active for next turn |
| Session ends during takeover | `session.ended` event; further turn.requests stop |
| Multiple agents take over same session | Last takeover wins (overwrites previous) |
| Takeover of non-existent session | `takeover.ack` with `ok: false` |
| Release without takeover | `release.ack` with `ok: false` |

## OpenClaw Plugin (Clawfinger)

If using the Clawfinger OpenClaw plugin, you don't need raw WebSocket code. The plugin tools map directly:

| Lifecycle step | Plugin tool |
|----------------|-------------|
| Dial | `clawfinger_dial` |
| Check sessions | `clawfinger_sessions` |
| Inspect state | `clawfinger_call_state` |
| Inject greeting | `clawfinger_inject` |
| Take over | `clawfinger_takeover` |
| Wait for caller | `clawfinger_turn_wait` — blocks until caller speaks, returns transcript + request_id |
| Reply to caller | `clawfinger_turn_reply` — send response text with the request_id |
| Release | `clawfinger_release` |
| Hang up | `clawfinger_hangup` |

**Takeover tool workflow:**
```
clawfinger_takeover(session_id)     → "Takeover active."
clawfinger_turn_wait()              → {transcript: "...", request_id: "abc123"}
clawfinger_turn_reply(request_id, reply)  → "Reply sent."
clawfinger_turn_wait()              → next turn...
clawfinger_turn_reply(...)          → ...
clawfinger_release(session_id)      → "Released."
```

Slash commands: `/clawfinger dial +49...`, `/clawfinger takeover <sid>`, `/clawfinger release <sid>`, `/clawfinger hangup`.

---

## Test Case: Human-Guided Takeover (3 turns)

A complete test walkthrough. Requires: gateway running, phone connected via ADB, a real phone number to call.

### Prerequisites

- Gateway running on `127.0.0.1:8996`
- Phone connected via ADB (`adb devices` shows device)
- ADB reverse active (`adb reverse tcp:8996 tcp:8996`)
- `websockets` Python package installed (`pip install websockets`)

### Test Script

Save as `test_takeover.py` in the gateway directory:

```python
#!/usr/bin/env python3
"""Live takeover test: dial, inject greeting, handle 3 turns, release."""

import asyncio
import json
import time

import websockets

GW = "ws://127.0.0.1:8996/api/agent/ws"
DIAL_NUMBER = "+49123456789"  # <-- change to your number
GREETING = (
    "Hello! This is a test from the agent takeover system. "
    "I am now controlling this call. Please say something "
    "and I will respond for three turns, then hand back to the local assistant."
)
REPLIES = [
    "That's interesting! I heard you clearly. This is turn one of three. Say something else.",
    "Got it! That was turn two. One more turn, then I hand back to the local assistant.",
    "Perfect, that was turn three! Releasing control now. You should notice a change. Goodbye from the agent!",
]


async def main():
    print(f"[*] Connecting to agent WS: {GW}")
    async with websockets.connect(GW) as ws:
        print("[+] Connected")

        # Helper: drain pending events
        async def drain(timeout=1.0):
            events = []
            try:
                while True:
                    raw = await asyncio.wait_for(ws.recv(), timeout=timeout)
                    ev = json.loads(raw)
                    events.append(ev)
                    print(f"    [event] {ev.get('type', '?')}")
            except asyncio.TimeoutError:
                pass
            return events

        await drain(0.5)

        # 1. Dial
        print(f"\n[1] Dialing {DIAL_NUMBER}...")
        await ws.send(json.dumps({"type": "dial", "number": DIAL_NUMBER}))
        while True:
            ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=15))
            print(f"    [event] {ev.get('type')}")
            if ev.get("type") == "dial.ack":
                if not ev.get("ok"):
                    print(f"    FAIL: {ev.get('detail')}")
                    return
                print("    OK: dial succeeded")
                break

        # 2. Wait for session
        print("\n[2] Waiting for call pickup (up to 60s)...")
        session_id = None
        start = time.time()
        while time.time() - start < 60:
            try:
                ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=2))
                print(f"    [event] {ev.get('type')}")
                if ev.get("session_id"):
                    session_id = ev["session_id"]
                    print(f"    OK: session = {session_id}")
                    break
            except asyncio.TimeoutError:
                pass
        if not session_id:
            events = await drain(5.0)
            for ev in events:
                if ev.get("session_id"):
                    session_id = ev["session_id"]
                    break
        if not session_id:
            print("    FAIL: no session appeared")
            return

        # 3. Inject greeting
        print(f"\n[3] Injecting greeting...")
        await ws.send(json.dumps({
            "type": "inject", "session_id": session_id, "text": GREETING,
        }))
        print("    OK: greeting queued (delivers on next turn poll)")
        await asyncio.sleep(0.5)

        # 4. Takeover
        print(f"\n[4] Taking over session {session_id[:12]}...")
        await ws.send(json.dumps({"type": "takeover", "session_id": session_id}))
        while True:
            ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=10))
            print(f"    [event] {ev.get('type')}")
            if ev.get("type") == "takeover.ack":
                print(f"    OK: takeover {'succeeded' if ev.get('ok') else 'FAILED'}")
                if not ev.get("ok"):
                    return
                break

        # 5. Handle 3 turns
        print(f"\n[5] Handling {len(REPLIES)} turns...")
        turns = 0
        while turns < len(REPLIES):
            try:
                ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=90))
                if ev.get("type") == "turn.request":
                    turns += 1
                    rid = ev.get("request_id", "")
                    print(f"\n    Turn {turns}/{len(REPLIES)}")
                    print(f"      Caller: {ev.get('transcript', '')!r}")
                    print(f"      Reply:  {REPLIES[turns-1]!r}")
                    await ws.send(json.dumps({
                        "reply": REPLIES[turns - 1], "request_id": rid,
                    }))
                    print(f"      Sent (request_id={rid[:8]}...)")
                else:
                    print(f"    [event] {ev.get('type')}")
            except asyncio.TimeoutError:
                print(f"    TIMEOUT after {turns} turns")
                break

        # 6. Release
        print(f"\n[6] Releasing takeover...")
        await ws.send(json.dumps({"type": "release", "session_id": session_id}))
        while True:
            ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=10))
            print(f"    [event] {ev.get('type')}")
            if ev.get("type") == "release.ack":
                print(f"    OK: released, local LLM resumes")
                break

        # 7. Observe post-release
        print(f"\n[7] Observing post-release (30s)...")
        t0 = time.time()
        while time.time() - t0 < 30:
            try:
                ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=5))
                etype = ev.get("type", "")
                if etype == "turn.complete":
                    model = ev.get("model", ev.get("metrics", {}).get("llm_model", ""))
                    print(f"    [turn] model={model} reply={ev.get('reply', '')[:60]!r}")
                elif etype == "session.ended":
                    print(f"    [session ended]")
                    break
                else:
                    print(f"    [event] {etype}")
            except asyncio.TimeoutError:
                print("    (quiet)")

        print("\n[*] Test complete!")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[*] Interrupted")
    except Exception as e:
        print(f"\n[!] Error: {e}")
        raise
```

### Running the Test

```bash
cd /path/to/gateway
python3 test_takeover.py
```

### Expected Output

```
[*] Connecting to agent WS: ws://127.0.0.1:8996/api/agent/ws
[+] Connected
    [event] agent.connected

[1] Dialing +49123456789...
    [event] dial.ack
    OK: dial succeeded

[2] Waiting for call pickup (up to 60s)...
    [event] call.dial
    [event] turn.started
    OK: session = d56a80fc30dc42b5ab2cecd2484ff847

[3] Injecting greeting...
    OK: greeting queued (delivers on next turn poll)

[4] Taking over session d56a80fc30dc...
    [event] turn.reply
    [event] turn.complete
    [event] agent.inject
    [event] agent.takeover
    [event] takeover.ack
    OK: takeover succeeded

[5] Handling 3 turns...
    [event] turn.started
    [event] turn.reply          <-- this is the injected greeting being delivered
    [event] turn.complete
    [event] turn.started
    [event] turn.transcript

    Turn 1/3
      Caller: "Okay, I'm saying something."
      Reply:  "That's interesting! I heard you clearly. ..."
      Sent (request_id=36fcc0e4...)
    [event] turn.reply
    [event] turn.complete
    [event] turn.started
    [event] turn.transcript

    Turn 2/3
      Caller: "Okay, I'm saying something else."
      Reply:  "Got it! That was turn two. ..."
      Sent (request_id=3582e133...)

    ...turn 3 similar...

[6] Releasing takeover...
    [event] agent.release
    [event] release.ack
    OK: released, local LLM resumes

[7] Observing post-release (30s)...
    [event] turn.reply
    [turn] model=local/... reply='Hello! How can I help you?'

[*] Test complete!
```

### What to Verify (Human)

1. **Greeting**: You hear the custom greeting text spoken by the TTS voice
2. **Turns 1-3**: You speak, and the canned agent replies play back (not the local LLM's responses)
3. **Post-release**: After turn 3, the next time you speak, the response is clearly different — it's the local LLM's personality/style, not the canned replies
4. **Latency**: Each turn should complete in 2-8 seconds (ASR + TTS, no LLM inference during takeover)
5. **No errors**: No timeouts, no dropped turns, no silence gaps

### Troubleshooting

| Symptom | Cause | Fix |
|---------|-------|-----|
| `dial.ack` ok but no session appears | Phone not picking up (DIALER role lost, app not running) | Check DIALER role, restart app |
| `turn.request` never arrives | Takeover didn't register, or phone isn't polling | Check `takeover.ack` was `ok: true`; check phone logs |
| Greeting doesn't play | Inject arrived after takeover consumed the poll | Inject BEFORE takeover, add 0.5s delay |
| Agent reply not heard | Missing `request_id` in reply | Always echo back the exact `request_id` |
| 60s timeout on turn | Agent reply too slow | Check network, agent processing time |
| Local LLM doesn't resume after release | Release failed | Check `release.ack` was `ok: true` |
| Phone stops picking up calls | DIALER role reset (reboot) or USB issue | Run post-reboot recovery |

---

## 中文说明

# 智能体接管 — 完整生命周期指南

外部智能体（OpenClaw 插件、自定义脚本或任意 WebSocket 客户端）如何接管一通实时电话、直接处理对话轮次，并将控制交还给本地 LLM。

## 架构概览

```
Caller  <-->  Phone App  <-->  Gateway /api/turn  <-->  Local LLM
                                      |
                                      +-- (takeover) --> Agent WS
```

正常流程：手机将音频发送到 `/api/turn`，网关运行 ASR → LLM → TTS，返回音频。

接管流程：在 `takeover` 之后，网关将 `turn.request` 发送到智能体 WebSocket，而不再调用本地 LLM。智能体以文本回复，网关运行 TTS，将音频返回给手机。

## 所用端点

### WebSocket（主要——完整的双向控制）

**`WS /api/agent/ws`** — WebSocket 本身无需认证。连接后接收所有总线事件，并发送命令。

| 发送（智能体 → 网关） | 字段 | 说明 |
|-------------------------|--------|-------------|
| `dial` | `number` | 通过 ADB 拨打外呼电话 |
| `inject` | `text`、`session_id` | 为下次轮询排队一条 TTS 消息 |
| `takeover` | `session_id` | 接管此会话的 LLM |
| `release` | `session_id` | 交还给本地 LLM |
| `hangup` | `session_id`（可选） | 强制挂断电话并结束会话 |
| `get_call_state` | `session_id` | 查询对话历史和状态 |
| `end_session` | `session_id` | 标记会话结束但不挂断电话 |
| `inject_context` | `session_id`、`context` | 向 LLM 上下文推送知识 |
| `clear_context` | `session_id` | 移除已注入的知识 |
| `ping` | — | 心跳 |

| 接收（网关 → 智能体） | 字段 | 说明 |
|----------------------------|--------|-------------|
| `dial.ack` | `ok`、`detail` | 拨号结果 |
| `takeover.ack` | `ok`、`session_id` | 接管已确认 |
| `release.ack` | `ok`、`session_id` | 释放已确认 |
| `hangup.ack` | `ok`、`detail`、`session_id` | 挂断结果 |
| `turn.request` | `session_id`、`transcript`、`request_id` | **仅接管时** — 来电者已说话，智能体必须回复 |
| `turn.started` | `session_id` | 轮次处理已开始 |
| `turn.transcript` | `transcript` | ASR 结果 |
| `turn.reply` | `reply` | LLM/智能体的回复文本 |
| `turn.complete` | `metrics`、`transcript`、`reply`、`model` | 轮次已完成 |
| `session.ended` | `session_id` | 会话已结束（过期清扫、挂断或显式结束） |

### REST（备选——无需持久连接）

| 方法 | 路径 | 用途 |
|--------|------|---------|
| `POST` | `/api/call/dial` | `{"number": "+49..."}` — 通过 ADB 拨号 |
| `POST` | `/api/call/hangup` | `{"session_id": "..."}` — 强制挂断 |
| `POST` | `/api/call/inject` | `{"text": "...", "session_id": "..."}` — 注入 TTS |
| `GET` | `/api/agent/sessions` | 列出活跃会话 ID |
| `GET` | `/api/agent/call/{sid}` | 完整调用状态（历史、指令、接管） |
| `POST` | `/api/agent/context/{sid}` | `{"context": "..."}` — 注入知识 |

**REST 无法执行接管。** 接管需要 WebSocket 来进行实时的 `turn.request` / 回复交换。REST 用于拨号、注入、挂断和观察即可。

## 接管轮次协议

在接管期间，网关用智能体替代本地 LLM 来生成响应：

```
Phone → /api/turn (audio) → Gateway ASR → transcript
                                              ↓
                           Gateway sends to Agent WS:
                           {"type": "turn.request",
                            "session_id": "abc123",
                            "transcript": "what caller said",
                            "request_id": "unique-id"}
                                              ↓
                           Agent replies on same WS:
                           {"reply": "agent's response",
                            "request_id": "unique-id"}
                                              ↓
                           Gateway TTS → audio → Phone
```

### 关键：`request_id` 关联

智能体**必须**回传 `turn.request` 中的 `request_id`。否则网关无法将回复匹配到待处理的轮次，请求将超时。

```json
// Gateway sends:
{"type": "turn.request", "session_id": "abc", "transcript": "hello", "request_id": "a1b2c3"}

// Agent must reply:
{"reply": "Hi there!", "request_id": "a1b2c3"}
```

回复中无需 `type` 字段——只要 `reply` + `request_id`。

### 超时与回退

如果智能体在超时时间内未回复（默认 60 秒，可通过配置中的 `agent_takeover_timeout` 配置），网关会在**那单一轮次**回退到本地 LLM。接管保持激活——下一轮次会再次尝试智能体。

## 时序模型

理解时序对于流畅的接管体验至关重要。

### 手机轮询节奏

手机应用在一个紧凑循环中轮询 `/api/turn`：
1. 录制音频块（约 2-5 秒语音）
2. POST 到 `/api/turn`
3. 等待响应（ASR + LLM/智能体 + TTS）
4. 播放响应音频
5. 回到第 1 步

手机并非按固定间隔轮询——它在播放完成且捕获到新音频后立即发送下一轮次。典型轮次周期：3-8 秒。

### 注入时序

`inject` 排队一条预合成的 TTS 消息。它在**下一次** `/api/turn` 轮询时、在 ASR/LLM 处理**之前**被送达：

```
Agent injects "Hello!" at T=0
  ↓
Phone polls /api/turn at T=3  (next natural poll)
  ↓
Gateway sees pending inject → returns inject audio immediately (skips ASR/LLM)
  ↓
Phone plays "Hello!" → polls again
```

**关键含义：**
- 注入并非即时——存在最多一个轮询周期的延迟（3-8 秒）
- 接管期间，手机通常正在等待智能体的回复，因此智能体响应后下一次轮询会很快发生
- 多条注入会排队——每条在后续轮询中送达
- 注入完全跳过 ASR——该次轮询中手机录制的音频被忽略

### 接管时序

```
T=0    Agent sends {"type": "takeover", "session_id": "..."}
T=0    Gateway immediately routes future turns to agent
T=0    Agent gets {"type": "takeover.ack", "ok": true}
T=3-8  Phone polls /api/turn → gateway ASR → turn.request sent to agent
T=3-8  Agent replies → gateway TTS → phone plays agent's response
```

接管在网关侧立即生效。第一条 `turn.request` 在下一次手机轮询时到达。

### 释放时序

```
T=0    Agent sends {"type": "release", "session_id": "..."}
T=0    Gateway removes takeover → local LLM handles future turns
T=0    Agent gets {"type": "release.ack", "ok": true}
T=3-8  Phone polls /api/turn → local LLM responds (no more turn.requests to agent)
```

释放同样是即时的。智能体继续接收总线事件（turn.complete 等），但不再收到 `turn.request` 消息。

### 注入 + 接管的顺序

当你快速连续地注入问候语并接管时：

```
T=0.0  Agent injects greeting text
T=0.5  Agent sends takeover
T=3    Phone polls → gets inject (greeting plays) — takeover is active but no turn.request yet
T=8    Phone polls again → NOW it's a takeover turn → turn.request sent to agent
```

注入会被先消费（它在 turn 端点中优先），然后接管在后续轮询中生效。这是"先注入问候语再接管"的正确顺序。

### 拨号到首轮次延迟

```
T=0     Agent sends dial command
T=0     ADB broadcast sent to phone
T=1-3   Phone initiates outbound call
T=5-30  Callee picks up (depends on the person)
T=+1    Phone detects call connected, sends first /api/turn (greeting)
T=+2    Gateway processes greeting (forced_reply → TTS only, no ASR/LLM)
T=+5    Greeting plays, phone captures first real audio
T=+8    First real turn arrives at gateway
```

拨号到首个真实轮次的总耗时：10-40 秒，取决于接听时间。

## 会话生命周期

会话有 **60 秒**无活动的 TTL（可通过 `session_ttl` 配置）。通话期间手机每 3-8 秒轮询一次，因此活跃通话永不触及 TTL。但如果：

- 手机崩溃或失去 USB 连接
- 来电者挂断而手机未发送 `/api/session/end`

……会话会在 60 秒无轮询后自动结束。

**拨号后的会话检测：** 拨号后，智能体需要会话 ID。可选方式：
1. **监听总线事件** — 通话连接时会到达一个带 `session_id` 的 `turn.started` 事件
2. **轮询 `GET /api/agent/sessions`** — 检查新的会话 ID
3. **发送 `get_call_state`** — 如果你已知会话 ID

方式 1（事件）最可靠也最快。

## 完整接管生命周期

```
1. CONNECT     ws://gateway:8996/api/agent/ws
2. DIAL        {"type": "dial", "number": "+49..."}
   WAIT        for dial.ack (ok: true)
3. DISCOVER    watch events for session_id (turn.started or session.started)
4. INJECT      {"type": "inject", "session_id": "...", "text": "Custom greeting"}
5. TAKEOVER    {"type": "takeover", "session_id": "..."}
   WAIT        for takeover.ack (ok: true)
6. HANDLE      receive turn.request → reply with {reply, request_id}
   REPEAT      for N turns
7. RELEASE     {"type": "release", "session_id": "..."}
   WAIT        for release.ack (ok: true)
8. OBSERVE     watch turn.complete events → model != "agent" confirms local LLM resumed
9. HANGUP      {"type": "hangup", "session_id": "..."} (optional — end call)
```

## 错误处理

| 场景 | 发生的情况 |
|----------|-------------|
| 接管期间智能体 WS 断开 | 所有接管自动释放，本地 LLM 恢复 |
| 智能体 60 秒内未回复 | 该轮次回退到本地 LLM；接管对下一轮次保持激活 |
| 接管期间会话结束 | 触发 `session.ended` 事件；后续 turn.request 停止 |
| 多个智能体接管同一会话 | 最后一个接管胜出（覆盖前者） |
| 接管不存在的会话 | `takeover.ack` 返回 `ok: false` |
| 未接管即释放 | `release.ack` 返回 `ok: false` |

## OpenClaw 插件（Clawfinger）

如果使用 Clawfinger OpenClaw 插件，你无需编写原始 WebSocket 代码。插件工具直接对应：

| 生命周期步骤 | 插件工具 |
|----------------|-------------|
| 拨号 | `clawfinger_dial` |
| 检查会话 | `clawfinger_sessions` |
| 检查状态 | `clawfinger_call_state` |
| 注入问候语 | `clawfinger_inject` |
| 接管 | `clawfinger_takeover` |
| 等待来电者 | `clawfinger_turn_wait` — 阻塞直到来电者说话，返回 transcript + request_id |
| 回复来电者 | `clawfinger_turn_reply` — 用 request_id 发送响应文本 |
| 释放 | `clawfinger_release` |
| 挂断 | `clawfinger_hangup` |

**接管工具工作流：**
```
clawfinger_takeover(session_id)     → "Takeover active."
clawfinger_turn_wait()              → {transcript: "...", request_id: "abc123"}
clawfinger_turn_reply(request_id, reply)  → "Reply sent."
clawfinger_turn_wait()              → next turn...
clawfinger_turn_reply(...)          → ...
clawfinger_release(session_id)      → "Released."
```

斜杠命令：`/clawfinger dial +49...`、`/clawfinger takeover <sid>`、`/clawfinger release <sid>`、`/clawfinger hangup`。

---

## 测试用例：人工引导的接管（3 轮）

完整的测试演练。需要：网关运行中、手机通过 ADB 连接、一个可拨打的真实电话号码。

### 前置条件

- 网关运行在 `127.0.0.1:8996`
- 手机通过 ADB 连接（`adb devices` 显示设备）
- ADB reverse 已激活（`adb reverse tcp:8996 tcp:8996`）
- 已安装 `websockets` Python 包（`pip install websockets`）

### 测试脚本

在网关目录中保存为 `test_takeover.py`：

```python
#!/usr/bin/env python3
"""Live takeover test: dial, inject greeting, handle 3 turns, release."""

import asyncio
import json
import time

import websockets

GW = "ws://127.0.0.1:8996/api/agent/ws"
DIAL_NUMBER = "+49123456789"  # <-- change to your number
GREETING = (
    "Hello! This is a test from the agent takeover system. "
    "I am now controlling this call. Please say something "
    "and I will respond for three turns, then hand back to the local assistant."
)
REPLIES = [
    "That's interesting! I heard you clearly. This is turn one of three. Say something else.",
    "Got it! That was turn two. One more turn, then I hand back to the local assistant.",
    "Perfect, that was turn three! Releasing control now. You should notice a change. Goodbye from the agent!",
]


async def main():
    print(f"[*] Connecting to agent WS: {GW}")
    async with websockets.connect(GW) as ws:
        print("[+] Connected")

        # Helper: drain pending events
        async def drain(timeout=1.0):
            events = []
            try:
                while True:
                    raw = await asyncio.wait_for(ws.recv(), timeout=timeout)
                    ev = json.loads(raw)
                    events.append(ev)
                    print(f"    [event] {ev.get('type', '?')}")
            except asyncio.TimeoutError:
                pass
            return events

        await drain(0.5)

        # 1. Dial
        print(f"\n[1] Dialing {DIAL_NUMBER}...")
        await ws.send(json.dumps({"type": "dial", "number": DIAL_NUMBER}))
        while True:
            ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=15))
            print(f"    [event] {ev.get('type')}")
            if ev.get("type") == "dial.ack":
                if not ev.get("ok"):
                    print(f"    FAIL: {ev.get('detail')}")
                    return
                print("    OK: dial succeeded")
                break

        # 2. Wait for session
        print("\n[2] Waiting for call pickup (up to 60s)...")
        session_id = None
        start = time.time()
        while time.time() - start < 60:
            try:
                ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=2))
                print(f"    [event] {ev.get('type')}")
                if ev.get("session_id"):
                    session_id = ev["session_id"]
                    print(f"    OK: session = {session_id}")
                    break
            except asyncio.TimeoutError:
                pass
        if not session_id:
            events = await drain(5.0)
            for ev in events:
                if ev.get("session_id"):
                    session_id = ev["session_id"]
                    break
        if not session_id:
            print("    FAIL: no session appeared")
            return

        # 3. Inject greeting
        print(f"\n[3] Injecting greeting...")
        await ws.send(json.dumps({
            "type": "inject", "session_id": session_id, "text": GREETING,
        }))
        print("    OK: greeting queued (delivers on next turn poll)")
        await asyncio.sleep(0.5)

        # 4. Takeover
        print(f"\n[4] Taking over session {session_id[:12]}...")
        await ws.send(json.dumps({"type": "takeover", "session_id": session_id}))
        while True:
            ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=10))
            print(f"    [event] {ev.get('type')}")
            if ev.get("type") == "takeover.ack":
                print(f"    OK: takeover {'succeeded' if ev.get('ok') else 'FAILED'}")
                if not ev.get("ok"):
                    return
                break

        # 5. Handle 3 turns
        print(f"\n[5] Handling {len(REPLIES)} turns...")
        turns = 0
        while turns < len(REPLIES):
            try:
                ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=90))
                if ev.get("type") == "turn.request":
                    turns += 1
                    rid = ev.get("request_id", "")
                    print(f"\n    Turn {turns}/{len(REPLIES)}")
                    print(f"      Caller: {ev.get('transcript', '')!r}")
                    print(f"      Reply:  {REPLIES[turns-1]!r}")
                    await ws.send(json.dumps({
                        "reply": REPLIES[turns - 1], "request_id": rid,
                    }))
                    print(f"      Sent (request_id={rid[:8]}...)")
                else:
                    print(f"    [event] {ev.get('type')}")
            except asyncio.TimeoutError:
                print(f"    TIMEOUT after {turns} turns")
                break

        # 6. Release
        print(f"\n[6] Releasing takeover...")
        await ws.send(json.dumps({"type": "release", "session_id": session_id}))
        while True:
            ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=10))
            print(f"    [event] {ev.get('type')}")
            if ev.get("type") == "release.ack":
                print(f"    OK: released, local LLM resumes")
                break

        # 7. Observe post-release
        print(f"\n[7] Observing post-release (30s)...")
        t0 = time.time()
        while time.time() - t0 < 30:
            try:
                ev = json.loads(await asyncio.wait_for(ws.recv(), timeout=5))
                etype = ev.get("type", "")
                if etype == "turn.complete":
                    model = ev.get("model", ev.get("metrics", {}).get("llm_model", ""))
                    print(f"    [turn] model={model} reply={ev.get('reply', '')[:60]!r}")
                elif etype == "session.ended":
                    print(f"    [session ended]")
                    break
                else:
                    print(f"    [event] {etype}")
            except asyncio.TimeoutError:
                print("    (quiet)")

        print("\n[*] Test complete!")


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        print("\n[*] Interrupted")
    except Exception as e:
        print(f"\n[!] Error: {e}")
        raise
```

### 运行测试

```bash
cd /path/to/gateway
python3 test_takeover.py
```

### 预期输出

```
[*] Connecting to agent WS: ws://127.0.0.1:8996/api/agent/ws
[+] Connected
    [event] agent.connected

[1] Dialing +49123456789...
    [event] dial.ack
    OK: dial succeeded

[2] Waiting for call pickup (up to 60s)...
    [event] call.dial
    [event] turn.started
    OK: session = d56a80fc30dc42b5ab2cecd2484ff847

[3] Injecting greeting...
    OK: greeting queued (delivers on next turn poll)

[4] Taking over session d56a80fc30dc...
    [event] turn.reply
    [event] turn.complete
    [event] agent.inject
    [event] agent.takeover
    [event] takeover.ack
    OK: takeover succeeded

[5] Handling 3 turns...
    [event] turn.started
    [event] turn.reply          <-- this is the injected greeting being delivered
    [event] turn.complete
    [event] turn.started
    [event] turn.transcript

    Turn 1/3
      Caller: "Okay, I'm saying something."
      Reply:  "That's interesting! I heard you clearly. ..."
      Sent (request_id=36fcc0e4...)
    [event] turn.reply
    [event] turn.complete
    [event] turn.started
    [event] turn.transcript

    Turn 2/3
      Caller: "Okay, I'm saying something else."
      Reply:  "Got it! That was turn two. ..."
      Sent (request_id=3582e133...)

    ...turn 3 similar...

[6] Releasing takeover...
    [event] agent.release
    [event] release.ack
    OK: released, local LLM resumes

[7] Observing post-release (30s)...
    [event] turn.reply
    [turn] model=local/... reply='Hello! How can I help you?'

[*] Test complete!
```

### 需要验证什么（人工）

1. **问候语**：你会听到由 TTS 语音朗读的自定义问候文本
2. **第 1-3 轮**：你说话后，会播放预设的智能体回复（而非本地 LLM 的响应）
3. **释放后**：第 3 轮之后，你下次说话时，响应明显不同——那是本地 LLM 的人格/风格，而非预设回复
4. **延迟**：每轮应在 2-8 秒内完成（ASR + TTS，接管期间无 LLM 推理）
5. **无错误**：无超时、无丢轮、无静默间断

### 故障排查

| 症状 | 原因 | 修复 |
|---------|-------|-----|
| `dial.ack` 为 ok 但无会话出现 | 手机未接听（DIALER 角色丢失、应用未运行） | 检查 DIALER 角色，重启应用 |
| `turn.request` 始终不到达 | 接管未注册，或手机未轮询 | 检查 `takeover.ack` 是否为 `ok: true`；检查手机日志 |
| 问候语不播放 | 注入在接管消费该次轮询之后到达 | 在接管**之前**注入，加 0.5 秒延迟 |
| 听不到智能体回复 | 回复中缺少 `request_id` | 始终回传完全一致的 `request_id` |
| 轮次出现 60 秒超时 | 智能体回复过慢 | 检查网络、智能体处理时间 |
| 释放后本地 LLM 不恢复 | 释放失败 | 检查 `release.ack` 是否为 `ok: true` |
| 手机停止接听电话 | DIALER 角色被重置（重启）或 USB 问题 | 运行重启后恢复流程 |
