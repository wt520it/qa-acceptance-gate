# Release decision

A plan has no gate. For actual acceptance, evaluate all conditions against the same frozen scope. Give one overall verdict and the evidence cutoff.

## Required for success

- A nonempty, agreed scope with all candidate identities confirmed. Every in-scope feature, mandatory scenario and required assertion has passed in the actual target using current, accessible evidence. Include all required clients, roles and complete business journeys.
- The stable release comparison accounts for affected existing behavior. Record approved changes or a justified absence of a prior surface. No unexplained regression remains.
- Applicable UI, security, data integrity, recovery, cross-system consistency, usage and billing checks pass. No blocker prevents reading, interacting, submitting or understanding the result.
- No open P0 or P1 defect or product question. Resolve P2 defects or obtain a valid waiver. Record a decision, waiver or explicit follow-up release for P2 and P3 product questions.
- All required human and specialist reviews are complete. Cleanup and evidence integrity are verified. No critical unknown remains.

Use `success` only if every condition holds. Otherwise use `failed`, name each blocker and give the next action and evidence needed. Separate confirmed product failures from missing access or proof. Source review, a passing build, generated scripts, simulated inputs and earlier runs can inform the work but cannot satisfy current runtime checks.

## Severity and ownership

Use the project's approved severity scale. Where none exists, propose P0 for catastrophic loss or exposure, P1 for a blocked core journey or material integrity risk, P2 for significant degradation with a workaround and P3 for limited impact. Explain severity using reach, harm and recoverability. Missing impact information must remain visible.

A waiver needs the accountable person's actual decision, affected users and builds, known impact, mitigation, expiry and retest trigger. It cannot waive missing execution, failed mandatory assertions or P0/P1 blockers. Never invent approvers. Record the operating conditions for rollback and long-term compatibility risks where relevant.

## Reopening a decision

New code, builds, deployment configuration, requirements or material environment changes invalidate affected conclusions. Assign a new run identity, retain the earlier report and rerun the affected paths and core regressions. Keep an individual fix recommendation separate from a release decision.
