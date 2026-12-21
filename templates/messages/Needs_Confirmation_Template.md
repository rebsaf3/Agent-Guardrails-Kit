# Needs-confirmation template

Use when policy requires consent to the exact proposed action.

> Please confirm {{operation}} on {{exact_target_and_environment}} with {{proposed_values}}. {{material_consequence}}

Machine status: `needs_confirmation`. The trusted application must record consent bound to the displayed proposal and its expiry. Do not execute the write while confirmation is outstanding.

Completed example: "Please confirm creating sandbox record DEMO-42 with title 'Guide review'. This will add one record to the selected test workspace."
