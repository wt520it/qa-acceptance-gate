![QA Acceptance Gate — Trace every release decision back to evidence](docs/cover.svg)

# QA Acceptance Gate

**English** · [简体中文](README.zh-CN.md)　|　[Codex](docs/codex.md) · [Claude Code](docs/claude.md) · [Google Antigravity](docs/antigravity.md) · [Kiro](docs/kiro.md)　|　[MIT](LICENSE)

**Can we ship this build? Which evidence would change that decision?**

QA Acceptance Gate is an [Agent Skill](https://agentskills.io/) for release reviews and bug retests. It guides a coding agent from a requirement to a real user action, the resulting state and a decision a reviewer can audit. It works with the tools and permissions already available in your workspace.

> A request can return `202 Accepted` while the job is still pending. A retry can cost the provider money without charging the user twice. The skill asks the agent to prove each outcome separately.

## Install in a project

From your target project, clone the skill alongside it. Run **one** installer command for your client. Codex and Antigravity share a directory.

```sh
git clone https://github.com/wt520it/qa-acceptance-gate.git ../qa-acceptance-gate
python ../qa-acceptance-gate/install.py codex .
```

| Client and guide | Installer argument | Project directory | Invoke in chat |
| --- | --- | --- | --- |
| [OpenAI Codex](docs/codex.md) | `codex` | `.agents/skills/` | `$qa-acceptance-gate` |
| [Claude Code](docs/claude.md) | `claude` | `.claude/skills/` | `/qa-acceptance-gate` |
| [Google Antigravity](docs/antigravity.md) | `antigravity` | `.agents/skills/` | Type `/` and select the skill |
| [Kiro](docs/kiro.md) | `kiro` | `.kiro/skills/` | `/qa-acceptance-gate` |

The optional installer uses Python 3.9+ with no dependencies. Use `py -3` on Windows or `python3` on macOS/Linux as needed. It copies only the listed skill files and the license. A different existing copy is left untouched. For manual installation or upgrades, follow the client guide and compare local changes before replacing files.

## First review

Select the skill, then paste one of these prompts. The first works without a browser, test account or deployment.

**Build a plan**

```text
Read the approved requirements and current diff. Map each affected journey
to the old behavior, expected outcome, required evidence and open questions.
Plan only. Do not edit files, run the product or give a release verdict.
```

**Review a candidate**

```text
Review the submitted build against the agreed scope in our authorized test
environment. Use existing records and read-only actions. Check the final
user-visible result and persisted state. Keep blocked paths in the report.
Do not change source, spend money, file issues or send messages.
```

**Retest a fix**

```text
Use the original issue and repair diff to retest the fixed build within
the approved test scope. Compare the original path, neighboring states
and downstream effects. Separate issue closure from release readiness.
```

## What the reviewer gets

| Question | Output |
| --- | --- |
| What changed for the user? | [Coverage map](skills/qa-acceptance-gate/references/coverage.md) with retained behavior, negative paths and recovery |
| Can a user complete the task? | [UI review](skills/qa-acceptance-gate/references/ui.md) by entry point, role, state and device |
| What persisted, and who paid? | [Service and cost reconciliation](skills/qa-acceptance-gate/references/services.md) across operations, attempts and ledgers |
| What should engineering reproduce? | [Defect handoff](skills/qa-acceptance-gate/assets/defect.md) with observations separated from hypotheses |
| Is release justified? | [Decision policy](skills/qa-acceptance-gate/references/decision.md) and [release report](skills/qa-acceptance-gate/assets/report.md) |

**Plans have no verdict.** For actual acceptance, `success` requires current evidence for all mandatory checks and all policy conditions. Missing proof yields `failed`. A blocked environment and a confirmed defect require different follow-up.

## Trust and verification

The skill contains instructions and blank templates. It supplies no browser driver, accounts, device access or billing integration. Your agent must already have the required tools. Keep evidence private. Publishing reports, changing production and sending notifications require separate authorization.

Checked on **2026-12-17** against the official documentation linked in each guide. Project installation, repeat installs and conflict protection were exercised on Windows for all four targets. Codex CLI 0.178.0 listed the isolated project copy as enabled. Full client conversations and product acceptance remain unverified.

Run `python scripts/validate_skill.py .` from this repository to check packaging and installer behavior. Contributions should include a reproducible check without customer data, credentials or private logs.

[Skill instructions](skills/qa-acceptance-gate/SKILL.md) · [Triage and retest](skills/qa-acceptance-gate/references/triage.md) · [MIT License](LICENSE)
