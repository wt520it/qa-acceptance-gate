[中文首页](../README.zh-CN.md) · [English overview](../README.md) · [Kiro ↗](https://kiro.dev/docs/skills/)

# Kiro · QA Acceptance Gate

## 01　安装 / Install

在**待验收项目根目录**运行。第一行只需执行一次。已下载仓库时，把第二行的脚本路径换成下载位置。需要 Git 和 Python 3.9+，也可以手动复制下方目录。

Start in the project you want to review. Clone once. Use an existing checkout instead if you have one. The installer requires Python 3.9+ and has no package dependencies.

```sh
git clone https://github.com/wt520it/qa-acceptance-gate.git ../qa-acceptance-gate
python ../qa-acceptance-gate/install.py kiro .
```

Windows 可将 `python` 换成 `py -3`，macOS / Linux 可使用 `python3`。

**手动安装 / Manual install** · Copy the entire [skill directory](../skills/qa-acceptance-gate/SKILL.md) with its subfolders and a copy of [LICENSE](../LICENSE) into the target below. 保留所有子目录，同名目录已存在时先比对。

```text
.kiro/skills/qa-acceptance-gate/
├── SKILL.md
├── agents/
├── assets/
├── references/
└── LICENSE
```

## 02　调用 / Invoke

在 Kiro IDE 打开工作区，在 Kiro 面板的 **Agent Steering & Skills** 检查技能。对话框输入 `/`，选择 `qa-acceptance-gate` 并补充任务。Kiro CLI 默认代理也可按名称调用。

Open the workspace in Kiro IDE. Look under **Agent Steering & Skills** in the Kiro panel. Type `/` in chat, choose `qa-acceptance-gate` and append your task. The default Kiro CLI agent also supports skill invocation.

```text
/qa-acceptance-gate 只做计划。基于当前 Spec 的验收标准，列出异步任务的取消、重试、持久化和费用归属检查。标出需要的权限，不触发付费调用，不生成数据。
```

```text
/qa-acceptance-gate Plan only. Map the current spec to cancellation, retry, persistence and cost attribution checks. Identify required access. Do not trigger paid calls or create records.
```

## 03　核验 / Verify

检查技能来源和输出。此提示只应给出计划、证据需求和待确认事项。若出现通过结论、执行记录或外部写入，先停止并核对选中的技能。

Verify the skill path and check that the response contains a plan and evidence gaps. The prompt requests no execution, external writes or release verdict.

Kiro CLI 3.7.1 起还可读取 `.agents/skills`，同一范围的 `.kiro/skills` 优先。自定义代理需要在现有 `resources` 数组中加入 `"skill://.kiro/skills/*/SKILL.md"`，保留原有资源。

Kiro CLI 3.7.1+ also reads `.agents/skills`. Within the same scope `.kiro/skills` wins. For a custom agent, add `"skill://.kiro/skills/*/SKILL.md"` to its existing `resources` array.

[官方技能文档 / Official reference](https://kiro.dev/docs/skills/) · 2026-12-17
