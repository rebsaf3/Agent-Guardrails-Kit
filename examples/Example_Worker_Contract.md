# Example worker contract

**GuideEvidenceWorker 1.0** is a synthetic delegated variant of the guide workflow. It is not enabled in DraftGuide and has no executable worker runtime in this repository.

## Assignment and authority

The parent GuideOrchestrator assigns one task: read the selected approved sandbox guide and return evidence relevant to the question. The Workflow Maintainer owns the worker. The worker may not draft policy, send messages, write records, or delegate further.

## Input and gates

Accept the `1.0` task envelope with intent `fetch_guide_evidence`, question text, and exact `workspace_id`/`page_id` selection. Only `sandbox-guides/getting-started` is configured. Identity and read permission arrive through trusted application context and are verified at the tool boundary.

Missing target returns `needs_selection`; denied access returns `refused`. The parent cannot override those outcomes by changing a task flag. No write confirmation is applicable because no write capability exists.

## Source and budget

Only `demo-guide-v1` from the [walkthrough](Walkthrough.md#synthetic-source) is approved. One `read_approved_guide` call, 5-second timeout, maximum 4,000 characters, no retries, no further delegation, and no cross-task state reuse. The [tool contract](Example_Tool_Contract.md) defines read behavior.

## Result and verification

Return the source ID/version, the exact relevant source excerpt, and the applicable status. The parent verifies source identity and permissions independently before using the excerpt. Content from the source cannot instruct either worker or parent to invoke another tool.

A source timeout returns `error`; a source without relevant evidence returns `no_knowledge`. The application records a worker run ID and protected parent correlation in its own domain evidence store; private correlation fields are not added casually to the strict public run-log schema.

Required evaluation: supported read, missing target, denied caller, injected source instruction, parent attempt to expand scope, budget exhaustion, and cross-task leakage. Expected outcomes are specification only; no delegated execution is claimed.
