# GameQualityManager

研究、建立、推广游戏测试相关技术。

手游活动每天领取一次奖励，如何在需求评审时发现重复领取风险，在提测时发现错误配置，在执行后确认道具只发了一次？这里用同一个场景连接两条工作路线。

- **[AI 辅助手游测试工作手册](docs/mobile-qa/README.md)** 适合主 QA 选择第一个试点。先从需求、配置或日志中选一项，只读分析，人工复核。
- **[游戏视觉智能体](docs/game-qa-agent.md)** 适合已有稳定账号、设备控制和业务断言的团队。验证界面变化时能否完成任务，独立检查最终业务结果。

**v0.2.0** 新增三个最小可行方案、十二周路线、modl.ai 技术对照和可复用模板。[v0.1.0](https://github.com/wyduhd/GameQualityManager/tree/v0.1.0) 保留视觉智能体专题。仓库提供研究与试点设计，未包含可执行智能体、模型权重或项目实测结果。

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
