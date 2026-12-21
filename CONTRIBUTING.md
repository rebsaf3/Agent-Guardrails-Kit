# Contributing

Contributions should make the kit clearer, more testable, or easier to adopt while preserving its narrow purpose. Read the [control model](docs/02_Core_Guardrails.md) and [code of conduct](CODE_OF_CONDUCT.md) first.

## Propose a change

Use a [bug report or improvement request](https://github.com/rebsaf3/Agent-Guardrails-Kit/issues/new/choose). Include the affected file, a synthetic scenario, expected behavior, and the proposed acceptance criteria. Small documentation fixes can go directly to a pull request. Larger changes to statuses, schemas, or capabilities benefit from an issue first.

Never submit employee/customer data, internal URLs, tenant identifiers, credentials, real run logs, or proprietary policy text. Use [SECURITY.md](SECURITY.md) for sensitive reports.

## Work locally

1. Create a focused branch from the current default branch.
2. Set up Python and run the commands in the [README](README.md#run-the-repository-checks).
3. Update related documentation, schemas, examples, and tests together.
4. Run the checker and unit tests. For behavior changes, add expected cases and describe how an adopter should evaluate them.
5. Review the [public redaction checklist](redaction/Public_Redaction_Checklist.md) and `git diff --check`.

There is no model or tenant test environment in this repository. Do not describe artifact validation as successful agent evaluation.

## Pull requests

Explain the concrete problem, resulting behavior, validation performed, compatibility impact, and remaining limits. Use the pull-request template. Add a [change-log entry](governance/Change_Log.md) for control/schema/behavior changes; use `Unreleased` until a release is actually published.

Keep changes focused. Preserve existing paths where practical and document migrations for breaking contracts. Do not add a runtime framework, provider integration, or production claim without a clear scope and maintenance plan.

The maintainer reviews fit, correctness, public data safety, and evidence. Changes may need revision before merging. Contributions are made under the repository's [MIT License](LICENSE); do not contribute content you lack permission to share.
