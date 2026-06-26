#!/usr/bin/env python3
"""
Seedance (火山引擎 ARK / 豆包 Seedance 2.0) image-to-video 生成器。

读 prompts.json → 每个 scene 用 reference_image 做首帧 + prompt 运镜 → 生成 mp4。
不含字幕/BGM（后期用 video-studio 的 mix_audio + burn_subtitles 拼）。

用法:
    python3 gen_seedance.py                 # 全部 scene
    python3 gen_seedance.py --only 01_hook  # 单个
    python3 gen_seedance.py --resume        # 只 poll/下载已提交的
"""

import argparse, base64, json, os, sys, time
from concurrent.futures import ThreadPoolExecutor, as_completed
from pathlib import Path
from urllib import request as urlrequest
from urllib.error import HTTPError, URLError

ROOT = Path(__file__).parent.resolve()
SKILL_ROOT = ROOT.parent
# OUT / META / PROMPTS 在 main() 里按 args 设定
OUT = ROOT / "outputs"
META = ROOT / "meta"
PROMPTS = ROOT / "prompts.json"

MODELS = {
    "fast": "doubao-seedance-2-0-fast-260128",  # 便宜快（默认）
    "standard": "doubao-seedance-2-0-260128",   # 质量更高
}
MODEL = MODELS["fast"]
ARK_BASE_DEFAULT = "https://ark.cn-beijing.volces.com/api/v3"


def _load_env_file(path: Path):
    if path.exists():
        for line in path.read_text().splitlines():
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                os.environ.setdefault(k.strip(), v.strip().strip('"').strip("'"))


def load_env():
    """ARK key 解析优先级：
    已有 env > skill 根 .env > 用户数据目录 config.json > 兜底 totalclaw-video-promo/.env
    """
    _load_env_file(SKILL_ROOT / ".env")
    # config.json (用户数据目录)
    try:
        sys.path.insert(0, str(ROOT))
        from lib import load_config  # type: ignore
        cfg = load_config()
        if cfg.get("ark_api_key") and "ARK_API_KEY" not in os.environ:
            os.environ["ARK_API_KEY"] = cfg["ark_api_key"]
        if cfg.get("ark_base_url") and "ARK_BASE_URL" not in os.environ:
            os.environ["ARK_BASE_URL"] = cfg["ark_base_url"]
    except Exception:
        pass
    # 兜底：totalclaw-video-promo/.env（开发机）
    _load_env_file(Path.home() / "Desktop" / "totalclaw-video-promo" / ".env")
    os.environ.setdefault("ARK_BASE_URL", ARK_BASE_DEFAULT)
    if "ARK_API_KEY" not in os.environ:
        sys.exit("❌ 未找到 ARK_API_KEY。请设以下任一：\n"
                 "  export ARK_API_KEY=ark-...\n"
                 f"  echo 'ARK_API_KEY=ark-...' >> {SKILL_ROOT}/.env\n"
                 "  或在 config.json 加 \"ark_api_key\": \"ark-...\"")


def http_json(method, url, body=None, timeout=60):
    key = os.environ["ARK_API_KEY"]
    data = json.dumps(body).encode() if body is not None else None
    req = urlrequest.Request(url, data=data, method=method)
    req.add_header("Authorization", f"Bearer {key}")
    if body is not None:
        req.add_header("Content-Type", "application/json")
    try:
        with urlrequest.urlopen(req, timeout=timeout) as resp:
            return json.loads(resp.read().decode())
    except HTTPError as e:
        raw = e.read().decode()
        try:
            return {"_http": e.code, **json.loads(raw)}
        except Exception:
            return {"_http": e.code, "_raw": raw}
    except URLError as e:
        return {"_error": str(e)}


def http_download(url, dest, timeout=600):
    try:
        with urlrequest.urlopen(urlrequest.Request(url), timeout=timeout) as resp:
            tmp = dest.with_suffix(dest.suffix + ".part")
            with open(tmp, "wb") as f:
                while True:
                    chunk = resp.read(65536)
                    if not chunk:
                        break
                    f.write(chunk)
            tmp.rename(dest)
        return True, ""
    except (HTTPError, URLError) as e:
        return False, str(e)


def build_content(scene, resolution, ratio):
    dur = max(5, min(10, int(scene.get("duration", 7))))
    flags = f"--rs {resolution} --dur {dur} --rt {ratio}"
    text = f"{scene['prompt']}\n\n{flags}"
    content = [{"type": "text", "text": text}]
    ref = scene.get("reference_image")
    if ref and Path(ref).exists():
        b = Path(ref).read_bytes()
        mime = "image/png" if ref.lower().endswith(".png") else "image/jpeg"
        content.append({
            "type": "image_url",
            "image_url": {"url": f"data:{mime};base64,{base64.b64encode(b).decode()}"},
        })
    elif ref:
        print(f"[warn] ref image missing: {ref}")
    return content


def meta_p(sid): return META / f"{sid}.json"
def out_p(sid): return OUT / f"{sid}.mp4"


def submit(scene, resolution, ratio):
    sid = scene["id"]
    if out_p(sid).exists():
        return {"id": sid, "status": "have_mp4"}
    m = json.loads(meta_p(sid).read_text()) if meta_p(sid).exists() else {}
    if m.get("task_id"):
        return {"id": sid, "status": "already_submitted", "task_id": m["task_id"]}
    base = os.environ["ARK_BASE_URL"].rstrip("/")
    body = {"model": MODEL, "content": build_content(scene, resolution, ratio)}
    print(f"[{sid}] submit (dur={scene.get('duration')}s)...")
    resp = http_json("POST", f"{base}/contents/generations/tasks", body)
    if "id" not in resp:
        print(f"[{sid}] SUBMIT FAILED: {resp}")
        return {"id": sid, "status": "submit_failed", "error": resp}
    meta_p(sid).write_text(json.dumps({"id": sid, "task_id": resp["id"], "scene": scene}, ensure_ascii=False, indent=2))
    print(f"[{sid}] queued task_id={resp['id']}")
    return {"id": sid, "status": "submitted"}


def find_url(info):
    c = info.get("content")
    cands = []
    if isinstance(c, dict):
        cands.append(c.get("video_url"))
    if isinstance(c, list):
        for it in c:
            if isinstance(it, dict):
                cands += [it.get("video_url"), it.get("url")]
    cands += [info.get("video_url"), (info.get("result") or {}).get("video_url")]
    for x in cands:
        if x and isinstance(x, str) and x.startswith("http"):
            return x
    return None


def poll(sid, max_min=30):
    base = os.environ["ARK_BASE_URL"].rstrip("/")
    if out_p(sid).exists():
        return {"id": sid, "status": "have_mp4"}
    m = json.loads(meta_p(sid).read_text()) if meta_p(sid).exists() else {}
    tid = m.get("task_id")
    if not tid:
        return {"id": sid, "status": "no_task"}
    deadline = time.time() + max_min * 60
    delay, last = 8, None
    while time.time() < deadline:
        info = http_json("GET", f"{base}/contents/generations/tasks/{tid}", timeout=30)
        st = info.get("status", "?")
        if st != last:
            print(f"[{sid}] {st}")
            last = st
        if st == "succeeded":
            url = find_url(info)
            if not url:
                print(f"[{sid}] succeeded but no url: {json.dumps(info)[:300]}")
                return {"id": sid, "status": "no_url"}
            print(f"[{sid}] downloading...")
            ok, err = http_download(url, out_p(sid))
            if ok:
                mb = out_p(sid).stat().st_size / 1048576
                print(f"[{sid}] DONE {mb:.1f}MB")
                return {"id": sid, "status": "done"}
            return {"id": sid, "status": "dl_failed", "err": err}
        if st in ("failed", "cancelled"):
            print(f"[{sid}] {st}: {info.get('error') or json.dumps(info)[:200]}")
            return {"id": sid, "status": st}
        time.sleep(delay)
        delay = min(delay + 4, 30)
    return {"id": sid, "status": "timeout"}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--only")
    ap.add_argument("--resume", action="store_true")
    ap.add_argument("--max-minutes", type=int, default=30)
    ap.add_argument("--prompts", default="prompts.json", help="spec JSON（可绝对路径）")
    ap.add_argument("--outdir", default="outputs", help="clip 输出目录（可绝对路径）")
    ap.add_argument("--model", choices=["fast", "standard"], default="fast")
    args = ap.parse_args()
    load_env()
    global OUT, META, PROMPTS, MODEL
    MODEL = MODELS[args.model]
    PROMPTS = Path(args.prompts) if Path(args.prompts).is_absolute() else ROOT / args.prompts
    OUT = Path(args.outdir) if Path(args.outdir).is_absolute() else ROOT / args.outdir
    META = OUT.parent / (OUT.name + "_meta")
    OUT.mkdir(parents=True, exist_ok=True)
    META.mkdir(parents=True, exist_ok=True)
    cfg = json.loads(PROMPTS.read_text())
    scenes = cfg["scenes"]
    if args.only:
        scenes = [s for s in scenes if s["id"] == args.only]
    res, ratio = cfg.get("resolution", "720p"), cfg.get("ratio", "9:16")
    print(f"=== {len(scenes)} scenes, {MODEL}, {res}, {ratio} ===")
    if not args.resume:
        for s in scenes:
            submit(s, res, ratio)
            time.sleep(1.5)
    print("\n=== polling ===")
    with ThreadPoolExecutor(max_workers=min(5, len(scenes))) as ex:
        futs = {ex.submit(poll, s["id"], args.max_minutes): s["id"] for s in scenes}
        results = [f.result() for f in as_completed(futs)]
    print("\n=== summary ===")
    for r in sorted(results, key=lambda x: x["id"]):
        print(f"  {r['id']}: {r['status']}")


if __name__ == "__main__":
    main()
