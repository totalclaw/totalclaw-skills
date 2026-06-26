#!/usr/bin/env python3
"""
video-studio 环境检查与安装向导。

用法:
    python3 setup.py            # 检查环境，列出缺失项，引导安装
    python3 setup.py --check    # 仅检查不安装，输出 JSON 状态
    python3 setup.py --install-all  # 全部安装（CI 模式，不交互）

只用标准库，不依赖第三方。
"""

import argparse
import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import lib

ROOT = lib.skill_root()
# 配置写到用户数据目录，不写到 skill 内（避免系统安装时 skill 只读）
CONFIG_PATH = lib.user_data_dir() / "config.json"

DEFAULT_CONFIG = {
    "tts_engine": "index-tts-2",      # or "chattts"
    "whisper_model": "medium",         # tiny / base / small / medium / large-v3
    "python_bin": "",                  # filled in by setup
    "default_platforms": ["redbook"],
}

# ANSI 颜色
G = "\033[32m"; R = "\033[31m"; Y = "\033[33m"; B = "\033[34m"; X = "\033[0m"


def cmd_exists(name: str) -> bool:
    return shutil.which(name) is not None


def run(cmd, check=False, capture=True):
    """Run a shell command and return (returncode, stdout)."""
    try:
        r = subprocess.run(
            cmd, shell=isinstance(cmd, str),
            capture_output=capture, text=True, check=check,
        )
        return r.returncode, (r.stdout or "") + (r.stderr or "")
    except subprocess.CalledProcessError as e:
        return e.returncode, (e.stdout or "") + (e.stderr or "")
    except FileNotFoundError as e:
        return 127, str(e)


def find_python_310_plus() -> str:
    """寻找 Python 3.10+ 解释器路径。"""
    candidates = [
        "/opt/homebrew/bin/python3.12",
        "/opt/homebrew/bin/python3.11",
        "/opt/homebrew/bin/python3.10",
        "/usr/local/bin/python3.12",
        "/usr/local/bin/python3.11",
        "python3.12", "python3.11", "python3.10",
    ]
    for c in candidates:
        path = shutil.which(c) if "/" not in c else (c if Path(c).exists() else None)
        if not path:
            continue
        rc, out = run([path, "--version"])
        if rc == 0 and "Python 3." in out:
            try:
                minor = int(out.strip().split(".")[1])
                if minor >= 10:
                    return path
            except (IndexError, ValueError):
                continue
    return ""


def check_env() -> dict:
    """检查所有依赖，返回状态字典。"""
    # 用 lib 的扫描器找 ffmpeg/ffprobe（覆盖 brew arm/intel/apt/snap/PATH）
    try:
        ffmpeg_path = lib.find_ffmpeg()
        ffmpeg_ok = True
    except RuntimeError:
        ffmpeg_path = ""
        ffmpeg_ok = False
    try:
        ffprobe_path = lib.find_ffprobe()
        ffprobe_ok = True
    except RuntimeError:
        ffprobe_path = ""
        ffprobe_ok = False
    try:
        whisper_path = lib.find_whisper_cli()
        whisper_ok = True
    except RuntimeError:
        whisper_path = ""
        whisper_ok = False

    sys_name = platform.system()
    status = {
        "platform": sys_name,
        "platform_arch": platform.machine(),
        "ffmpeg": ffmpeg_ok,
        "ffmpeg_path": ffmpeg_path,
        "ffprobe": ffprobe_ok,
        "whisper_cpp": whisper_ok,
        "whisper_path": whisper_path,
        "brew": cmd_exists("brew"),
        "apt": cmd_exists("apt"),
        "python_310_plus": find_python_310_plus(),
        "node": cmd_exists("node"),
        "chinese_font": lib.find_chinese_font_path(),
        "chrome": (
            Path("/Applications/Google Chrome.app").exists()
            or cmd_exists("google-chrome")
            or cmd_exists("chromium")
            or cmd_exists("chromium-browser")
        ),
    }

    # 检查 Python 包（只在 3.10+ 解释器里检查）
    py = status["python_310_plus"]
    status["pkg_torch"] = False
    status["pkg_selenium"] = False
    status["pkg_chattts"] = False
    status["pkg_indextts"] = False
    if py:
        for pkg, key in [
            ("torch", "pkg_torch"),
            ("selenium", "pkg_selenium"),
            ("ChatTTS", "pkg_chattts"),
            ("indextts", "pkg_indextts"),
        ]:
            rc, _ = run([py, "-c", f"import {pkg}"])
            status[key] = (rc == 0)

    return status


def print_status(status: dict):
    print(f"\n{B}=== video-studio 环境检查 ==={X}")
    sys_name = status["platform"]
    is_mac = sys_name == "Darwin"
    is_linux = sys_name == "Linux"
    is_win = sys_name == "Windows"

    if is_mac:
        ffmpeg_hint = "brew install ffmpeg-full（含 libass/libfreetype）"
        whisper_hint = "brew install whisper-cpp"
        py_hint = "brew install python@3.11"
        chrome_hint = "brew install --cask google-chrome"
    elif is_linux:
        ffmpeg_hint = "sudo apt install ffmpeg libavfilter-extra"
        whisper_hint = "github.com/ggerganov/whisper.cpp 编译，或 nix-env -i whisper-cpp"
        py_hint = "sudo apt install python3.11"
        chrome_hint = "sudo apt install chromium-browser"
    elif is_win:
        ffmpeg_hint = "winget install Gyan.FFmpeg  或  scoop install ffmpeg"
        whisper_hint = "scoop install whisper-cpp  或  自行编译"
        py_hint = "winget install Python.Python.3.11  或 python.org"
        chrome_hint = "winget install Google.Chrome"
    else:
        ffmpeg_hint = "（请按平台安装 ffmpeg + libass + libfreetype）"
        whisper_hint = "见 github.com/ggerganov/whisper.cpp"
        py_hint = "python.org / pyenv"
        chrome_hint = "https://www.google.com/chrome/"

    rows = [
        (f"ffmpeg ({status.get('ffmpeg_path','-')})",
         status["ffmpeg"], ffmpeg_hint),
        ("ffprobe",           status["ffprobe"],        "随 ffmpeg 一起装"),
        ("中文字体",          bool(status["chinese_font"]),
         "macOS 默认有 / Linux: apt install fonts-noto-cjk"),
        ("whisper.cpp",       status["whisper_cpp"],    whisper_hint),
        ("Python 3.10+",      bool(status["python_310_plus"]), py_hint),
        ("Chrome / Chromium", status["chrome"],         chrome_hint),
        ("torch (PyTorch)",   status["pkg_torch"],      "pip install torch（TTS 需要）"),
        ("selenium",          status["pkg_selenium"],   "pip install selenium"),
        ("ChatTTS",           status["pkg_chattts"],    "pip install ChatTTS"),
        ("Index-TTS-2",       status["pkg_indextts"],   "pip install indextts"),
    ]
    max_name = max(len(r[0]) for r in rows)
    for name, ok, hint in rows:
        mark = f"{G}✓{X}" if ok else f"{R}✗{X}"
        line = f"  {mark}  {name.ljust(max_name)}"
        if not ok:
            line += f"  {Y}→ {hint}{X}"
        print(line)
    py = status["python_310_plus"]
    if py:
        print(f"\n  使用的 Python 3.10+: {py}")
    print()


def install_missing(status: dict) -> dict:
    """根据状态自动安装缺失项。按平台调度 brew / apt / winget。"""
    sys_name = status["platform"]
    is_mac = sys_name == "Darwin"
    is_linux = sys_name == "Linux"
    is_win = sys_name == "Windows"

    if is_mac:
        if not status["brew"]:
            print(f"{R}Homebrew 未安装，请先访问 https://brew.sh 安装{X}")
            return status
        if not status["ffmpeg"]:
            print(f"{Y}安装 ffmpeg-full（含字幕渲染依赖，10-15 分钟）...{X}")
            run("brew install ffmpeg-full", capture=False)
        if not status["whisper_cpp"]:
            print(f"{Y}安装 whisper.cpp...{X}")
            run("brew install whisper-cpp", capture=False)
        if not status["python_310_plus"]:
            print(f"{Y}安装 Python 3.11...{X}")
            run("brew install python@3.11", capture=False)
    elif is_linux:
        if not status["apt"]:
            print(f"{R}apt 不可用。请按发行版手动安装 ffmpeg / whisper-cpp / python3.11{X}")
            return status
        if not status["ffmpeg"]:
            print(f"{Y}安装 ffmpeg + libavfilter-extra...{X}")
            run("sudo apt update && sudo apt install -y ffmpeg libavfilter-extra fonts-noto-cjk", capture=False)
        if not status["python_310_plus"]:
            print(f"{Y}安装 python3.11...{X}")
            run("sudo apt install -y python3.11 python3.11-venv python3-pip", capture=False)
        if not status["whisper_cpp"]:
            print(f"{Y}whisper-cpp Linux apt 暂无官方包，请手动编译：{X}")
            print(f"  git clone https://github.com/ggerganov/whisper.cpp && cd whisper.cpp && make")
    elif is_win:
        # Windows: 优先 winget，备选 scoop；都需要用户已装包管理器
        winget_ok = cmd_exists("winget")
        scoop_ok = cmd_exists("scoop")
        if not (winget_ok or scoop_ok):
            print(f"{R}Windows 上请先装 winget 或 scoop 包管理器：{X}")
            print(f"  winget: 内置于 Win10+ App Installer")
            print(f"  scoop:  iwr -useb get.scoop.sh | iex")
            return status
        if not status["ffmpeg"]:
            print(f"{Y}安装 ffmpeg...{X}")
            if winget_ok:
                run("winget install --silent Gyan.FFmpeg", capture=False)
            else:
                run("scoop install ffmpeg", capture=False)
        if not status["python_310_plus"]:
            print(f"{Y}安装 Python 3.11...{X}")
            if winget_ok:
                run("winget install --silent Python.Python.3.11", capture=False)
            else:
                run("scoop install python", capture=False)
        if not status["whisper_cpp"]:
            print(f"{Y}whisper-cpp Windows 没有官方包，尝试 scoop：{X}")
            if scoop_ok:
                run("scoop install whisper-cpp", capture=False)
            else:
                print(f"  需要 scoop。或从 github.com/ggerganov/whisper.cpp 编译")
    else:
        print(f"{R}不支持的平台: {sys_name}。请手动安装依赖。{X}")
        return status

    # 重新检测
    status = check_env()
    py = status["python_310_plus"]
    if not py:
        print(f"{R}Python 3.10+ 仍然不可用，跳过 pip 包安装{X}")
        return status

    # pip 包
    pip_pkgs = []
    if not status["pkg_torch"]:
        pip_pkgs.append("torch")
    if not status["pkg_selenium"]:
        pip_pkgs.append("selenium")
    # ChatTTS 兜底引擎
    if not status["pkg_chattts"]:
        pip_pkgs.append("ChatTTS")
    # Index-TTS-2 主引擎
    if not status["pkg_indextts"]:
        pip_pkgs.append("indextts")

    if pip_pkgs:
        print(f"{Y}用 {py} 安装 pip 包: {', '.join(pip_pkgs)}{X}")
        run([py, "-m", "pip", "install", "--upgrade"] + pip_pkgs, capture=False)

    return check_env()


def load_config() -> dict:
    cfg = lib.load_config()
    # 用 DEFAULT_CONFIG 补缺省键
    for k, v in DEFAULT_CONFIG.items():
        cfg.setdefault(k, v)
    return cfg


def save_config(cfg: dict):
    p = lib.save_config(cfg)
    print(f"{G}✓{X} 配置已保存: {p}")


def prompt_choice(question: str, options: list, default_idx: int = 0) -> str:
    print(f"\n{B}{question}{X}")
    for i, opt in enumerate(options):
        mark = "→" if i == default_idx else " "
        print(f"  {mark} [{i+1}] {opt}")
    try:
        raw = input(f"  选择 [1-{len(options)}, 默认 {default_idx+1}]: ").strip()
        idx = int(raw) - 1 if raw else default_idx
        if 0 <= idx < len(options):
            return options[idx]
    except (ValueError, EOFError, KeyboardInterrupt):
        pass
    return options[default_idx]


def interactive_config(status: dict) -> dict:
    cfg = load_config()
    cfg["python_bin"] = status["python_310_plus"] or sys.executable

    tts_engine = prompt_choice(
        "TTS 引擎（两个都本地，可随时切换）",
        ["index-tts-2  （推荐，旁白音色稳定，单句 1-2s）",
         "chattts      （对话感更强，单句 5-10s）"],
        default_idx=0,
    )
    cfg["tts_engine"] = "index-tts-2" if "index" in tts_engine else "chattts"

    whisper_model = prompt_choice(
        "Whisper 模型大小（首次会下载，~/Desktop/video-studio/cache/whisper/）",
        ["tiny      (39MB,  极快,  中文一般)",
         "base      (74MB,  快,    中文还行)",
         "small     (244MB, 平衡)",
         "medium    (1.5GB, 推荐 - 准确度好且 M 系列能跑得动)",
         "large-v3  (3GB,   最准但慢)"],
        default_idx=3,
    )
    cfg["whisper_model"] = whisper_model.split()[0]

    save_config(cfg)
    return cfg


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true", help="仅检查不安装，输出 JSON")
    parser.add_argument("--install-all", action="store_true", help="全部安装，不交互")
    args = parser.parse_args()

    status = check_env()

    if args.check:
        print(json.dumps(status, indent=2, ensure_ascii=False))
        return

    print_status(status)

    missing = not all([
        status["ffmpeg"], status["whisper_cpp"], status["python_310_plus"],
        status["pkg_torch"], status["pkg_selenium"],
    ])

    if missing:
        if args.install_all:
            status = install_missing(status)
        else:
            ans = input(f"{Y}是否自动安装缺失项？[y/N]: {X}").strip().lower()
            if ans in ("y", "yes"):
                status = install_missing(status)
            else:
                print("已跳过安装。后续可重跑 setup.py。")
        print_status(status)

    # 配置阶段
    if not args.install_all and not CONFIG_PATH.exists():
        cfg = interactive_config(status)
    else:
        cfg = load_config()
        cfg["python_bin"] = status["python_310_plus"] or sys.executable
        save_config(cfg)

    print(f"\n{G}✓ setup 完成{X}")
    print(f"  配置: {CONFIG_PATH}")
    print(f"  下一步: 试着生成一段 TTS")
    print(f"    {cfg['python_bin']} scripts/tts.py --text '你好世界' --output /tmp/test.mp3")


if __name__ == "__main__":
    main()
