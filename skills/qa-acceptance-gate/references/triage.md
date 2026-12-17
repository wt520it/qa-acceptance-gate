# Triage and retest

Use this guide when an observation is surprising, the requirement is unclear or a fix needs verification.

## Classify before filing

| Finding | Minimum basis | Next action |
| --- | --- | --- |
| Implementation defect | Agreed expectation, matching candidate, real deviation and attributable evidence | Prepare a private engineering handoff |
| Product question | Omitted, contradictory or untestable expectation | Record competing interpretations, impact and owner decision needed |
| Environment or tooling failure | A named prerequisite or observer failed | Preserve diagnostics and rerun after recovery |
| Static risk | Code or historical clue only | Design a focused runtime check |
| Evidence gap | Required observation unavailable | State exactly what remains unknown |

Cross-check the applicable build, source, logs, service records and billing when relevant. Keep the observable failure separate from inferred root cause. State which sources were inaccessible. A timeout in the test harness alone does not establish a user-facing timeout.

For intermittent issues, report failures over actual attempts and conditions. Preserve the first occurrence. Never rerun until green and discard earlier attempts.

## Bug-only contract

When there is no specification, identify the original report, affected version and roles, pre-fix observations, expected correction, repair diff and actual replacement build. If critical facts are missing, leave the retest inconclusive and the release gate failed. Do not manufacture a requirement from the patch.

1. Repeat the original path on the fixed build with equivalent preconditions.
2. Check neighboring states and the inverse case in the same module.
3. Exercise affected upstream and downstream paths and shared clients.
4. Revisit relevant historical failures and run core smoke checks.
5. Compare before and after evidence. Record the closure recommendation per original issue ID, independent of the overall verdict.

Keep the original tracker IDs or supplied row numbers. External writes require explicit permission for that destination and action. If permitted, deduplicate, check the target again, write only verified findings and read back the saved record. Permission to create an issue does not imply permission to notify people or change status.
