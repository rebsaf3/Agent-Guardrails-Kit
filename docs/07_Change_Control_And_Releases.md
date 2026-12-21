# Change control and releases

Treat instructions, source registries, tool permissions, schemas, models, and evaluation criteria as behavior-bearing configuration. Record their changes so reviewers can explain why a run behaved differently.

## Release sequence

1. Describe the problem, expected behavior, affected controls, and acceptance criteria in an issue or change record.
2. Update the implementation/configuration, its examples, and affected evaluation cases together.
3. Run repository checks and the integrated agent's behavioral evaluation. Retain actual results and versions.
4. Obtain review appropriate to risk. Source owners approve policy content; tool owners approve new capabilities; the release owner accepts residual limitations.
5. Add an entry to the [change log](../governance/Change_Log.md), including compatibility and rollback notes.
6. Tag a reviewed release when distributing a stable snapshot. Use a changelog-backed `vMAJOR.MINOR.PATCH` tag; never imply a tag exists before publishing it.
7. Monitor the new deployment and keep a known-good configuration available for rollback.

## Compatibility

This repository's schema contract is `1.0`; that is separate from repository release tags. The original unversioned permissive payloads require migration. Follow the [schema migration notes](09_Schema_Reference.md#migrating-unversioned-payloads).

Adding required fields, removing statuses, or narrowing accepted values can break consumers. Introduce a new contract version and provide fixtures and migration guidance. New optional fields still require consumer review when strict schemas are used.

## Rollback and incidents

Disable affected write capabilities first if a permission, consent, or target control fails. Restore the last reviewed instruction/tool/source configuration, re-run critical cases, and verify health before resuming. Rollback does not undo external side effects; reconcile them with the operation owner.

Use the [change-control record](../governance/Change_Control.md) for concrete implementation decisions. See [SECURITY.md](../SECURITY.md) for reporting sensitive findings.
