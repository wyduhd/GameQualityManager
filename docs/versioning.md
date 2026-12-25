# README 版本规则

[返回版本记录](../README.md#版本记录) · [查看更新任务](https://github.com/wyduhd/GameQualityManager/actions/workflows/version-history.yml)

每个进入 `main` 历史的项目提交分配一个 `v主版本.次版本.修订号`。时间取 Git 提交者时间，统一换算为北京时间（UTC+8），精确到秒。表格按版本倒序显示，最新清单默认展开。

## 如何递增

从上到下匹配第一条适用规则。无需手动修改 README 中的版本号。

| 变更 | 识别条件 | 从 v0.3.0 递增的示例 |
| --- | --- | --- |
| 不兼容变更 | 标题使用 `feat!:`、`refactor(api)!:` 等标记，或在正文写一行 `BREAKING CHANGE:` | v1.0.0 |
| 新功能或新专题 | 标题以 `feat:` 或 `feat(范围):` 开头，或在 `docs/`、`templates/` 下新增文件 | v0.4.0 |
| 修订 | 修复、补充现有文档、例行维护和其余提交 | v0.3.1 |

按实际文件路径判断新增，改名按删除旧路径和新增新路径登记。保留历史标签 v0.1.0、v0.2.0，仓库初始化补记为 v0.0.1。已发出的版本号不复用，遇到标签冲突会停止并报告。

## 如何写出清楚的变更清单

一般只需写清提交标题。脚本根据 Git 差异列出每个文件的新增、更新或删除状态、行数，以及 Markdown 改动所在的章节。二进制文件提供版本快照。删除的文件链接到删除前的快照。

想精确描述某一文件的用途时，可以在提交正文中按下面格式写一行或多行。路径相对仓库根目录，必须与本次改动匹配。

```text
feat: 增加弱网重连检查

Change: docs/reconnect.md | 断线重连测试 | 覆盖提交前、回执丢失后和重登三种断线位置。
Change: templates/network.md | 弱网记录模板 | 增加网络类型、恢复耗时和重复请求计数。
```

历史提交的标题和逐项解读保存在 [version_notes.json](../scripts/version_notes.json)。要订正旧版说明，以完整提交 SHA 为键修改此文件，保留原标签。自动更新使用仓库内规则，无需外部模型或额外密钥。

## 自动更新的范围

- [GitHub Actions](../.github/workflows/version-history.yml) 在推送到 `main` 后读取完整历史，一次推送多个提交也会分别登记。普通合并按首次并入的顺序记录分支提交和合并提交。压缩合并只记录保留在 `main` 上的提交。
- 每个版本标签和提交链接都指向实际项目变更。机器人另做一次仅更新 README 的提交，以便写入已经确定的提交 SHA。只有符合机器人身份、固定标题、仅修改 README 这三项条件的同步提交会被忽略。人工修改 README 仍会递增版本。
- 只重建 `<!-- versions:start -->` 和 `<!-- versions:end -->` 之间的内容。不要删除这两个标记。历史快照中的版本表可能落后于该快照的提交，完整索引以 [main 首页](https://github.com/wyduhd/GameQualityManager#版本记录) 为准。
- 工作流原子推送 README 和缺失的标签，不强推。机器人更新后，本地无未提交修改时可以用 `git pull --ff-only` 同步。若工作流被跳过或写入受限，恢复后在 Actions 中对 main 手动重跑，或等待下一次正常推送补登。

## 本地验证

在完整克隆的仓库根目录运行下面的命令。测试使用临时 Git 仓库。第二条命令只在本地按已提交的历史重建 README 版本区并打印待创建的标签。

```sh
python3 -m unittest discover -s tests -p 'test_version_history.py'
python3 scripts/version_history.py
git diff -- README.md
```
