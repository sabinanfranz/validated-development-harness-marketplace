# Changelog

## 0.1.0-rc.2 - Public Git release candidate

- Add the MIT License with `sabinanfranz` as the copyright holder.
- Prepare the repository for public, credential-free Git installation.
- Preserve the `level-3-protocol-v1`, `validated-plan/v1`, and `development-harness/v1` workflow contracts from `0.1.0-rc.1`.

## 0.1.0-rc.1 - Release candidate

Artifact compatibility:

- Protocol: `level-3-protocol-v1`
- Kernel schema: `validated-plan/v1`
- Harness schema: `development-harness/v1`
- Automatic resume from earlier standalone or pre-plugin artifacts: not declared compatible; preserve them and return `migration_required` or start a separately named run with explicit user direction.
- Resume within the `0.1.0-rc.1` protocol family: allowed only after the protocol, schema, task identity, workspace root, artifact directory, and next action checks pass.

- Bundle `validated-plan` and `development-harness` as one plugin.
- Introduce Level 3 Protocol v1 with `plan_only`, `execute`, and `resume` modes.
- Default new run artifacts to `planning-runs/{slug}` so standard workspace-write policy can create them.
- Remove runtime reliance on external orchestration packages and vendor-specific model routing.
- Add immutable resume authority, a closed state machine, digest-bound independent review, portable SHA-256 baselines, two-phase product writes, pending-write recovery, explicit verification, validation calibration, gap revalidation, alignment, and handoff contracts.
- Add clean-install, routing, non-Git, dirty-worktree, upgrade, and uninstall release gates.
- Publish the immutable `v0.1.0-rc.1` tag for controlled private Git pilots and record exact-tag install evidence.

The stable version remains unreleased until the full release checklist passes. Local verification builds add a `+codex.<token>` suffix to `0.1.0-rc.1`.
