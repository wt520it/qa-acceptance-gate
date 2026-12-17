# Services, state and money

## Follow the operation across boundaries

Trace the user action to each real request, response, queued job, attempt, durable state and final read. Keep identifiers pseudonymous and consistent. For each hop compare required, conditional, omitted, null and defaulted fields to the contract. Verify the transformation from an upstream result into the next input. Record actual response semantics and the user's final state.

Check negative permissions, validation and retry behavior only within authorized test boundaries. Where applicable, review older clients, existing data, partial success, out-of-order completion, duplicate delivery, concurrent changes, cancellation and compensation. Confirm whether rollback is supported before considering an authorized rehearsal. Preserve the state before recovery and after reconciliation.

## Reconcile charges in both directions

Before execution, flag any paid dependency, internal cost or user debit. Include background work, free user features, cached responses and retries. Establish permission and a cost limit before triggering chargeable work. When only read access is authorized, inspect existing records and label their age and coverage.

| Layer | Match on | Verify |
| --- | --- | --- |
| User action | Operation, actor alias, environment and time | Intended outcome and retry policy |
| Provider | Request, attempt, service tier and usage unit | Measured quantity, rate version, currency, billable stage |
| Internal cost | Source event, job, tenant, business owner | Completeness, attribution, duplicates and adjustments |
| User ledger | Entitlement, debit, credit and reversal | Policy, net charge and balance change |

1. Align window, time zone, settlement delay, precision, taxes, discounts and currency. Compare amounts in minor units or decimal arithmetic. Keep currencies and incompatible units separate.
2. Trace operations forward to records. Scan the authorized ledger window backwards for orphan entries, including those without an owner. Deduplicate joins by stable keys before summing. Show expected, matched, missing, extra and unattributed counts.
3. Distinguish rejection before dispatch, upstream failure, timeout after execution, replay and compensation. A second provider attempt may incur cost while the user owes only one debit. Equal amounts alone prove neither duplication nor correctness.
4. Report provider cost, internal attribution and user charge independently. Unavailable invoices remain UNKNOWN until settlement can be checked. Missing required usage, unexplained variance or unknown ownership blocks success. If costs cannot arise, record the basis for non-applicability.
