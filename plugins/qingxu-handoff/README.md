# 轻续 · Codex 上下文交接插件

## 行为设置说明

本插件没有独立阈值面板，也没有 4 轮或 Token 阈值设置。两个技能 `qingxu-save` 和 `qingxu-resume` 均为 `allow_implicit_invocation = false`，默认不自动匹配：只有当你当前明确要求执行、明确选择技能、或发送 `$qingxu-handoff:...` 完整命令时，才会生成或读取交接。单纯谈论上限、要求提醒、询问设置、或只是引用命令文本，都不会触发执行。只有保存后才会产生摘要文件，未请求时不写任何草稿；生成摘要会消耗宿主模型 Token，摘要保持简短、按需生成，不凑字数。已有对话可能保留旧指令（如自动提醒），以你本次的明确决定为准。

旧聊天明确调用「保存交接」，把返回的完整接续指令发到同项目新聊天。摘要由当前 Codex 聊天生成，接续指令自动携带保存绑定的项目/工作树目录与文件路径，不用手工补路径、粘贴摘要或填写下一步目标。

本插件只有两个技能和本地文件脚本，没有 Token/费用统计、聊天扫描、独立窗口、后台服务，也不携带 Python/Tk 运行库。它复用当前 Codex 的模型和授权，不需要另配 API Key 或登录另一套模型。

## 安装

需要支持 `codex plugin` 的 Codex，以及 Python 3.11+（仅标准库）。本机 Windows 部署还需可写的 `E:\AI_Tools\Codex\data`，遵守 Jovi 的工作区规则；没有 E 盘的 Windows 不能直接使用该默认路径，需按本机政策显式选择脚本的 `--store` 路径并同步技能说明。不自动下载运行环境。本机验证环境使用已有 Python 3.14。其他系统的存储默认值已实现但未实机验收。这是聊天技能插件，不是侧栏嵌入式窗口。

源码使用：在仓库根目录运行以下命令。下载 ZIP 使用：完整解压到稳定目录，再把第一行的路径换为解压根目录。

```powershell
codex plugin marketplace add 'E:\project\token_dasboard'
codex plugin add qingxu-handoff@qingxu-local --json
codex plugin list --json
```

先用 `Get-Command codex` 核对实际命令。本机该命令是 Magpie 包装，会强制切到另一套 CODEX_HOME；应把上述 `codex` 替换为官方 `codex.exe` 的绝对路径，通过 `& '绝对路径' plugin ...` 调用，不能把 Magpie 的安装结果当成当前 Codex App 已安装。

CLI 注册和安装后，在新聊天检查是否能选择「保存交接」「继续上次」。当前聊天的技能列表不保证立即刷新；如宿主需要重启，先保存当前工作再手动重启。不要手工复制到 Codex 缓存或覆盖配置。移除使用同一个官方程序的 `plugin remove qingxu-handoff@qingxu-local`；交接数据独立保留。

## 使用

1. 在旧聊天可靠触发方式：手动在技能列表选择「保存交接」（`qingxu-save`），或发送完整命令 `$qingxu-handoff:qingxu-save`。仅输入「保存交接」这类文字只是提醒，不会自动保存。Codex 整理目标、进展、证据和下一步，保存并读回；回复文件路径和回执中的 `resume_prompt`（完整可复制，含 `$qingxu-handoff:qingxu-resume`、作为唯一执行目录的确切项目/工作树路径、确切文件路径，以及不得用默认 cwd 或父目录替代的说明，两项路径为 JSON 字符串，Windows使用`E:/...`避免复制时反斜杠被重复转义）。
2. 自己打开同项目新聊天，把旧聊天给出的 `resume_prompt` 整段发过去；不要手写、缩写或改路径。
3. 新聊天按 `resume_prompt` 中 JSON 字符串解析出的确切项目/工作树目录执行，不用默认 cwd 或父目录替代；用户在本条消息另给绝对工作树且核对一致时以该目录为准，明显不匹配则停止。检查摘要完整性后继续原任务。也可只输入 `$qingxu-handoff:qingxu-resume`；存在多份交接时会先让你选择来源，不擅自接最近的其他任务。

Windows 默认交接目录：`E:\AI_Tools\Codex\data\qingxu-handoff\<项目目录哈希>\`。脚本从当前聊天传入的确切绝对项目目录绑定交接，**不扫描 Codex 聊天库或凭据**；新聊天应按回执 `resume_prompt` 中的确切路径执行，不用默认 cwd 或父目录替代，明显不匹配时停止。接续运行时不修改项目代码、Git 配置或 Codex 参数；安装插件会通过官方命令注册 marketplace 和插件状态。独立 Git 工作树分别绑定。项目移动后不会自动猜测迁移。

摘要文件每次唯一新建，不覆盖历史；正文最多16KiB，完整文件最多48KiB，保存后读回。哈希检查损坏，不认证模型摘要内容或来源聊天；宿主没有提供聊天ID时明确标记未知，不编造ID。摘要不是权限凭证，不能替代当前用户授权。敏感信息不要写进摘要或提交仓库。

原桌面版和已有数据保留。本插件不读取原设置、不自动迁移原交接；旧版 Markdown 可以作为人工核对资料，但不能称为已自动验证的插件交接。知识库更新仍由当前用户授权决定。

## 验证范围

仓库测试：`python -m unittest discover -s tests -p test_handoff_plugin.py -v`。当前结果见仓库 `docs/verification/qingxu-plugin-0.1.3/README.md`；0.1.0真实核心验收保留为历史证据。

隔离合成文件流程、CLI 安装识别、当前聊天生成摘要、真实新聊天读取并执行，是四个不同层级。未完成的层级不能用文件测试替代。旧版系统缩放与隔离登录验收继续暂缓；插件不含 GUI。

`scripts/sync.py` 是 `work/qingxu/sync.py` 的原样副本，以便插件独立分发；测试核对字节一致。它提供原有路径/链接检查、原子新建和读回，不引入统计依赖。更改该文件应从维护源更新副本。

插件格式参考：[OpenAI 官方插件打包文档](https://developers.openai.com/plugins/build/plugins)。
