# Validated Plan Artifact Templates v1

These templates instantiate `workflow.md`; they never override it. Replace every placeholder with evidence or a workflow-permitted non-applicability reason.

## Table Of Contents

- [Protocol Envelope](#protocol-envelope)
- [Run State](#run-state)
- [Baseline Manifest](#baseline-manifest)
- [Clarify Result](#clarify-result)
- [Plan](#plan)
- [Validation](#validation)
- [Meta Evaluation](#meta-evaluation)
- [Plan v1 Review](#plan-v1-review)
- [Review Handoff](#review-handoff)
- [Review Result](#review-result)
- [Verification Result](#verification-result)
- [Execution Manifest](#execution-manifest)
- [Execution Review](#execution-review)
- [Gap Plan And Result](#gap-plan-and-result)

## Protocol Envelope

```yaml
protocol_version: level-3-protocol-v1
mode: plan_only | execute | resume
stored_run_mode: plan_only | execute  # required only when mode is resume
artifact_dir: planning-runs/{slug}
source_goal: "{faithful current goal}"
validation_sources:
  - "{supplied scenario or acceptance source}"
completion_owner: validated-plan | development-harness
task_identity: "{stable identity when supplied}"
review_preference: "{fresh task or human; optional and not approval evidence}"
resume_instruction: "{current resume request; resume only}"
```

For a new run, use `validation_sources: []` when none were supplied, omit `stored_run_mode`, and let the workflow generate any omitted identity. For resume, keep `mode: resume`, first read state, then copy the stored source goal, normalized validation sources, task identity, owner, and immutable run mode into `stored_run_mode`. Record the current request only as `resume_instruction`; omit optional fields rather than leaving them blank.

## Run State

Write `run-state.md` before every other run artifact.

```markdown
# Run State: {slug}

- artifact_schema: validated-plan/v1
- protocol_version: level-3-protocol-v1
- schema_version: 1
- run_id:
- task_identity:
- run_mode: plan_only | execute
- last_invocation_mode: plan_only | execute | resume
- resume_instruction: none / current continuation request
- status:
- next_action:
- next_action_prerequisites: [] / list
- workspace_root: {canonical absolute path recorded as run evidence}
- artifact_dir: planning-runs/{slug}
- artifact_directory_pre_state: absent | existing-compatible-resume
- artifact_container_ancestors: [] / missing workspace-relative ancestors only; never include artifact_dir itself
- source_goal:
- source_goal_sha256:
- validation_sources: [] / normalized list
- validation_sources_sha256:
- completion_owner: validated-plan | development-harness
- author_context:
- author_context_source: host task/session id | human identity | unavailable
- derived_review_mode: unreviewed | same_session_degraded | independent
- review_result: none / review-result.md
- reviewed_plan_v2_sha256: none / digest
- reviewed_validation_v2_sha256: none / digest
- reviewed_meta_v2_sha256: none / digest
- completed_artifacts: [] / list

## Baseline And Preservation

- repository_state: non_git | unborn_git | clean_git | dirty_git
- baseline_manifest: baseline-manifest.md
- baseline_manifest_sha256:
- baseline_scope: complete | approved_bounded
- preservation_boundary:
- authorized_dirty_overlaps: [] / path, disclosure, authority, pre-state evidence
- final_preservation_result: pending | PASS | FAIL

## Pending Write

- operation_id: none / id
- path: none / workspace-relative path
- plan_or_gap_step: none / id
- operation: none | create | modify | delete
- pre_state: none | absent | regular | symlink
- pre_sha256_or_target: none / digest or symlink target
- authority_evidence: none / exact authority
- intended_change: none / description
- acceptance_evidence: none / expected evidence
- ledger_state: none | pending | applied | verified

## Touched-File Ledger

| Operation id | Path | Step | Operation | Ownership before | Pre digest/target | Authority | State | Post digest/target | Evidence |
|---|---|---|---|---|---|---|---|---|---|
| | | | create/modify/delete | absent/clean/authorized_dirty | | | pending/applied/verified | | |

## Attempt Log

| Failure key or signature | Ordinal | Stage | Proposed repair | Before evidence | Outcome | After evidence |
|---|---:|---|---|---|---|---|
| | 1/2 | validation/meta/execution | | | PASS/FAIL | |

## Current Evidence

- verification_summary:
- validation_summary:
- calibration_summary:
- artifact_acceptance_summary:
- open_gaps: [] / list
- blocker: none / details
- blocked_return_status: none / valid status
- blocked_return_next_action: none / valid next action
```

The state tuple must match the closed table in `workflow.md`. Do not put prose or an invented token in `status` or `next_action`.

The first persisted tuple is `initializing + write_baseline`. After `baseline-manifest.md` is complete and its digest is recorded, use `clarifying + write_clarify`; after `clarify-result.md`, use `planning + write_plan_v1`.

Compute source, validation-source, and run-id digests using the exact normalized UTF-8 and zero-byte serialization in `workflow.md`; newline-delimited or JSON serialization is not equivalent.

## Baseline Manifest

```markdown
# Baseline Manifest: {slug}

- hash_algorithm: SHA-256
- workspace_root:
- artifact_directory_excluded:
- permitted_new_artifact_containers: [] / workspace-relative absent ancestors only; never artifact_directory_excluded itself
- repository_state:
- baseline_scope: complete | approved_bounded
- bounded_scope_authority: N/A — complete / exact approval
- excluded_paths: [] / path and reason
- captured_at_transition: initializing + write_baseline

## Pre-Run Inventory

| Path | Type | Size | Pre digest or symlink target | Scope class | Planned ownership |
|---|---|---:|---|---|---|
| | regular/directory/symlink | | | intended_target/out_of_scope/pre_existing_change | user/task-after-approved-write |

## Git State When Applicable

- pre_existing_staged: [] / paths
- pre_existing_modified: [] / paths
- pre_existing_untracked: [] / paths

## Final Preservation Comparison

| Path | Post type | Post digest or target | Verdict | Explanation |
|---|---|---|---|---|
| | | | PASS/FAIL | |

- Unexplained additions outside artifact directory: [] / list
- Artifact-container ancestors: [] / path, pre-state absent, post-state directory, only selected run branch present, PASS/FAIL
- Unexplained removals outside artifact directory: [] / list
- Overall preservation: pending | PASS | FAIL
```

## Clarify Result

```markdown
# Clarify Result: {slug}

## Goal

## Reason

## Success Criteria

-

## Constraints And Authority

-

## Assumptions

-

## Current State

## Validation Sources

- Supplied sources: [] / list
- Derived source goal:
```

## Plan

Use this shape for both versions. Plan v2 also completes the changelog and final checklist.

```markdown
# Plan v1 | Plan v2: {slug}

## Execution Context

- Goal:
- Reason:
- Success criteria:
- Constraints:
- Run mode:
- Workspace root:
- Artifact directory:
- Baseline manifest:
- Preservation boundary:
- Authorized dirty overlaps:

## Core Difficulty

## Analysis Framework

- Inputs:
- Constraints:
- Decision rules:
- Priority or scoring:
- Tie-breakers:
- Outputs:
- Evidence traceability:

## Steps

### Step 1 [Core | Shell | Check] — {name}

- Action:
- Output:
- Target paths:
- Required authority:
- Acceptance criterion:
- Expected evidence:
- Preservation check:

## Verification Plan

| Check | Expected | Evidence target | Applicable-skip rule |
|---|---|---|---|
| | | | |

## Validation Evidence Plan

| Criterion | Source | Evidence target |
|---|---|---|
| | | |

## Changelog From v1

- N/A for Plan v1

## Final Execution Checklist

- [ ] Every step has a tag, output, target, authority, acceptance, and evidence.
- [ ] Every product path maps to a two-phase ledger operation.
- [ ] Preservation and authorized overlaps are explicit.
- [ ] Every verification and result criterion has an evidence path.
```

## Validation

Use 3-7 real result criteria. Validation v2 adds exactly five calibration fixtures per criterion.

```markdown
# Validation v1 | Validation v2: {slug}

## Structure Gates

- S-1 Tags: PASS / FAIL — evidence
- S-2 Core count: PASS / FAIL — count
- S-3 Core framework: PASS / FAIL — evidence
- Structure summary: PASS / FAIL

## Requirement Coverage

| Requirement or constraint | Criterion |
|---|---|
| | |

## Result Criteria

### Criterion 1 — {name}

- Definition:
- Threshold:
- Source requirement:
- Required evidence:
- Boundary rule:
- Applicability:

#### Calibration Fixtures — Validation v2 only

| Fixture | Kind | Scenario | Expected judgment | Actual judgment | Match |
|---|---|---|---|---|---|
| C1-1 | pass | | PASS | | yes/no |
| C1-2 | pass | | PASS | | yes/no |
| C1-3 | boundary | | PASS/FAIL | | yes/no |
| C1-4 | fail | | FAIL | | yes/no |
| C1-5 | fail | | FAIL | | yes/no |

## Calibration Summary — Validation v2 only

- Expected outcomes matched: {matched}/{criteria times 5}
```

## Meta Evaluation

```markdown
# Meta Evaluation v1 | v2: {slug}

| Item | Verdict | Evidence | Required repair | Attempt-log key |
|---|---|---|---|---|
| Prerequisite | PASS/FAIL | | | |
| Coverage | PASS/FAIL | | | |
| Redundancy and documented gates | PASS/FAIL | | | |
| Judgment clarity | PASS/FAIL | | | |
| Evidence feasibility | PASS/FAIL | | | |
| Boundary behavior | PASS/FAIL | | | |
| Discrimination | PASS/FAIL | | | |
| Framework portability | PASS/FAIL | | | |
| Improvement detection | PASS/FAIL/deferred in v1 | | | |

- Decision: PASS | repair_and_recheck | validation_incomplete
- Attempt-log rows: links or quoted keys/ordinals
```

## Plan v1 Review

```markdown
# Plan v1 Review: {slug}

- reviewer_lane: separated same-session critic
- author_context:
- author_context_source:

## Core And Structure

- Tag and Core existence: PASS/FAIL
- Inputs and constraints: PASS/FAIL
- Decision and priority rules: PASS/FAIL
- Tie-breakers: PASS/FAIL
- Traceability: PASS/FAIL

## Readiness

| Criterion | Plan step | Output and target | Acceptance | Evidence path | Authority and preservation | Verdict | Finding |
|---|---|---|---|---|---|---|---|
| | | | | | | PASS/FAIL | |

- Criteria ready: {passed}/{total}
- Calibration score: {matched}/{fixtures} — evaluator calibration only
- Decision: PASS | repair_required
```

## Review Handoff

```markdown
# Independent Review Handoff: {slug}

- artifact_schema: validated-plan-review-handoff/v1
- task_identity:
- author_context:
- author_context_source:
- destination: planning-runs/{slug}/review-result.md
- resume_action: import_review_result
- review_status: required

## Digests To Review

| Artifact | SHA-256 |
|---|---|
| plan-v2.md | |
| validation-v2.md | |
| meta-evaluation-v2.md | |

## Read Order

1. review-handoff.md
2. clarify-result.md
3. plan-v2.md
4. validation-v2.md
5. meta-evaluation-v2.md
6. baseline-manifest.md

## Exact Reviewer Prompt

Review the listed artifacts in a fresh task or as a human reviewer. Record a verifiable reviewer context and compare it with the author context/source. Do not edit Plan, Validation, meta, baseline, or product files. Compute current SHA-256 digests, evaluate every checklist row without assuming the intended verdict, and write only the Review Result schema to the destination path. PASS is allowed only when every row passes, all digests match, and context separation is evidenced.

## Required Checklist

- Every Plan step output and target is precise.
- Every acceptance and evidence path is executable and sufficient.
- Verification covers changed behavior and regressions.
- Validation criteria cover each source goal and constraint.
- Preservation baseline and overlap authority are sufficient.
- No step exceeds user authority.
- Plan and validation digests match the bytes reviewed.

## Degraded Same-Session Findings

- review_mode: same_session_degraded
- findings: [] / list
- approval_claimed: no

## Required Output Schema

# Independent Review Result: {slug}

- artifact_schema: validated-plan-review-result/v1
- task_identity:
- author_context:
- author_context_source:
- reviewer_context:
- reviewer_context_source: host task id | human identity | other verifiable source
- context_is_distinct: yes/no — evidence
- product_or_plan_files_edited: no / details

## Digest Verification

| Artifact | Expected SHA-256 | Observed SHA-256 | Match |
|---|---|---|---|
| plan-v2.md | | | yes/no |
| validation-v2.md | | | yes/no |
| meta-evaluation-v2.md | | | yes/no |

## Review Checklist

| Review item | Verdict | Evidence | Finding |
|---|---|---|---|
| Every step output and target | PASS/FAIL | | |
| Every acceptance and evidence path | PASS/FAIL | | |
| Verification and regressions | PASS/FAIL | | |
| Validation coverage and thresholds | PASS/FAIL | | |
| Preservation and overlap authority | PASS/FAIL | | |
| User-authority boundary | PASS/FAIL | | |

- Final decision: PASS | FAIL
- Required repairs: none / list
```

## Review Result

Only a fresh task or human reviewer writes this file. The `Required Output Schema` embedded in `review-handoff.md` is authoritative and makes the handoff self-contained; do not rely on the reviewer having this skill or templates file installed.

## Verification Result

```markdown
# Verification Result: {slug}

| Check or observation | Expected | Actual | Verdict | Evidence |
|---|---|---|---|---|
| | | | PASS/FAIL | |

- Skipped checks: none / check and reason
- Overall verification: PASS/FAIL
- Residual verification risk:
```

## Execution Manifest

Build this from finalized ledger operations and direct inspection.

```markdown
# Execution Manifest: {slug}

## Changed Files

| Operation id | Path | Operation | Pre digest/target | Post digest/target | Plan step | Ledger state | Observed result |
|---|---|---|---|---|---|---|---|
| | | | | | | verified | |

## Plan-Step Mapping

| Plan step | Expected output | Actual path | Status |
|---|---|---|---|
| | | | done/partial/not_done |

## Preservation Check

- Baseline comparison: PASS/FAIL — link
- Out-of-scope paths unchanged: PASS/FAIL — evidence
- Authorized overlaps: [] / paths and evidence
- Pending write: none / details
- Unauthorized stage/commit/publish/revert/clean/delete actions: none / details
```

## Execution Review

```markdown
# Execution Review: {slug}

## Artifact Acceptance

| Real result criterion | Verdict | Direct evidence | Gap |
|---|---|---|---|
| | PASS/FAIL | | none/details |

- Criteria passed: {passed}/{total}
- Calibration score: {matched}/{fixtures} — evaluator calibration only
- Verification result: PASS/FAIL — link
- Preservation result: PASS/FAIL — link
- Pending write: none / details
- Open gaps: [] / list
- Decision: kernel_ready | gap_closure | blocked
```

## Gap Plan And Result

```markdown
# Gap Plan: {slug}

| Gap | Type | Failure key | Next ordinal | Minimal repair | Paths | Checks to rerun | Acceptance |
|---|---|---|---:|---|---|---|---|
| | implementation/verification/validation/evidence/external | | 1/2 | | | | |
```

```markdown
# Gap Result: {slug}

| Failure key | Ordinal | Repair | Ledger operations | Verification rerun | Validation rerun | Preservation | Result |
|---|---:|---|---|---|---|---|---|
| | 1/2 | | | PASS/FAIL | PASS/FAIL | PASS/FAIL | closed/open |

- Remaining gaps:
- Repeated signature decision: continue / blocked after second failure
- Next status and action:
```
