---
name: validated-plan
description: Build and optionally execute a validation-first plan through clarification, plan and validation refinement, independent review, verification, and gap closure. Use when the user explicitly asks for a validated plan or verification-backed implementation plan, explicitly invokes $validated-plan with mode=plan_only, mode=execute, or mode=resume, or when development-harness invokes Level 3 Protocol v1. Do not trigger merely because an ordinary request uses words such as execute or resume. Do not use for simple one-off edits, basic questions, downloads, command resumption, or a read-only review of an existing plan.
---

# Validated Plan

Use this skill as the planning and execution kernel for work that needs an explicit quality contract.

## Required reading

Before creating or changing any run artifact, read [references/workflow.md](references/workflow.md) in full. It is the authoritative source for protocol, safety, Steps 0–10, review gates, completion, and resume behavior.

Before writing an artifact, read [references/templates.md](references/templates.md) and use its schema. Templates are shapes, not a second source of workflow rules.

## Route the invocation

Choose exactly one mode:

- `plan_only`
- `execute`
- `resume`

An explicit Level 3 Protocol v1 envelope controls routing only when it is consistent with current user authority. For a direct invocation without an envelope, derive the route from explicit intent; ambiguous implementation authority routes to planning only.

## Normalize the invocation

Supply every Level 3 Protocol v1 field defined in the workflow:

- `protocol_version`
- `mode`
- `stored_run_mode` for `resume` only
- `artifact_dir`
- `source_goal`
- `validation_sources`
- `completion_owner`

For a direct new run, set `completion_owner: validated-plan` and omit `stored_run_mode`. On resume, keep `mode: resume`, load immutable run authority and identity from existing state before normalization, and copy state `run_mode` into `stored_run_mode`; never apply new-run defaults. A caller may own final completion while this skill owns its kernel artifacts.

## Run

1. Load both references.
2. Normalize and validate the protocol envelope.
3. Perform the capability, workspace, collision, review, and ownership preflight.
4. Create `run-state.md` before every other run artifact, or validate it read-only before a resume write.
5. Follow the mode's Steps and gates exactly as defined in the workflow.
6. Update run state and the touched-file ledger after every material transition or write.
7. Return invocation mode, immutable run mode, status, artifact directory, derived review evidence, verification, validation, preservation, pending write, gaps, and next action.

Do not silently replace a missing input, bypass an independent-review gate, infer ownership of an existing change, or claim completion from calibration examples. Do not delete a file or directory without the user's explicit approval for the named target and reason.

## Language and portability

Write narrative content in the user's language. Keep filenames, protocol fields, and status values in English. Work without optional delegation or Git by using the documented serial-role and manual-ledger paths. Require no network service, tool server, or separate language runtime. Do not invoke Python, Node.js, Ruby, Perl, or a project runtime for protocol mechanics such as hashing, path allocation, state transitions, or artifact rendering. Use host-native shell/filesystem and system SHA-256 capabilities; a later authorized product execution may use the project's own runtime only when the Plan requires it.
