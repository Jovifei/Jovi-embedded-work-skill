# 轻续交接 · Codex个人工作插件

当前版本 **0.1.3**，个人技能库分发修订 **1**（2026-12-06）。插件版本以[plugin.json](../../plugins/qingxu-handoff/plugin.json)为准；来源、文件哈希和发布身份见[版本清单](versions/0.1.3.json)。

## 做什么与怎么用

只保留两个手动技能：旧聊保存交接，同项目新聊继续。默认关闭隐式调用；没有轮数/Token监控、费用统计、独立窗口或后台扫描。用户自己决定是否交接，生成摘要使用当前Codex模型额度。

1. 在旧聊明确执行 `$qingxu-handoff:qingxu-save`。
2. 保存并读回成功后，把返回的完整 `resume_prompt` 原样发到新聊。它自动携带本次保存绑定的确切项目/工作树目录和文件路径，不需要手工补路径或填写摘要/目标。
3. 新聊按显式工作树核对和读回；不能用默认父目录或另一克隆替代。校验失败就停，不绕过安全检查。

保存不自动创建新聊天、提交仓库或更新知识库。旧版schema1交接读取后也能生成完整指令，无需重新生成摘要；哈希只证明文件完整性，不认证摘要事实。

## 下载与安装

[下载0.1.3完整插件ZIP](../../install/plugins/Qingxu-Handoff-0.1.3-Codex-Plugin.zip)，21,750字节，SHA-256 `1f71adfdfdb09226165e6b4aeecaa99894250a798b5626972262ab6a56d99562`。完整解压后，解压根目录就是marketplace根；也可以直接使用本仓库根目录。

需要支持plugin命令的Codex及Python3.11+标准库。Windows默认保存到 `E:/AI_Tools/Codex/data/qingxu-handoff`，没有E盘时不能直接使用此默认部署；其他平台默认 `~/.local/share/qingxu-handoff`，实机未验。不自动下载Python。

先确认调用的是当前Codex App对应的官方 `codex.exe`，不是会改写CODEX_HOME的Magpie包装命令；以下 `$codexExe` 应由你设置成该官方程序的绝对路径。按实际克隆/解压根目录替换示例：

```powershell
& $codexExe plugin marketplace add 'E:\AI_Tools\Codex\workspaces\Jovi-embedded-work-skill' --json
& $codexExe plugin add qingxu-handoff@qingxu-local --json
& $codexExe plugin list --marketplace qingxu-local --json
```

若已登记qingxu-local且来源不同，先备份当前Codex配置，再通过官方 `plugin marketplace remove qingxu-local` 移除该来源登记，随后add新根并重装本插件。保留旧包和独立交接数据，不覆盖全局配置。当前聊天可能仍持有旧技能文本；在新聊天或明确选中当前版本技能核对。仅上传本仓库不修改现有安装来源。

上游插件[README](../../plugins/qingxu-handoff/README.md)按原字节保留，其中旧源码路径仅为示例；本个人技能仓库的安装入口以本页为准。MIT许可证只随[轻续模块](../../plugins/qingxu-handoff/LICENSE)收录，不改变其他技能的许可状态。

## 版本与后续更新

- 0.1.3：Windows显示路径使用E:/形式；保存以代码块返回，接续不把外层Markdown续行当作路径。上游本轮28项Windows回归和已安装原生Codex合成临时会话真实read/随机标记通过，原文件完整。
- 0.1.2：完整接续指令自动携带已验证的项目/工作树和文件路径，父目录误读仍拒绝。
- 0.1.1：关闭自动匹配，只在明确调用时保存/读取，不按聊天轮数推断上限。
- 0.1.0：初始保存/读回/跨项目隔离流程。以上历史来自原项目，不代表本仓库重跑了所有真实模型用例。

更新步骤：先在原项目完成修复和测试，正式变化分配新插件版本；复制整个插件有效载荷和新ZIP，保留旧版本包；增加 `docs/qingxu-handoff/versions/<版本>.json`，更新本页、README版本表和CHANGELOG；记录上游固定提交/Tag、包长度和SHA-256。若只修分发文档，插件版本不变，只增加distribution_revision及变更记录，不替换已经发布的同名ZIP。

本库验证命令：`python -m unittest discover -s tests -p test_qingxu_handoff_distribution.py -v`。检查ZIP/源码/版本清单一致，并在合成目录实跑save→从父cwd按回执读取工作树→父路径拒绝；CI覆盖Windows/Linux。测试不扫描真实聊天或读取凭据。原项目0.1.2的26项回归和真实旧文件只读证据见[上游验收](https://github.com/Jovifei/Token_dishboard_codex/blob/c6c490f07fae23fa1568408a2ae32a50dcebb0e5/docs/verification/qingxu-plugin-0.1.2/README.md)。本轮未额外运行真实模型新聊天。

当前[变更记录](../变更记录/QX-20261206-SKILL-01.md)，个人仓库固定Tag为 `qingxu-handoff-v0.1.3`，随本次PR合入默认分支生效。

2026-11-30本机个人仓库回归：运行20项，19通过、1项原有Windows平台条件跳过，新增3项全通过；独立只读复核未发现确定阻断。CI结果以收录PR的精确提交为准，不把声明的CI配置当运行成功。

0.1.3源码及真实模型验收见[上游固定提交](https://github.com/Jovifei/Token_dishboard_codex/tree/e298be1e6a95ef6973960bd58860769012ef35c1/docs/verification/qingxu-plugin-0.1.3)。本库不额外调用模型；仅分发和实际脚本CLI复验。旧版[0.1.2清单](versions/0.1.2.json)与ZIP保留，不覆盖同名历史产物。
