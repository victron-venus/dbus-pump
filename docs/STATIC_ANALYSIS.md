# Static analysis review

## Local release CLI inputs and fuzz argv — 2026-12-07

Three `pythonsecurity:S8707` flows are confined in code rather than excepted.
`version_plan._rooted_bytes()` rejects parent traversal, Git directories and
paths that resolve outside the resolved checkout. `release_control.read_manifest_input()`
accepts only a regular, single-link manifest below the working directory.
`release_fuzz.reviewed_argv()` rejects every command token outside a bounded
literal argument pattern before the process launcher runs, resolving
`pythonsecurity:S2076/S6350`.

Regression coverage: `test_cli_inputs_must_stay_inside_the_resolved_checkout`,
`test_cli_manifest_read_stays_inside_the_working_directory` and
`test_reviewed_commands_are_bounded_literal_argv`.

## Full local Bandit review — 2026-10-12

The [dated review](evidence/bandit-review-2026-10-12.json) retains every finding
from an additional all-severity Bandit 1.9.2 scan. No high or medium finding
remained; low findings are individually explained fixed-argument subprocesses
or deliberately invalid placeholder tokens. This triage does not disable the
existing scanner or remove source from its configured scope.
