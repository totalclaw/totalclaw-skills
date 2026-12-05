---
name: zx
description: |
  使用 Google zx 编写 shell 脚本的综合指南 — 一种使用 JavaScript/TypeScript 编写更好脚本的工具。在编写、调试或重构 zx 脚本（使用 zx 的 .mjs、.js、.ts 文件）、从 JavaScript 执行 shell 命令、使用 ProcessPromise/ProcessOutput API、管道流、配置 zx 选项或使用 zx CLI 时使用。  请勿用于与 shell 脚本编写无关的一般 Node.js 问题。
description_en: "A comprehensive guide to writing shell scripts with Google zx — a tool for writing better scripts with JavaScript/TypeScript. Use when writing, debugging, or refactoring zx scripts (.mjs, .js, .ts files using zx), executing shell commands from JavaScript, using the ProcessPromise/ProcessOutput API, piping streams, configuring zx options, or using the zx CLI. Do not use for general Node.js questions unrelated to shell scripting."
description_ar: "دليل شامل لكتابة سكربتات shell باستخدام Google zx — أداة لكتابة سكربتات أفضل باستخدام JavaScript/TypeScript. استخدمه عند كتابة أو تصحيح أو إعادة هيكلة سكربتات zx (ملفات .mjs و.js و.ts التي تستخدم zx)، أو تنفيذ أوامر shell من JavaScript، أو استخدام واجهة ProcessPromise/ProcessOutput، أو تدفقات الأنابيب، أو تكوين خيارات zx، أو استخدام zx CLI. لا تستخدمه لمشكلات Node.js العامة غير المتعلقة بكتابة سكربتات shell."
description_ms: "Panduan menyeluruh untuk menulis skrip shell menggunakan Google zx — alat untuk menulis skrip yang lebih baik dengan JavaScript/TypeScript. Gunakan semasa menulis, menyahpepijat atau membina semula skrip zx (fail .mjs, .js, .ts yang menggunakan zx), melaksanakan arahan shell daripada JavaScript, menggunakan API ProcessPromise/ProcessOutput, aliran paip, mengkonfigurasi pilihan zx atau menggunakan zx CLI. Jangan gunakan untuk isu Node.js umum yang tidak berkaitan dengan penulisan skrip shell."
description_vi: "Hướng dẫn toàn diện về viết shell script bằng Google zx — công cụ viết script tốt hơn bằng JavaScript/TypeScript. Dùng khi viết, gỡ lỗi hoặc tái cấu trúc script zx (tệp .mjs, .js, .ts dùng zx), thực thi lệnh shell từ JavaScript, dùng API ProcessPromise/ProcessOutput, luồng pipe, cấu hình tùy chọn zx hoặc dùng zx CLI. Không dùng cho các vấn đề Node.js chung không liên quan đến viết shell script."

---

# Zx — Write Better Shell Scripts with JavaScript

## Overview

zx is Google's tool for writing shell scripts in JavaScript/TypeScript. It wraps `child_process`, auto-escapes arguments, and provides sensible defaults — giving you the power of the JavaScript ecosystem in your scripts.

```js
#!/usr/bin/env zx

await $`cat package.json | grep name`

const branch = await $`git branch --show-current`
await $`dep deploy --branch=${branch}`

const name = 'foo & bar'
await $`mkdir /tmp/${name}`  // No quotes needed — auto-escaped
```

Bash is great for simple tasks, but when scripts grow complex, a full programming language helps. zx adds helpful wrappers around `child_process`, escapes arguments, and gives sensible defaults. **Think: bash + JavaScript in one script.**

## Triggers

Also triggers when users ask about running shell commands in JavaScript, converting bash scripts to zx, executing remote scripts, Markdown scripts, or TypeScript shell scripts.

## Quick Start

```bash
npm install zx
```

Write scripts as `.mjs` files (supports top-level `await`). Add `#!/usr/bin/env zx` shebang or run via CLI:

```bash
zx ./script.mjs           # Direct execution
npx zx ./script.mjs       # Via npx
node --import zx/globals  # As Node.js loader
```

All functions (`$`, `cd`, `fetch`, etc.) are globally available in zx scripts without imports. For explicit imports (better VS Code autocomplete):

```js
import 'zx/globals'
```

## Core Concepts

### `` $`command` `` — Execute Shell Commands

The tagged template literal is the heart of zx. Everything in `${...}` is auto-escaped and quoted.

```js
// Async (standard) — returns ProcessPromise
const output = await $`ls -la`

// Sync variant — returns ProcessOutput directly
const dir = $.sync`pwd`

// Arrays are flattened
const flags = ['--oneline', '--decorate', '--color']
await $`git log ${flags}`

// Non-zero exit codes throw ProcessOutput
try {
  await $`exit 1`
} catch (p) {
  console.log(`Exit: ${p.exitCode}, Error: ${p.stderr}`)
}
```

### Preset Configuration with `$({...})`

Create custom `$` instances with preset options — chainable and composable:

```js
const $$ = $({ verbose: false, env: { NODE_ENV: 'production' } })
const pwd = $$.sync`pwd`

// Presets are chainable
const $1 = $({ nothrow: true })
const $2 = $1({ sync: true })  // Both nothrow + sync applied
```

### ProcessPromise & ProcessOutput

```
$`cmd`              ProcessPromise (extends Promise)
  ├── .pipe()       Stream piping
  ├── .kill()       Terminate process
  ├── .text()       Output as string
  ├── .json()       Output as parsed JSON
  ├── .lines()      Output split by lines
  ├── .nothrow()    Suppress errors for this command
  ├── .quiet()      Suppress output for this command
  ├── .timeout()    Auto-kill after duration
  ├── .stdio()      Configure I/O
  ├── .exitCode     Promise<exit code>
  ├── .stdout       Readable stream
  ├── .stderr       Readable stream
  ├── .stdin        Writable stream
  ├── .pid / .cmd   Process metadata
  └── await → ProcessOutput
                ├── .stdout    string
                ├── .stderr    string
                ├── .exitCode  number
                ├── .signal    string|null
                ├── .text() / .json() / .lines() / .buffer() / .blob()
                └── .ok        boolean (when nothrow)
```

## Decision Tree

When writing zx scripts, use this decision tree:

| Goal | Approach |
|------|----------|
| Run a command | `` await $`cmd` `` |
| Run synchronously | `` $.sync`cmd` `` |
| Pipe output | `` .pipe($`next`) `` / `` .pipe('file.txt') `` |
| Handle errors gracefully | `` $({nothrow: true}) `` / `` .nothrow() `` |
| Set timeout | `` $({timeout: '30s'}) `` / `` .timeout('30s') `` |
| Parse JSON output | `` (await $`cmd`).json() `` |
| Real-time streaming | `` for await (const line of $`cmd`) `` |
| Retry on failure | `` retry(5, () => $`cmd`) `` |
| User prompt | `` question('Name: ') `` |
| Progress indicator | `` await spinner('Working...', () => $`cmd`) `` |
| Change directory | `` cd('/path') `` or `` within(() => { $.cwd = '/tmp' }) `` |
| Temp files/dirs | `` tmpfile() `` / `` tmpdir() `` |
| Parse CLI args | `` argv.flag `` or `` minimist(process.argv.slice(2)) `` |
| Load .env file | `` dotenv.config('.env') `` |

## Writing Effective zx Scripts

### Parallel Execution

```js
const results = await Promise.all([
  $`sleep 1; echo 1`,
  $`sleep 2; echo 2`,
  $`sleep 3; echo 3`,
])
```

### Error Handling with nothrow

```js
$.nothrow = true

const repos = ['zx', 'webpod']
const clones = repos.map(n => $`git clone https://github.com/google/${n}`)

const results = await Promise.all(clones)
const errors = results.filter(o => !o.ok).map(o => o.stderr.trim())
console.log('Errors:', errors.join('\n'))
```

### Stream Piping

```js
// Chain commands like bash pipes
const greeting = await $`printf "hello"`
  .pipe($`awk '{printf $1", world!"}'`)
  .pipe($`tr '[a-z]' '[A-Z]'`)

// Pipe to file
await $`echo "Hello!"`.pipe('/tmp/output.txt')

// Real-time output to terminal
await $`echo 1; sleep 1; echo 2; sleep 1; echo 3`.pipe(process.stdout)
```

### Stream Splitting & Merging

```js
// Split one source to multiple consumers
const p = $`some-command`
const [o1, o2] = await Promise.all([
  p.pipe`log`,
  p.pipe`extract`,
])

// Merge multiple sources
const $h = $({ halt: true })
const p1 = $`echo foo`
const p2 = $h`echo a && sleep 0.1 && echo b`
const p3 = $h`echo c && sleep 0.1 && echo d`
const cat = $h`cat`
p1.pipe(cat); p2.pipe(cat); p3.pipe(cat)
await cat.run()
```

### Output Formatters

```js
const p = $`echo '{"foo":"bar"}\nline2'`

await p.json()    // { foo: 'bar' }
await p.lines()   // ['{"foo":"bar"}', 'line2']
await p.text()    // '{"foo":"bar"}\nline2\n'
```

### Async Iteration

```js
for await (const line of $`git log --oneline --max-count=5`) {
  console.log(line)
}
```

## Shell Configuration

zx defaults to bash. Switch shells as needed:

```js
import { useBash, usePowerShell, usePwsh } from 'zx'

usePowerShell()  // PowerShell.exe
usePwsh()        // PowerShell v7+
useBash()        // Back to bash

// Manual override
$.shell = '/bin/zsh'
```

On Windows, consider using WSL or Git Bash for bash support, or switch to PowerShell via `usePowerShell()`.

## Built-in Helpers Summary

| Helper | Purpose | Example |
|--------|---------|---------|
| `cd()` | Change directory | `cd('/tmp')` |
| `fetch()` | HTTP requests, supports `.pipe()` | `fetch('https://api.example.com')` |
| `question()` | Interactive user input | `question('Name: ')` |
| `sleep()` | Delay execution | `await sleep(1000)` |
| `echo()` | Print to stdout | `` echo`Status: ${p}` `` |
| `stdin()` | Read stdin | `JSON.parse(await stdin())` |
| `within()` | Isolated async config context | `within(() => { $.cwd = '/tmp' })` |
| `retry()` | Retry with delay/backoff | `retry(5, () => $`curl url`)` |
| `spinner()` | CLI progress indicator | `await spinner(() => $`long-cmd`)` |
| `glob()` | File glob matching (globby) | `glob('**/*.js')` |
| `which()` | Find executable path | `await which('node')` |
| `ps` | Cross-platform process list | `ps.lookup({ command: 'node' })` |
| `tmpdir()` | Temp directory | `tmpdir('sub')` |
| `tmpfile()` | Temp file | `tmpfile('f.txt', 'content')` |
| `argv` | Parsed CLI arguments | `argv.verbose` |
| `dotenv` | .env file loading | `dotenv.config('.env')` |

**Exposed npm packages:** `chalk` (colors), `fs` (fs-extra), `os`, `path`, `YAML` (yaml), `minimist`.

## Resources

- **[references/api.md](references/api.md)** — Full API reference: `$` options, `cd()`, `fetch()`, `question()`, `sleep()`, `echo()`, `stdin()`, `within()`, `retry()`, `spinner()`, `glob()`, `which()`, `ps`, `kill()`, `tmpdir()`, `tmpfile()`, `minimist`, `argv`, `chalk`, `fs`, `os`, `path`, `YAML`, `dotenv`, `quote()`, `useBash()`, `usePowerShell()`, `usePwsh()`
- **[references/configuration.md](references/configuration.md)** — All `$.options`: `shell`, `prefix`, `postfix`, `quote`, `verbose`, `quiet`, `env`, `cwd`, `timeout`, `nothrow`, `detached`, `preferLocal`, `spawn`, `kill`, `log`, `input`, `signal`, `stdio`, `halt`, `delimiter`, `defaults`
- **[references/cli.md](references/cli.md)** — CLI usage: flags, env vars, Markdown scripts, remote scripts, stdin execution, REPL mode
- **[references/process.md](references/process.md)** — ProcessPromise/ProcessOutput lifecycle, piping, killing, aborting, output formatters, stream handling

---

## 中文说明

# Zx —— 用 JavaScript 编写更好的 Shell 脚本

## 概述

zx 是 Google 用于使用 JavaScript/TypeScript 编写 shell 脚本的工具。它封装了 `child_process`，自动转义参数，并提供合理的默认值 —— 让你在脚本中拥有 JavaScript 生态系统的强大能力。

```js
#!/usr/bin/env zx

await $`cat package.json | grep name`

const branch = await $`git branch --show-current`
await $`dep deploy --branch=${branch}`

const name = 'foo & bar'
await $`mkdir /tmp/${name}`  // No quotes needed — auto-escaped
```

Bash 擅长处理简单任务，但当脚本变得复杂时，一门完整的编程语言会有所帮助。zx 在 `child_process` 周围添加了有用的封装，转义参数，并给出合理的默认值。**可以理解为：在一个脚本中同时拥有 bash + JavaScript。**

## 触发场景

当用户询问在 JavaScript 中运行 shell 命令、将 bash 脚本转换为 zx、执行远程脚本、Markdown 脚本或 TypeScript shell 脚本时也会触发。

## 快速开始

```bash
npm install zx
```

将脚本编写为 `.mjs` 文件（支持顶层 `await`）。添加 `#!/usr/bin/env zx` shebang，或通过 CLI 运行：

```bash
zx ./script.mjs           # Direct execution
npx zx ./script.mjs       # Via npx
node --import zx/globals  # As Node.js loader
```

所有函数（`$`、`cd`、`fetch` 等）在 zx 脚本中全局可用，无需导入。对于显式导入（更好的 VS Code 自动补全）：

```js
import 'zx/globals'
```

## 核心概念

### `` $`command` `` —— 执行 Shell 命令

带标签的模板字面量是 zx 的核心。`${...}` 中的所有内容都会被自动转义和加引号。

```js
// Async (standard) — returns ProcessPromise
const output = await $`ls -la`

// Sync variant — returns ProcessOutput directly
const dir = $.sync`pwd`

// Arrays are flattened
const flags = ['--oneline', '--decorate', '--color']
await $`git log ${flags}`

// Non-zero exit codes throw ProcessOutput
try {
  await $`exit 1`
} catch (p) {
  console.log(`Exit: ${p.exitCode}, Error: ${p.stderr}`)
}
```

### 使用 `$({...})` 进行预设配置

创建带预设选项的自定义 `$` 实例 —— 可链式调用且可组合：

```js
const $$ = $({ verbose: false, env: { NODE_ENV: 'production' } })
const pwd = $$.sync`pwd`

// Presets are chainable
const $1 = $({ nothrow: true })
const $2 = $1({ sync: true })  // Both nothrow + sync applied
```

### ProcessPromise 与 ProcessOutput

```
$`cmd`              ProcessPromise (extends Promise)
  ├── .pipe()       Stream piping
  ├── .kill()       Terminate process
  ├── .text()       Output as string
  ├── .json()       Output as parsed JSON
  ├── .lines()      Output split by lines
  ├── .nothrow()    Suppress errors for this command
  ├── .quiet()      Suppress output for this command
  ├── .timeout()    Auto-kill after duration
  ├── .stdio()      Configure I/O
  ├── .exitCode     Promise<exit code>
  ├── .stdout       Readable stream
  ├── .stderr       Readable stream
  ├── .stdin        Writable stream
  ├── .pid / .cmd   Process metadata
  └── await → ProcessOutput
                ├── .stdout    string
                ├── .stderr    string
                ├── .exitCode  number
                ├── .signal    string|null
                ├── .text() / .json() / .lines() / .buffer() / .blob()
                └── .ok        boolean (when nothrow)
```

## 决策树

编写 zx 脚本时，使用此决策树：

| 目标 | 方法 |
|------|----------|
| 运行命令 | `` await $`cmd` `` |
| 同步运行 | `` $.sync`cmd` `` |
| 管道输出 | `` .pipe($`next`) `` / `` .pipe('file.txt') `` |
| 优雅地处理错误 | `` $({nothrow: true}) `` / `` .nothrow() `` |
| 设置超时 | `` $({timeout: '30s'}) `` / `` .timeout('30s') `` |
| 解析 JSON 输出 | `` (await $`cmd`).json() `` |
| 实时流式处理 | `` for await (const line of $`cmd`) `` |
| 失败时重试 | `` retry(5, () => $`cmd`) `` |
| 用户提示 | `` question('Name: ') `` |
| 进度指示器 | `` await spinner('Working...', () => $`cmd`) `` |
| 切换目录 | `` cd('/path') `` 或 `` within(() => { $.cwd = '/tmp' }) `` |
| 临时文件/目录 | `` tmpfile() `` / `` tmpdir() `` |
| 解析 CLI 参数 | `` argv.flag `` 或 `` minimist(process.argv.slice(2)) `` |
| 加载 .env 文件 | `` dotenv.config('.env') `` |

## 编写高效的 zx 脚本

### 并行执行

```js
const results = await Promise.all([
  $`sleep 1; echo 1`,
  $`sleep 2; echo 2`,
  $`sleep 3; echo 3`,
])
```

### 使用 nothrow 处理错误

```js
$.nothrow = true

const repos = ['zx', 'webpod']
const clones = repos.map(n => $`git clone https://github.com/google/${n}`)

const results = await Promise.all(clones)
const errors = results.filter(o => !o.ok).map(o => o.stderr.trim())
console.log('Errors:', errors.join('\n'))
```

### 流式管道

```js
// Chain commands like bash pipes
const greeting = await $`printf "hello"`
  .pipe($`awk '{printf $1", world!"}'`)
  .pipe($`tr '[a-z]' '[A-Z]'`)

// Pipe to file
await $`echo "Hello!"`.pipe('/tmp/output.txt')

// Real-time output to terminal
await $`echo 1; sleep 1; echo 2; sleep 1; echo 3`.pipe(process.stdout)
```

### 流的拆分与合并

```js
// Split one source to multiple consumers
const p = $`some-command`
const [o1, o2] = await Promise.all([
  p.pipe`log`,
  p.pipe`extract`,
])

// Merge multiple sources
const $h = $({ halt: true })
const p1 = $`echo foo`
const p2 = $h`echo a && sleep 0.1 && echo b`
const p3 = $h`echo c && sleep 0.1 && echo d`
const cat = $h`cat`
p1.pipe(cat); p2.pipe(cat); p3.pipe(cat)
await cat.run()
```

### 输出格式化器

```js
const p = $`echo '{"foo":"bar"}\nline2'`

await p.json()    // { foo: 'bar' }
await p.lines()   // ['{"foo":"bar"}', 'line2']
await p.text()    // '{"foo":"bar"}\nline2\n'
```

### 异步迭代

```js
for await (const line of $`git log --oneline --max-count=5`) {
  console.log(line)
}
```

## Shell 配置

zx 默认使用 bash。可按需切换 shell：

```js
import { useBash, usePowerShell, usePwsh } from 'zx'

usePowerShell()  // PowerShell.exe
usePwsh()        // PowerShell v7+
useBash()        // Back to bash

// Manual override
$.shell = '/bin/zsh'
```

在 Windows 上，可考虑使用 WSL 或 Git Bash 以支持 bash，或通过 `usePowerShell()` 切换到 PowerShell。

## 内置辅助函数汇总

| 辅助函数 | 用途 | 示例 |
|--------|---------|---------|
| `cd()` | 切换目录 | `cd('/tmp')` |
| `fetch()` | HTTP 请求，支持 `.pipe()` | `fetch('https://api.example.com')` |
| `question()` | 交互式用户输入 | `question('Name: ')` |
| `sleep()` | 延迟执行 | `await sleep(1000)` |
| `echo()` | 打印到 stdout | `` echo`Status: ${p}` `` |
| `stdin()` | 读取 stdin | `JSON.parse(await stdin())` |
| `within()` | 隔离的异步配置上下文 | `within(() => { $.cwd = '/tmp' })` |
| `retry()` | 带延迟/退避的重试 | `retry(5, () => $`curl url`)` |
| `spinner()` | CLI 进度指示器 | `await spinner(() => $`long-cmd`)` |
| `glob()` | 文件 glob 匹配（globby） | `glob('**/*.js')` |
| `which()` | 查找可执行文件路径 | `await which('node')` |
| `ps` | 跨平台进程列表 | `ps.lookup({ command: 'node' })` |
| `tmpdir()` | 临时目录 | `tmpdir('sub')` |
| `tmpfile()` | 临时文件 | `tmpfile('f.txt', 'content')` |
| `argv` | 解析后的 CLI 参数 | `argv.verbose` |
| `dotenv` | .env 文件加载 | `dotenv.config('.env')` |

**暴露的 npm 包：** `chalk`（颜色）、`fs`（fs-extra）、`os`、`path`、`YAML`（yaml）、`minimist`。

## 资源

- **[references/api.md](references/api.md)** —— 完整 API 参考：`$` options、`cd()`、`fetch()`、`question()`、`sleep()`、`echo()`、`stdin()`、`within()`、`retry()`、`spinner()`、`glob()`、`which()`、`ps`、`kill()`、`tmpdir()`、`tmpfile()`、`minimist`、`argv`、`chalk`、`fs`、`os`、`path`、`YAML`、`dotenv`、`quote()`、`useBash()`、`usePowerShell()`、`usePwsh()`
- **[references/configuration.md](references/configuration.md)** —— 所有 `$.options`：`shell`、`prefix`、`postfix`、`quote`、`verbose`、`quiet`、`env`、`cwd`、`timeout`、`nothrow`、`detached`、`preferLocal`、`spawn`、`kill`、`log`、`input`、`signal`、`stdio`、`halt`、`delimiter`、`defaults`
- **[references/cli.md](references/cli.md)** —— CLI 用法：flags、环境变量、Markdown 脚本、远程脚本、stdin 执行、REPL 模式
- **[references/process.md](references/process.md)** —— ProcessPromise/ProcessOutput 生命周期、管道、终止、中止、输出格式化器、流处理
