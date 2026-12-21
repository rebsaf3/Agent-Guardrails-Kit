# Handoff template

Use for durable task transfer or review. Replace every field and keep private evidence in its approved location.

## Assignment

- Task and accountable owner: {{task_and_owner}}
- Scope and acceptance criteria: {{objective_and_boundaries}}
- State: {{in_progress_blocked_ready_for_review_or_complete}}
- Stage: {{current_step}}
- As of: {{timestamp_with_timezone}}

## Artifacts and evidence

- Repository/branch/revision or artifact: {{verified_reference}}
- Changes and findings: {{concrete_result}}
- Checks actually run and environment: {{commands_results_and_evidence}}
- External effects and verification: {{observed_effects_or_none}}
- Unverified claims/limits: {{explicit_limits}}

## Remaining work and blockers

- Remaining actions: {{ordered_next_steps}}
- Blocker/action/error: {{specific_dependency_and_sanitized_exact_error_or_none}}
- Impact and attempted fallback: {{what_cannot_be_verified}}
- Next owner and requested action: {{accountable_role_and_action}}
- Approval/release boundary: {{pending_review_or_required_consent}}

Do not call a task complete while required work remains. A ready-for-review branch is not a merged release; a merged release is not a verified deployment.
