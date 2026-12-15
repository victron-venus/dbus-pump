# CI orchestration

Quality gate owns pull request and merge queue validation. The release pipeline
owns default branch and nightly checks for applications; validation-only projects
run those events through Quality gate. Callable validators do not launch duplicate
runs. Superseded PR runs are cancelled, and validation jobs have explicit timeouts.

The required CI configuration contracts check CodeQL pin compatibility, validation
triggers, timeouts, and complete gate dependencies. Dependency Review, where present,
blocks the same gate for pull requests and reports other events as not applicable.
CodeQL action updates are grouped where Dependabot Actions updates are configured.

Auto-merge uses the checks configured in the repository workflow. BOT_PAT remains
the merger token; approval token policies are unchanged. The gate and external
security checks retain strict branch protection and verified source GitHub Apps.

## Selective toolkit maintenance

The existing vendored baseline is retained. The following behavior-preserving
changes are backported from [toolkit ba1e3e7](https://github.com/victron-venus/venus-os-ci-toolkit/commit/ba1e3e7810783dca5ba6dec85274e2df60bdeef1):

- ASCII-only NIGHTLY identity pattern.
- Prepare exception-test fixtures before entering the expected-error assertion.

The repository-specific imports, type annotations, policy and workflow inputs
remain authoritative; this is not a full generator upgrade.

Shared CI is pinned to [toolkit b8154df](https://github.com/victron-venus/venus-os-ci-toolkit/commit/b8154dfcf2d4cf829cb41514ef3cbf82c68a418f). The shared Python CI workflow installs the committed `uv.lock` with `dev` extras. The `build` group bootstraps wheel-only build backends before the local project is installed without build isolation. Existing test, type-check, and coverage settings are retained.

## Runner tiers

This repository names no scale set of its own. It reaches the private tier
through the just-in-time runner broker in `4alvit/k3s-self-healing`
(`deployments/16-jit-runner-broker`), which mints one runner Pod per queued job
and removes it when the job ends — there is no idle worker and no registration
that outlives its job.

The ladder still tries every hosted tier first, in this order:

1. GitHub-hosted.
2. Blacksmith.
3. `["self-hosted","jit-ci-dbus-pump"]` — the `ci-dbus-pump` broker pool.

`CI_RUNNER_MODE` is `self-hosted` and `CI_RUNNER_LABELS` is
`["self-hosted","jit-ci-dbus-pump"]`. The variable is what selects the last rung:
until it named a label set, the ladder fell through to
`private-runner-not-configured` and the tier failed closed. Setting the mode
alone does nothing here and pinning the mode to a tier would defeat the ladder.

The pool runs the same suite the hosted tiers do — `scripts/ci.sh` and the locked
pytest job — with no Docker daemon, no `sudo` and no LAN address, which is why it
is the pool this repository can use. Rollback is the one variable back to a hosted
tier; the pool needs no change.
