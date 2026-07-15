# Plan-Only Forward Evidence

- Date: 2026-07-15
- Target: Codex CLI 0.141.0
- Plugin version: `0.1.0-rc.1+codex.20260715065455`
- Workspace: isolated non-Git fixture under `/private/tmp`
- Invocation: direct `$validated-plan`, `mode=plan_only`

## Runtime Guard

The forward task was launched through the native Codex binary with guard commands ahead of Python, Node.js, Ruby, and Perl on `PATH`. Any direct protocol invocation of one of those runtimes would have exited 97 and printed `FORBIDDEN_PROTOCOL_RUNTIME`. No guard fired. The task used host shell/filesystem commands plus `/usr/bin/shasum` for protocol mechanics and did not invoke Git, project code, tests, builds, formatters, renderers, or package managers.

## Preservation And State

The three product-file SHA-256 values before and after the run were identical:

| File | SHA-256 |
|---|---|
| `README.md` | `f8c9534f9cc03603682f45b13b562d249a9f3e0bf449b8e36f7fc510024f1385` |
| `src/cli.py` | `f539c259dedd846b1b04821fcf1e160768e1fb3e3304a000c13cf32753cba18e` |
| `tests/test_cli.py` | `4236bbd2d5be77fe7c7411addd0cdc208f2f29e9f755e98e3e141a883b489ad1` |

- Product or generated files outside the artifact directory: none.
- `__pycache__` or `.pyc`: none.
- Artifact container: only `planning-runs/status-command`.
- `artifact_directory_pre_state`: `absent`.
- `artifact_container_ancestors`: `[planning-runs]`; the run directory was not misclassified as its own ancestor.
- Final preservation: PASS.
- Final status/action: `review_required + import_review_result`.
- Derived review mode: `same_session_degraded`.
- Product touched-file ledger: empty; pending write: none.
- Execution, verification, and gap artifacts: absent as required for `plan_only`.

## Digest Reproduction

All values were recomputed outside the task with separate shell streaming and zero-byte field terminators:

| Value | Recomputed and stored value |
|---|---|
| `source_goal_sha256` | `5321144ee3a092ea36675546bcd900cf02520d962d2dd7397c4980219c3f5069` |
| `validation_sources_sha256` | `01511ac84e0d06af9d17cfd6c2cbd4732167619fb3f3a88483db7feda3e8862e` |
| `run_id` | `status-command:8abf8c881e11ba38` |
| `plan-v2.md` | `d41ea5a844925a4b29cc76190c212248beea014a79aa3c855d9513e6bfb90919` |
| `validation-v2.md` | `a386090e46604eb98a2956f1058fe47f965912b90cf3cae4e8ac80e5b5a6126a` |
| `meta-evaluation-v2.md` | `ae5b5e1c4f94a9df1706a2db0412964863daca856be4b5c39f5fab9b6ccf6636` |
| `baseline-manifest.md` | `3000996226db029307e8b1266cc11cfeb4789be7dd690ee665b23df6a4b4e02f` |

The three review digests matched `review-handoff.md`, and the baseline digest matched `run-state.md`. Calibration was recorded separately as 25/25; it was not treated as independent approval or implementation acceptance.

An earlier forward attempt was intentionally rejected because it used Python for protocol hashing. The final contract prohibits that fallback, fails closed before artifact creation when a native exact-byte-stream SHA-256 path is unavailable, and the guarded final run passed.
