[中文首页](../README.zh-CN.md) · [English overview](../README.md) · [OpenAI Codex ↗](https://developers.openai.com/codex/skills/)

# OpenAI Codex · QA Acceptance Gate

## 01　安装 / Install

在**待验收项目根目录**运行。第一行只需执行一次。已下载仓库时，把第二行的脚本路径换成下载位置。需要 Git 和 Python 3.9+，也可以手动复制下方目录。

Start in the project you want to review. Clone once. Use an existing checkout instead if you have one. The installer requires Python 3.9+ and has no package dependencies.

```sh
git clone https://github.com/wt520it/qa-acceptance-gate.git ../qa-acceptance-gate
python ../qa-acceptance-gate/install.py codex .
```

Windows 可将 `python` 换成 `py -3`，macOS / Linux 可使用 `python3`。

**手动安装 / Manual install** · Copy the entire [skill directory](../skills/qa-acceptance-gate/SKILL.md) with its subfolders and a copy of [LICENSE](../LICENSE) into the target below. 保留所有子目录，同名目录已存在时先比对。

```text
.agents/skills/qa-acceptance-gate/
├── SKILL.md
├── agents/
├── assets/
├── references/
└── LICENSE
```

## 02　调用 / Invoke

在目标仓库里启动 Codex CLI，或在 IDE 扩展里打开该仓库。输入 `/skills` 查看列表，也可以键入 `$`，选择 `qa-acceptance-gate`。如果刚安装的技能没有出现，重启 Codex。

Start Codex in your repository. In the CLI or IDE extension, type `$` to select the skill or use `/skills` to inspect the list. Restart Codex if the new skill is missing.

```text
$qa-acceptance-gate 只做验收计划。对照当前分支和已确认需求，列出受影响的旧功能、必测路径和每条路径的证据要求。不要改文件，不要运行产品，不给上线结论。
```

```text
$qa-acceptance-gate Plan only. Map this branch to the agreed requirements, retained behavior and evidence needed. Do not edit files, run the product or give a verdict.
```

## 03　核验 / Verify

检查技能来源和输出。此提示只应给出计划、证据需求和待确认事项。若出现通过结论、执行记录或外部写入，先停止并核对选中的技能。

Verify the skill path and check that the response contains a plan and evidence gaps. The prompt requests no execution, external writes or release verdict.

Codex 从当前目录向上查找到仓库根目录。若已安装同名个人技能，核对来源路径，避免混淆私有版和项目版。

Codex scans up to the repository root. If you have another copy under your home directory, verify the selected path.

[官方技能文档 / Official reference](https://developers.openai.com/codex/skills/) · 2026-12-17
