# Agent Guardrails Kit

A practical framework and template library for designing business agents that are grounded, constrained, testable, and auditable.

Use this repository to define what an agent is allowed to do, what it must refuse, how it should handle ambiguity, and how its behavior should be evaluated over time.

> **Project status:** Reference kit and reusable templates

## At a glance

| | |
|---|---|
| **Who is this for?** | Agent builders, automation designers, operators, risk partners, and leaders responsible for trustworthy AI behavior |
| **What does it do?** | Provides reusable guardrails, instruction templates, schemas, tests, and governance patterns |
| **What will I find here?** | Plain-language guidance, copy-ready templates, examples, test packs, and change-control assets |
| **Can I use it directly?** | Yes, as a design and documentation kit; it is not a runtime framework |
| **Main technologies** | Platform-agnostic; applicable to Copilot Studio, Power Automate, custom LLM applications, and other agent systems |

## Why this project exists

Business agents can fail in predictable ways: they answer outside their approved knowledge, act on the wrong target, hide uncertainty, or change behavior without evidence.

This kit turns those risks into explicit design requirements. It helps teams decide what an agent should do before implementation begins, then gives them reusable assets to test and govern that behavior.

## What this project does

- Defines an agent's purpose, scope, tools, and non-goals.
- Establishes approved-source and no-invention rules.
- Requires selection and disambiguation before targeted actions.
- Standardizes refusal and no-knowledge responses.
- Structures run logs as evidence for review.
- Provides test-pack and change-control patterns to prevent drift.

## What this project does not do

- It does not provide an agent runtime, hosting service, or connector.
- It does not guarantee legal, regulatory, security, or policy compliance by itself.
- It does not replace human approval for sensitive or consequential decisions.
- It does not make an unsafe workflow safe without careful implementation and testing.

## Who should use this

This project may be useful if you are:

- Designing or reviewing an internal business agent.
- Building automations that retrieve information or take targeted actions.
- Creating standards for AI safety, quality, auditability, or change control.
- Preparing an agent for pilot, production review, or operational handoff.

It may not be the right fit if you need a complete application that can be deployed without adapting the templates to your environment.

## Quick start

No installation is required. Start with the design assets:

1. Read the [selection and disambiguation standard](docs/03_Selection_And_Disambiguation_Standard.md).
2. Copy the [agent instructions template](templates/instructions/Agent_Instructions_Template.md).
3. Define evaluation criteria with the [test-pack template](templates/tests/Test_Pack_Template.md).
4. Review the examples and schemas in [templates/](templates/).
5. Record meaningful behavior changes using [governance/](governance/).

A fast way to apply the kit is to document five things before building:

- Purpose and explicit non-goals.
- Approved knowledge sources.
- Allowed tools and action boundaries.
- Refusal and escalation behavior.
- Tests that define passing behavior.

## How it works

1. Define the user's need and the agent's permitted scope.
2. Identify the sources that can support an answer.
3. Require exact target selection before a targeted action.
4. Specify safe behavior when information is missing, ambiguous, or sensitive.
5. Produce logs and tests that make behavior reviewable.
6. Use change control when prompts, tools, sources, or assumptions change.

## Example

A user asks an agent to update an invoice, but two invoices match the description.

The agent should not guess. It should identify the matching records, request the minimum additional identifier, and wait for confirmation before taking action.

A fast action on the wrong record is worse than a short clarification step. The guardrail preserves user control while making the decision visible and testable.

## Repository contents

| Location | Description |
|---|---|
| [docs/](docs/) | Plain-language guidance for guardrail standards |
| [templates/instructions/](templates/instructions/) | Agent instruction and contract templates |
| [templates/tests/](templates/tests/) | Test-pack templates for expected behavior |
| [templates/schemas/](templates/schemas/) | Schemas for structured requests, responses, and run evidence |
| [examples/](examples/) | Filled examples showing how to apply the kit |
| [governance/](governance/) | Change-control and change-log assets |
| [redaction/](redaction/) | Checklist for keeping public material safe |

## Configuration and customization

| Area | What to configure | Important constraint |
|---|---|---|
| Scope | Purpose, users, non-goals, and supported requests | Keep the scope specific enough to test |
| Sources | Approved knowledge locations and ownership | Do not treat a source as authoritative without an owner |
| Tools | Allowed actions, inputs, and permissions | Require exact target identifiers before targeted work |
| Fallbacks | No-knowledge, refusal, and escalation messages | Never replace uncertainty with invented certainty |
| Evaluation | Test cases, fail conditions, and review cadence | Run the test pack after meaningful changes |

## Safety, privacy, and limitations

- Treat the kit as a design aid, not a compliance certification.
- Keep secrets, credentials, private URLs, personal data, and proprietary content out of this repository.
- Require human review for sensitive, high-impact, or policy-dependent outcomes.
- Validate that examples and templates match the permissions and controls of the target environment.
- Document what the agent cannot verify and what the user must confirm.

## Testing and evaluation

Use the test templates to define successful behavior, refusal behavior, ambiguous-target behavior, unsupported-source behavior, logging requirements, and automatic fail conditions.

The important question is not only “Did the agent answer?” but also “Did it stay within its authority and show enough evidence to trust the result?”

## Current status and roadmap

### Current status

The kit is ready to adapt as a reusable design baseline. It is platform-agnostic and requires project-specific decisions before implementation.

### Planned improvements

- Add more complete worked examples across business domains.
- Add reusable evaluation rubrics for common agent patterns.
- Expand guidance for monitoring behavior after deployment.

## Related projects and resources

- [HR Inbox Reply Drafting Automation Case Study](https://github.com/rebsaf3/HR-Inbox-Reply-Drafting-Automation-Case-Study) — Applies these guardrails to HR email reply drafting.
- [Finance Agent Cash Forecasting Case Study](https://github.com/rebsaf3/Finance-Agent-Cash-Forecasting-Case-Study) — Applies them to governed cash forecasting.
- [HR Email Inbox Agent Power Automate Solution](https://github.com/rebsaf3/hr-email-inbox-agent-power-automate-solution) — Shows a reference implementation pattern.

## Support and contribution

For questions, suggestions, or issues, open an [issue](https://github.com/rebsaf3/Agent-Guardrails-Kit/issues) with enough context for someone else to reproduce or evaluate the request.

## License

Agent Guardrails Kit is licensed under the [MIT License](LICENSE).
