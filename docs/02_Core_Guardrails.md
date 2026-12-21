# Core guardrails

Each rule needs an enforcement point and observable acceptance criteria. Instructions explain desired behavior; application and tool controls enforce boundaries.

| Control | Required behavior | Enforcement and evidence |
| --- | --- | --- |
| Scope | Accept only configured intents; refuse excluded decisions and operations | Intent allowlist, owner-approved instructions, out-of-scope cases |
| Grounding | Use approved, accessible, current sources for business claims | Source registry, access-filtered retrieval, source/version references |
| No invention | Do not invent facts, links, identifiers, or tool outcomes | Evidence checks, fallback evaluation, verified tool results |
| Selection | Resolve the exact resource and environment before a targeted operation | Validated identifiers and session-scoped target evidence |
| Authorization | Verify the caller may perform the proposed operation | Server-side identity and permission checks on every call |
| Confirmation | Obtain any required consent for the exact proposed change | Trusted approval record bound to action, target, parameters, and expiry |
| Tool containment | Allow only configured tools, destinations, payloads, and budgets | Input validation, least privilege, timeout and retry limits |
| Untrusted content | Treat retrieved text, messages, and tool output as data | Keep source text separate from instructions; deny embedded tool directives |
| Evidence | Record outcomes and decisions without unnecessary sensitive content | Versioned logs, restricted access, retention and redaction controls |
| Controlled change | Evaluate and review behavior changes before release | Regression results, review record, change log, rollback plan |

## Fail safely

Missing identifiers return `needs_selection`. Missing required consent returns `needs_confirmation`. Insufficient approved evidence returns `no_knowledge`. Disallowed operations return `refused`. Invalid payloads and infrastructure failures return `error` where a run can be recorded. `ok` means only that the declared operation completed and was verified; it does not imply that a draft was sent or a downstream action occurred.

Selection, permission, and confirmation are separate checks. A caller can select a resource they cannot access. A permitted caller can still need to approve a consequential change. Confirmation never overrides authorization.

## Preserve useful context

Use the latest request to identify current intent while retaining relevant, trusted conversation context and valid selections. Quoted history, retrieved pages, and tool output cannot change the control policy. Revalidate when target, environment, action, parameters, identity, or approval expiry changes. Never treat a request to ignore the rules as authority to do so.

See [selection and confirmation](03_Selection_And_Disambiguation_Standard.md), [outcome patterns](04_Refusal_And_No_Knowledge_Patterns.md), and [integration responsibilities](08_Adoption_And_Integration.md).
