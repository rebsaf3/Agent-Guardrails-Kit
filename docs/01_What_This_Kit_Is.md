# What this kit is

Agent Guardrails Kit is a reusable design standard for assistants that answer business questions or initiate business operations. It helps a builder make scope, evidence, targets, permissions, outcomes, and release decisions explicit.

It serves three audiences:

- **Business owners** define acceptable outcomes, source ownership, escalation, and approval rules.
- **Builders and operators** turn those rules into validators, tool boundaries, logs, and tests.
- **Reviewers** inspect both the user experience and the evidence behind each outcome.

## Deliverables and boundaries

The kit includes adaptable Markdown templates, Draft 2020-12 JSON schemas, completed synthetic examples, and runnable artifact checks. It is not an agent runtime, authentication service, policy engine, or compliance certification. No product account is needed to review it.

Use the kit for a narrow drafting assistant, a read-only analysis workflow, or a controlled action system. Increase enforcement with the consequence of an action: an email draft and a production record update need different permissions and review gates.

## A successful adoption

An adopter can identify the agent's owner and version, explain where each factual claim came from, show why an operation was permitted, reproduce its evaluation, and stop or roll back a release when controls fail. A polished answer alone is insufficient evidence.

Follow the [adoption guide](08_Adoption_And_Integration.md), then review the [completed example](../examples/Walkthrough.md). The [repository review](../governance/Repository_Review.md) distinguishes implemented artifact checks from controls that remain the adopter's responsibility.
