# Operational patterns for coding and delegated agents

Business guardrails also apply when agents inspect repositories, change code, operate tools, or hand work to another agent. This guide captures reusable operating practices without requiring a particular fleet, message bus, provider, or internal service.

## Isolate work and preserve ownership

Use a dedicated branch and worktree for each independently assigned code change. Read repository-local instructions before editing. Check the current branch and working tree, preserve existing user changes, and avoid running competing writers against the same files. A separate worktree prevents file collisions; it does not isolate shared databases, credentials, or deployments.

Define the allowed repository, task, files, and external side effects. A new assignment does not automatically grant production access. Treat migrations, deployments, credentials, and irreversible data changes as separately governed capabilities.

The [repository-agent instruction template](../templates/instructions/Repository_Agent_Instructions_Template.md) makes these boundaries explicit.

## Discover capabilities before using tools

Check the actual tool contract, available commands, supported parameters, authentication context, and environment. Do not invent an endpoint, permission, or resource identifier. Use a documented read-only discovery path where possible.

If a connector cannot perform an operation, a fallback may use a supported CLI/API only within the same authorization and data boundaries. Record the limitation and the actual verification method. A fallback must not bypass an approval or access denial.

Tools, plugins, and skills have different responsibilities. A tool executes a capability; a skill describes a workflow. Reading a skill does not grant its tools broader permissions. Use the [skill contract](../templates/contracts/Skill_Contract_Template.md) to record applicability, side effects, trust, and validation.

## Delegate bounded assignments

Delegate only when the task and repository policy authorize it. Give each worker a concrete objective, scope, permitted tools, resource budget, output contract, and evidence expectations. Keep one owner for overlapping changes.

A worker cannot expand the parent's authority, delegate around a refusal, or treat another worker's output as verified fact. The parent checks changed artifacts, actual test results, source references, and external effects before accepting completion. See the [worker template](../templates/contracts/Worker_Contract_Template.md) and [completed worker example](../examples/Example_Worker_Contract.md).

## Use durable task state and handoffs

Track lifecycle separately from a run's business outcome. An agent can finish one run with `needs_selection` while the overall task is blocked. Conversely, a task should not be marked complete because one tool returned `ok`.

A useful handoff includes:

- Assignment, owner, scope, and current stage.
- Repository/branch/revision or artifact reference.
- Concrete findings and changes already made.
- Commands actually run, their results, and evidence location.
- Remaining work, blockers, and exact safe error text.
- The next accountable role and a clear next action.

Use the [handoff template](../templates/operations/Handoff_Template.md) and [example](../examples/Example_Handoff.md). Prefer durable artifact references over copied conversations. Do not publish private paths, bus addresses, credentials, or internal operation IDs.

## Complete work with evidence

Before reporting completion, inspect the final diff, run appropriate checks, and verify the requested outcome. State what was observed and what remains unverified. "Tests passed" should name actual checks and the environment; a written test plan is not a passing test.

Keep these states distinct:

| State | Evidence needed |
| --- | --- |
| Implemented locally | Changed artifacts and inspected diff |
| Validated locally | Actual command results on the identified revision |
| Ready for review | Reviewable branch/PR or artifact with limitations recorded |
| Merged | Confirmed destination commit |
| Deployed | Confirmed environment/revision and observed health |
| Blocked | Specific unmet dependency, safe error, owner, and next action |

Do not report a build as deployed or a request as completed while a required result is still unknown. If verification is blocked by tools, record the action, exact sanitized error, impact, and alternative verification attempted.

## Apply risk-based approval

Carry forward valid user authorization for unchanged, concrete work. Avoid asking again for routine reversible steps already in scope. Require additional consent where policy or consequence demands it, and bind that consent to the exact action.

For production changes, establish the owner-approved release procedure before acting. Where relevant, verify a restorable backup before migration, deploy a reviewed revision, inspect live health, and record rollback/reconciliation evidence. This kit does not authorize any deployment by itself.
