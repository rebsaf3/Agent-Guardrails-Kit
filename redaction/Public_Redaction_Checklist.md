# Public redaction checklist

Apply this checklist to files, diffs, screenshots, issue text, pull requests, artifacts, and Git history before publishing. Ignoring a file does not remove an already tracked copy.

## Review the content

- [ ] Remove real tenant/organization identifiers, internal hostnames, share links, mailbox addresses, and connector/resource identifiers.
- [ ] Remove credentials, tokens, cookies, authorization headers, connection strings, and environment files.
- [ ] Remove personal, employee, customer, financial-account, and proprietary policy data.
- [ ] Replace real examples with intentionally synthetic values; use reserved example domains if a URL/address is necessary.
- [ ] Remove unnecessary screenshot metadata, hidden spreadsheet sheets, document comments, and embedded file properties.
- [ ] Keep only details needed to explain the design; confirm source material can be redistributed.
- [ ] Ensure links do not grant access to private resources.
- [ ] Check that examples do not imply a real deployment, permission grant, or measured business outcome.

## Review the repository and delivery

- [ ] Inspect staged/unstaged diffs and untracked files; confirm ignored local files are not already tracked.
- [ ] Review relevant history and generated CI artifacts for previously exposed data.
- [ ] Run repository checks and any organization-approved secret scanner. Passing the included checker is not a secret-scan guarantee.
- [ ] Keep runtime logs and private source registries outside this public kit.
- [ ] Use [SECURITY.md](../SECURITY.md) for suspected exposure; do not paste the material into an issue.

If data was already published, deletion from the latest revision is insufficient. Notify the owner privately, revoke/rotate affected credentials through the authorized owner, and coordinate history/artifact remediation. Do not rewrite shared history casually.

Reviewer/date/evidence are recorded in the downstream release or pull-request record, rather than placing private review evidence in this checklist.
