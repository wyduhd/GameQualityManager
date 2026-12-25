# GameQualityManager

研究、建立、推广游戏测试相关技术。

首个研究方向是**游戏视觉智能体**。当活动入口换了位置、弹窗挡住按钮时，智能体能否继续完成测试？如果界面提示领取成功，服务端却重复发奖，QA 又该怎样发现问题？

**v0.1.0** 收录架构分析、试点设计和评估模板。当前版本没有可执行的智能体、预训练权重或真实项目测试结果。

## 阅读与使用

| 你要做的事 | 推荐材料 |
| --- | --- |
| 评审投入、技术风险与推广条件 | [七页评审稿（PDF）](docs/game-qa-agent.pdf) |
| 拆解模型、设备控制、任务编排和业务断言 | [技术栈与四周实施方案](docs/game-qa-agent.md) |
| 用登录冒烟检查设备接入和异常归因 | [登录冒烟试点手册](docs/login-pilot.md) |
| 对照人工结论，计算误报、漏判和净节省工时 | [试点评估表（Excel）](templates/qa-pilot.xlsx) |

## 执行与判定分开记录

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

## 怎样启动第一轮试点

1. **建立对照。** 在测试服准备可复位账号，选两种分辨率。冻结活动规则、原脚本和一组未参与调试的测试样本。
2. **测量增益。** 分别在原界面、入口换位、公告弹窗和文案变化下运行原脚本与视觉辅助方案。每个组合重复 5 次，合计每组 40 次。另用已知故障验证漏发、重复发放和状态不同步。
3. **复核结果。** 每个版本、每个方案各复制一份评估表，先录入人工结论，再与工具对照。记录首次到达率、人工接管和维护成本。证据不足的任务也要计入。
4. **决定是否扩展。** 观察两个真实版本，检查严重问题漏判和扣除维护后的节省工时，再让第二个项目独立接入。试点期间保留人工放行。

使用受控设备和测试账号。请将填写后的评估表、原始截图、业务流水与访问凭据保存在团队授权的环境中，仓库仅收录空白模板和模拟示例。

## 研究依据

- [腾讯 WeTest 技术分享](https://www.wetest.net/blog/tencent-wetest-ai-agents-automated-testing-qa-1263.html)介绍视觉执行、专用智能体分工及基于运行时证据的 QA 验证。
- [AnchorNav 项目](https://tencent.github.io/AnchorNavPage/)与[论文](https://arxiv.org/abs/2612.27251)说明如何用地点记忆和局部路径点支持长距离导航。
- [FIRE 项目](https://tencent.github.io/Failure-Informed-Recovery-Post-Training/)与[论文](https://arxiv.org/abs/2612.29995)说明如何从战斗失败中选择需要补录的恢复示范。
- 可参考的开源项目包括 [GameAISDK](https://github.com/Tencent/GameAISDK)、[GAutomator](https://github.com/Tencent/GAutomator)、[Airtest](https://github.com/AirtestProject/Airtest) 和 [MaaFramework](https://github.com/MaaXYZ/MaaFramework)。

[微信文章](https://mp.weixin.qq.com/s/kEYsRW6jWnonS95tvu6qvg)提供了研究线索，仅核对到标题。文中的技术分析依据上述公开资料，试点选型、人力和验收阈值是供项目验证的建议。
