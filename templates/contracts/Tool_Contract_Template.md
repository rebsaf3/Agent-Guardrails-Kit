# Tool contract template

Complete one contract per callable tool. Use `not applicable` with a reason for capabilities that are intentionally absent.

## Ownership and capability

| Field | Required value |
| --- | --- |
| Tool/version | {{stable_tool_name_and_contract_version}} |
| Owner | {{accountable_role}} |
| Purpose | {{single_responsibility}} |
| Operation | {{read_or_write}} |
| Allowed callers | {{authenticated_principals_or_worker_roles}} |
| Allowed resources/environments | {{destination_and_resource_allowlist}} |
| Prohibited operations | {{explicit_denials}} |

## Input contract

- Required fields, types, and limits: {{field_table_or_schema_link}}
- Optional fields and defaults: {{explicit_defaults}}
- Target identifiers: {{exact_keys_and_resolution_rules}}
- Domain validation: {{business_constraints}}
- Rejected fields/payloads: {{rejection_rules}}

Validate at the tool boundary, independently of model instructions. The generic [task envelope](../schemas/Task_Envelope_Schema.json) does not replace domain validation.

## Permission and consent

- Trusted identity source: {{application_identity_context}}
- Per-call permission check: {{authorization_policy}}
- Required confirmation: {{proposal_fields_consent_evidence_and_expiry}}
- Changed-target handling: {{invalidation_and_recheck}}

Selection is not permission. User/model payloads cannot grant either permission or consent.

## Output contract

- Verified success: {{success_shape_and_verification}}
- Denial/gate: {{status_and_safe_next_step}}
- Failure/uncertainty: {{error_shape_partial_effects_and_operation_reference}}

Map outcomes to the [run-log statuses](../../docs/09_Schema_Reference.md). An accepted request is not proof of completion.

## Operational limits

| Limit | Configuration |
| --- | --- |
| Timeout | {{duration}} |
| Maximum calls/run and payload size | {{budgets}} |
| Retry/backoff | {{maximum_attempts_and_retriable_conditions}} |
| Write idempotency/reconciliation | {{key_scope_and_unknown_outcome_path}} |
| Audit persistence failure | {{fail_closed_or_owner_approved_read_policy}} |

## Evidence and acceptance

Log tool name, operation, observed outcome, safe source/operation references, and decision codes. Define access and retention: {{evidence_policy}}.

Required cases: valid call, invalid payload, missing target, denied caller, missing/expired consent where applicable, dependency failure, and duplicate/unknown write outcome where applicable. Evaluation evidence: {{test_pack_link}}.
