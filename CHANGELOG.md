# Changelog

版本号写在各 skill 的 `SKILL.md` 文首 `**Version:**` 或对应版本声明，以及本文件。README「当前版本」表应与之一致。

## 2026-12-06：轻续0.1.3复制转义修复

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| qingxu-handoff | 0.1.2 | **0.1.3**（分发修订1） | 消息中的Windows路径改用E:/形式，避免双反斜杠在复制后变三；保留JSON特殊字符和项目/哈希安全。 |

同步上游固定提交e298be1和原包；保留0.1.2包、清单和Tag。当前[版本清单](docs/qingxu-handoff/versions/0.1.3.json)；变更编号[QX-20261206-SKILL-01](docs/变更记录/QX-20261206-SKILL-01.md)。本库复验分发/真实CLI，实际模型新会话证据来自上游本轮，不冒充本库额外模型调用。固定Tagqingxu-handoff-v0.1.3随PR合main生效。

## 2026-11-30：收录轻续Codex交接插件

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| qingxu-handoff | 本库未收录 | **0.1.2**（分发修订1） | 原有效载荷和ZIP保持字节一致；手动保存/接续，完整指令自带准确项目/工作树与文件路径。 |

新增[安装与更新说明](docs/qingxu-handoff/README.md)、[来源/版本清单](docs/qingxu-handoff/versions/0.1.2.json)、完整安装包与Windows/Linux分发验证。原仓库固定源码c6c490f、Tagqingxu-plugin-v0.1.2；本库Tagqingxu-handoff-v0.1.2随PR合入main生效。既有其他技能和本机插件安装状态不变。变更编号[QX-20261130-SKILL-01](docs/变更记录/QX-20261130-SKILL-01.md)。

## 2026-11-25：通用原则纠偏

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| code_sc | V0.3.4 | **V0.3.5** | 通用审查不预设具体模块、函数、产品合同或实现；案例只解释原则，按当前输入核对约束。 |
| code_wrt | V0.4.3 | **V0.4.4** | 移除固定任务数量、Owner 名称与调度方案；合并和重构依据当前工程选择实现。 |
| code_zl | V0.2.11 | **V0.2.12** | 具体符号、路径和样式限定为示例或本项目已采用约定，避免注释规则夹带结构要求。 |
| prj_zl | V0.2.0 | **V0.2.1** | 目录由职责和现有构建约定确定；工具字段保留实际语义，示意目录不作为默认目标。 |

两份重构原则文档重写为 v1.2：移除产品参数、具体库与函数文件归属、固定模块清单和历史待办；通用原则、项目约束、实施方案、说明性例子分开。具体对象只能来自当前项目方案，例子不能新增需求或决定验收。

删除 skill 内作为默认依据的专属项目合同，保留可复用的安全、并发、状态、数据、合并及验证规则。上一版验证记录属于上一版，本轮结果和边界在 `tests/EMBEDDED_SKILL_VALIDATION.md` 重新记录。

## 2026-11-25

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| code_sc | V0.3.3 | **V0.3.4** | 按真实可达后果与证据分级；区分正常提交/紧急关断、库合同、时间/采样、持久化与部署；核心检查按需分入引用。 |
| code_wrt | V0.4.2 | **V0.4.3** | 明确结构/修复/功能/优化四类变化和已有授权；保留简洁模块、库与参数边界，取消可选工具缺失即停的依赖。 |
| code_zl | V0.2.10 | **V0.2.11** | 注释按真实上下文与验证等级，去除固定调度、恢复拆法和跨芯片硬件承诺；样式与模板渐进读取。 |
| prj_zl | V0.1.0 | **V0.2.0** | 归属与构建消费者映射、现有目录保护、最小 include 修正、条件重命名及 SDK 依赖；新增只读 Keil 路径检查器。 |

新增 `docs/refactoring/Embedded_Refactoring_Principles.md` 与 `AGENTS_Refactoring_Template.md`（均 v1.1），由已交付 v1.0 规范整理为仓库稳定路径，补技能分工、项目特例边界与版本区别。当前 C300 的合同和旧审查待办作为有日期的项目快照，不作为后续工程的通用数值或合格证明。

保留四个既有下划线命令名，独立复制各目录仍可读取所需资源。本次仅更新技能、文档、检查器和验证材料，未修改任何产品固件；没有自动安装到用户其他设备。实际验证见 `tests/EMBEDDED_SKILL_VALIDATION.md`。

## 2026-11-22

| Skill | 从（维护库） | 到 | 说明 |
|---|---|---|---|
| code_wrt | V0.4.0 | **V0.4.2** | 按实际范围收口接口、同拍状态、显式模式、重复计算与目标镜像验证。吸收安装版 V0.4.1 的命名使用链检查。 |
| code_sc | V0.3.2 | **V0.3.3** | 核查实际写点、预览与缓存、诊断回流、复位与重启时序，按证据逐项验收。 |
| code_zl | V0.2.8 | **V0.2.10** | 纳入安装版 V0.2.9 的有用语义检查，明确函数头与逐行覆盖、暂存范围和模板大括号规则。 |

## 2026-11-04

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| code_wrt | V0.3.2 | **V0.4.0** | 增加已拍板模块命名合同、搜索/编排/数学 helper 分层、candidate/approved/committed/driver 语义、floor/boundary/max 与控制时基门禁；补命名迁移完成门和 MPPT 压力场景。 |
| code_zl | V0.2.2 | **V0.2.8** | 增加命名与注释真实性联审：floor/boundary/max、候选/提交/驱动设定、last_control_ms/control_dt_ms、Demo/Vref 前缀和历史旧名分类。 |
| clangd_init | V1.1.0 | **V1.1.1** | 同步发布说明：Ctrl+S 必须使用 clangd formatter，`.clang-format` 为唯一格式来源，code_zl 模板和 VS Code 设置作为可复现资源。 |

本次同步只更新 skill 规则、示例、eval 和 clangd/格式化资源，不改固件源码。

## 2026-10-15

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| code_zl | V0.2.1 | **V0.2.2** | 统一完整真实签名、唯一函数合同头与简单私有函数例外；声明仅在同作用域、同条件守护且可证明等价时前置；检查结构体同类型分组但不重排成员，收紧注释任务及配置同步范围。 |
| code_sc | V0.3.1 | **V0.3.2** | 补真实消费者分类、自有命名迁移、结构体类型分组及固定布局例外；保留必要控制状态、授权遥测与短硬件时序接口，按最终内容和实际验证给结论。 |
| code_wrt | V0.3.1 | **V0.3.2** | 在授权范围内完成命名、Owner、API和成员分组收口；核查初始化及外部布局依赖，同步测试/接收端，保留内部控制状态和安全时间屏障，分离技能与固件版本。 |

依据 MPPT V0.15.28 的实际优化加固通用规则，不固化该项目阈值、帧长或一次性删除选择。成员按相同声明类型分别集中，同类保留原顺序；bool 与 uint8_t 不混组，固定 Flash/协议/DMA/ABI 布局保留，函数形参顺序不变。新增场景与资源/版本检查随发布提供；静态与行为评估不代表固件或实板验证。

## 2026-09-29

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| code-study | V1.3.0 | **V2.0.0** | 按运行阶段与功能的完整口语图文教程；保留原函数查询层，升级离线阅读器，修复递归索引、摘要和失败退出码，补工具回归与逐章复审。 |
| product-doc | 新增 | **V1.0.0** | 源码驱动的产品说明、运行逻辑与参数台账；定义和使用处溯源，区分推导/实测/未知，提供保护恢复、验收、多格式规范及只读检查器。 |
| README | — | — | 同步两项文档技能版本、入口、安装示例与使用场景。其他skill不变。 |

验证边界和复现命令见`code-study/tests/VALIDATION.md`与`product-doc/tests/VALIDATION.md`；本次不含产品固件。

## 2026-09-23

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| code_sc | V0.3.0 | **V0.3.1** | 增加冗余审计矩阵、数值清洗与安全时间屏障分层、candidate/approved/driver_setting/physically_effective 四层语义、证据分桶与重构合同收口。 |
| code_wrt | V0.3.0 | **V0.3.1** | 增加最小改动门禁、单一真源与单点清洗边界、删除前全量检索、物理行为冻结、重构后 API/工程/测试/文档闭环和失败回滚原则。 |
| code_zl | V0.2.0 | **V0.2.1** | 增加注释经济性、事实单一 Owner、函数头/行内注释分工、异步状态白话术语和注释残留/不变性检查。 |
| README | — | — | 同步三项 skill 版本和本次工程反馈门禁。 |

## 2026-09-19

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| code_wrt | V0.2.1 | **V0.3.0** | 从“写前/写后架构门禁”升级为工程集成门禁：精确 SHA、merge-as-new-code、公共头最小化/IWYU、安全宏 definedness、API Consumer Matrix、IRQ 向量强实现、临时停波 re-arm ramp、veto 可达性、WCET/tick/CI 分级；eval 14→25。 |
| code_sc | V0.2.0 | **V0.3.0** | 新增 merge 合同矩阵、public contract resurrection、关键预处理值、NVIC→vector→strong handler、re-arm stale Duty、orphan veto、liveness≠deadline、header economy、CI/旧 SHA 证据隔离；eval 15→26。 |
| code_zl | V0.1.8 | **V0.2.0** | 注释从“白话”提升到“白话且真实”：数字/单位/硬件能力/时序/验证等级必须与源码一致；发现传递 include 安全宏、75%/80%、ODR/触点、bool tick/精确 1ms 等矛盾必须报警；eval 6→13。 |
| README | — | — | 同步三项 skill 新版本、触发能力与工程防错原则。 |

## 2026-09-17

| 项 | 说明 |
|---|---|
| code_sc | **V0.1.0 → V0.2.0**：补齐 safety-edge 第一拍/最后一拍、COMP/Break live window、ISR/main TOCTOU、same-generation safety snapshot、lifecycle single-owner、API truthfulness、producer-consumer reachability、driver→app 逆向依赖、产品 envelope 单一真值与完整审查完成门；eval 从 6 条扩展到 15 条。 |
| README | 对齐 `SKILL.md`：补 `code_sc` V0.1.0、`code-study` V1.3.0；`code_wrt` 纠正为 **V0.2.1**（旧 README 误写 V0.1.5）；增加全量版本清单、安装命令与使用场景 |

## 2026-09-16

| Skill | 从 | 到 | 说明 |
|---|---|---|---|
| code_sc | 新增 | **V0.1.0** | 深度嵌入式代码审查：Owner/边界/依赖环/调用关系/DTO/API/隐藏依赖/状态机/PWM-Relay-Protection/ISR 并发/死接口 |
| code_wrt | V0.2.0 | **V0.2.1** | 明确 Driver/Application 层级合同、ISR→Driver→callback/pending→Application service 全链、Application 模块关系、task 调度边界、函数角色命名、参数命名/单位/位置规则 |
| code-study | 新增 | **V1.3.0** | 项目 `docs/code-study/<基线>/` 直接生成逐模块/逐函数 Markdown、SVG、阶段学习与唯一搜索HTML；函数页先看完整原函数，再做代码解释 |
| update-project-docs | V1.0.0 | **V1.1.0** | Full Refresh 全树清单；代码 diff 驱动现网口径；README/GUIDE/`00-阅读指引` 介绍面是完成条件；禁止只改几篇专题 |
| code_zl | V0.1.0 | **V0.1.8** | 白话注释、先定义再使用、`// todo:`、任务目录/1ms 标志注释口径 |
| prj_zl | V0.1.0 | V0.1.0 | 号未升；与本地 Keil `app/driver` 规则核对后同步 |

未改：`clangd_init` V1.1.0、`project-init`、`day_sum`、`child-claude`、`codex-memory`、`c-pan-reorganize`、Android 三件套 v0.1.0。\n
