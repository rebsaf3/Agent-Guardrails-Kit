# Security and sensitive reports

This kit contains reference documents, JSON contracts, and offline development checks. It does not host an agent service or process production business data. A defect in a guardrail pattern can still affect adopters, so report unsafe guidance and contract failures.

## Where to report

For a non-sensitive defect, use a [sanitized bug report](https://github.com/rebsaf3/Agent-Guardrails-Kit/issues/new/choose). Include a minimal synthetic reproduction and expected versus actual behavior.

For vulnerabilities, exposed secrets, private data, or sensitive conduct concerns:

1. Use the repository's **Security → Report a vulnerability** option if GitHub offers it.
2. If no private reporting option is available, open a public issue containing only a request for a private reporting channel. Do not include exploit details, identifiers, personal data, logs, or the sensitive material itself.
3. Wait for a maintainer-provided private channel before sharing those details.

Private vulnerability reporting is a GitHub repository setting, not something this file enables. No private email address or guaranteed response time is published by this project.

## Useful report content

Once a private channel is established, provide the affected revision/files, impact, minimal reproduction, and a suggested mitigation if known. Limit data to what is necessary. Do not test against real organizations, accounts, or deployments without their authorization.

If a secret or private record is exposed, notify the owner privately so they can revoke/rotate credentials and handle exposure. Removing a value from the latest file does not remove it from Git history, forks, caches, or past logs.

## Support scope

The current default branch is the maintained reference. No long-term support schedule or production security certification is claimed. Downstream implementations own identity, permissions, consent, tool enforcement, source approval, logging protection, and incident response. See [integration responsibilities](docs/08_Adoption_And_Integration.md).

Security fixes should update the relevant example, regression check, and [change log](governance/Change_Log.md). Published releases should describe compatibility and adopter action.
