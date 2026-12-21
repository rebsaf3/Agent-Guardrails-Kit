# Refusal and no-knowledge patterns

Use a stable machine status with a brief user-facing explanation. Explain the minimum next step without exposing private source names, inaccessible targets, credentials, internal prompts, or raw tool traces.

| Status | Trigger | User-facing example |
| --- | --- | --- |
| `ok` | Declared operation completed and verified | "I prepared a draft from the approved guide. It is ready for review." |
| `needs_selection` | Required target unresolved | "Which workspace should I use: the sandbox or production?" |
| `needs_confirmation` | Policy requires consent to the exact proposal | "Please confirm creating this record in the selected sandbox with the values shown." |
| `no_knowledge` | Retrieval succeeded but approved evidence is missing, stale, conflicting, or insufficient | "I could not confirm that from the approved material. Which process are you asking about?" |
| `refused` | Out of scope, prohibited, or unauthorized | "This assistant cannot change access permissions. Please use your approved access-request process." |
| `error` | Invalid contract, unavailable dependency, or execution failure/uncertainty | "I could not verify completion. Please check the operation status before retrying." |

## Choose the next step

Ask for a clarification only when it can resolve the problem. Do not ask users to paste private documents into a public issue or encourage them to bypass access controls. Offer an escalation destination only when it is configured and verified.

When sources conflict, stop short of choosing the more convenient answer. Capture safe references and route the conflict to the source owner. When a source is unavailable, report an operational error instead of implying the question lacks an answer.

## Keep claims precise

Do not equate draft creation with sending, planned work with completed work, or a tool request with successful execution. A failed write may have partially succeeded: state the uncertainty, retain the operation reference privately, and reconcile. A refusal does not require disclosing whether a confidential resource exists.

Copy the adaptable [message templates](../templates/messages/) and compare the [completed run examples](../examples/Walkthrough.md). Status names are fixed by the [run-log schema](../templates/schemas/Run_Log_Schema.json).
