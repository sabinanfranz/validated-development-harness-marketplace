---
name: development-harness
description: Size and route substantial software-development work through R1-R6 rigor assessment and Level 0-3 execution paths. Use when Codex must choose development rigor, separate verification from validation, preserve evidence, align results with a larger plan, create a resumable handoff, or invoke the bundled validated-plan skill for Level 3 planning, execution, or resume. Trigger on requests mentioning a development harness, R1-R6, rigor sizing, Level 0-3, alignment review, handoff readiness, resume contracts, or equivalent Korean terms such as 개발 하네스, 난이도 산정, 정렬 검토, 인계, and 재개. Do not use for questions or obviously tiny work that needs none of these controls.
---

# Development Harness

Act as the outer router for development work. Own work-unit selection, rigor sizing, alignment review, and the final handoff. Delegate Level 3 planning and execution to the bundled `$validated-plan` kernel; do not duplicate its workflow.

## Load The Contract

1. Read `references/rulebook-v2.md` completely before sizing or executing work. Treat it as the authoritative operating contract.
2. Read `references/templates.md` before writing an artifact.
3. Read `references/examples.md` only when a sizing boundary, downgrade, standalone bootstrap, or mode choice is unclear.
4. Write project artifacts in the target workspace, never in this skill folder.

## Route The Work

1. Determine the requested operation: `plan_only`, `execute`, or `resume`.
2. Select the smallest coherent work unit: Initiative, Wave, Scope, or Task. If no macro plan exists, create the rulebook's standalone bootstrap from the user's current goal.
3. Score R1-R6, apply forced upgrades, and record any permitted downgrade.
4. Route to Level 0, 1, 2, or 3 using the canonical matrix in the rulebook.
5. Preserve the selected level's verification, validation, evidence, alignment, and handoff requirements throughout execution. Re-size upward immediately when new risk, complexity, or validation need appears.
6. Finish with the required alignment disposition and mini or full handoff. Declare `complete` only when the rulebook's completion gate passes.

For `plan_only`, create only the selected level's planning and resume artifacts and make no product change. Finish `plan_ready` only when the selected contract's review gates pass; otherwise preserve the truthful non-complete status. For `resume`, require compatible existing state and never disguise a missing or incompatible run as new execution.

## Route Level 3

Before Level 3, confirm that `$validated-plan` is discoverable. If it is missing, stop with an incomplete-installation error, tell the user to reinstall or repair the plugin, and recommend starting a new Codex task after repair. Do not silently substitute another workflow.

Choose the kernel mode exactly:

- Planning requested without implementation: `plan_only`.
- New implementation requested: `execute`.
- Resume requested with a compatible harness-owned `run-state.md`: `resume`.
- Resume state missing: `blocked`; ask for the correct artifact directory or permission to start a new run.
- Resume state incompatible: `migration_required`; preserve it and report the incompatibility.

Resolve the task slug and workspace-relative artifact directory before invocation. Send every required `level-3-protocol-v1` field from the rulebook, including `completion_owner: development-harness`. A Level 3 resume is compatible only when state already records that owner. Keep the same artifact directory for the entire run.

After the kernel returns:

- Keep `plan_ready`, `review_required`, `validation_incomplete`, `migration_required`, and `blocked` as non-complete outcomes.
- Treat `kernel_complete` as kernel success, not task completion.
- Write or update the harness-owned rigor sizing, alignment review, and full handoff.
- Promote `kernel_complete` to `complete` only after every harness completion gate passes.

## Non-Negotiable Output Rules

- Use the exact Level 2 single-file shape: `planning-runs/{slug}/lightweight.md` with four required sections.
- Include a four-field mini handoff for Level 0-1 and a full handoff with read order for Level 2-3.
- Never leave a required field blank. Use `N/A — <specific reason>` only where the rulebook permits non-applicability.
- Keep verification and validation distinct. A passing test is validation only when it directly proves the stated user goal or source scenario.
- Preserve pre-existing user changes and record the preservation boundary in every full handoff.
- Apply the rulebook's workspace-safety preflight and touched-file ledger at every level before product writes; never stage, commit, revert, delete, or overwrite a pre-existing change without the required explicit authority.
- Do not invoke Python, Node.js, Ruby, Perl, or a project runtime for harness protocol mechanics. Use host-native shell/filesystem and system SHA-256 capabilities; a later authorized product check may use its project runtime only when the selected Plan requires it.
