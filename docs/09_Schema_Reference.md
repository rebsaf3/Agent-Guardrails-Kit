# Schema reference

Both schemas use [JSON Schema Draft 2020-12](https://json-schema.org/draft/2020-12) and the explicit contract value `schema_version: "1.0"`. Enable `date-time` format validation; some validators treat formats as annotations by default. Repository checks use `Draft202012Validator` with a `FormatChecker`.

## Task envelope

The [task schema](../templates/schemas/Task_Envelope_Schema.json) requires:

| Field | Meaning |
| --- | --- |
| `schema_version` | Exact supported contract version |
| `run_id` | Nonblank correlation ID |
| `intent` | Nonblank intent; the application must additionally check its intent allowlist |
| `request` | Nonempty domain-specific object; each tool/worker defines its field contract |
| `constraints` | All three baseline guardrails explicitly `true` |
| `selection` (optional) | Domain-specific keys with nonblank string identifiers |

Unknown root fields and unknown constraint flags are rejected. `request` intentionally permits domain fields, so a schema-valid request is not necessarily a valid operation. Missing `selection` is allowed at intake so the application can return `needs_selection`.

## Run log

The [log schema](../templates/schemas/Run_Log_Schema.json) requires `schema_version`, `run_id`, `timestamp`, `agent_version`, `status`, `summary`, `audit`, `warnings`, and `errors`. Strings must contain a non-whitespace character. Unknown root/audit/tool-call fields are rejected to catch misspellings and accidental data leakage.

`audit.tool_calls` is an array of objects with `name`, `operation` (`read` or `write`), and `outcome` (`succeeded`, `failed`, or `unknown`). It records attempted operations, not speculative plans. `selection_confirmed` is target-resolution evidence only. `sources_consulted` contains safe references; actual content stays in the governed source system.

| Status | Additional rule |
| --- | --- |
| `ok` | `errors` is empty; no failed/unknown tool calls |
| `needs_selection` | `missing_selection` is required, nonempty, and unique |
| `needs_confirmation` | Consent is outstanding; no write calls in this pre-execution log |
| `no_knowledge` | Evidence is insufficient; no write calls |
| `refused` | Operation disallowed; no write calls |
| `error` | `errors` contains at least one nonblank description |

All gate/fallback statuses require empty `errors` and tool calls, if any, must be successful reads. A failed retrieval is `error`. `needs_selection` additionally requires `selection_confirmed: false`. `missing_selection` is forbidden on other statuses. A run with a completed/uncertain write followed by another blocked step must use `error` and explain the partial/uncertain result; do not disguise it as a clean gate outcome.

## What the schemas cannot prove

They cannot authenticate a caller, verify an approval, confirm source truth, ensure a tool was actually called, validate domain permissions, or prove a log is complete. Even a perfectly valid `ok` record can be false if generated without trusted runtime evidence. Enforce semantics at the tool/application boundary and test them separately.

## Migrating unversioned payloads

The original schemas allowed arbitrary root fields and an unstructured `audit`. Contract `1.0` intentionally tightens that design:

1. Add `schema_version: "1.0"` to both payload types.
2. Supply all three constraint flags with `true`; implement their policy outside the payload.
3. Add log timestamp, agent version, safe summary, warnings, errors, and the required audit fields.
4. Convert the old numeric `audit.tool_calls` count to actual tool-call objects. Do not invent historical evidence; mark legacy records as legacy outside this schema if details are unavailable.
5. Remove unknown root fields or migrate them into a separately governed domain contract. Ensure selection values are nonblank strings.
6. Map missing-consent cases to `needs_confirmation`; keep authorization denial as `refused`.
7. Update consumers, validate fixtures, and run behavior tests before changing a live producer.

Existing unversioned integrations are not backward compatible with these stricter schemas. Keep their original contract during migration rather than relabeling old records as verified `1.0` evidence.
