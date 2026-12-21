# Repository review

Reviewed on **2026-12-20**. Scope: tracked documents, templates, schemas, examples, development checks, public presentation, and available GitHub configuration. The original baseline was commit `04f66da`. This is a repository quality review, not a production security assessment or model evaluation.

Remote commit `9e9bf6a` updated the README while this review was underway. Its audience/context improvements and ambiguous-invoice example were reviewed and incorporated into the refreshed presentation. The review branch is based on that newer main-branch revision.

## Findings and changes

| Priority | Finding at baseline | Result of this refresh |
| --- | --- | --- |
| High | README began with an unclosed code fence, hiding normal Markdown rendering | Rebuilt the README with entry points, runnable checks, control flow, and explicit limits; regression test reproduces the defect |
| High | Schemas accepted blank IDs, arbitrary audit objects, and missing guardrail flags | Introduced strict `1.0` contracts, typed evidence, status conditions, and negative tests; migration is documented |
| High | Selection was treated too closely to permission/approval | Documented independent selection, authorization, and consent gates, including changed-target and expiry behavior |
| High | Instruction-only guardrails could imply enforcement | Added application/tool responsibilities, untrusted-content boundaries, and explicit limits on what schemas/logs prove |
| Medium | Most templates were headings without a practical completion format | Completed every original template with fields, constraints, examples, and evaluation expectations |
| Medium | Only a minimal success example existed | Added a consistent synthetic drafting walkthrough, bounded tool contract, and all six outcome shapes |
| Medium | No automated validation or CI existed | Added offline schema/example/Markdown checks, negative regression tests, and Windows/Linux CI for Python 3.12 and 3.14 |
| Medium | Contributor guidance referenced issue templates that did not exist | Added issue forms, pull-request checklist, review routing, security guidance, and fuller contribution/conduct policies |
| Medium | Operational agent practices were absent | Added isolated code-work guidance, tool/skill capability boundaries, bounded delegation, durable handoffs, and evidence-based completion |
| Low | Repository metadata and editing conventions were sparse | Added formatting/ignore rules, dependency updates, author attribution, and links to verified public case studies |

## Validation and evidence boundaries

The included unit suite covers valid fixtures, required fields, disabled guardrails, unknown fields, blank identifiers, selection gates, forbidden write calls in fallback logs, failed/unknown tool outcomes, timestamp validity, Markdown fences/anchors, link casing, duplicate JSON keys, and missing artifacts.

Run from the repository root:

```console
python scripts/check_repository.py
python -m unittest discover -s tests -p "test_*.py" -v
git diff --check
```

Local verification uses Windows and Python 3.12.10. The checked-in CI matrix defines additional environments; it is not itself evidence that hosted jobs have run. Actual command and hosted-check results belong in the change/PR record.

Local results for this refresh: the checker passed 2 schemas, 7 JSON examples, and 39 Markdown documents; all 23 unit tests passed; all five GitHub YAML files parsed successfully and the workflow's event/permission/matrix settings were checked. `git diff --check` passed. External links were reviewed selectively, not exhaustively monitored by an automated link service.

Hosted verification was attempted in [Actions run 50731819119](https://github.com/rebsaf3/Agent-Guardrails-Kit/actions/runs/50731819119). All four jobs were prevented from starting by an account-level runner restriction; no test step executed. Resolve the account restriction and rerun CI before treating the Windows/Linux matrix as verified. The pull request remains a draft while this check is blocked.

No live connector, model evaluation, delegated worker execution, production deployment, external business action, compliance certification, or measured performance result is claimed. The behavioral cases are an evaluation specification, and JSON logs are illustrative expected shapes.

## Hosted configuration and owner decisions

At review start, GitHub reported no repository rulesets, an unprotected `main` branch, and private vulnerability reporting disabled. Actions were enabled, workflow tokens defaulted to read access, and workflows could not approve pull-request reviews. These are point-in-time observations, not guarantees of future state.

This refresh enabled private vulnerability reporting, automatic deletion of merged branches, and descriptive repository topics. It did not impose a new review or required-check rule before the new hosted checks existed.

The workflow configuration uses pinned action commits, read-only permissions, bounded execution, and credential-free checkout. GitHub's [secure-use guidance](https://docs.github.com/en/actions/reference/security/secure-use) explains the relevant workflow trust boundaries.

Before adopting a protected release process, require the new CI checks on `main`, prevent force pushes/deletion, and choose a review rule that fits a sole-maintainer repository. A CODEOWNERS file routes review but does not enforce it without a branch rule. Enabling a required-check rule should use the actual check names after hosted checks have appeared.

Private reporting, branch protection, secret-scanning availability, and dependency alerts are hosted settings; tracked files alone cannot establish them. Verify those settings through GitHub administration. Dependency update configuration takes effect only when it reaches the default branch and the service is enabled.

## Compatibility and maintenance

The stricter schemas break the previous unversioned shapes. Use the [migration guide](../docs/09_Schema_Reference.md#migrating-unversioned-payloads), retain historical records honestly, and test consumers before switching producers. No published `v1.0.0` repository release is claimed by the schema version.

Templates intentionally retain `{{field}}` adaptation markers. Completed examples contain no unresolved fields. Review dependency updates and rerun relevant checks when schemas, instructions, tools, sources, or model configurations change. Keep private implementation details outside this public kit.
