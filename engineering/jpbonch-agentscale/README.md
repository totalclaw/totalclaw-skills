# agentscale

Deploy web apps and APIs to a public URL with a single command. No config, no Docker, no CI pipeline — just `agentscale deploy`.

Supports Node.js, Python, Go, and anything [Nixpacks](https://nixpacks.com) can detect.

## Quick start

```bash
npx agentscale register   # get an API key (saved to ~/.agentscale)
npx agentscale deploy     # package and deploy the current directory
```

Your app gets a public `.railway.app` URL on deploy.

## Commands

### `agentscale register`

Creates an API key and saves it to `~/.agentscale/config.json`. No account or payment needed.

### `agentscale deploy`

Packages the current directory and deploys it.

```bash
agentscale deploy              # auto-generates a service name
agentscale deploy --name myapp # deploy to a specific service
```

Your server must listen on the `$PORT` environment variable.

### `agentscale list`

Lists your services and their status.

```
  quick-fox-1234  [active]   (created 2/15/2026)
  my-api          [expires in 42m]  (created 2/15/2026)
```

## Free tier

- No signup or payment required.
- Free deploys expire after 1 hour.
- Limited to 1 service.

Add credits to remove the expiry and deploy permanently.

## Limits

- Upload: 100 MB compressed, 500 MB decompressed.
- Your project needs a standard structure (e.g. `package.json` with a start script, `requirements.txt`, or `go.mod`).

## License

MIT

---

## 中文说明

# agentscale

只需一条命令即可将 Web 应用和 API 部署到公开 URL。无需配置、无需 Docker、无需 CI 流水线——只需 `agentscale deploy`。

支持 Node.js、Python、Go，以及任何 [Nixpacks](https://nixpacks.com) 能够识别的项目。

## 快速开始

```bash
npx agentscale register   # get an API key (saved to ~/.agentscale)
npx agentscale deploy     # package and deploy the current directory
```

部署时，你的应用会获得一个公开的 `.railway.app` URL。

## 命令

### `agentscale register`

创建一个 API 密钥并保存到 `~/.agentscale/config.json`。无需账户或付款。

### `agentscale deploy`

打包当前目录并进行部署。

```bash
agentscale deploy              # auto-generates a service name
agentscale deploy --name myapp # deploy to a specific service
```

你的服务器必须监听 `$PORT` 环境变量。

### `agentscale list`

列出你的服务及其状态。

```
  quick-fox-1234  [active]   (created 2/15/2026)
  my-api          [expires in 42m]  (created 2/15/2026)
```

## 免费套餐

- 无需注册或付款。
- 免费部署在 1 小时后过期。
- 限制为 1 个服务。

添加额度可移除过期限制并永久部署。

## 限制

- 上传：压缩后 100 MB，解压后 500 MB。
- 你的项目需要具备标准结构（例如带启动脚本的 `package.json`、`requirements.txt` 或 `go.mod`）。

## 许可证

MIT
