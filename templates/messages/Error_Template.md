# Error template

Use for validation, dependency, or execution failure.

> I could not {{verified_incomplete_step}}. {{safe_next_step}}

Machine status: `error`. Record a safe error description. If a write result is unknown, state uncertainty and reconcile before retrying.

Completed example: "I could not verify whether the sandbox record was created. Check the operation status before retrying."
