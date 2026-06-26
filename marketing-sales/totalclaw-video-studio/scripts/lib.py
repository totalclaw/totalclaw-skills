"""共用工具：跨平台定位 ffmpeg/ffprobe/字体，路径无关 cache 目录。

不假设 macOS、不假设 Homebrew。所有路径都做候选扫描 + 环境变量覆盖。
"""

import json
import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path


# ---------- 二进制定位 ----------

# 按优先级扫描 ffmpeg/ffprobe 的候选位置（跨平台）
def _ext_for_bin(name: str) -> str:
    """Windows 二进制带 .exe 后缀。"""
    if platform.system() == "Windows" and not name.endswith(".exe"):
        return name + ".exe"
    return name


_FFMPEG_CANDIDATES = [
    # macOS Homebrew (Apple Silicon) ffmpeg-full
    "/opt/homebrew/opt/ffmpeg-full/bin/{name}",
    # macOS Homebrew (Intel) ffmpeg-full
    "/usr/local/opt/ffmpeg-full/bin/{name}",
    # macOS Homebrew default ffmpeg
    "/opt/homebrew/bin/{name}",
    "/usr/local/bin/{name}",
    # Linux standard
    "/usr/bin/{name}",
    "/usr/local/bin/{name}",
    # MacPorts
    "/opt/local/bin/{name}",
    # Snap / Flatpak Linux
    "/snap/bin/{name}",
    # Windows: 常见手动安装位置
    "C:/ffmpeg/bin/{name}.exe",
    "C:/Program Files/ffmpeg/bin/{name}.exe",
    "C:/Program Files (x86)/ffmpeg/bin/{name}.exe",
    # Windows: chocolatey
    "C:/ProgramData/chocolatey/bin/{name}.exe",
    # Windows: scoop
    "{home}/scoop/apps/ffmpeg/current/bin/{name}.exe",
    # Windows: winget 默认装到 %LOCALAPPDATA%/Microsoft/WinGet/Packages/Gyan.FFmpeg_.../ffmpeg-*/bin/
    "{localappdata}/Microsoft/WinGet/Links/{name}.exe",
]


def _find_bin(name: str, env_var: str) -> str:
    """优先环境变量 → 候选路径 → PATH。返回绝对路径或抛错。"""
    env = os.environ.get(env_var, "").strip()
    if env and Path(env).exists():
        return env

    home = str(Path.home())
    localappdata = os.environ.get("LOCALAPPDATA", str(Path.home() / "AppData/Local"))

    for tmpl in _FFMPEG_CANDIDATES:
        p = tmpl.format(name=name, home=home, localappdata=localappdata)
        if Path(p).exists():
            return p

    # PATH 兜底（Windows 上 shutil.which 会自动加 .exe）
    p = shutil.which(name)
    if p:
        return p

    raise RuntimeError(
        f"找不到 {name}。安装指引：\n"
        f"  macOS:   brew install ffmpeg-full\n"
        f"  Linux:   sudo apt install ffmpeg libavfilter-extra\n"
        f"  Windows: winget install Gyan.FFmpeg  或  scoop install ffmpeg\n"
        f"  或设置环境变量 {env_var}=/path/to/{name}"
    )


def find_ffmpeg() -> str:
    return _find_bin("ffmpeg", "FFMPEG_BIN")


def find_ffprobe() -> str:
    return _find_bin("ffprobe", "FFPROBE_BIN")


def find_whisper_cli() -> str:
    """whisper.cpp 的可执行：whisper-cli > whisper-cpp > main > $WHISPER_BIN"""
    env = os.environ.get("WHISPER_BIN", "").strip()
    if env and Path(env).exists():
        return env
    names = ("whisper-cli", "whisper-cpp", "main")
    if platform.system() == "Windows":
        names = tuple(n + ".exe" for n in names) + names
    for name in names:
        p = shutil.which(name)
        if p:
            return p
    raise RuntimeError(
        "找不到 whisper.cpp。安装指引：\n"
        "  macOS:   brew install whisper-cpp\n"
        "  Linux:   github.com/ggerganov/whisper.cpp 编译\n"
        "  Windows: scoop install whisper-cpp  或  自行编译\n"
        "  或设置环境变量 WHISPER_BIN=/path/to/whisper-cli"
    )


# ---------- 字体定位（字幕烧录用）----------

# 跨平台中文字体候选
_FONT_CANDIDATES = [
    # macOS
    "/System/Library/Fonts/PingFang.ttc",
    "/System/Library/Fonts/Hiragino Sans GB.ttc",
    "/System/Library/Fonts/STHeiti Medium.ttc",
    "/Library/Fonts/Songti.ttc",
    # Linux (Noto / WenQuanYi)
    "/usr/share/fonts/opentype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/truetype/noto/NotoSansCJK-Regular.ttc",
    "/usr/share/fonts/wqy-microhei/wqy-microhei.ttc",
    "/usr/share/fonts/wqy-zenhei/wqy-zenhei.ttc",
    # Windows (if anyone tries)
    "C:/Windows/Fonts/msyh.ttc",
    "C:/Windows/Fonts/simhei.ttf",
]


def find_chinese_font_path() -> str:
    """返回中文字体文件绝对路径。未找到返回 ''。"""
    env = os.environ.get("CHINESE_FONT_PATH", "").strip()
    if env and Path(env).exists():
        return env
    for p in _FONT_CANDIDATES:
        if Path(p).exists():
            return p
    return ""


def find_chinese_font_name() -> str:
    """字体名（用于 ASS 文件 FontName 字段，libass 会自己找）。
    优先看路径里有什么，给一个能匹配的名字。
    """
    env = os.environ.get("CHINESE_FONT_NAME", "").strip()
    if env:
        return env
    path = find_chinese_font_path()
    base = Path(path).name.lower() if path else ""
    if "pingfang" in base:
        return "PingFang SC"
    if "hiragino" in base:
        return "Hiragino Sans GB"
    if "noto" in base:
        return "Noto Sans CJK SC"
    if "wqy" in base or "wenquanyi" in base:
        return "WenQuanYi Micro Hei"
    if "msyh" in base:
        return "Microsoft YaHei"
    if "simhei" in base:
        return "SimHei"
    return "sans-serif"


# ---------- 路径：skill 根、user cache、config ----------

def skill_root() -> Path:
    """这个 lib.py 所在的 scripts/ 父目录 = skill 根。"""
    return Path(__file__).resolve().parent.parent


def user_data_dir() -> Path:
    """跨平台用户数据目录（写得起的、与 skill 安装位置无关）。

    优先级：
      $VIDEO_STUDIO_HOME → $XDG_DATA_HOME/video-studio → 平台默认
    """
    # 新旧环境变量都支持，便于过渡
    env = (os.environ.get("TOTALCLAW_VIDEO_STUDIO_HOME", "").strip()
           or os.environ.get("VIDEO_STUDIO_HOME", "").strip())
    if env:
        return Path(env).expanduser()
    xdg = os.environ.get("XDG_DATA_HOME", "").strip()
    if xdg:
        return Path(xdg).expanduser() / "totalclaw-video-studio"
    home = Path.home()
    sys_name = platform.system()
    if sys_name == "Darwin":
        return home / "Library" / "Application Support" / "totalclaw-video-studio"
    if sys_name == "Windows":
        appdata = os.environ.get("APPDATA")
        if appdata:
            return Path(appdata) / "totalclaw-video-studio"
    # Linux / others
    return home / ".local" / "share" / "totalclaw-video-studio"


def cache_dir(sub: str = "") -> Path:
    """User cache 子目录（tts / bgm / whisper）。会自动创建。"""
    base = user_data_dir() / "cache"
    if sub:
        base = base / sub
    base.mkdir(parents=True, exist_ok=True)
    return base


def assets_dir(sub: str = "") -> Path:
    """skill 内 assets/，如 bgm_local。"""
    base = skill_root() / "assets"
    if sub:
        base = base / sub
    return base


def config_path() -> Path:
    """config.json：优先 user data dir，其次 skill 根。

    skill 根的 config 可能是 read-only 系统安装；写时务必写 user data dir。
    """
    udd = user_data_dir() / "config.json"
    if udd.exists():
        return udd
    fallback = skill_root() / "config.json"
    return udd if not fallback.exists() else fallback


def load_config() -> dict:
    p = config_path()
    if p.exists():
        try:
            return json.loads(p.read_text())
        except json.JSONDecodeError:
            pass
    return {
        "tts_engine": "index-tts-2",
        "whisper_model": "medium",
        "default_platforms": ["redbook"],
    }


def save_config(cfg: dict):
    """总是写到 user data dir。"""
    udd = user_data_dir()
    udd.mkdir(parents=True, exist_ok=True)
    p = udd / "config.json"
    p.write_text(json.dumps(cfg, indent=2, ensure_ascii=False))
    return p


# ---------- 模块级常量（懒加载，import 不会立刻失败）----------

class _LazyBin:
    """import 时不去找 ffmpeg，第一次使用时再找。
    这样 setup.py 也能 import lib 跑预检查，而不会在没装 ffmpeg 时就 crash。
    """
    def __init__(self, finder):
        self._finder = finder
        self._value = None

    def __str__(self):
        if self._value is None:
            self._value = self._finder()
        return self._value

    def __fspath__(self):
        return str(self)


FFMPEG = _LazyBin(find_ffmpeg)
FFPROBE = _LazyBin(find_ffprobe)


# ---------- 常用 ffprobe 包装 ----------

def probe_duration(path: str) -> float:
    r = subprocess.run(
        [str(FFPROBE), "-v", "error", "-show_entries", "format=duration",
         "-of", "csv=p=0", path],
        capture_output=True, text=True, check=True,
    )
    return float(r.stdout.strip())


def has_audio(path: str) -> bool:
    r = subprocess.run(
        [str(FFPROBE), "-v", "error", "-select_streams", "a", "-show_entries",
         "stream=codec_type", "-of", "csv=p=0", path],
        capture_output=True, text=True,
    )
    return "audio" in r.stdout


def probe_dim(path: str) -> tuple:
    r = subprocess.run(
        [str(FFPROBE), "-v", "error", "-select_streams", "v:0",
         "-show_entries", "stream=width,height", "-of", "json", path],
        capture_output=True, text=True, check=True,
    )
    s = json.loads(r.stdout)["streams"][0]
    return int(s["width"]), int(s["height"])
