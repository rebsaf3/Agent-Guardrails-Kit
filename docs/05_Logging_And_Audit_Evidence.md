# Logging and audit evidence

A run log records observable decisions and outcomes. It should enable review without copying the entire conversation, source documents, secrets, or private reasoning.

## Minimum record

The [run-log schema](../templates/schemas/Run_Log_Schema.json) requires a contract version, run ID, timestamp, agent version, outcome status, safe summary, structured audit record, warnings, and errors. The audit record contains:

- `selection_confirmed`: whether required targets were resolved; this is not authorization or consent.
- `sources_consulted`: safe source/version references, empty if none were consulted.
- `decisions`: concise control outcomes, such as "read access verified".
- `tool_calls`: tool name, read/write operation, and observed outcome for each attempted call.

Use a unique correlation ID for a real run. The examples use fixed synthetic IDs for readability. `timestamp` is an RFC 3339 date-time with a timezone. `agent_version` identifies the instructions/tool configuration used; an adopter should also retain model, source snapshot, policy, and deployment versions in its protected evidence store.

## Privacy and integrity

Store only the minimum needed for review. Prefer approved source references and operation IDs to raw content. Redact secrets and personal data before persistence and before forwarding logs to support. Do not log hidden reasoning, credentials, authorization headers, or sensitive business payloads by default.

Production owners must define who can read logs, retention duration, deletion handling, incident access, and storage integrity. A JSON file is not tamper-evident storage and does not prove a control actually ran. Generate decisions from trusted runtime checks and tool outcomes, rather than asking the model to attest to its own compliance.

## Failure behavior

Record error codes or safe descriptions and whether side effects are known, absent, or uncertain. Never turn an unknown tool result into `ok`. Reconcile retriable writes using the operation ID and idempotency policy. Alert on failed audit persistence; an owner must decide whether the affected operation can proceed without durable evidence. Consequential writes should fail closed when required audit persistence is unavailable.

See the [schema reference](09_Schema_Reference.md) for conditional fields and the [walkthrough](../examples/Walkthrough.md) for the difference between illustrative logs and runtime evidence.
