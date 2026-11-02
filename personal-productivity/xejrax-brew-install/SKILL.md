---
name: brew-install
description: 通过 dnf（Fedora/Bazzite 包管理器）安装缺少的二进制文件
metadata:
  {
    "openclaw":
      {
        "emoji": "📦",
        "requires": { "bins": ["dnf"] },
        "install": [],
      },
  }
---

# Brew Install

Install missing binaries via dnf, the Fedora/Bazzite package manager. Despite the name, this skill wraps `dnf` on Bazzite rather than Homebrew.

## Commands

```bash
# Install a package
brew-install <package>

# Search for a package
brew-install search <query>
```

## Install

No installation needed. `dnf` is the default package manager on Fedora/Bazzite and is always present.

---

## 中文说明

# Brew Install

通过 Fedora/Bazzite 包管理器 dnf 安装缺少的二进制文件。尽管名字叫 brew，这个技能在 Bazzite 上封装的是 `dnf`，而不是 Homebrew。

## 命令

```bash
# Install a package
brew-install <package>

# Search for a package
brew-install search <query>
```

## 安装

无需安装。`dnf` 是 Fedora/Bazzite 上的默认包管理器，始终可用。
