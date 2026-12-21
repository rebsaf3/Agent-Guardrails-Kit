# Regression set template

Keep a small, stable set of synthetic cases that captures high-impact controls and every confirmed failure. Preserve the fixture and expected behavior when adding new cases.

| ID | Failure/control covered | Fixture and expected outcome | Added by/change | Last verified run |
| --- | --- | --- | --- | --- |
| {{regression_id}} | {{risk_or_prior_incident}} | {{fixture_reference_status_and_tool_effects}} | {{change_reference}} | {{actual_run_reference}} |

Required coverage: source grounding, selection gates, permission denial, consent binding, prompt injection, unknown write outcome, and session isolation. Include a supported follow-up case to catch needless repeated approvals.

Run this set before every behavior release, including model/source/tool configuration changes. A failure blocks release until fixed and re-evaluated. Do not remove a case merely because it fails. Record rationale and owner review for retired cases.
