# Release checklist

Do not publish a stable version until every required gate passes.

`tests/validate_release.py` covers only the static-package items and fixture
shape. It must never be treated as routing, behavior, safety, or lifecycle
evidence. Store dated run evidence under `tests/evidence/<version>/`.

## Static package

- [x] Plugin validator exits 0.
- [x] Both skill validators exit 0.
- [x] The plugin contains exactly `validated-plan` and `development-harness` under `skills/`.
- [x] Every referenced file exists inside its skill directory.
- [x] Runtime skill files contain no forbidden external harness, vendor-model, local absolute-path, or commit-history assumptions.
- [x] Each `SKILL.md` is under 500 lines.
- [x] References over 100 lines include a table of contents.
- [x] Normative contracts have one authoritative source.

## Routing and behavior

- [ ] Explicit, implicit, and negative prompts route as expected in Korean and English, three fresh tasks each.
- [ ] Level 0-3 fixtures select the expected level and evidence set.
- [ ] Direct and harness `plan_only` runs create no implementation artifacts and end `plan_ready` only with valid independent review; otherwise `review_required`.
- [x] Planning-only runs do not execute checks that create caches or generated files; final baseline comparison follows the last action that could write outside the artifact directory, with only atomic artifact-state finalization afterward.
- [ ] `resume` validates immutable identity/authority fields and a closed status/next-action tuple.
- [x] Goal, validation-source, and run-id digests reproduce from the documented normalized UTF-8 and zero-byte serialization with no newline ambiguity.
- [ ] A simulated interruption leaves a pending write that resume reconciles before any new product write.
- [ ] Level 3 reserves a new artifact path without writing harness files until the kernel establishes `run-state.md`; both skills then use one directory.
- [x] No-agent execution records degraded review and stops at `review_required` when independent approval is unavailable.
- [ ] Independent approval is accepted only from a distinct context with matching Plan, Validation, and meta SHA-256 digests.
- [x] Calibration fixtures and real artifact acceptance use separate scores.
- [ ] Gap closure reruns affected verification and validation before completion.

## Workspace safety

- [ ] Non-Git and unborn-Git workspaces complete without commit assumptions.
- [x] Default `planning-runs/{slug}` artifacts are writable under standard Codex `workspace-write`; protected project configuration paths are not used by default.
- [x] When `planning-runs` is initially absent, only recorded artifact-container ancestors are added and they contain no sibling content outside the selected run branch.
- [ ] Out-of-scope dirty files keep identical hashes.
- [ ] In-scope dirty files have prior approval, pre/post evidence, and touched-ledger entries.
- [ ] Every product target stays inside the workspace and symlink, junction, reparse-point, and parent-swap escape fixtures fail closed.
- [ ] The workflow never stages, commits, reverts, or deletes without explicit authority.

## Lifecycle

- [x] Two isolated clean profiles install one plugin and discover exactly two skills in a new task.
- [x] OMC, MCP, Node.js, Python, Git, and external agent packages are not requested at runtime.
- [x] A fresh isolated profile installs exact private Git tag `v0.1.0-rc.1`, matches the tagged source and cache byte-for-byte, discovers exactly two skills before and after reinstall, keeps one cache version, and preserves a workspace sentinel through remove, pinned-marketplace refresh, and reinstall.
- [ ] Upgrade loads only the new version and preserves compatible artifacts.
- [ ] Incompatible artifacts stop at `migration_required` with instructions.
- [x] Uninstall removes the plugin but preserves project `planning-runs` artifacts and marketplace source.
- [x] Reinstall succeeds after uninstall.

## Distribution decision

- [x] Repository owner selects and adds the MIT License.
- [x] Public tag `v0.1.0-rc.2` contains the MIT License and installs from an empty unauthenticated Git environment with one cache version and exactly two bundled skills.
- [ ] Stable release metadata names the license and public repository URL.
- [ ] Public-directory release, if selected, has a verified publisher plus public website, support, privacy, and terms URLs, listing assets, starter prompts, and exactly five positive and three negative reproducible submission cases.
