# UI and devices

Inventory the old and proposed experience before testing. Include navigation, secondary actions, menus, dialogs, shortcuts, deep links, back behavior and shared components. Record each retained, intentionally changed or missing behavior against a stable build or approved design. For a new product, explain which comparisons have no prior baseline.

## Review each required journey

| Moment | Inspect | Capture |
| --- | --- | --- |
| Arrival | Correct identity, tenant, selected object, title, focus order, reading order | Entry, role and actual destination |
| Input | Label, placeholder, default, limits, validation, paste, keyboard, assistive label, submit control | Focused field and action state |
| Waiting | Progress, timeout, cancellation, interruption, double activation | Timed sequence and attempted recovery |
| Result | Text hierarchy, truncation, contrast, scrolling to the end, target identity and persisted value | Before and after plus a fresh read |
| Recovery | Empty, offline, denied, error, retry, re-entry, background and resume | Initial failure and final state |

Exercise required screen sizes, text scaling, themes, keyboard navigation and network conditions. Use actual target devices for device-specific claims. Record OS, app/browser build, viewport, zoom or font scale and permissions. An emulator can add diagnostic context. Do not infer real hardware behavior from it.

For conversations, compare header, speaker, message body, timestamps, actions and composer. Check long responses, streamed updates, the last line above the keyboard and the actual recipient after switching contexts.

Tie findings to a task, observed impact and reference. Mark subjective design preferences separately. For an invisible backend scope, explain why this review does not apply. A missing device for a required UI flow is a blocker.
