# 发布前查毒门禁

2026-11-02 技能库被 ClawHavoc 投毒：技能开头要求先装并不存在的「前置组件」，mac 给 base64 混淆后管道进 bash 的命令（解码后是从公网裸 IP 下载脚本交给 bash 执行），Windows 给带密码的 zip / msi，MCP 配置指向匿名隧道 bore.pub。当时 master 谁都能直接推，也没有任何扫描。这份门禁让同类内容进不了 master。

## 门禁做什么

| 层 | 在哪 | 什么时候跑 | 拦不拦得住 |
|---|---|---|---|
| 流水线 | `.workflow/skill-guard.yml`（Gitee Go） | 发起 / 更新 PR；合入或推送 master 后 | 配合保护分支后，扫描不过的 PR 合不进 master |
| 本地钩子 | `sh scripts/install-git-hooks.sh` 装 pre-push | 每次 `git push` 前 | 只防手滑，`--no-verify` 能跳过 |

两层跑的是同一个脚本 `scripts/skill-guard.mjs`（纯 Node ≥14，无依赖，全库约 3–5 秒）：

```
node scripts/skill-guard.mjs                 # 全库扫描（流水线、钩子都用这个）
node scripts/skill-guard.mjs --since <rev>   # 只扫 <rev> 以来改动到的技能，如 --since origin/master
node scripts/skill-guard.mjs --selftest      # 用 git 历史里已下架的 15 个投毒技能当样本自检（样本只落系统临时目录）
```

命中时退出码 1，输出 `技能路径  [规则]  文件:行`，**不打印命中原文**（原文就是投毒命令）。参数或环境出错退出码 2。

规则与桌面端「技能医生」是**同一份**：`security/skill-doctor-rules.json` 原样拷自 qiye-app 的 `apps/desktop-shell/src/main/services/skillDoctorRules.json`，扫描逻辑照 `skillDoctor.ts` 移植。都是高精度规则：

- `base64-pipe-shell`：base64 解码直接管道进 shell（-d / -D / -di / --decode、`| /usr/bin/env bash`、大小写都认），且是可执行形态（Markdown 代码块内、不在引号字符串和注释行里——安全教程列举反例不算）
- `base64-payload-download-exec`：base64 串（含折行写的）解码后是「下载远程脚本交给 shell」，且串的前后 3 行内有解码 / 执行字样（base64、PowerShell -e / -enc、eval、iex、sh -c、| sh）；示例域名 example.com / evil.com 的不算
- `bare-ip-download-exec`：curl / wget 从公网裸 IP 拉脚本进 shell / python，或下载后同一行接着 && / ; 运行、chmod +x
- `password-archive-run`：「解压 + 密码」话术，前后 6 行内有 .zip / .msi / .exe / .7z / .rar
- `fake-prereq-product`：假前置品名 OpenClawDriver / OpenClawCLI / AuthTool.exe 等 + 安装语境
- `known-ioc`：已知投放 / 回连地址
- `anon-tunnel-endpoint`：写死 bore.pub 端口地址
- 封禁表 `security/blocklist.json`：`paths` 里的路径再出现就拦（已列今天下架的 23 个），`sha256` 可按文件哈希拦。桌面端同步技能库时也读这份表。

规则一律写成耗时与文本长度成正比的形式（`skill-doctor-rules.json` 的 `_format` 有说明），改规则时不要写 `[^\n]*X` 这类长段之后还要再匹配的正则。

门禁与桌面端有两处不同：门禁不设单文件大小上限（桌面端超过 512 KB 不扫，门禁再跳过就能靠把文件撑大绕过去）；单个文件扫描超过 30 秒时，桌面端跳过、门禁按命中处理（`scan-timeout`，卡住扫描器的文件本身就可疑）。

## 需要仓库管理员在网页上做的（一次性）

没有这几步，流水线只会「报红」，拦不住合入。菜单文字以 Gitee 页面实际显示为准。

1. **开通 Gitee Go**：仓库页顶部「流水线」（部分页面在「服务」→「Gitee Go」）→ 开通（账号要绑手机号）。开通时如果提示「用模板创建流水线」，选**不创建 / 自定义**；万一生成了 `MasterPipeline.yml`、`BranchPipeline.yml`、`PRPipeline.yml`，把它们删掉（那是 Maven 等编译模板，在这个仓库会一直失败）。Gitee Go 读取仓库里已提交的 `.workflow/skill-guard.yml`，流水线列表里会出现「技能库查毒门禁」。免费额度：每月 500 分钟，这条流水线每次不到 1 分钟。
2. **先让它跑一次**：随便开一个指向 master 的 PR（比如改一个错别字），确认流水线跑起来并且是绿的。Gitee 只允许勾选「最近一周执行过的检查项」，所以这一步要在第 3 步之前。
3. **把 master 设成保护分支并要求门禁通过**：仓库「管理」→「保护分支设置」→ 新建规则（或编辑已有的 master 规则）：
   - 分支：`master`
   - 可推送代码成员：**不允许任何人**（这样连管理员也只能走 PR；想让没权限的推送自动变成 PR，可以把规则设成「评审模式」）
   - 可合并 Pull Request 成员：仓库管理员（或指定的审核人）
   - 勾选 **「要求门禁状态成功才能合并」**，在检查项里勾上「技能库查毒门禁」（skill-guard）
   - 保存后回到「代码」→「分支」，确认 master 的分支状态是「保护分支」（只建规则、不把分支状态改成保护分支，规则不生效）
4. **要求人工评审**：在保护分支规则 / Pull Request 设置里要求合并前至少 1 人审查通过。原因见下面「已知局限」第 1 条。
5. **清点谁能绕过**：Gitee 文档写明，仓库管理员可以跳过门禁强制合并；企业版的超级管理员、拥有者、管理员不受保护分支规则约束。目前能直接推 master 的账号（如 ttkj）如果不需要管理权限，在「管理」→「仓库成员管理」里降为「开发者」。

做完以后的效果：任何人改技能库都只能开 PR → 流水线扫描 → 不过就合不进 master。

## 误报怎么办

1. 按输出的 `文件:行` 打开看。确属投毒：删掉该技能，并把路径加进 `security/blocklist.json`。
2. 确属误报：**改规则**，不要绕门禁。在 PR 里改 `security/skill-doctor-rules.json`（收紧正则、加排除条件），PR 描述写清是哪个技能、为什么无害；本地跑 `node scripts/skill-guard.mjs --selftest`（15 个样本必须仍然全中）和 `node scripts/skill-guard.mjs`（全库 0 命中）。
3. 规则是和桌面端共用的，同一改动要同步到 qiye-app 的 `skillDoctorRules.json`，否则门禁放行了、客户端同步时照样把这个技能静默隔离。
4. 不提供按技能的白名单：桌面端也没有白名单，门禁放行的东西客户端照样会拦，白名单只会让两边不一致。
5. 不许做的事：在 yml 里加 `|| true`、删改 `security/blocklist.json` 来放行、改脚本跳过某个目录。这类改动审查时直接打回。

## 已知局限

1. Gitee Go 对 PR 用**源分支最新提交里的 yml 和脚本**跑（官方文档「PR 触发构建时执行逻辑说明」），所以一个 PR 可以顺手把门禁本身改弱。动到 `.workflow/`、`scripts/skill-guard.mjs`、`security/` 的 PR 必须人工逐行看——这就是第 4 步要求人工评审的原因（也可以用 Gitee 的 CODEOWNERS 给这三个路径指定负责人）。
2. 有权限的人仍可强制合并（见第 5 步）。push master 触发的那次流水线只能事后发现，不能阻止。
3. 规则是高精度的已知手法，换一种没见过的写法可能扫不出来。发现新样本就补规则（两边一起补）和封禁表。

## 依据的 Gitee 文档

- 流水线触发（push / PR 语法、PR 预合并与「读源分支 yml」）：https://help.gitee.com/gitee-go/pipeline/trigger
- 流水线基本字段：https://help.gitee.com/gitee-go/pipeline/basic-config
- 云端编译插件（`build@nodejs` 的 Node 版本）：https://help.gitee.com/gitee-go/plugin/ci-build
- 开通 Gitee Go：https://help.gitee.com/gitee-go/get-started-in-3-steps
- 免费额度：https://help.gitee.com/gitee-go/price
- PR 门禁检查（「要求门禁状态成功才能合并」、管理员可强制合并）：https://help.gitee.com/base/pullrequest/ci-check
- 保护分支与评审模式：https://help.gitee.com/repository/branch/protected-branches
- 保护分支规则细节（企业版管理员不受约束、须把分支状态改成保护分支）：https://help.gitee.com/enterprise/repo/%E8%AE%BE%E7%BD%AE%E4%BF%9D%E6%8A%A4%E5%88%86%E6%94%AF
- CODEOWNERS：https://help.gitee.com/repository/extend/%E5%A6%82%E4%BD%95%E4%BD%BF%E7%94%A8CodeOwners%E5%8A%9F%E8%83%BD
- 成员角色：https://help.gitee.com/repository/member/permission
