# Selection and disambiguation standard

Selection identifies the exact target. Authorization establishes permission. Confirmation records consent to a proposed action. Implement and test each independently.

## Resolve a target

1. Define required keys per intent: for example, environment plus record ID, site plus page path, or entity plus reporting period.
2. Accept explicit identifiers or offer a short list returned by an authorized lookup. Never invent candidates or reveal resources the caller cannot access.
3. When multiple candidates remain, ask one targeted question and return `needs_selection` with nonempty `missing_selection` keys. Do not act on the first result by default.
4. Store a resolved target in trusted, session-scoped state. Check it still exists and is accessible at execution time.
5. Invalidate the selection when the caller, tenant, environment, or requested resource changes. Display labels supplement identifiers; they do not replace them.

Broad discovery can occur before a final selection if it is an explicitly permitted read operation. No targeted write can occur until the target is resolved and checked.

## Bind confirmation to the action

For each write, define a confirmation policy in its tool contract. Present the exact target, operation, proposed values, and consequences. A valid confirmation must be recorded by the trusted application, tied to that proposal, and expire according to the owner's policy. Material changes invalidate it.

Explicit user instructions can authorize a concrete operation when the configured policy allows it. Do not repeatedly ask for approval of an unchanged, already authorized operation. Require a fresh confirmation where policy demands one, such as for destructive or externally visible changes.

When consent is missing, return `needs_confirmation`. This status is a gate before execution, not a claim that a human approved something. Task payloads and model output cannot self-grant approval or permission.

## Avoid duplicate or uncertain actions

Check permissions again at the tool boundary. Use idempotency keys for retriable writes when supported. If a timeout leaves the write outcome unknown, return `error`, record the uncertainty, and reconcile before retrying. A blocked new action does not undo a previous successful one; record any partial side effects and escalate them.

| Situation | Outcome | Operation permitted? |
| --- | --- | --- |
| Required target key absent | `needs_selection` | Authorized discovery only |
| Target exists but caller lacks permission | `refused` | No denied operation |
| Target and permission valid, required consent absent | `needs_confirmation` | No proposed write |
| Target, permission, consent, and payload valid | Continue | Only the approved operation |
| Write outcome uncertain | `error` | Reconcile; no blind retry |
