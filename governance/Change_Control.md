# Change control

Every change to instructions, evidence policy, tool capability, sources, schema, or evaluation criteria must be visible and reviewable. This process applies both to the kit and to downstream adopters, with runtime-specific steps performed by the adopter.

## Required workflow

1. Record the problem and expected result in an issue/change record.
2. Identify affected controls, files, consumers, and data exposure.
3. Update examples and evaluation cases alongside the change.
4. Run appropriate checks; record actual results and limitations.
5. Review proportional to risk and identify the release owner.
6. Update the [change log](Change_Log.md), including migration and rollback.
7. Publish a tagged snapshot only after review. Monitor an actual deployment separately.

Small spelling/link corrections can be reviewed in a pull request without a separate issue. Schema, behavior, permission, and source-policy changes require explicit impact analysis.

## Copyable change record

| Field | Required content |
| --- | --- |
| Change ID / owner | {{reference_and_accountable_role}} |
| Problem and intended behavior | {{concrete_trigger_and_result}} |
| Controls/files/consumers | {{impact_list}} |
| Risk and public data review | {{exposure_and_mitigation}} |
| Acceptance cases | {{test_and_fixture_references}} |
| Actual validation | {{commands_results_and_runtime_evidence_if_any}} |
| Compatibility and migration | {{consumer_changes_or_none_with_reason}} |
| Review/release decision | {{reviewer_decision_and_date}} |
| Rollback and side effects | {{known_good_revision_and_reconciliation_plan}} |

## Release and incident gates

Do not ship a known failure in authorization, consent, target resolution, source grounding, or sensitive-data handling. Disable affected capabilities and restore a reviewed version if those controls regress. A rollback cannot reverse external effects; reconcile them explicitly.

See [release guidance](../docs/07_Change_Control_And_Releases.md) and [schema migration](../docs/09_Schema_Reference.md#migrating-unversioned-payloads).
