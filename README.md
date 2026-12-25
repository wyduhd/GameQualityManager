# GameQualityManager

研究、建立、推广游戏测试相关技术。

手游活动每天领取一次奖励，如何在需求评审时发现重复领取风险，在提测时发现错误配置，在执行后确认道具只发了一次？这里用同一个场景连接两条工作路线。

- **[AI 辅助手游测试工作手册](docs/mobile-qa/README.md)** 适合主 QA 选择第一个试点。先从需求、配置或日志中选一项，只读分析，人工复核。
- **[游戏视觉智能体](docs/game-qa-agent.md)** 适合已有稳定账号、设备控制和业务断言的团队。验证界面变化时能否完成任务，独立检查最终业务结果。

仓库提供研究与试点设计，未包含可执行智能体、模型权重或项目实测结果。

## 版本记录

点击版本查看当时的仓库，点击提交查看差异。下方可逐版展开文件清单。[查看版本规则与自动更新说明](docs/versioning.md)

<!-- versions:start -->

**当前版本 [v0.3.0](https://github.com/wyduhd/GameQualityManager/tree/v0.3.0)**

| 版本 | 提交 | 提交日期 | 时间（UTC+8） | 变更主题 |
| --- | --- | --- | --- | --- |
| [**v0.3.0**](https://github.com/wyduhd/GameQualityManager/tree/v0.3.0) | [`4be522c`](https://github.com/wyduhd/GameQualityManager/commit/4be522c990529341949d7d02f925a26dfb938668) | 2026-12-25 | 16:38:06 | 自动递增三段版本号并生成可折叠变更清单 |
| [**v0.2.0**](https://github.com/wyduhd/GameQualityManager/tree/v0.2.0) | [`493382b`](https://github.com/wyduhd/GameQualityManager/commit/493382b4cd153029ad3db5fa07b66194caf1446a) | 2026-12-25 | 16:27:57 | AI 辅助手游测试方法、三个 MVP 与 modl.ai |
| [**v0.1.0**](https://github.com/wyduhd/GameQualityManager/tree/v0.1.0) | [`50f4f16`](https://github.com/wyduhd/GameQualityManager/commit/50f4f16eaa55baa3b74f8515cea037567076d50a) | 2026-12-25 | 16:14:54 | 腾讯 Turing Lab 游戏视觉智能体 |
| [**v0.0.1**](https://github.com/wyduhd/GameQualityManager/tree/v0.0.1) | [`d68755c`](https://github.com/wyduhd/GameQualityManager/commit/d68755c40d7c8eaf83693f56018da4b7fd7adaf8) | 2026-12-25 | 16:11:24 | 建立游戏测试技术研究仓库 |

### 各版本变更清单

<details open>
<summary><strong>v0.3.0</strong>　自动递增三段版本号并生成可折叠变更清单</summary>

| 文档或文件 | 操作 | 核心内容 |
| --- | --- | --- |
| [项目首页](https://github.com/wyduhd/GameQualityManager/blob/4be522c990529341949d7d02f925a26dfb938668/README.md) | 更新 | 版本表逐条列出提交链接、日期、北京时间和变更主题，最新清单默认展开，历史版本按需展开。 |
| [版本管理说明](https://github.com/wyduhd/GameQualityManager/blob/4be522c990529341949d7d02f925a26dfb938668/docs/versioning.md) | 新增 | 说明升级规则、合并提交计数、文件说明写法与漏登补录方法。 |
| [GitHub 自动更新任务](https://github.com/wyduhd/GameQualityManager/blob/4be522c990529341949d7d02f925a26dfb938668/.github/workflows/version-history.yml) | 新增 | 主分支推送后运行测试，同步版本表和对应标签。 |
| [版本记录生成器](https://github.com/wyduhd/GameQualityManager/blob/4be522c990529341949d7d02f925a26dfb938668/scripts/version_history.py) | 新增 | 解析提交与文件差异，按变更类型递增版本，保留可追溯的历史快照。 |
| [历史版本说明](https://github.com/wyduhd/GameQualityManager/blob/4be522c990529341949d7d02f925a26dfb938668/scripts/version_notes.json) | 新增 | 补全仓库初始化、视觉智能体、手游 QA 三次提交的逐文件说明。 |
| [自动化测试](https://github.com/wyduhd/GameQualityManager/blob/4be522c990529341949d7d02f925a26dfb938668/tests/test_version_history.py) | 新增 | 验证版本递增、多提交、合并、时区、删除文件、内容转义和重复执行。 |
| [忽略规则](https://github.com/wyduhd/GameQualityManager/blob/4be522c990529341949d7d02f925a26dfb938668/.gitignore) | 更新 | 排除本地 Python 测试缓存。 |

</details>

<details>
<summary><strong>v0.2.0</strong>　AI 辅助手游测试方法、三个 MVP 与 modl.ai</summary>

| 文档或文件 | 操作 | 核心内容 |
| --- | --- | --- |
| [AI 辅助手游测试工作手册](https://github.com/wyduhd/GameQualityManager/blob/493382b4cd153029ad3db5fa07b66194caf1446a/docs/mobile-qa/README.md) | 新增 | 主 QA 工作方法、十二周实施路线、权限分级和推广条件。 |
| [需求测试点助手](https://github.com/wyduhd/GameQualityManager/blob/493382b4cd153029ad3db5fa07b66194caf1446a/docs/mobile-qa/requirements.md) | 新增 | 从需求中提取风险，保留来源，明确审核和验收口径。 |
| [配置表检查助手](https://github.com/wyduhd/GameQualityManager/blob/493382b4cd153029ad3db5fa07b66194caf1446a/docs/mobile-qa/config.md) | 新增 | 覆盖字段、跨表引用、业务规则和 AI 语义一致性检查。 |
| [日志聚类与版本风险日报](https://github.com/wyduhd/GameQualityManager/blob/493382b4cd153029ad3db5fa07b66194caf1446a/docs/mobile-qa/logs.md) | 新增 | 归并重复异常、关联历史缺陷，按受影响会话比较版本风险。 |
| [modl.ai 技术拆解](https://github.com/wyduhd/GameQualityManager/blob/493382b4cd153029ad3db5fa07b66194caf1446a/docs/mobile-qa/modl-ai.md) | 新增 | 对比视觉黑盒、引擎灰盒和实时行为模型，列出自研及采购验收要点。 |
| [版本风险日报模板](https://github.com/wyduhd/GameQualityManager/blob/493382b4cd153029ad3db5fa07b66194caf1446a/templates/risk-daily.md) | 新增 | 提供数据对账、异常趋势、灰度观察和回滚条件的填写表格。 |
| [技术文章评审模板](https://github.com/wyduhd/GameQualityManager/blob/493382b4cd153029ad3db5fa07b66194caf1446a/templates/research-review.md) | 新增 | 用八个问题评估技术证据、试点成本和适用范围。 |
| [项目首页](https://github.com/wyduhd/GameQualityManager/blob/493382b4cd153029ad3db5fa07b66194caf1446a/README.md) | 更新 | 整合手游 QA 和游戏视觉智能体两条阅读路线。 |

</details>

<details>
<summary><strong>v0.1.0</strong>　腾讯 Turing Lab 游戏视觉智能体</summary>

| 文档或文件 | 操作 | 核心内容 |
| --- | --- | --- |
| [游戏视觉智能体与 QA 落地方案](https://github.com/wyduhd/GameQualityManager/blob/50f4f16eaa55baa3b74f8515cea037567076d50a/docs/game-qa-agent.md) | 新增 | 拆解任务编排、视觉决策、动作控制和独立业务断言，给出活动领奖回归的四周试点方案。 |
| [技术评审稿（PDF）](https://github.com/wyduhd/GameQualityManager/blob/50f4f16eaa55baa3b74f8515cea037567076d50a/docs/game-qa-agent.pdf) | 新增 | 用七页说明架构、人员投入、导航与战斗研究、验收和推广条件。 |
| [登录冒烟试点手册](https://github.com/wyduhd/GameQualityManager/blob/50f4f16eaa55baa3b74f8515cea037567076d50a/docs/login-pilot.md) | 新增 | 定义设备准备、登录状态、异常归因和人工接管流程。 |
| [试点评估表（Excel）](https://github.com/wyduhd/GameQualityManager/blob/50f4f16eaa55baa3b74f8515cea037567076d50a/templates/qa-pilot.xlsx) | 新增 | 分开统计历史回放与现场试点，计算问题检出率、告警准确率和净节省工时。 |
| [项目首页](https://github.com/wyduhd/GameQualityManager/blob/50f4f16eaa55baa3b74f8515cea037567076d50a/README.md) | 更新 | 加入技术架构图、资料索引和原脚本对照方法。 |
| [本地文件忽略规则](https://github.com/wyduhd/GameQualityManager/blob/50f4f16eaa55baa3b74f8515cea037567076d50a/.gitignore) | 新增 | 排除临时产物、运行记录和本地环境配置。 |

</details>

<details>
<summary><strong>v0.0.1</strong>　建立游戏测试技术研究仓库</summary>

| 文档或文件 | 操作 | 核心内容 |
| --- | --- | --- |
| [项目简介](https://github.com/wyduhd/GameQualityManager/blob/d68755c40d7c8eaf83693f56018da4b7fd7adaf8/README.md) | 新增 | 说明仓库用于研究、建立和推广游戏测试技术。 |

</details>

<!-- versions:end -->

## 阅读与使用

| 你要做的事 | 推荐材料 |
| --- | --- |
| 为团队选择试点，安排十二周工作 | [主 QA 工作手册](docs/mobile-qa/README.md) |
| 从需求生成有依据的测试点 | [需求测试点助手](docs/mobile-qa/requirements.md) |
| 定位配置表错误，区分规则与语义提示 | [配置表检查助手](docs/mobile-qa/config.md) |
| 从重复异常中发现版本风险 | [日志聚类与版本风险日报](docs/mobile-qa/logs.md) · [日报模板](templates/risk-daily.md) |
| 对比视觉黑盒、引擎灰盒与实时行为模型 | [modl.ai 技术拆解与选型](docs/mobile-qa/modl-ai.md) |
| 将下一篇技术文章转成可验证的试点 | [文章评审与试点决策模板](templates/research-review.md) |
| 评审投入、技术风险与推广条件 | [七页评审稿（PDF）](docs/game-qa-agent.pdf) |
| 拆解模型、设备控制、任务编排和业务断言 | [技术栈与四周实施方案](docs/game-qa-agent.md) |
| 用登录冒烟检查设备接入和异常归因 | [登录冒烟试点手册](docs/login-pilot.md) |
| 对照人工结论，计算误报、漏判和净节省工时 | [试点评估表（Excel）](templates/qa-pilot.xlsx) |

## 视觉智能体怎样分开记录执行与判定

```mermaid
flowchart LR
    T[测试目标] --> O[任务编排]
    O --> V[画面理解与动作选择]
    V --> A[受限操作执行器]
    A --> G[测试客户端]
    G -->|新画面| V
    A -->|操作回执| Q[独立业务断言]
    G -->|前后画面| Q
    E[只读业务流水] --> Q
    Q --> R[结论与证据]
```

以一次领取 100 个道具为例。即使智能体已经抵达结果页，若同一领取资格对应了两笔有效发奖，仍应记录 `execution=REACHED` 和 `verdict=FAIL`。若流水暂时无法查询，记录 `INCONCLUSIVE` 并转人工复核，避免重复点击领取。

## 视觉执行试点怎么做

1. **建立对照。** 在测试服准备可复位账号，选两种分辨率。冻结活动规则、原脚本和一组未参与调试的测试样本。
2. **测量增益。** 分别在原界面、入口换位、公告弹窗和文案变化下运行原脚本与视觉辅助方案。每个组合重复 5 次，合计每组 40 次。另用已知故障验证漏发、重复发放和状态不同步。
3. **复核结果。** 每个版本、每个方案各复制一份评估表，先录入人工结论，再与工具对照。记录首次到达率、人工接管和维护成本。证据不足的任务也要计入。
4. **决定是否扩展。** 观察两个真实版本，检查严重问题漏判和扣除维护后的节省工时，再让第二个项目独立接入。试点期间保留人工放行。

使用受控设备和测试账号。请将填写后的评估表、原始截图、业务流水与访问凭据保存在团队授权的环境中，仓库仅收录空白模板和模拟示例。

## 视觉智能体研究依据

- [腾讯 WeTest 技术分享](https://www.wetest.net/blog/tencent-wetest-ai-agents-automated-testing-qa-1263.html)介绍视觉执行、专用智能体分工及基于运行时证据的 QA 验证。
- [AnchorNav 项目](https://tencent.github.io/AnchorNavPage/)与[论文](https://arxiv.org/abs/2612.27251)说明如何用地点记忆和局部路径点支持长距离导航。
- [FIRE 项目](https://tencent.github.io/Failure-Informed-Recovery-Post-Training/)与[论文](https://arxiv.org/abs/2612.29995)说明如何从战斗失败中选择需要补录的恢复示范。
- 可参考的开源项目包括 [GameAISDK](https://github.com/Tencent/GameAISDK)、[GAutomator](https://github.com/Tencent/GAutomator)、[Airtest](https://github.com/AirtestProject/Airtest) 和 [MaaFramework](https://github.com/MaaXYZ/MaaFramework)。

[微信文章](https://mp.weixin.qq.com/s/kEYsRW6jWnonS95tvu6qvg)提供了研究线索，仅核对到标题。文中的技术分析依据上述公开资料，试点选型、人力和验收阈值是供项目验证的建议。
