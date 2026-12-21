# Example tool contract

**Tool:** `read_approved_guide`, contract `1.0`. Synthetic design; no connector is implemented.

| Field | Configuration |
| --- | --- |
| Owner | Guide Owner (content); Workflow Maintainer (execution) |
| Purpose | Return the approved sandbox getting-started guide |
| Operation | Read only |
| Caller | Authenticated user with read access to the configured sandbox guide |
| Required input | `workspace_id: "sandbox-guides"`, `page_id: "getting-started"` |
| Validation | Reject missing, unknown, nonstring, blank, or different input values |
| Identity | Trusted application session, never an input field |
| Source | `demo-guide-v1`, exact synthetic content in the walkthrough |
| Success | Source ID, version, and guide body verified against the configured registry |
| Missing target | `needs_selection`, no targeted read |
| Denied permission | `refused`, no source body disclosed |
| Unavailable/invalid response | `error`, no reply claiming guide content |
| Confirmation | Not required for this permitted read; writes are unavailable |
| Execution | One call/run, 5 seconds, maximum 4,000 response characters, no automatic retries |
| Destinations/delegation | No external destinations or delegates |
| Evidence | Tool name, read operation, observed outcome, safe source ID, permission/target decisions |

A protected audit sink is required for a real adoption. If it is unavailable, this example design stops the workflow with an operational error; it does not claim a logged successful run.

The [instruction example](Example_Agent_Instructions.md), [walkthrough](Walkthrough.md), and [test pack](Example_Test_Pack.md) define its expected behavior. They do not demonstrate a running tool.
