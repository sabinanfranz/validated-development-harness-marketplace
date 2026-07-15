# Development Harness Examples

Use these examples to interpret `rulebook-v2.md`. They illustrate the contract and do not add rules.

## Table Of Contents

- [Level 1 Small Execution](#level-1-small-execution)
- [Forced Level 2 With One Artifact](#forced-level-2-with-one-artifact)
- [Boundary Downgrade](#boundary-downgrade)
- [Standalone Level 3 Execution](#standalone-level-3-execution)
- [Level 3 Planning Only](#level-3-planning-only)
- [Level 3 Resume](#level-3-resume)
- [Permitted N-A](#permitted-n-a)
- [Incomplete Installation](#incomplete-installation)
- [Rejected Patterns](#rejected-patterns)

## Level 1 Small Execution

```text
Task: Add a role label to an existing renderer and update one deterministic test.

R1 = 1: source and test both change.
R2 = 0: an existing local pattern is reused.
R3 = 0: the expected label is explicit.
R4 = 0: no behavior beyond the label changes.
R5 = 0: the deterministic assertion proves the requested label.
R6 = 0: no later task or decision depends on this change.

Score: 1
Forced floor: none
Selected level: Level 1
Verification: PASS — renderer test asserts the new label.
Validation: PASS — the user goal is the exact label asserted by the test.
Alignment: update_handoff_only — record the changed file and passing check.

Mini handoff:
- Current position: label and deterministic test updated.
- Last completed action: targeted test passed.
- Do next: continue to the next ready task.
- Do not: change unrelated renderer output.
```

This is good because every axis has a reason, evidence is classified explicitly, and the mini handoff is actionable.

## Forced Level 2 With One Artifact

```text
Task: Add a user-visible recovery message and its decision routing.

Measured score: 2
R4 = 1: existing recovery behavior changes.
R5 = 1: wording and next-action meaning need scenario validation.
Forced floor: Level 2
Selected level: Level 2

Artifact tree:
planning-runs/recovery-message/
└── lightweight.md

lightweight.md top-level sections:
1. Task Plan
2. Verification-Validation
3. Execution Summary
4. Alignment Note

Alignment Note contains the full handoff and numbered read order.
Validation source: recovery scenario R-09.
```

This is good because the forced floor overrides the base mapping and Level 2 remains one file. Four separate evidence files would violate the contract.

## Boundary Downgrade

```text
Expected rigor: Level 2
Initial score: 3
Actual finding: one template heading is misspelled; no rendering logic changes.

Fresh score:
R1 = 1: template and snapshot change.
R2 = 0: no abstraction, schema, interface, API, or contract change.
R3 = 0: correct spelling is explicit.
R4 = 0: the corrected heading preserves behavior.
R5 = 0: the rendered snapshot directly proves the goal.
R6 = 0: no downstream entry criterion changes.

Selected level: Level 1
Downgrade reason: boundary inspection reduced the measured work to one local correction.
Residual risk: none observed.
Handoff impact: record the re-sizing and snapshot result.
Alignment: update_handoff_only.
```

This is acceptable because the fresh score, absence of a forced floor, residual risk, and handoff effect are all explicit.

## Standalone Level 3 Execution

The user asks to implement an entire resume workflow and supplies no macro plan.

```text
Standalone bootstrap:
Initiative: Deliver a resumable development workflow.
Wave: Standalone Wave 1
Wave goal: Resume an interrupted run without losing decisions or evidence.
Wave exit gate: An interrupted fixture resumes from recorded state and all acceptance checks pass.
Task: Implement and verify the resume workflow.
Source goal: Implement the entire resume workflow.
Validation sources: [user goal, interrupted-run fixture]

R1 = 1, R2 = 1, R3 = 1, R4 = 1, R5 = 1, R6 = 1
Selected level: Level 3
Artifact directory: planning-runs/resume-workflow
```

The harness calculates and retains the bootstrap and sizing without creating the reserved directory, then invokes:

```yaml
protocol_version: level-3-protocol-v1
mode: execute
artifact_dir: planning-runs/resume-workflow
source_goal: "Implement the entire resume workflow."
validation_sources:
  - "User goal"
  - "Interrupted-run fixture"
completion_owner: development-harness
task_identity: "resume-workflow"
```

After the kernel establishes `run-state.md`, the harness writes the retained bootstrap and sizing to `rigor-sizing.md` in the same directory. If the kernel returns `kernel_complete`, the harness still writes `alignment-review.md` and `handoff.md` and checks every completion gate before reporting `complete`.

## Level 3 Planning Only

```text
User intent: Produce the complete plan, but do not implement it.
Selected level: Level 3
Kernel mode: plan_only
Kernel finish with independent digest-bound review: plan_ready
Kernel finish without independent review: review_required
Product-file changes: none
Implementation verification: N/A — implementation not requested
Harness next action: write planning alignment and full handoff.
Resume action with independent review: continue_current_task
Resume action without independent review: obtain_review, then resume at import_review_result
Concrete target: after planning approval, start a new execute run in a new artifact directory and cite this Plan v2 as an input; do not promote the planning-only run in place.
Final outcome: plan_ready, not complete
```

This is good because planning success is not mislabeled as execution completion.

## Level 3 Resume

```text
Requested operation: resume
Requested artifact directory: planning-runs/resume-workflow
run-state protocol: level-3-protocol-v1
run-state task identity: resume-workflow
run-state run mode: plan_only
Current request identity: resume-workflow
Compatibility: yes
Envelope mode: resume
Envelope stored_run_mode: plan_only
```

If the recorded protocol or task identity differs, preserve the directory and report `migration_required`. If state is missing, report `blocked` and ask for the correct directory or permission to begin a new run. Do not allocate a new slug and call it a resume.

## Permitted N-A

```text
Task: Correct one misspelled internal comment.
Selected level: Level 0
Quick check: re-read the edited line and its surrounding block.
Verification: PASS.
Validation: N/A — the internal comment does not change behavior, user-facing meaning, or decision quality.
Alignment: N/A — there is no macro context, downstream task effect, or pre-existing handoff to update.

Mini handoff:
- Current position: comment spelling corrected.
- Last completed action: surrounding block re-read.
- Do next: return to the caller's next task.
- Do not: alter executable code for this documentation-only correction.
```

`N/A` without each specific reason would be incomplete.

## Incomplete Installation

```text
Selected level: Level 3
Bundled kernel discovery: failed
Outcome: blocked before product changes
Message: The plugin installation is incomplete because the bundled Level 3 kernel is unavailable. Repair or reinstall the plugin, then start a new Codex task.
Preservation: existing planning artifacts left unchanged
```

This is good because the harness exposes the packaging problem instead of inventing a substitute workflow.

## Rejected Patterns

### Four Level 2 Files

```text
One planning file
One verification file
One execution file
One alignment file
```

Reject this shape. Consolidate the content into the four required top-level sections of one `lightweight.md`.

### False Completion

```text
Kernel status: kernel_complete
Alignment review: missing
Full handoff: missing
Final claim: complete
```

Reject the final claim. The kernel succeeded, but the harness completion gate did not.

### Blank Non-Applicability

```text
Validation: N/A
Alignment: not needed
```

Reject both entries. Each needs a specific rulebook-permitted reason.

### Unsafe Resume

```text
Resume requested.
Recorded task identity: payment-recovery
Current task identity: account-recovery
Action: reuse the same directory and overwrite run-state.
```

Reject the action. Preserve the existing run and report `migration_required` or choose a new run only after the user changes the request from resume to new execution.
