# Validated Plan Workflow v1

This file is the authoritative operating contract for `validated-plan`. If the entry point or a template conflicts with this file, follow this file and report the drift.

## Table Of Contents

- [1. Protocol And Ownership](#1-protocol-and-ownership)
- [2. Modes State Machine And Completion](#2-modes-state-machine-and-completion)
- [3. Preflight](#3-preflight)
- [4. State Resume And Two-Phase Writes](#4-state-resume-and-two-phase-writes)
- [5. Roles And Review Integrity](#5-roles-and-review-integrity)
- [6. Step 0 Clarify](#6-step-0-clarify)
- [7. Steps 1-6 Plan And Validation](#7-steps-1-6-plan-and-validation)
- [8. Planning-Only Finish](#8-planning-only-finish)
- [9. Steps 7-10 Execution And Gap Closure](#9-steps-7-10-execution-and-gap-closure)
- [10. Failure Retry And Reporting](#10-failure-retry-and-reporting)

## 1. Protocol And Ownership

Use artifact schema `validated-plan/v1`, schema version `1`, and protocol `level-3-protocol-v1`.

Normalize every invocation before writing artifacts:

| Field | Required value |
|---|---|
| `protocol_version` | `level-3-protocol-v1` |
| `mode` | `plan_only`, `execute`, or `resume` |
| `stored_run_mode` | Resume only: exact `plan_only` or `execute` value loaded from state |
| `artifact_dir` | Workspace-relative path; default `planning-runs/{slug}` |
| `source_goal` | New run: faithful current user goal. Resume: exact stored goal loaded from state |
| `validation_sources` | New run: supplied scenarios or criteria, or `[]`. Resume: exact stored normalized list |
| `completion_owner` | `validated-plan` for a direct new run or the calling harness |

`task_identity`, `review_preference`, and `resume_instruction` are optional. `stored_run_mode` is conditionally required when `mode: resume` and forbidden for a new run. `review_preference` may request a review path but is never approval evidence. `resume_instruction` records the current request to continue and never replaces the stored source goal. Do not accept `review_mode` as caller input.

For a new run, external `mode` becomes immutable `run_mode` and must be `plan_only` or `execute`. `execute` requires current explicit implementation authority. For `resume`, keep envelope `mode: resume`, read `run-state.md` without writing first, copy its immutable `run_mode` into envelope `stored_run_mode`, load `completion_owner`, and compare the current request with the stored identity. Never put the stored value into envelope `mode`, or default or replace either mode field during resume.

For a new run, compute source and validation-source SHA-256 digests with this exact byte contract:

1. Normalize every text value by converting CRLF and CR to LF and removing trailing LF characters; preserve every other character and encode as UTF-8. Reject U+0000 in an input value.
2. `source_goal_sha256` hashes the normalized goal bytes with no terminator.
3. `validation_sources_sha256` hashes the ordered normalized source bytes, adding one zero byte after every source. The empty list hashes zero bytes. Do not sort or deduplicate sources.
4. Lowercase hexadecimal is the only stored digest representation.

If `task_identity` was omitted, set it to `goal-sha256:{first 16 lowercase hex characters of source_goal_sha256}`. Compute the run-id seed as the normalized UTF-8 bytes of `protocol_version`, canonical workspace root, canonical artifact directory, `source_goal_sha256`, and `validation_sources_sha256`, in that order, with one zero byte after every value. Set `run_id` to `{artifact-directory-basename}:{first 16 lowercase hex characters of SHA-256(run-id seed)}`. Persist both before any other run artifact; they are authoritative thereafter.

Construct these byte streams structurally; never form one escaped string. In pseudocode, hash the goal as `SHA256(UTF8(normalized_goal))`, hash validation sources as `SHA256(CONCAT(UTF8(value), BYTE(0) for value in ordered_sources))`, and build the run-id seed with the same `CONCAT(..., BYTE(0))` operation over its five ordered values. An empty validation-source loop emits zero bytes. If a POSIX-style shell is used only as an implementation aid, stream each field separately with `printf '%s\0' "$value"` inside a loop and stream the goal with `printf '%s' "$normalized_goal"`; never store NUL bytes in a shell variable, use input text as the format string, or place `\0` immediately before literal or digest digits in one format string. Feed the stream directly to an available platform SHA-256 implementation. Do not invoke Python, Node.js, Ruby, Perl, or a project language runtime to implement this protocol; those are not plugin dependencies or permitted fallbacks for hashing.

An envelope controls routing only when it is consistent with current user authority. A caller cannot grant broader product-write, deletion, external-write, or publication authority than the user supplied.

This kernel owns:

- `run-state.md`
- `baseline-manifest.md`
- `clarify-result.md`
- `plan-v1.md` and `plan-v2.md`
- `validation-v1.md` and `validation-v2.md`
- `meta-evaluation-v1.md` and `meta-evaluation-v2.md`
- `plan-v1-review.md`
- `review-handoff.md` and `review-result.md`
- `verification-result.md`
- `execution-manifest.md` and `execution-review.md`
- `gap-plan.md` and `gap-result.md` when gaps exist

When another skill owns completion, do not create or rewrite its sizing, alignment, or handoff artifacts.

## 2. Modes State Machine And Completion

`run_mode` is immutable:

- `plan_only`: create an independently reviewable execution plan without product changes.
- `execute`: plan, obtain independent Plan approval, implement, verify, validate, and close gaps.

`invocation_mode` is the current call: `plan_only`, `execute`, or `resume`. A `resume` continues the stored `run_mode`; it never promotes a planning-only run into execution. To implement a prior planning-only result, start a new `execute` run in a new artifact directory and cite the prior Plan as an input.

Use only these status values:

```text
initializing
clarifying
planning
plan_ready
executing
verifying
reviewing
gap_closure
kernel_complete
review_required
validation_incomplete
migration_required
blocked
complete
```

Use only the following `next_action` values and tuples. Every prerequisite must be directly evidenced before the transition.

| Status | Allowed next action | Required prerequisite or transition |
|---|---|---|
| `initializing` | `write_baseline` | Envelope, containment, authority, identity, and baseline scope decision recorded |
| `clarifying` | `write_clarify` | Baseline manifest complete and its digest recorded |
| `planning` | `write_plan_v1` | `clarify-result.md` complete |
| `planning` | `write_validation_v1` | `plan-v1.md` complete |
| `planning` | `write_meta_v1` | `validation-v1.md` complete |
| `planning` | `write_validation_v2` | v1 meta findings recorded |
| `planning` | `write_meta_v2` | `validation-v2.md` complete |
| `planning` | `write_plan_v1_review` | v2 meta gate PASS |
| `planning` | `write_plan_v2` | v1 Plan review complete |
| `planning` | `prepare_review_handoff` | Plan v2 and Validation v2 digests recorded |
| `review_required` | `import_review_result` | Review handoff exists; no trusted PASS is present |
| `plan_ready` | `none` | `run_mode: plan_only` and independent review PASS |
| `executing` | `begin_product_write` | `run_mode: execute`, independent review PASS, no pending write |
| `executing` | `write_verification` | All Plan writes finalized; no pending write |
| `verifying` | `write_execution_review` | Verification result complete |
| `reviewing` | `write_gap_plan` | At least one real criterion or check failed |
| `reviewing` | `finalize` | Verification and artifact acceptance PASS; no open gap |
| `gap_closure` | `begin_product_write` | Gap Plan approved and no pending write |
| `gap_closure` | `rerun_affected_checks` | Every gap write finalized |
| `kernel_complete` | `none` | Kernel gates passed; another owner controls completion |
| `complete` | `none` | Direct-run completion gates passed |
| `blocked` | `resolve_blocker` | Blocker plus valid return status/action recorded |
| `validation_incomplete` | `none` | Repeated validation failure recorded |
| `migration_required` | `none` | Version or identity incompatibility recorded |

Any unknown status, action, tuple, or missing prerequisite is corrupt state. Stop at `blocked`, preserve all files, and report the exact invalid field. Version, schema, or immutable-identity mismatch is `migration_required`.

`plan_ready` is successful planning, not implementation completion. Direct execution may end `complete` only when all of these are true:

```text
independent Plan v2 review matches current digests
+ verification PASS
+ artifact acceptance N/N PASS
+ baseline preservation PASS
+ required evidence present
+ no pending write
+ no open gap
```

When another skill owns completion, the same kernel gates end `kernel_complete`. Missing independent approval ends `review_required`, never a completion status.

## 3. Preflight

Complete preflight before the first run artifact and before every product-file write.

### 3.1 Intent And Authority

- New `execute` requires explicit current implementation authority.
- Planning-only or ambiguous intent selects `plan_only`.
- `resume` requires an existing artifact directory and state; stored authority remains controlling.
- Do not widen the goal or perform external writes, stage, commit, publish, revert, clean, rename, or delete unless separately authorized for the concrete operation and scope.
- Deletion requires approval naming the target and reason.

### 3.2 Workspace Root And Artifact Containment

Resolve the workspace root in this order: a host-declared workspace root, otherwise the repository top level when available, otherwise the current working directory. Record the canonical path.

Artifact-directory rules:

1. Use `planning-runs/{slug}` by default because workspace policy may reserve product configuration directories.
2. Reject an absolute path, an empty segment, `.` or `..` traversal, or any lexical escape.
3. Resolve the nearest existing parent and every existing path segment. Reject a symlink or canonical path that escapes the workspace root.
4. For a new run, any existing candidate path is occupied and immutable, including an empty directory. Choose `-2`, `-3`, and so on even when its apparent task identity matches. A calling harness may reserve the path in memory, but it must not create the directory or write `rigor-sizing.md` before this kernel establishes `run-state.md`.
5. Only a compatible `resume` may reuse its existing run directory. An existing non-directory candidate is never reusable.
6. If the resolved directory is not writable, return `blocked`; never silently switch locations.

Do not create a missing artifact-container component or the artifact directory until the capability gate in Section 3.3 passes. After it passes, if one or more lexical ancestors of a valid new artifact directory do not yet exist, artifact allocation may create only those missing directories immediately before `run-state.md`. Starting at the validated nearest existing parent, create exactly one component at a time with a no-follow/no-reparse operation that fails when the component already exists; do not use one recursive parents operation for several components. Immediately inspect and canonically revalidate the new component before descending. If creation reports that the component now exists, treat it as untrusted and rerun the full symlink, junction, reparse-point, and containment checks before continuing; block on ambiguity. Record each missing ancestor with pre-state `absent` and role `artifact_container` in the initial state and baseline. Record the final selected directory separately as `artifact_directory_pre_state: absent`; never include the artifact directory itself in `artifact_container_ancestors`. Existing ancestors and all of their pre-existing contents remain in the preservation baseline. A newly created container may contain only the selected artifact-directory subtree; any sibling entry or non-directory replacement is an unexplained addition. These directories are artifact infrastructure, not product writes, and `run-state.md` remains the first run file.

### 3.3 Capability Detection

Perform this capability gate before creating an artifact-container component, artifact directory, or run artifact. Record but do not require optional delegation, Git, network services, or a separate language runtime. A fresh independent task or a human reviewer may provide independent review. A host-native or standard system SHA-256 capability that accepts the exact byte streams in Section 1 is required for run identity, baseline, and review evidence. Do not substitute Python, Node.js, Ruby, Perl, or the project's runtime for missing protocol mechanics. If that SHA-256 or exact-byte-stream capability is unavailable, report `blocked` without creating or changing any run artifact or artifact directory. On resume, perform the capability check read-only after locating state and return `blocked` without a write when it fails.

### 3.4 Baseline And Existing Changes

Create `run-state.md` first with `initializing + write_baseline`, then create `baseline-manifest.md` before other run artifacts. After its digest is stored, transition to `clarifying + write_clarify`. Exclude only the canonical artifact-directory subtree from content hashing. Record any absent-and-created artifact-container ancestors separately as permitted directory additions; do not exclude or forgive their pre-existing contents. On resume at `initializing + write_baseline`, finish or recreate this kernel-owned manifest from the current pre-product-write workspace; no product operation is permitted before that transition completes.

Use SHA-256 over exact file bytes. Record path, type, size, digest or symlink target, scope class, and intended ownership.

- In Git, inventory every pre-existing staged, modified, and untracked path plus every intended target. Hash all regular files in that set.
- In non-Git or unborn Git, inventory and hash every existing workspace file outside the artifact directory. If the workspace is too large, obtain a user-approved bounded preservation scope before execution and record excluded paths and risk. Without a complete or approved bounded baseline, execution is `blocked`.
- Treat every existing path as user-owned until the Plan and explicit authority assign a task write.
- Preserve all out-of-scope paths. An in-scope pre-existing changed path requires disclosure, explicit overlap approval, and pre-state evidence before a write.
- `unknown` baseline evidence never supports execution completion.

Recompute the same inventory at planning finish and execution finish. Any unexplained out-of-scope addition, removal, type change, symlink change, or digest change is a preservation failure. A recorded artifact-container ancestor passes only when it is still a directory, its pre-state was absent, and it contains no entry outside the selected artifact-directory branch. The final comparison must be the last action that can affect bytes outside the artifact directory. Atomic finalization of kernel-owned state inside the artifact directory may follow; any later action that may write elsewhere invalidates PASS and requires a new comparison.

## 4. State Resume And Two-Phase Writes

Create `run-state.md` before every other run artifact and update it after each material transition. State must preserve:

- artifact schema, protocol, schema version, run id, and task identity;
- immutable `run_mode`, completion owner, source goal and digest, validation sources and digest;
- last invocation mode, status, next action, and prerequisites;
- canonical workspace root and artifact directory;
- author context, derived review mode, reviewed digests, and review result;
- baseline manifest digest and preservation boundary;
- pending write, touched-file ledger, completed artifacts, attempt log, gaps, and blocker return tuple.

### 4.1 Resume Compatibility

For `resume`, compare all of these with state before any write:

- `artifact_schema`, `protocol_version`, and `schema_version`;
- `run_id` and `task_identity`;
- stored `run_mode` and `completion_owner`;
- exact source goal plus its digest;
- normalized validation sources plus their digest;
- canonical workspace root and artifact directory;
- current status, next action, and its required prerequisites.

A direct resume keeps invocation `mode: resume` and loads owner, `stored_run_mode`, source goal, validation sources, task identity, and run id from state; it never applies new-run defaults. A harness must copy the stored run mode into `stored_run_mode`, and copy the stored goal and stored normalized sources into its resume envelope after reading state. Record the user's current “resume” wording separately as `resume_instruction`. A caller-supplied owner and `stored_run_mode` must match state. Any requested semantic change to the goal, source set, workspace, or authority must use a new run rather than overwrite this one.

Read in this order:

1. `run-state.md`
2. `baseline-manifest.md`
3. current Plan and Validation artifacts named by state
4. `review-handoff.md` and `review-result.md` when present
5. verification and execution review when present
6. gap artifacts and attempt log when present
7. ledger paths needed for the recorded next action

Resume from a valid `next_action`, never conversational memory.

### 4.2 Two-Phase Product Writes

The touched-file ledger is authoritative. Before each product write, persist one `pending` operation with:

- unique operation id;
- path and Plan or Gap step;
- operation: create, modify, or approved delete;
- pre-state, SHA-256 digest or absence, and overlap authority;
- intended change and acceptance evidence;
- ledger state `pending`.

Immediately before persisting that operation and again before the product write, validate the target independently of the artifact-directory check:

1. Require a workspace-relative path with no empty, `.`, or `..` segment and no lexical escape.
2. Resolve the nearest existing parent and inspect every existing segment. Reject any canonical escape, symbolic link, junction, reparse point, or equivalent indirection in the parent chain.
3. Never follow an existing final-path symlink for `modify`. Changing a symlink itself requires a separately authorized `delete` that records its link target, followed by a new `create`; neither operation may read from or write through the link target.
4. Create missing parent directories only as separately planned and ledgered `create` operations beneath a validated existing parent.
5. If containment changes between the pending-state write and the product write, stop `blocked`; do not race, follow, or replace the path.

Only after that state write may the product write occur. Immediately afterward, inspect the path, record its post-state and digest, and change the ledger state to `applied`, then `verified` after its step acceptance passes. Clear `pending_write` only after finalization. Multi-file work uses one pending record at a time.

On resume, reconcile a pending operation before any other transition:

1. If current state matches the recorded pre-state, the product write did not take effect; retain or safely retry the recorded action.
2. If current state differs, treat it as a possibly interrupted write. Compare it with the intended operation and acceptance rule.
3. If it matches the intended result, finalize the ledger with evidence.
4. If ownership or intent cannot be proven, stop `blocked`; do not overwrite, revert, delete, or guess.

Build manifests from this ledger and direct inspection, never from an assumed commit range.

A native two-path rename is not a supported pending operation in schema v1. Model a move only as (1) a destination `create` whose absent pre-state and intended digest are verified, followed by (2) a separately authorized source `delete` naming the source and reason. If the destination exists, deletion authority is missing, or those two steps would not preserve required semantics, stop `blocked` and request a revised Plan or authority.

### 4.3 Retry Attempt Log

Before each validation repair or execution-gap retry, append an attempt row: stable failure key or error signature, ordinal, stage, proposed repair, evidence before, outcome, and evidence after. A second failure with the same key is terminal for the current plan: return `validation_incomplete` for validation/meta failure or `blocked` for execution failure. Do not try a third variation without a new Plan or user decision.

## 5. Roles And Review Integrity

Roles are responsibilities, not external packages:

- Planner authors Plans and repairs.
- Critic evaluates validation or Plan readiness without product edits.
- Architect evaluates whether validation criteria discriminate correctly.
- Executor performs only approved writes through the two-phase ledger.
- Reviewer independently approves the exact Plan and Validation bytes.

Record a host-provided author task/session identifier and its source when available. A generic label such as `current-session` is not independent-context evidence. Review is `independent` only when all conditions hold:

1. `review-result.md` identifies a fresh task or human context different from the author context.
2. It records the exact paths and SHA-256 digests of `plan-v2.md`, `validation-v2.md`, and `meta-evaluation-v2.md`.
3. Those digests still match current bytes at import and before execution.
4. It checks every Plan-step output, target, acceptance criterion, evidence path, verification path, validation criterion, preservation boundary, and authority boundary.
5. Every applicable row is PASS and the final decision is PASS.

Review mode is derived from that evidence. It is never accepted from an invocation. Any Plan, Validation, or meta artifact change invalidates the result and requires a new digest and review.

When independent review is unavailable, perform a separated same-session critique for findings, record `same_session_degraded`, write `review-handoff.md`, and return `review_required`. The handoff must contain:

- author context and task identity;
- exact artifact read order and current digests;
- an exact fresh-task or human-review prompt that reveals no intended verdict;
- the full review checklist;
- required destination `review-result.md`;
- instruction not to edit Plan or product files;
- resume action `import_review_result`.

An imported result with stale digests, the same context, incomplete rows, or an asserted-but-unproven identity is not approval. Preserve it as evidence, return `review_required`, and create a corrected handoff if needed.

If a read-only role changes a product file, record the path and evidence, stop `blocked`, and request a safe recovery decision. Never conceal or automatically revert it.

## 6. Step 0 Clarify

Evaluate Goal, Reason, Success Criteria, and Constraints. Ask at most three blocking questions at once. Use a safe assumption only when it does not change scope, authority, or success meaning; record it.

Inspect the current workspace. At `clarifying + write_clarify`, write `clarify-result.md` with those four fields, assumptions, current state, and supplied validation sources. Transition to `planning + write_plan_v1`.

## 7. Steps 1-6 Plan And Validation

### Step 1 — Plan v1

Write `plan-v1.md`. Identify the core difficulty. Tag every step `[Core]`, `[Shell]`, or `[Check]` and require at least one Core step.

A Core framework states inputs, constraints, decision rules, priority or scoring, tie-breakers, outputs, and evidence traceability. Each Plan step names action, output, target paths, acceptance criterion, evidence, and required write authority.

### Step 2 — Validation v1

Write `validation-v1.md` with structure gates and 3-7 real result criteria. Each criterion contains definition, threshold, source requirement, evidence, boundary rule, and applicability. Cover every clarified requirement without inventing unsupported goals.

If tags, Core existence, or Core framework structure fails, repair the Plan before judging result criteria.

### Step 3 — Meta Evaluation v1

Write `meta-evaluation-v1.md`. Evaluate Validation v1 for prerequisite handling, coverage, non-redundancy, judgment clarity, evidence feasibility, boundary behavior, discrimination, and framework portability. Improvement detection is deferred until v2 exists.

### Step 4 — Validation v2 And Calibration

Write `validation-v2.md`, repairing all v1 findings. Add exactly five evaluator fixtures per criterion: two clear pass, one boundary, and two clear fail. Apply criterion text to each fixture and record matched outcomes. Calibration tests the evaluator, never the real product.

Write `meta-evaluation-v2.md`. Log every repair attempt by failed item. All applicable meta items and calibration expectations must pass. The same item failing twice returns `validation_incomplete`.

### Step 5 — Plan v1 Review

Write `plan-v1-review.md`. Review Core/tag integrity, framework quality, real-criterion readiness, verification paths, preservation evidence, and authority boundaries. Record criteria ready/total separately from calibration score.

### Step 6 — Plan v2 And Review Handoff

Write `plan-v2.md`, repairing all Plan v1 findings. Include embedded execution context, tagged steps, outputs, paths, acceptance and evidence, preservation and authority boundaries, verification/validation plans, v1 changelog, and final checklist.

Compute and record current SHA-256 digests for Plan v2, Validation v2, and meta v2. Write `review-handoff.md`. If a valid independent `review-result.md` is returned, import it through the state-machine transition. Do not begin implementation before trusted review PASS.

## 8. Planning-Only Finish

For `run_mode: plan_only`, make no product change and do not create verification, execution, or gap artifacts. Do not run product code, tests, builds, formatters, renderers, package managers, or any command that may create caches or generated output. Inspect their definitions and record the future command instead. A command may run only when its read-only behavior is proven and it cannot write outside the artifact directory.

If any planning-time probe creates or changes a path outside the artifact directory, update the baseline evidence, record the unexpected path, and return `blocked`; do not delete or conceal it without explicit recovery authority.

- Before any planning-only return, recompute the workspace baseline after the last command that could affect bytes outside the artifact directory. Atomic artifact-only state finalization may follow; no later action may touch other workspace paths without invalidating the comparison.
- Independent review PASS: set `plan_ready + none`, and return.
- Independent review unavailable or invalid: set `review_required + import_review_result`.
- Meta gate unresolved: set `validation_incomplete + none`.
- External input, containment, baseline, or permission missing: set `blocked + resolve_blocker` with a valid return tuple.

Return artifact directory, Plan v2, Validation v2, current digests, calibration score, review result, preservation result, and next action.

## 9. Steps 7-10 Execution And Gap Closure

Proceed only for immutable `run_mode: execute`, after trusted review PASS still matches current digests.

### Step 7 — Execute Plan v2

Set `executing + begin_product_write`. For every create, modify, or approved delete, use the two-phase ledger before touching the product path. Represent a requested move only through the schema-v1 create-then-approved-delete rule in Section 4. Check each step acceptance and finalize its operation before starting another.

When all Plan writes are `verified` and no pending write remains, write `execution-manifest.md` from the ledger and direct inspection, then transition to `executing + write_verification`.

### Step 8 — Verify And Validate Execution

Write `verification-result.md` separately. For every planned check record command or observation, expected, actual, PASS/FAIL, skipped checks, and evidence. Configure checks to suppress caches or direct generated output to an authorized isolated path. If that is impossible, include each generated path in the Plan and two-phase ledger before running the check. An applicable skipped check is not PASS.

Write `execution-review.md` by reading every manifest path directly. Apply real result criteria to actual outputs and record criteria passed/total, evidence, and gaps. Keep this separate from calibration. Recompute the baseline and record preservation PASS/FAIL.

### Step 9 — Gap Plan

Classify each gap as implementation, verification, validation, evidence, or external. Write the minimum repair, paths, checks to rerun, and acceptance in `gap-plan.md`. Re-plan instead when scope, criteria, authority, or upper task order changes.

### Step 10 — Repair And Recheck

Log the attempt, set `gap_closure`, and apply repairs through the two-phase ledger. Write `gap-result.md`. Rerun every affected verification check and result criterion, then update verification, manifest, execution review, baseline result, and gaps.

A repeated error signature failing twice returns `blocked`. Earlier PASS evidence does not survive a repair that can affect it.

### Completion Return

- Direct owner and every completion gate PASS: `complete + none`.
- Another completion owner and every kernel gate PASS: `kernel_complete + none`.
- Missing or stale independent approval: `review_required + import_review_result`.
- Any pending write, preservation failure, applicable skipped check, or open gap remains non-complete.

## 10. Failure Retry And Reporting

Never convert incomplete evidence into success.

- `blocked`: missing authority, containment, baseline, external decision, corrupt state, unresolved pending write, preservation failure, or repeated execution failure.
- `validation_incomplete`: a validation or meta item failed twice.
- `migration_required`: protocol, schema, or immutable identity is incompatible.
- `review_required`: fresh digest-bound independent approval is absent.

At every major boundary report status, completed artifact, result, and next action. The final response states invocation mode, immutable run mode, kernel status, artifact directory, derived review mode, reviewed digests, verification, artifact acceptance, calibration, preservation, pending write, gaps, and the concrete resume or handoff action.
