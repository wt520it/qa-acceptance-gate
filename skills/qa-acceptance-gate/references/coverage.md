# Coverage and execution

## Start with a testable promise

Capture the business outcome in the user's vocabulary. Prefer signed requirements, acceptance criteria, approved designs, interface contracts and confirmed issue reports. Use implementation and history to locate risks. If sources disagree, name both, the affected users and the decision needed. A feature observed in code alone cannot establish the expected behavior.

Map each requirement to one or more observable paths.

```text
requirement or issue → entry + role → precondition → action → wait condition
                     → assertion → evidence → finding or decision
```

Keep source IDs. Assign stable local IDs for missing structure and mark inferred nodes. Split entry points when identity, tenant, permissions, link parameters, cache or return navigation differ. Include cross-module completion. Record exclusions and their authority before execution.

| Planning question | Required detail |
| --- | --- |
| What changed? | Prior behavior, new promise, diff impact, shared consumers, baseline evidence |
| Who can be affected? | Role, tenant, client, version, locale, accessibility needs |
| What must be observable? | Expected state and forbidden side effects at each step |
| What could interrupt it? | Boundary, invalid input, denial, timeout, duplicate, cancellation, recovery |
| How will we know? | Artifact type, source, approved threshold, responsible reviewer |

## Execute without losing failures

- Before each path, capture the starting state and confirm a safe account and allowed data. Do not run seed or demo commands without authorization.
- Use the real entry point. Observe the immediate response and the final business state independently. A rejected operation passes only when the correct denial is visible and no forbidden side effect occurred.
- Wait for an observable condition. Record start, end, network, target state, threshold source, elapsed time with units and retry count. Without an agreed timing budget, report the observation and leave performance compliance unknown. Capture transient states during the action.
- Retain run, scenario, step, version and timestamp on the evidence index. Bind before/after screenshots to the action. Capture video and key frames for intermittent, order-sensitive or severe UI failures. Pair asynchronous results with correlated service records. Verify attachment contents, access restrictions and readability.
- If a retry could repeat a write or charge, first inspect the prior outcome. Stop if uncertain. Preserve all attempts and distinguish first failure from recovery.
- For persistent changes, track owner, run, creation time and cleanup policy. Only clean up explicitly authorized items created by this run. Verify the final state.

## Count outcomes

Use separate rows for each mandatory scenario and its assertions. Assign one status per row.

| Status | Meaning |
| --- | --- |
| PASS | All required observations match, backed by current evidence |
| FAIL | At least one observed result violates a confirmed expectation |
| PARTIAL | Execution started but one or more required observations are missing, with no known violation |
| BLOCKED | A named prerequisite prevents execution |
| NOT_RUN | Execution has not started |

A known failure takes precedence over incomplete observations. Keep the missing checks visible. Record justified non-applicability outside the denominator. Show fully executed scenarios (all required checks observed, including negative results) and passed scenarios separately over the same mandatory total. Track features, entry points and state transitions independently. Never average away a missing platform. A zero denominator is undefined.
