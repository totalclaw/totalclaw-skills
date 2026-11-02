# Windsurf Cascade Agent Skill

This repository contains the definition and documentation for the `windsurf-cascade` skill, updated for 2026 features.

## Overview

The `windsurf-cascade` skill encapsulates workflows and commands for the Windsurf IDE and its Cascade AI agent, enabling efficient AI-pair programming with deep codebase awareness. This skill includes all modern features from the Wave 13 update (January 2026).

## What's New in v1.0.0

- **Cascade Agent**: Agentic AI assistant with Write/Chat modes, tool calling, voice input, and real-time awareness
- **Skills System**: Bundle instructions, templates, and supporting files for Cascade to invoke on complex tasks
- **Workflows**: Reusable markdown-based step sequences invoked via `/workflow-name` slash commands
- **Memories & Rules**: Auto-generated memories and user-defined rules at global, workspace, and system levels
- **MCP Integration**: Connect custom tools and services (GitHub, Slack, Stripe, Figma, databases) via MCP servers
- **Model Flexibility**: Switch between SWE-1.5, Claude, GPT-5.x, Gemini 3, and BYOK models
- **Parallel Sessions**: Run multiple Cascade sessions simultaneously with Git worktrees support
- **Dedicated Terminal**: Reliable zsh shell for agent command execution
- **Turbo Mode**: Auto-execute terminal commands without manual confirmation
- **Fast Context**: SWE-grep powered code retrieval up to 20x faster

## Contents

- **SKILL.md**: The core skill definition file containing all features, workflows, and usage instructions
- **README.md**: This file, providing an overview and quick reference

## Quick Start

Download and install Windsurf:
- **macOS / Windows / Linux**: Download from [windsurf.com](https://windsurf.com)
- Optionally install `windsurf` in PATH for CLI access

Open Cascade:
```
Cmd+L (Mac) / Ctrl+L (Windows/Linux)
```

Switch between Write and Chat modes:
```
Cmd+Shift+L (Mac) / Ctrl+Shift+L (Windows/Linux)
```

Open Command Palette:
```
Cmd+Shift+P (Mac) / Ctrl+Shift+P (Windows/Linux)
```

## Usage

Refer to `SKILL.md` for comprehensive instructions on:
- Installation and setup (macOS, Windows, Linux, WSL)
- Cascade Write and Chat modes
- Skills, Workflows, Memories, and Rules configuration
- MCP server management
- Model selection and switching
- Terminal integration and Turbo Mode
- Keyboard shortcuts and @ mentions
- Code review, refactoring, debugging, and deployment workflows

---

## 中文说明

# Windsurf Cascade 代理技能

本仓库包含 `windsurf-cascade` 技能的定义与文档，已针对 2026 年的功能进行更新。

## 概览

`windsurf-cascade` 技能封装了 Windsurf IDE 及其 Cascade AI 代理的工作流和命令，实现具备深度代码库感知能力的高效 AI 结对编程。该技能包含 Wave 13 更新（2026 年 1 月）中的所有现代功能。

## v1.0.0 新增内容

- **Cascade Agent**：具备 Write/Chat 模式、工具调用、语音输入和实时感知能力的智能体 AI 助手
- **技能系统**：将指令、模板和支持文件打包，供 Cascade 在复杂任务中调用
- **工作流**：可重用的基于 markdown 的步骤序列，通过 `/workflow-name` 斜杠命令调用
- **记忆与规则**：自动生成的记忆以及在全局、工作区和系统级别上用户自定义的规则
- **MCP 集成**：通过 MCP 服务器连接自定义工具和服务（GitHub、Slack、Stripe、Figma、数据库）
- **模型灵活性**：在 SWE-1.5、Claude、GPT-5.x、Gemini 3 和 BYOK 模型之间切换
- **并行会话**：借助 Git worktrees 支持同时运行多个 Cascade 会话
- **专用终端**：用于代理命令执行的可靠 zsh shell
- **Turbo 模式**：自动执行终端命令，无需手动确认
- **快速上下文**：由 SWE-grep 驱动的代码检索，速度提升最高可达 20 倍

## 内容

- **SKILL.md**：核心技能定义文件，包含所有功能、工作流和使用说明
- **README.md**：本文件，提供概览和快速参考

## 快速开始

下载并安装 Windsurf：
- **macOS / Windows / Linux**：从 [windsurf.com](https://windsurf.com) 下载
- 可选地将 `windsurf` 安装到 PATH 中以便通过 CLI 访问

打开 Cascade：
```
Cmd+L (Mac) / Ctrl+L (Windows/Linux)
```

在 Write 和 Chat 模式之间切换：
```
Cmd+Shift+L (Mac) / Ctrl+Shift+L (Windows/Linux)
```

打开命令面板：
```
Cmd+Shift+P (Mac) / Ctrl+Shift+P (Windows/Linux)
```

## 用法

请参阅 `SKILL.md` 以获取关于以下内容的完整说明：
- 安装与设置（macOS、Windows、Linux、WSL）
- Cascade Write 和 Chat 模式
- 技能、工作流、记忆和规则的配置
- MCP 服务器管理
- 模型选择与切换
- 终端集成与 Turbo 模式
- 键盘快捷键和 @ 提及
- 代码审查、重构、调试和部署工作流
