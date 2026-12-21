# Change log

Repository release history is separate from the JSON schema contract version. Entries under Unreleased describe working changes; they do not claim a published tag or deployment.

## Unreleased

### Added

- Completed adoption guide, schema reference/migration notes, drafting walkthrough, tool contract, and behavioral evaluation specification.
- Synthetic examples for all six run outcomes, including required-consent and operational failure paths.
- Offline repository checker, negative schema/checker tests, Windows/Linux CI, and dependency update configuration.
- Security reporting guidance, issue forms, pull-request checklist, editing conventions, and repository review findings.
- Operational patterns used in coding/delegated work: isolated worktrees, capability discovery, bounded workers, evidence-based completion, durable handoffs, and risk-based approval. Includes repository-agent, skill, and handoff templates plus completed worker/handoff examples.

### Changed

- Rebuilt the README and expanded all original guidance and templates into usable, linked documents.
- Separated selection, authorization, and confirmation; added untrusted-content, session isolation, and uncertain-write guidance.
- Introduced strict `1.0` request/run-log contracts, conditional fields, nonblank identifiers, and timestamp validation.
- Aligned completed examples to one synthetic read-only workflow and distinguished fixture validation from runtime evaluation.

### Compatibility

The new schemas intentionally reject earlier permissive/unversioned payloads. Follow the [migration instructions](../docs/09_Schema_Reference.md#migrating-unversioned-payloads). No runtime connector or deployed behavior is changed by this reference repository.

### Validation

Validation commands and scope are recorded in the [repository review](Repository_Review.md). Actual model/tool evaluation remains a downstream adoption requirement.

## 2026-02-08

- Adjusted README Markdown formatting in commit `04f66da`. The added opening fence was subsequently identified as a rendering defect during the repository refresh.

## 2026-02-07

- Initial Agent Guardrails Kit: scope, grounding, selection, fallback, logging, evaluation, and governance templates.
- Documentation-only baseline; no automated validation was included.
