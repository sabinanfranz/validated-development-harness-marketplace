# Development Harness Templates

These templates instantiate `rulebook-v2.md`; they do not override it. Store completed artifacts in the target workspace, never in the skill folder. Replace every placeholder with evidence or a rulebook-permitted `N/A — <specific reason>`.

## Table Of Contents

- [Standalone Bootstrap Block](#standalone-bootstrap-block)
- [Rigor Sizing Record](#rigor-sizing-record)
- [Level 0 Final Record](#level-0-final-record)
- [Level 1 Task Note](#level-1-task-note)
- [Level 2 Single-File Artifact](#level-2-single-file-artifact)
- [Level 3 Protocol Payload](#level-3-protocol-payload)
- [Level 3 Rigor Sizing](#level-3-rigor-sizing)
- [Level 3 Alignment Review](#level-3-alignment-review)
- [Level 3 Full Handoff](#level-3-full-handoff)

## Standalone Bootstrap Block

Use this block in the level-specific location defined by the rulebook when no macro plan exists.

```markdown
### Standalone Bootstrap

- Initiative:
- Wave: Standalone Wave 1
- Wave goal:
- Wave exit gate:
- Task:
- Task scope:
- Out of scope:
- Source goal:
- Validation sources: []
```

## Rigor Sizing Record

Use this table wherever the selected level requires sizing evidence.

```markdown
### R1-R6 Sizing

| Axis | Score | Evidence-based reason |
|---|---:|---|
| R1 Effort and size | 0/1 | |
| R2 Complexity | 0/1 | |
| R3 Uncertainty | 0/1 | |
| R4 Risk and blast radius | 0/1 | |
| R5 Validation need | 0/1 | |
| R6 Handoff need | 0/1 | |

- Measured score:
- Base level:
- Forced floor and reason:
- Selected level:
- Downgrade: no / yes — reason, residual risk, handoff impact
- Re-sizing trigger to watch:
```

## Level 0 Final Record

Include this in the final response. Keep the standalone context fields when no macro plan exists; otherwise link the current work unit.

```markdown
## Level 0 Final Record

- Artifact schema: development-harness/v1
- Operation: plan_only / execute / resume
- Status: plan_ready / in_progress / migration_required / blocked / complete
- Task identity:
- Workspace root:
- Underlying operation: plan_only / execute
- Selected level: Level 0
- Concrete next action:
- Initiative / macro context:
- Wave / Task:
- Wave goal:
- Wave exit gate:
- Source goal:
- Validation sources: [] / list
- Intent:
- Changed target:
- Workspace state: Git / non-Git / unborn-Git
- Pre-existing dirty state and baseline:
- Overlap authority: N/A — no overlap / explicit authority and scope
- Touched-file ledger: path, prior state, reason, ownership, pre/post evidence
- Preservation re-check:
- Quick check:
- Verification result: PASS / FAIL / N/A — implementation not requested
- Validation disposition: PASS with source / N/A — specific permitted reason
- Alignment disposition: outcome / N/A — specific permitted reason
- Residual risk:

### Mini Handoff

- Current position:
- Last completed action:
- Do next:
- Do not:
```

## Level 1 Task Note

Use a conversation record or workspace task note.

```markdown
# Level 1 Task Note: {slug}

- Artifact schema: development-harness/v1
- Operation: plan_only / execute / resume
- Status: plan_ready / in_progress / migration_required / blocked / complete
- Task identity:
- Workspace root:
- Underlying operation: plan_only / execute
- Concrete next action:

## Context And Sizing

- Initiative / macro context:
- Wave / Scope / Task:
- Wave goal:
- Wave exit gate:
- Source goal:
- Validation sources: [] / list
- R1-R6 score:
- Forced floor: none / value and reason
- Selected level: Level 1

## Intent And Plan

- Intent:
- Scope:
- Out of scope:
- Step 1:
- Step 2:

## Workspace Safety

- Workspace state: Git / non-Git / unborn-Git
- Artifact-container ancestors: [] / missing ancestors only, pre-state absent, selected run branch only; exclude the run directory itself
- Pre-existing dirty paths and baseline:
- In-scope overlap: none / paths, disclosure, explicit authority, pre-change evidence
- Out-of-scope preservation boundary:
- Touched-file ledger: path, prior state, reason, ownership, pre/post evidence
- Preservation re-check:

## Result And Evidence

- Changed files: paths / N/A — implementation not requested
- Verification check:
- Verification result: PASS / FAIL / N/A — implementation not requested
- Validation disposition: PASS with source / N/A — specific permitted reason
- Alignment disposition: outcome / N/A — specific permitted reason
- Residual risk:

## Mini Handoff

- Current position:
- Last completed action:
- Do next:
- Do not:
```

## Level 2 Single-File Artifact

Write exactly one file at `planning-runs/{slug}/lightweight.md`. Preserve the four top-level sections exactly; add detail only as subsections.

```markdown
# Level 2 Lightweight Artifact: {slug}

## Task Plan

- Artifact schema: development-harness/v1
- Operation: plan_only / execute / resume
- Status: plan_ready / in_progress / verifying / validating / migration_required / blocked / complete
- Task identity:
- Workspace root:
- Underlying operation: plan_only / execute
- Concrete next action:
- Initiative / macro-plan or standalone-bootstrap source:
- Current Wave / Scope / Task:
- Wave goal:
- Wave exit gate:
- Source goal:
- Scope:
- Out of scope:
- Validation sources:

### R1-R6 Sizing

| Axis | Score | Evidence-based reason |
|---|---:|---|
| R1 Effort and size | 0/1 | |
| R2 Complexity | 0/1 | |
| R3 Uncertainty | 0/1 | |
| R4 Risk and blast radius | 0/1 | |
| R5 Validation need | 0/1 | |
| R6 Handoff need | 0/1 | |

- Measured score:
- Base level:
- Forced floor and reason:
- Selected level: Level 2
- Downgrade: no / yes — reason, residual risk, handoff impact

### Execution Plan

1.
2.
3.

### Workspace Safety

- Workspace state: Git / non-Git / unborn-Git
- Artifact directory: planning-runs/{slug}
- artifact_directory_pre_state: absent | existing-compatible-resume
- Artifact-container ancestors: [] / missing ancestors only, pre-state absent, selected run branch only; exclude the run directory itself
- Pre-existing dirty paths and baseline:
- In-scope overlap: none / paths, disclosure, explicit authority, pre-change evidence
- Out-of-scope preservation boundary:
- Touched-file ledger: path, prior state, reason, ownership, pre/post evidence
- Forbidden without separate authority: stage, commit, publish, revert, clean, delete

## Verification-Validation

### Verification

| Check | Expected | Result | Evidence |
|---|---|---|---|
| V1 | | PASS / FAIL / N/A — implementation not requested | |

### Validation

| Source | Criterion | Result | Evidence |
|---|---|---|---|
| User goal / scenario / dogfood / benchmark / acceptance criterion / human review | | PASS / FAIL / N/A — implementation not requested | |

## Execution Summary

- Changed files: paths / N/A — implementation not requested
- New files: paths / N/A — none created
- Commands or checks run:
- Verification result:
- Validation result:
- Skipped checks: none / check and reason
- Residual risks: none / details
- Sizing accuracy: right / over-sized / under-sized — reason
- Next recommendation:
- Preservation re-check:

## Alignment Note

### Alignment Decision

- Outcome: no_change / update_handoff_only / update_next_task / update_task_scope / update_global_gate
- Reason:
- Required updates:
- Update targets:
- Next recommendation:
- Handoff impact:
- Residual risk:
- Application status: applied / deferred — reason

### Full Handoff

- Initiative and macro-plan or standalone-bootstrap link:
- Current Wave / Scope / Task:
- Current lifecycle status:
- Current rigor level and operation:
- Artifact directory: planning-runs/{slug}
- Last completed action:
- Verification already run:
- Validation evidence:
- Evidence links:
- Open gaps: none / details
- Accepted risks and deferred work: none / details
- Alignment outcome and evidence:
- Handoff freshness: fresh / stale — reason
- Pre-existing dirty state: none observed / paths / unknown — reason
- Preservation boundary:
- New-session read order:
  1. `planning-runs/{slug}/lightweight.md`
  2. Linked macro context or the `Task Plan` standalone bootstrap
  3. Changed files and cited evidence as needed
- Do next:
- Do not:
- Resume action:
- Concrete resume target:
- Handoff decision: handoff_ready / handoff_incomplete — reason
```

## Level 3 Protocol Payload

Resolve `{slug}` and `artifact_dir` before invoking the bundled kernel.

```yaml
protocol_version: level-3-protocol-v1
mode: plan_only | execute | resume
stored_run_mode: plan_only | execute  # required only when mode is resume
artifact_dir: planning-runs/{slug}
source_goal: "{faithful user goal}"
validation_sources:
  - "{supplied scenario or criterion}"
completion_owner: development-harness
task_identity: "{stable identity when available}"
review_preference: "{fresh task or human; optional and not approval evidence}"
resume_instruction: "{current resume request; resume only}"
```

For a new run, write `validation_sources: []` when no source was supplied and omit `stored_run_mode`. For resume, keep `mode: resume`, first require state `completion_owner: development-harness`, copy its immutable `run_mode` into `stored_run_mode`, and copy its stored source goal, normalized validation sources, and identity into the payload; record the current continuation request only as `resume_instruction`. A different stored owner returns `migration_required` without writes. Omit optional fields rather than leaving them blank.

## Level 3 Rigor Sizing

Calculate and retain this sizing before kernel invocation, but do not create the directory or file yet. Write `planning-runs/{slug}/rigor-sizing.md` only after the kernel establishes `run-state.md` in that exact directory. If the kernel cannot establish state, report the sizing in the response and leave the reserved path empty.

```markdown
# Rigor Sizing: {slug}

- Artifact schema: development-harness/v1
- Protocol version: level-3-protocol-v1
- Operation: plan_only / execute / resume
- Artifact directory: planning-runs/{slug}

## Context

- Initiative / macro-plan source:
- Current Wave / Scope / Task:
- Wave goal:
- Wave exit gate:
- Source goal:
- Validation sources: [] / list

## R1-R6

| Axis | Score | Evidence-based reason |
|---|---:|---|
| R1 Effort and size | 0/1 | |
| R2 Complexity | 0/1 | |
| R3 Uncertainty | 0/1 | |
| R4 Risk and blast radius | 0/1 | |
| R5 Validation need | 0/1 | |
| R6 Handoff need | 0/1 | |

- Measured score:
- Base level:
- Forced floor and reason:
- Selected level: Level 3
- Downgrade: no
```

## Level 3 Alignment Review

Write or update `planning-runs/{slug}/alignment-review.md` after a stable kernel return.

```markdown
# Alignment Review: {slug}

- Artifact schema: development-harness/v1
- Kernel status: plan_ready / kernel_complete / review_required / validation_incomplete / migration_required / blocked
- Outcome: no_change / update_handoff_only / update_next_task / update_task_scope / update_global_gate
- Reason:
- Required updates:
- Update targets:
- Next recommendation:
- Handoff impact:
- Residual risk:
- Gap closure status: none needed / closed / gap remains — link
- Application status: applied / deferred — reason
- Evidence links:
```

## Level 3 Full Handoff

Write `planning-runs/{slug}/handoff.md` after the alignment review.

```markdown
# Development Handoff: {slug}

- Artifact schema: development-harness/v1
- Protocol version: level-3-protocol-v1
- Initiative and macro-plan or standalone-bootstrap link:
- Current Wave / Scope / Task:
- Kernel status:
- Harness status: plan_ready / alignment_required / handoff_incomplete / review_required / validation_incomplete / migration_required / blocked / complete
- Current rigor level: Level 3
- Operation: plan_only / execute / resume
- Artifact directory: planning-runs/{slug}
- Last completed action:

## Evidence

- Verification already run: results and links / N/A — implementation not requested
- Validation evidence: results and links
- Review evidence: derived mode, reviewer context, reviewed artifact digests
- Pending product write: none / operation and reconciliation action
- Other evidence links:
- Open gaps: none / details and links
- Accepted risks and deferred work: none / details
- Alignment outcome and evidence:

## Preservation

- Pre-existing dirty state: none observed / paths / unknown — reason
- Preservation boundary:
- Handoff freshness: fresh / stale — reason

## New-Session Read Order

1. `planning-runs/{slug}/handoff.md`
2. `planning-runs/{slug}/rigor-sizing.md`
3. `planning-runs/{slug}/run-state.md`
4. Current plan and validation artifacts named in `run-state.md`
5. Current verification and execution review when present
6. `planning-runs/{slug}/alignment-review.md`
7. Changed files and cited evidence as needed

## Resume Contract

- Do next:
- Do not:
- Resume action:
- Concrete resume target:
- Handoff decision: handoff_ready / handoff_incomplete — reason
```
