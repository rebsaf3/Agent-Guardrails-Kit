# Agent Guardrails Kit

**Reusable contracts, evaluation patterns, and governance for business agents.**

By [Rebel Saffold](https://github.com/rebsaf3). This kit connects business workflow design with source grounding, explicit action boundaries, reviewable evidence, and controlled change. Use it when an assistant can influence an answer, a workflow, or a business record.

**Status:** public reference kit with versioned JSON schemas and offline repository checks. Examples are synthetic. This repository contains no deployed agent, connectors, credentials, or production performance claims. Instructions and schemas support an implementation; enforcement belongs in the application and tool layer.

## Why this project exists

Business agents can answer outside approved knowledge, act on the wrong target, hide uncertainty, or change behavior without evidence. This kit turns those failure modes into explicit design requirements that builders, business owners, operators, and risk reviewers can inspect together.

For example, if two invoices match a request, an action-capable agent should present only authorized candidates and resolve the exact record before proposing a change. It must then check permission and any required consent. A correct selection alone does not authorize an update.

## Start here

| Your goal | Start with |
| --- | --- |
| Understand the approach | [Overview](docs/01_What_This_Kit_Is.md) and [core controls](docs/02_Core_Guardrails.md) |
| Adapt the kit | [Adoption guide](docs/08_Adoption_And_Integration.md) and [agent instructions](templates/instructions/Agent_Instructions_Template.md) |
| Review a complete example | [Drafting walkthrough](examples/Walkthrough.md), [instructions](examples/Example_Agent_Instructions.md), and [test pack](examples/Example_Test_Pack.md) |
| Validate the artifacts | [Schema reference](docs/09_Schema_Reference.md) and the commands below |
| Assess readiness | [Evaluation guidance](docs/06_Testing_And_Evaluation.md), [change control](governance/Change_Control.md), and [repository review](governance/Repository_Review.md) |
| Apply current operating practices | [Coding/delegation patterns](docs/10_Operational_Agent_Patterns.md), [repository-agent instructions](templates/instructions/Repository_Agent_Instructions_Template.md), and [handoff template](templates/operations/Handoff_Template.md) |

## The control model

1. Define the supported intents and explicit exclusions.
2. Retrieve only sources approved for the task and the authenticated caller.
3. Resolve exact target identifiers; keep selection separate from authorization.
4. Bind any required confirmation to the proposed action, target, and current parameters.
5. Enforce access, validation, and tool limits outside the model.
6. Return an honest outcome and record minimal, structured evidence.
7. Evaluate failure paths before releasing a behavior change.

```mermaid
flowchart TD
    A[Request and authenticated context] --> B{In scope and permitted?}
    B -->|No| C[refused]
    B -->|Yes| D{Target resolved?}
    D -->|No| E[needs_selection]
    D -->|Yes| F{Approved evidence sufficient?}
    F -->|No| G[no_knowledge or error]
    F -->|Yes| H{Required confirmation current?}
    H -->|No| I[needs_confirmation]
    H -->|Yes or not required| J[Validate and execute permitted operation]
    J --> K[Verified result and run log]
```

An infrastructure failure is `error`; a successful search with insufficient evidence is `no_knowledge`. Neither permits an unsupported answer. For read-only drafting, approval to send remains a separate downstream gate.

## Quick start

Reading and copying the kit requires no software installation.

1. Copy the [instruction template](templates/instructions/Agent_Instructions_Template.md), [tool contract](templates/contracts/Tool_Contract_Template.md), and [test pack](templates/tests/Test_Pack_Template.md) into your project.
2. Replace every `{{field}}` with an owner-approved value. Templates deliberately contain adaptation fields; the [worked examples](examples/Walkthrough.md) are completed.
3. Define approved source ownership, caller permissions, exact target keys, and confirmation requirements before connecting tools.
4. Validate request and run-log payloads against the [schemas](docs/09_Schema_Reference.md). Use a Draft 2020-12 validator with format checking enabled.
5. Run the behavioral cases against your implementation and review tool evidence. Repository checks alone do not establish agent safety.

## Run the repository checks

Requires Python 3.12 or newer. From the repository root, create an isolated environment:

```console
python -m venv .venv
```

Activate it with `.venv\Scripts\Activate.ps1` in PowerShell or `source .venv/bin/activate` on macOS/Linux. If PowerShell activation is restricted, use `.venv\Scripts\python.exe` in place of `python` below.

```console
python -m pip install -r requirements-dev.txt
python scripts/check_repository.py
python -m unittest discover -s tests -p "test_*.py" -v
```

The checker validates schemas, every JSON example, local Markdown links and anchors, and basic Markdown structure. Tests exercise rejected payloads and the checker itself. After dependencies are installed, checks run offline and need no API keys. CI runs the same commands on Windows and Linux. These are artifact checks, not model evaluations or evidence of a live integration.

## What this work demonstrates

| Capability | Evidence in this kit |
| --- | --- |
| Business analysis | Intent, scope, ownership, and acceptance criteria in the [adoption guide](docs/08_Adoption_And_Integration.md) |
| Agent and workflow design | [Selection standard](docs/03_Selection_And_Disambiguation_Standard.md) and [instruction example](examples/Example_Agent_Instructions.md) |
| Data contracts | Versioned [request](templates/schemas/Task_Envelope_Schema.json) and [run-log](templates/schemas/Run_Log_Schema.json) schemas with conditional requirements |
| Quality engineering | [Negative schema tests](tests/test_schemas.py) and [behavioral evaluation cases](examples/Example_Test_Pack.md) |
| Operational governance | [Logging guidance](docs/05_Logging_And_Audit_Evidence.md), [release process](docs/07_Change_Control_And_Releases.md), and [redaction checklist](redaction/Public_Redaction_Checklist.md) |
| Reliable agent operations | [Work isolation, tool discovery, bounded delegation, and evidence-based handoffs](docs/10_Operational_Agent_Patterns.md) |

## Repository guide

| Location | Contents |
| --- | --- |
| [docs/](docs/) | Controls, integration guidance, evaluation, and schema compatibility |
| [templates/](templates/) | Adaptable instructions, tool/worker contracts, messages, tests, and schemas |
| [examples/](examples/) | Completed synthetic drafting scenario and all six outcome shapes |
| [scripts/](scripts/) and [tests/](tests/) | Offline artifact validation and regression checks |
| [governance/](governance/) | Change process, change history, and review findings |
| [redaction/](redaction/) | Public-release data handling checklist |

## Integration boundaries

The patterns can be adapted to Copilot Studio, Power Automate, custom LLM applications, and delegated workers. No platform connector or import package is included. The [integration guide](docs/08_Adoption_And_Integration.md) maps each control to an implementation responsibility.

Prompt text is not an access-control mechanism. Schema validity does not prove authorization, source truth, correct target selection, or successful execution. Production adopters must implement those controls, set retention and incident procedures, and evaluate their actual model/tool combination. Never use model-generated approval flags as proof of human consent.

## Related public work

- [HR Inbox Reply Drafting Automation](https://github.com/rebsaf3/HR-Inbox-Reply-Drafting-Automation-Case-Study): approved-source drafting and human review.
- [Finance Agent Cash Forecasting](https://github.com/rebsaf3/Finance-Agent-Cash-Forecasting-Case-Study): governed inputs, deterministic calculations, and reviewable outputs.

## Contributing and support

Use [issues](https://github.com/rebsaf3/Agent-Guardrails-Kit/issues) for sanitized questions, defects, or proposals. See [CONTRIBUTING.md](CONTRIBUTING.md), [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md), and [SECURITY.md](SECURITY.md). This is a reference repository without a response-time or production-support commitment.

Licensed under the [MIT License](LICENSE).
