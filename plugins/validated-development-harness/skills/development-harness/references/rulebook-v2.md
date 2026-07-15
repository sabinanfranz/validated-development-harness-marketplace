# Development Harness Rulebook v2

This file is the authoritative contract for `development-harness`. If the entry point, a template, or an example appears to conflict with this file, follow this file and report the drift.

## Table Of Contents

- [1. Invariants And Ownership](#1-invariants-and-ownership)
- [2. Work Unit And Standalone Bootstrap](#2-work-unit-and-standalone-bootstrap)
- [3. Operation And Lifecycle](#3-operation-and-lifecycle)
- [4. R1-R6 Sizing](#4-r1-r6-sizing)
- [5. Level Selection](#5-level-selection)
- [6. Canonical Level Contract](#6-canonical-level-contract)
- [7. Level 3 Protocol v1](#7-level-3-protocol-v1)
- [8. Verification Validation And Evidence](#8-verification-validation-and-evidence)
- [9. Alignment](#9-alignment)
- [10. Handoff And Resume](#10-handoff-and-resume)
- [11. Failure Gap And Completion](#11-failure-gap-and-completion)

## 1. Invariants And Ownership

Use artifact schema `development-harness/v1` and Level 3 protocol `level-3-protocol-v1`.

Apply these invariants:

1. Size the actual current work unit before execution.
2. Apply a forced level as a floor after score mapping.
3. Keep verification, validation, evidence, alignment, and handoff as distinct gates.
4. Preserve the user's existing files and changes. Never infer ownership from a commit boundary alone.
5. Write project artifacts only under the target workspace.
6. Never claim execution completion for a planning-only run.
7. Never leave a required field blank. Write `N/A — <specific reason>` only when this rulebook permits non-applicability.
8. Require no optional capability for Level 0-2. Level 3 requires only the bundled `$validated-plan` skill; that kernel owns its own capability fallbacks.

Artifact ownership is fixed:

| Owner | Artifacts and decisions |
|---|---|
| `development-harness` | Work unit, standalone bootstrap, R1-R6 sizing, selected level, downgrade record, `rigor-sizing.md`, Level 2 `lightweight.md`, `alignment-review.md`, mini handoff, and final `handoff.md` |
| `$validated-plan` | `run-state.md`, `baseline-manifest.md`, clarify result, plan and validation versions, meta evaluations, Plan review, review handoff/result, execution manifest/review, verification result, gap plan/result, and kernel status |

Do not edit a kernel-owned artifact to make a harness gate appear satisfied. Link to it from the harness-owned alignment review or handoff.

## 2. Work Unit And Standalone Bootstrap

Use this object model:

```text
Initiative -> Wave -> optional Scope -> Task -> Evidence
```

- Initiative: the long-running goal.
- Wave: a required capability milestone with a goal and exit gate.
- Scope: an optional independently validatable vertical slice.
- Task: the smallest executable vertical slice.
- Evidence: artifacts or observations proving a gate.

Prefer Task, then Scope, then a small Wave. Select a whole Wave only when the user explicitly requests it or splitting it would invalidate the goal.

When a usable macro plan exists, read it and record its Initiative, current Wave, goal, exit gate, and current Task before sizing.

When no macro plan exists, create a standalone bootstrap before sizing. Derive only what the user's goal supports:

```text
Initiative: a concise restatement of the source goal
Wave: Standalone Wave 1
Wave goal: the coherent capability this run should deliver
Wave exit gate: observable evidence that the capability is ready
Task: the smallest current execution unit
Task scope: included and excluded boundaries
Source goal: the user's request, quoted or faithfully restated
Validation sources: supplied scenarios/criteria, or [] when none were supplied
```

Store the bootstrap without adding another artifact:

- Level 0: include it in the final summary and mini handoff.
- Level 1: include it in the task note or conversation record.
- Level 2: include it under `Task Plan` in `lightweight.md`.
- Level 3: include it under Context in `rigor-sizing.md` and link to that section as the macro-plan source.

For a full handoff, this bootstrap satisfies the macro-context requirement. Do not write a fake external macro-plan path; use the artifact and section that actually contain the bootstrap.

## 3. Operation And Lifecycle

Determine one operation before selecting a level:

| Operation | Meaning | Allowed finish |
|---|---|---|
| `plan_only` | Prepare a decision-complete plan without product changes | `plan_ready`, or a truthful blocker status |
| `execute` | Plan as needed, implement, verify, validate, align, and hand off | `complete`, or a truthful non-complete status |
| `resume` | Continue a compatible recorded run from its next action | Same as the resumed operation |

For Level 0-2 `plan_only`, create the selected level's planning structure and handoff, mark checks that require implementation `N/A — implementation not requested`, make no product changes, and finish `plan_ready`. Do not run product code, tests, builds, formatters, renderers, package managers, or another command that may create caches or generated output; inspect and record the future check instead unless read-only behavior is proven.

For Level 0-2 `resume`, require an existing level record with artifact schema, task identity, workspace root, selected level, underlying operation, status, touched-file ledger, and concrete next action. Compare those fields with the current request and workspace before any write. Missing state returns `blocked`; an incompatible schema, task identity, or workspace returns `migration_required`. Preserve the old record in either case. Resume the recorded level or re-size upward; never silently re-size downward. A Level 0 conversation record counts only when it is available in the current task or supplied by the user.

`resume` never promotes a recorded `plan_only` operation to `execute`. To implement a planning-only result, obtain explicit implementation authority and start a new `execute` run in a new artifact directory, citing the prior planning record as an input. A compatible resume always continues its recorded underlying operation.

Use this harness lifecycle for Level 0-2:

```text
candidate -> ready -> in_progress -> verifying -> validating
          -> alignment_required -> handoff_required -> complete
```

Use `blocked` from any active state when an external dependency or unresolved decision prevents progress. Use `cancelled` only when the user abandons or supersedes the work. Resume from the recorded next action, not from memory.

For Level 3, preserve the kernel status rather than translating it prematurely. Section 7 defines the handshake.

## 4. R1-R6 Sizing

Score each axis 1 when any check applies; otherwise score it 0. Record one evidence-based reason for every axis. The total is 0-6.

### R1 — Effort And Size

- Multiple files, documents, or modules will change.
- Explaining the execution needs at least three concrete steps.
- Implementation and tests or documentation both change.

### R2 — Complexity

- An existing abstraction, schema, interface, API, or contract changes.
- Multiple existing components must be connected or composed.
- Wrong execution order creates material rollback or rework cost.

### R3 — Uncertainty

- Multiple viable approaches exist and the correct choice is unclear.
- A requirement, success criterion, or user expectation remains open.
- A spike, exploration, or dogfood pass is needed before the plan stabilizes.

### R4 — Risk And Blast Radius

- Existing user-facing behavior may change.
- Existing tests, fixtures, documentation, consumers, or downstream work may break because protected behavior or a contract is changing.
- Failure may change macro task order or scope.

A routine update to one targeted deterministic test or snapshot does not by itself check R4 when it only mirrors an explicit, local change and no protected behavior beyond that target can change. If a failing check could reveal broader consumer, contract, or user impact, check R4.

### R5 — Validation Need

- User-facing meaning, experience, or decision quality must be judged.
- A scenario, dogfood pass, benchmark, or acceptance criterion is needed.
- False-pass risk exists: checks can pass while the user goal remains unmet.

### R6 — Handoff Need

- A new session would need recorded context to restore decisions.
- The result affects a later task's entry criteria or priority.
- Missing evidence, risks, or boundaries would cause rework.

Do not count the number of checked statements. Count checked axes.

## 5. Level Selection

Map the measured score first:

| Checked axes | Base level |
|---:|---|
| 0 | Level 0 — Direct |
| 1-2 | Level 1 — Lightweight Plan |
| 3-4 | Level 2 — Verification/Validation |
| 5-6 | Level 3 — Validated Plan |

Then apply the highest forced floor:

- Any R4 or R5 check: minimum Level 2.
- Schema, interface, API, or contract change: minimum Level 2.
- Macro plan or rulebook change: minimum Level 2.
- User-facing behavior change: minimum Level 2.
- Whole-Wave execution: Level 3.
- Complex/Cynefin work: Level 3.
- Failure that may change the upper plan: Level 3.

Use these operational tests:

- Whole-Wave execution means all remaining Tasks in one Wave are executed in one continuous run.
- Complex/Cynefin means the approach cannot be judged without trying it and cause/effect will be clear only in hindsight.
- A Level 0 quick check is a command or direct observation likely to surface an obvious break, such as build, run, render, or re-reading the changed output.

Set `final level = max(base level, forced floor)`.

Permit a one-level downgrade only at a boundary score of exactly 3 or 5, with neither R4 nor R5 checked, and only when all of the following are recorded:

1. A fresh R1-R6 score supports the lower level.
2. No forced floor applies.
3. Verification, validation, and evidence gates remain intact.
4. The downgrade reason appears in alignment.
5. Residual risk and handoff impact are explicit.

Never downgrade from Level 2 or 3 directly to Level 0. Never downgrade more than one level per re-score. When any sizing reason is speculative, retain the higher level.

Re-size upward immediately if execution reveals a previously unchecked R2, R4, or R5 condition. Adopt the higher level's artifacts and gates before continuing; never backfill them only at the end.

### Workspace Safety At Every Level

Run this preflight before any product-file write at Level 0-2. Level 3 delegates the same safety contract to the bundled kernel.

Harness protocol mechanics must use host-native shell/filesystem and standard system SHA-256 capabilities. Do not invoke Python, Node.js, Ruby, Perl, or a project language runtime for sizing, hashing, artifact allocation, state, or handoff generation. A later authorized product execution may use the project's required runtime only for a planned product check or operation. If a required native/system capability is unavailable, report a truthful non-complete status instead of adding a runtime dependency.

1. Resolve the workspace root. If Git is available and the workspace is a repository, record its current changed paths and states. Otherwise record `non-Git` or `unborn-Git`; neither state is an error.
2. Establish a baseline for every known pre-existing changed path. Prefer a content hash plus status when available; otherwise record a readable pre-change snapshot or why stronger evidence is unavailable.
3. Classify intended targets as clean, pre-existing in-scope change, or out-of-scope change. Never infer that an existing change belongs to this run.
4. Preserve every out-of-scope change. Do not overwrite, reformat, stage, commit, revert, delete, or otherwise normalize it.
5. Before touching a pre-existing in-scope change, disclose the overlap and obtain explicit approval covering the named file or clearly bounded path set. Record that authority and pre-change evidence. A generic request to implement the task is not ownership evidence for previously dirty content.
6. Maintain a touched-file ledger for every created, modified, renamed, or explicitly approved deleted path. Record path, prior state, reason, run ownership, and pre/post evidence. Keep it in the final record at Level 0, the task note at Level 1, `lightweight.md` at Level 2, or kernel artifacts at Level 3.
7. After execution, re-check the baseline. Any unexplained out-of-scope difference is a preservation failure and blocks completion. The comparison must be the last action that may write outside the selected artifact directory. Atomic finalization of required harness-owned state inside that directory may follow; any later action that may write elsewhere invalidates the comparison.

Before every Level 0-2 product write, require a workspace-relative target with no empty, `.`, or `..` segment. Resolve the nearest existing parent and inspect every existing segment; reject any canonical escape, symbolic link, junction, reparse point, or equivalent indirection in the parent chain. Never modify through a final-path symlink. Replacing the symlink itself requires explicit authority for a recorded unlink/delete followed by a separately recorded create, and neither action may follow its target. Create missing parents as named ledger operations beneath a validated existing parent. Recheck containment immediately before writing and stop if it changed.

For a new Level 2 run, treat any existing candidate artifact path as occupied, including an empty directory, and choose `-2`, `-3`, and so on. Only a compatible Level 2 resume may reuse its existing run directory; an existing non-directory candidate is never reusable. Record the selected new directory as `artifact_directory_pre_state: absent` or a compatible resume as `artifact_directory_pre_state: existing-compatible-resume`.

For a new Level 2 artifact path, missing lexical ancestors such as `planning-runs` may be created as artifact containers before `lightweight.md`. Starting at the validated nearest existing parent, create one component at a time with no-follow/no-reparse behavior that fails if it already exists; never create several missing components with one recursive parents operation. Immediately inspect and canonically revalidate each component before descending. If it unexpectedly exists, treat it as untrusted and rerun all symlink, junction, reparse-point, and containment checks. Record only missing ancestors as artifact containers; record the selected run directory separately and never list it as its own ancestor. Preserve every existing ancestor and its contents. After validating that the selected new run directory is absent, create that one final component with the same no-follow/no-reparse and immediate containment checks, then write `lightweight.md`. A created container may contain only the selected artifact branch. At final comparison, a sibling entry, type change, or path not recorded as artifact infrastructure is a preservation failure. Level 3 delegates the same container rule to the kernel, and the harness still reserves its chosen path only in memory before invocation.

Never stage, commit, publish, revert, clean, or delete as an implied side effect of the harness. Each requires explicit user authority for the concrete operation and scope. Deletion additionally requires the named target and reason. Do not use an assumed parent-commit range as the source of truth for touched files; the ledger is authoritative.

## 6. Canonical Level Contract

This matrix is the sole level-to-artifact contract. Templates instantiate it; examples do not redefine it.

| Level | Execution and evidence | Validation and alignment | Required handoff | Successful execution finish |
|---|---|---|---|---|
| 0 | Direct change; final response records intent, changed target, quick check, check result, and residual risk. No separate artifact. | Record validation and alignment as a result or a permitted `N/A — reason`. | Four-field mini handoff in the final response. | `complete` only with a passing quick check and all applicable gates. |
| 1 | Short plan plus change; conversation record or task note contains intent, scope/out-of-scope, plan, verification result, and changed files. | Record validation evidence when user-goal fit is material; otherwise a permitted `N/A — reason`. Record alignment outcome or permitted non-applicability. | Four-field mini handoff in the same record. | `complete` only with verification PASS and all applicable gates. |
| 2 | Exactly one artifact: `planning-runs/{slug}/lightweight.md`, with top-level sections `Task Plan`, `Verification-Validation`, `Execution Summary`, and `Alignment Note`. | Verification and validation are both required. `Alignment Note` records one outcome and contains the full handoff. | Full handoff embedded under `Alignment Note`, including read order and preservation boundary. | `complete` only with every completion gate passing. |
| 3 | Harness owns `rigor-sizing.md`, `alignment-review.md`, and `handoff.md`; kernel owns the planning/execution evidence for the chosen mode. | Kernel supplies planning/execution verification and validation evidence; harness writes alignment and final completion decision. | Separate full `handoff.md`, including read order and preservation boundary. | `kernel_complete` may become `complete` only after every harness gate passes. |

Level 2's single-file requirement permits subsections but no substitute evidence files. A handoff nested inside `Alignment Note` is part of the same `lightweight.md`.

Every Level 0-2 record must also carry the resume identity fields and workspace-safety evidence defined above. These are fields inside the canonical record, not additional artifacts.

For Level 0-1, validation may be non-applicable only when the change has no material user-goal, scenario, experience, or decision-quality question. Alignment may be non-applicable only when there is no macro context, standalone bootstrap consequence, next-task effect, or pre-existing handoff field to update. State the specific reason.

For Level 2-3, validation and alignment are never silently omitted. If they cannot be completed, record the blocker and remain non-complete.

## 7. Level 3 Protocol v1

### 7.1 Preflight

Confirm `$validated-plan` is discoverable before creating or changing product files. If it is not discoverable:

1. Stop.
2. Report that the plugin installation is incomplete because the bundled kernel is unavailable.
3. Tell the user to reinstall or repair the plugin and then begin a new Codex task.
4. Preserve all existing artifacts; do not emulate or replace the kernel.

Resolve a lowercase hyphenated slug and a workspace-root-relative artifact directory before invocation. Default to `planning-runs/{slug}` because product configuration directories may be protected by workspace policy. For a new run, treat any existing candidate path as occupied, including an empty directory, and suffix it with `-2`, `-3`, and so on. Reserve the chosen path only in memory: do not create the directory or write `rigor-sizing.md` until the kernel has created `run-state.md`. Only a compatible resume may reuse its existing run directory; an existing non-directory candidate is never reusable.

Reject absolute paths, `.` or `..` traversal, and any existing symlink or canonical parent that escapes the workspace root. If containment or write access cannot be proven, stop before product changes and report `blocked`.

### 7.2 Payload

Send these required fields:

| Field | Required value |
|---|---|
| `protocol_version` | `level-3-protocol-v1` |
| `mode` | `plan_only`, `execute`, or `resume` |
| `stored_run_mode` | Resume only: exact `plan_only` or `execute` value loaded from state |
| `artifact_dir` | Workspace-root-relative directory resolved by the harness |
| `source_goal` | New run: faithful current user goal. Resume: exact stored goal loaded from state |
| `validation_sources` | New run: supplied sources or `[]`. Resume: exact stored normalized list |
| `completion_owner` | `development-harness` |

`stored_run_mode` is conditionally required when `mode: resume` and forbidden for a new run. Optional interoperability fields are `task_identity`, `review_preference`, and resume-only `resume_instruction`. Supply `task_identity` when a stable issue, task, or run identity exists; otherwise the kernel generates it. A review preference may select a fresh-task or human path, but it is never approval evidence; the kernel derives review mode from digest-bound review artifacts.

Do not pass an absolute artifact path. Do not omit `validation_sources`; an empty list is meaningful.

### 7.3 Mode Selection

| User intent and state | Kernel mode or harness outcome |
|---|---|
| Planning requested, no implementation | `plan_only` |
| New implementation requested | `execute` |
| Resume requested and compatible `run-state.md` exists | `resume` |
| Resume requested but state is missing | Harness `blocked`; request the correct directory or permission to start a new run |
| Resume state has incompatible protocol, schema, or task identity | `migration_required`; preserve state and report the mismatch |
| Resume state has `completion_owner` other than `development-harness` | `migration_required`; use the originating owner or request a new harness run |

For `resume`, read state first and require stored `completion_owner: development-harness`; a different owner is not a harness-compatible resume and returns `migration_required` without writes. Then keep envelope `mode: resume`, use the existing artifact directory and identity, copy state `run_mode` into `stored_run_mode`, and copy the stored source goal and normalized validation sources into the envelope. Record the user's current continuation wording only as `resume_instruction`. The kernel's stored run mode, completion owner, source evidence, and state-machine tuple remain controlling. Any requested semantic change starts a new run. Never put the stored run mode into envelope `mode`, allocate a new slug, or change immutable authority to make an incompatible resume appear successful.

### 7.4 Status Handshake

Accept kernel statuses without weakening them:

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

With `completion_owner: development-harness`, a successful execution returns `kernel_complete`; a direct `complete` return is not required and must still pass harness gates before final reporting. `plan_only` returns `plan_ready` only with valid digest-bound independent review; otherwise preserve `review_required`.

After `kernel_complete`, write `alignment-review.md`, update `handoff.md`, confirm all required kernel evidence, and run the completion gate. If any item fails, preserve `kernel_complete` as the kernel result and report the harness-level non-complete state.

For `review_required`, set the handoff resume action to obtain the required review. For `validation_incomplete`, point to the failed criteria and next validation action. For `migration_required`, state the incompatible versions or identity. For `blocked`, state the external decision or input needed.

## 8. Verification Validation And Evidence

Verification asks whether the planned thing was built correctly. Prefer a pass/fail check that directly exercises the changed behavior.

Validation asks whether the right thing was built for the user goal. Link it to at least one named source: scenario, user goal, dogfood gap, benchmark, acceptance criterion, or human review target.

A test result counts as validation only when the test directly proves the named source's meaning. Otherwise it is verification only.

Use `PASS`, `FAIL`, or a permitted `N/A — reason`; do not use vague words such as “looks good.” A skipped applicable check is not PASS.

Level 0-1 may use `N/A` under the conditions in Section 6. Level 2-3 must either provide applicable evidence or remain non-complete. A plan-only run may mark implementation checks `N/A — implementation not requested`; this supports a planning outcome but does not bypass the Level 3 independent-review gate.

At Level 3, keep the kernel's `verification-result.md` separate from validation results. At Level 2, keep them as distinct subsections inside `Verification-Validation`.

## 9. Alignment

Choose exactly one applicable alignment outcome:

```text
no_change
update_handoff_only
update_next_task
update_task_scope
update_global_gate
```

When several apply, use this precedence:

```text
update_global_gate > update_task_scope > update_next_task > update_handoff_only > no_change
```

Use `update_handoff_only` whenever any handoff field changes while macro structure, task scope, and global gates remain unchanged. Use `no_change` only when the handoff is already fresh and unchanged.

An applicable alignment record is complete only when it includes outcome, reason, required updates, update targets, next recommendation, handoff impact, residual risk, and applied/deferred status.

At Level 0-1, `N/A — reason` is permitted only under Section 6. At Level 2, write alignment inside `lightweight.md`. At Level 3, the harness writes `alignment-review.md` after the kernel reaches `plan_ready`, `kernel_complete`, or another stable return status, and updates it after later resume work.

## 10. Handoff And Resume

Treat a handoff as a resume contract, not a retrospective summary.

### 10.1 Mini Handoff — Level 0-1

Include all four fields:

```text
Current position
Last completed action
Do next
Do not
```

The mini handoff is ready only when all four contain actionable values. `N/A` is not valid for `Do next` or `Do not`.

### 10.2 Full Handoff — Level 2-3

Include all of these fields:

```text
Initiative and macro-plan or standalone-bootstrap link
Current Wave / Scope / Task
Current lifecycle or kernel status
Current rigor level and operation
Artifact directory
Last completed action
Verification already run
Validation evidence
Evidence links
Open gaps
Accepted risks and deferred work
Alignment outcome and evidence
Handoff freshness
Pre-existing dirty state
Preservation boundary
New-session read order
Do next
Do not
Resume action and concrete target
```

For pre-existing dirty state, name known modified, staged, or untracked paths when available; otherwise say `none observed` or `unknown — <reason>`. The preservation boundary must state which existing changes and out-of-scope paths must not be overwritten, reverted, staged, committed, deleted, or reformatted.

Specify a numbered read order that begins with the handoff-bearing artifact:

- Level 2: `lightweight.md`, then the linked macro plan or standalone bootstrap context, then changed files and cited evidence as needed.
- Level 3: `handoff.md`, `rigor-sizing.md`, `run-state.md`, current plan and validation, current verification/execution review when present, `alignment-review.md`, then changed files as needed.

Mark a full handoff ready only when:

1. Macro context or a standalone bootstrap supplies a Wave goal and exit gate.
2. Current Wave, Scope, Task, status, rigor, operation, and artifact directory are clear.
3. Required verification and validation evidence exists, or a plan-only non-applicability reason is explicit.
4. Gaps, accepted risks, deferred work, dirty state, and preservation boundaries are recorded.
5. Alignment is processed or truthfully blocked.
6. The next action, `Do not` boundaries, resume action, and numbered read order are present.

If any item is missing, mark `handoff_incomplete` and do not claim completion.

Use one resume action:

```text
continue_current_task
run_verification
run_validation
close_gap
obtain_review
write_alignment_review
update_handoff
start_next_task
replan_scope_or_wave
ask_user_for_decision
```

## 11. Failure Gap And Completion

Classify a remaining difference as one of:

```text
implementation_gap
verification_gap
validation_gap
evidence_gap
alignment_gap
external_blocker
```

Stop and re-plan when a fix requires out-of-scope work, validation changes the task boundary, the same error signature survives two fix attempts, success criteria are proven wrong, or downstream task order changes. Do not attempt a third variation of the same failed fix without a new plan or user decision.

Map an `external_blocker` to `blocked`, record the needed decision in the handoff, and select `ask_user_for_decision` unless another ready task is explicitly chosen.

Execution is `complete` only when all applicable gates are satisfied:

```text
verification PASS
+ validation PASS
+ required evidence present
+ required alignment complete
+ required handoff ready
```

A rulebook-permitted `N/A — reason` satisfies only that expressly non-applicable gate. Weak, skipped, missing, or blank evidence never satisfies a gate.

Additional Level 3 conditions apply:

- `plan_ready` is a successful planning outcome, not execution completion.
- `kernel_complete` is necessary but insufficient when the harness owns completion.
- `review_required`, `validation_incomplete`, `migration_required`, and `blocked` are non-complete.
- Promote to `complete` only after kernel evidence, alignment review, full handoff, and every applicable gate pass.
