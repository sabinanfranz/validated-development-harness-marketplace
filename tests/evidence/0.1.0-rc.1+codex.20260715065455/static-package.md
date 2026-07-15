# Static Package Evidence

- Date: 2026-07-15
- Target: Codex CLI 0.141.0
- Plugin version: `0.1.0-rc.1+codex.20260715065455`
- Source: local marketplace checkout

## Results

| Gate | Result |
|---|---|
| `python3 tests/validate_release.py` | PASS |
| `quick_validate.py` — `validated-plan` | PASS |
| `quick_validate.py` — `development-harness` | PASS |
| `validate_plugin.py` | PASS |
| `git diff --check` | PASS |
| Plugin skill directories | exactly `development-harness`, `validated-plan` |
| Runtime text scan | no OMC, external skill, vendor-model, local-user-path, or commit-history dependency |

The release validator also checks the five-positive/three-negative routing-fixture shape, R1-R6 level fixture consistency, reference containment, long-reference tables of contents, entry-point length, and required contract anchors. It does not stand in for forward behavior tests.

An independent contract review found no remaining P0/P1 contradiction after the final fixes to resume mode/owner handling, existing-empty artifact collisions, Level 2 allocation, deterministic hash serialization, and fail-closed native SHA-256 capability detection.
