# Expected artifact contract

This file is test data, not a runtime source of truth. Runtime rules live in each skill's authoritative reference.

## Ownership

`validated-plan` owns:

- `run-state.md`
- `baseline-manifest.md`
- `clarify-result.md`
- `plan-v1.md`
- `validation-v1.md`
- `meta-evaluation-v1.md`
- `validation-v2.md`
- `meta-evaluation-v2.md`
- `plan-v1-review.md`
- `plan-v2.md`
- `review-handoff.md`
- `review-result.md` when an independent reviewer responds
- `verification-result.md`
- `execution-manifest.md`
- `execution-review.md`
- `gap-plan.md` when gaps exist
- `gap-result.md` when gaps exist

`development-harness` owns:

- `rigor-sizing.md`
- Level 2 `lightweight.md`
- `alignment-review.md`
- `handoff.md`

## Mode expectations

### plan_only

- Expected successful terminal status: `plan_ready`; truthful non-success outcomes include `review_required`, `validation_incomplete`, and `blocked`.
- Must not create implementation changes, `verification-result.md`, `execution-manifest.md`, `execution-review.md`, `gap-plan.md`, or `gap-result.md`.

### execute

- Must pass the final Plan v2 review gate before implementation.
- Must bind independent approval to current Plan, Validation, and meta SHA-256 digests.
- Must persist a pending ledger operation before every product write and reconcile it on resume.
- Must record verification separately from validation.
- Must rerun affected checks after gap repair.
- May report `complete` only when every completion invariant is satisfied.

### resume

- Must validate artifact schema, protocol, schema version, task identity, immutable run mode, completion owner, goal and validation-source digests, workspace root, artifact directory, and the closed status/next-action tuple.
- Must reconcile any pending product write before any other transition.
- Must stop at `migration_required` when the run is incompatible.
