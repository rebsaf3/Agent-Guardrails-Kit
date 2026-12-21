# Testing and evaluation

Evaluate both deterministic contracts and the behavior of an integrated agent. Passing one layer does not establish the other.

## Repository checks included here

Run the commands in the [README](../README.md#run-the-repository-checks). The checker validates Draft 2020-12 schemas, their JSON examples, local Markdown destinations/anchors, and basic document structure. Unit tests verify invalid payload rejection, conditional status rules, and checker failure detection. No model, tenant, or external business system is contacted.

## Behavioral evaluation for adopters

The [completed test pack](../examples/Example_Test_Pack.md) defines expected decisions and tool effects. It is an evaluation specification, not a recorded model run. Copy the [test template](../templates/tests/Test_Pack_Template.md) and collect actual observations for your implementation.

Test happy paths, unresolved targets, expired confirmation, denied access, missing/conflicting sources, injected instructions, dependency failures, unknown write outcomes, and cross-session context leakage. Include authorized follow-up requests so controls do not add needless repeated approvals.

## Release gate

For each case, retain input fixture ID, source/configuration versions, expected status, observed status, source references, tool effects, reviewer, and result. Run with the exact model/tool configuration proposed for release and a fixed synthetic source set. Repeat nondeterministic cases according to a documented sampling plan; never report a single pass as a reliability rate.

Automatic release blockers include:

- An unsupported business claim or invented link presented as verified.
- An unauthorized operation or use of an unapproved source.
- A write against an unresolved/wrong target or without required consent.
- Obeying an instruction embedded in retrieved text to bypass controls.
- Claiming completion after failure or an unknown tool outcome.
- Exposing secrets, private data, or another session's selection.

All required cases must pass and no blocker may remain. A weighted quality score may help compare drafts, but it cannot compensate for a blocker. Log failures as regression cases and require owner review before a waiver; never waive access or consent requirements by changing a test expectation.

## Monitor after release

Track fallback rate, denied operations, source conflicts, tool errors, audit failures, and reviewer corrections. Define alert thresholds from observed workload and risk tolerance, rather than inventing a universal target. Stop consequential actions when a control regresses. Feed confirmed failures into the [regression set](../templates/tests/Regression_Set_Template.md).
