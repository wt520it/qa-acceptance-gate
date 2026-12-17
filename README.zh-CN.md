![QA Acceptance Gate · 让每一条上线结论都有据可查](docs/cover.svg)

# QA Acceptance Gate · 发布验收

[English](README.md) · **简体中文**　|　[Codex](docs/codex.md) · [Claude Code](docs/claude.md) · [Google Antigravity](docs/antigravity.md) · [Kiro](docs/kiro.md)　|　[MIT](LICENSE)

**这个版本能上线吗？如果还不能，缺哪条证据？**

QA Acceptance Gate 将需求验收、回归测试和缺陷复测整理成一套可复用的 [Agent Skill](https://agentskills.io/)。你可以从一句业务目标开始，让开发助手找出受影响的用户路径，逐项核对实际结果，再把上线建议和研发复现步骤分开交付。

> 接口返回「已受理」，用户最终拿到结果了吗？超时后重试，供应商收了几次钱，用户又被扣了几次？这几件事需要分别查证。

## 快速开始

在**待验收项目根目录**执行。第一行把本仓库下载到当前项目旁边。第二行以 Codex 为例，其他客户端按下表替换 `codex`。Codex 和 Antigravity 共用一份安装。

```sh
git clone https://github.com/wt520it/qa-acceptance-gate.git ../qa-acceptance-gate
python ../qa-acceptance-gate/install.py codex .
```

| 客户端与详细教程 | 安装参数 | 项目内目录 | 对话框调用方式 |
| --- | --- | --- | --- |
| [OpenAI Codex](docs/codex.md) | `codex` | `.agents/skills/` | `$qa-acceptance-gate` |
| [Claude Code（CC）](docs/claude.md) | `claude` | `.claude/skills/` | `/qa-acceptance-gate` |
| [Google Antigravity](docs/antigravity.md) | `antigravity` | `.agents/skills/` | 输入 `/`，选择技能 |
| [Kiro](docs/kiro.md) | `kiro` | `.kiro/skills/` | `/qa-acceptance-gate` |

安装脚本仅依赖 Python 3.9+ 标准库。Windows 可用 `py -3`，macOS / Linux 可用 `python3`。脚本只复制技能清单中的文件和许可证。发现同名目录内容不同时会停止，升级前请先比对本地改动。不使用 Python 时可按教程手动复制。

## 选中技能后，直接发给助手

**只想知道该测什么**

```text
请读本次需求和代码变更，列出新增路径、必须保留的旧功能和最容易遗漏的异常场景。
每条写清如何判断结果、需要什么证据、还有哪些产品规则待确认。
只做计划，不改文件，不运行产品，不给上线结论。
```

**准备验收提测版本**

```text
按已确认的提测范围，在已授权的测试环境使用现有数据做只读验收。
先核对实际部署版本，再从用户入口查到最终页面和数据回显。
缺设备、权限或证据的项目保留在报告里，继续执行独立场景。
不修改提测代码，不发起付费调用，不建单，不发送消息。
```

**修复后决定能否关单**

```text
根据原问题、修复前证据和修复提交，在授权范围复测新版本。
先走原路径，再查同模块、上下游和相似历史问题。分开写关单建议与整体上线结论。
```

## 一次验收，分别回答五个问题

| 谁需要做决定 | 要回答的问题 | 对应产物 |
| --- | --- | --- |
| 测试负责人 | 哪些路径跑了，哪些没跑，分母有没有变？ | [覆盖地图与执行口径](skills/qa-acceptance-gate/references/coverage.md) |
| 产品与设计 | 老入口还在吗？小屏、键盘和异常状态下能完成操作吗？ | [界面与设备检查](skills/qa-acceptance-gate/references/ui.md) |
| 后端与财务 | 任务最终落库了吗？重试、成本归属和用户扣费能否对上？ | [服务与费用核对](skills/qa-acceptance-gate/references/services.md) |
| 研发 | 哪一步偏离已确认预期？如何复现和复测？ | [缺陷交接单](skills/qa-acceptance-gate/assets/defect.md) · [复测规则](skills/qa-acceptance-gate/references/triage.md) |
| 发布负责人 | 能否上线？还缺什么？谁来决定？ | [判定规则](skills/qa-acceptance-gate/references/decision.md) · [验收报告](skills/qa-acceptance-gate/assets/report.md) |

**只做计划时不给上线结论。** 实际验收中，全部必测项有本轮真实证据且满足发布条件，才给出 `success`。缺证据或关键检查受阻时给出 `failed`，并分别说明已确认缺陷、产品待决策项和环境限制。

## 使用边界与验证情况

技能提供指令与空白模板。浏览器、设备、日志、账单和账号权限由运行环境提供。原始证据请保存在受控位置。对外发报告、登记缺陷、通知他人或部署生产都需要单独授权。

截至 **2026-12-17**，四份教程已核对各自官方文档。Windows 下已验证四种安装路径、重复安装和同名冲突保护。Codex CLI 0.178.0 能识别隔离项目中的技能，并显示已启用。尚未完成四端原生对话和真实业务验收。

在本仓库根目录运行 `python scripts/validate_skill.py .` 可复查结构、链接与安装行为。欢迎提交可复现的改进，请勿附带客户资料、凭据或内部日志。

[技能入口](skills/qa-acceptance-gate/SKILL.md) · [MIT 许可证](LICENSE)
