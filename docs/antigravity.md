[中文首页](../README.zh-CN.md) · [English overview](../README.md) · [Google Antigravity ↗](https://antigravity.google/docs/skills)

# Google Antigravity · QA Acceptance Gate

## 01　安装 / Install

在**待验收项目根目录**运行。第一行只需执行一次。已下载仓库时，把第二行的脚本路径换成下载位置。需要 Git 和 Python 3.9+，也可以手动复制下方目录。

Start in the project you want to review. Clone once. Use an existing checkout instead if you have one. The installer requires Python 3.9+ and has no package dependencies.

```sh
git clone https://github.com/wt520it/qa-acceptance-gate.git ../qa-acceptance-gate
python ../qa-acceptance-gate/install.py antigravity .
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

用 Antigravity App 打开目标工作区，在输入框键入 `/` 并选择 `qa-acceptance-gate`。确认对话里出现技能标签，点击可查看指令。使用 Antigravity CLI 时，运行 `/skills reload` 或开启新对话，再输入 `/qa-acceptance-gate`。

Open your workspace in the Antigravity App. Type `/`, select `qa-acceptance-gate` and inspect the skill chip in the conversation. In Antigravity CLI, run `/skills reload` or start a new conversation, then type `/qa-acceptance-gate`.

```text
请用 qa-acceptance-gate 只设计界面验收地图。对照已批准设计和当前页面入口，覆盖小屏、键盘弹起、超时、重试和返回。列出需要的截图与录屏，不启动浏览器或修改项目。
```

```text
Use qa-acceptance-gate to plan a UI review against the approved design. Cover small screens, the keyboard, timeout, retry and back navigation. List capture points. Do not open a browser or modify files.
```

## 03　核验 / Verify

检查技能来源和输出。此提示只应给出计划、证据需求和待确认事项。若出现通过结论、执行记录或外部写入，先停止并核对选中的技能。

Verify the skill path and check that the response contains a plan and evidence gaps. The prompt requests no execution, external writes or release verdict.

当前推荐 `.agents/skills`，与 Codex 共用。旧版单数 `.agent/skills` 仍有兼容支持。远端会话无法读取只存在于本机的目录，请核对远端所附仓库中是否已包含技能。

The current workspace default is `.agents/skills`, shared with Codex. The legacy `.agent/skills` path remains supported. Remote sessions need the skill in the attached repository or a supported remote customization.

[官方技能文档 / Official reference](https://antigravity.google/docs/skills) · 2026-12-17
