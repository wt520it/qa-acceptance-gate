[中文首页](../README.zh-CN.md) · [English overview](../README.md) · [Claude Code (CC) ↗](https://code.claude.com/docs/en/skills)

# Claude Code (CC) · QA Acceptance Gate

## 01　安装 / Install

在**待验收项目根目录**运行。第一行只需执行一次。已下载仓库时，把第二行的脚本路径换成下载位置。需要 Git 和 Python 3.9+，也可以手动复制下方目录。

Start in the project you want to review. Clone once. Use an existing checkout instead if you have one. The installer requires Python 3.9+ and has no package dependencies.

```sh
git clone https://github.com/wt520it/qa-acceptance-gate.git ../qa-acceptance-gate
python ../qa-acceptance-gate/install.py claude .
```

Windows 可将 `python` 换成 `py -3`，macOS / Linux 可使用 `python3`。

**手动安装 / Manual install** · Copy the entire [skill directory](../skills/qa-acceptance-gate/SKILL.md) with its subfolders and a copy of [LICENSE](../LICENSE) into the target below. 保留所有子目录，同名目录已存在时先比对。

```text
.claude/skills/qa-acceptance-gate/
├── SKILL.md
├── agents/
├── assets/
├── references/
└── LICENSE
```

## 02　调用 / Invoke

在目标仓库根目录启动 Claude Code，审阅项目内容后按团队规则处理工作区信任提示。在对话框里输入 `/qa-acceptance-gate`。命令名来自技能所在的文件夹。

Start Claude Code at the project root. Review the workspace before trusting it. Type `/qa-acceptance-gate` in chat. The directory name supplies the slash command.

```text
/qa-acceptance-gate 只做复测计划。基于我提供的缺陷描述和修复 diff，逐项列出原路径、同模块、上下游和相似缺陷回归。缺少修复前证据时单列，不执行、不改代码。
```

```text
/qa-acceptance-gate Plan a retest from the supplied bug and repair diff. Cover the original path, neighboring states and downstream regressions. List missing pre-fix evidence. Do not run tests or edit code.
```

## 03　核验 / Verify

检查技能来源和输出。此提示只应给出计划、证据需求和待确认事项。若出现通过结论、执行记录或外部写入，先停止并核对选中的技能。

Verify the skill path and check that the response contains a plan and evidence gaps. The prompt requests no execution, external writes or release verdict.

请检查 `.claude/skills/qa-acceptance-gate/SKILL.md` 的层级。仅安装到 `.agents/skills` 不会创建这里的项目命令。若团队限制了技能加载，请遵循管理员设置。

Check the project path under `.claude/skills` and your administrator’s skill policy. The shared `.agents` install does not populate this path.

[官方技能文档 / Official reference](https://code.claude.com/docs/en/skills) · 2026-12-17
