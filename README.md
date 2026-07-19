# Validated Development Harness

An installable Codex plugin that bundles exactly two skills:

- `development-harness`: sizes long-running work with R1-R6 and routes it to a Level 0-3 workflow.
- `validated-plan`: creates, executes, reviews, and resumes plans with explicit verification and validation.

The plugin has no runtime dependency on OMC, MCP servers, external agent packages, Git, Node.js, or Python. Native delegation and Git are optional capabilities with documented fallback behavior.

## Release status

This checkout is a public Git release candidate, not a stable release. Version `0.1.0-rc.2` adds the MIT License and public distribution metadata without changing either skill's workflow contract. A fresh environment with no GitHub account, token, or credential helper installed that exact public tag and found one plugin cache version with exactly the two bundled skills. The preceding private `v0.1.0-rc.1` pilot also passed fresh-task discovery, remove, pinned-marketplace refresh, reinstall, and workspace-artifact preservation checks. See the [public distribution evidence](tests/evidence/0.1.0-rc.2/public-distribution.md), the [private-pilot evidence](tests/evidence/0.1.0-rc.1/git-distribution.md), the [preceding local verification evidence](tests/evidence/0.1.0-rc.1+codex.20260715065455/), and the [release checklist](tests/release-checklist.md).

Stable and public-directory publication remain intentionally blocked until every applicable checklist item is evidenced, including publisher identity, remaining safety/resume/execute forward tests, and directory-submission requirements. The public Git RC is available under the MIT License.

## Runtime contract

```text
development-harness
├── Level 0-2: execute within the harness evidence contract
└── Level 3: call bundled validated-plan
    ├── plan_only: stop at plan_ready
    ├── execute: implement, verify, validate, and close gaps
    └── resume: continue a compatible run-state
```

Execution mode requires a writable workspace. When independent review is unavailable, the workflow records a derived `same_session_degraded` review state and ends at `review_required` instead of claiming independent approval. A caller cannot assert its own approval state.

## Install from a local checkout

Before installing, follow [MIGRATION.md](MIGRATION.md) if either skill already exists as a standalone user skill.

```bash
codex plugin marketplace add /path/to/validated-development-harness-marketplace
codex plugin add validated-development-harness@validated-harnesses
```

Start a new Codex task after installation so the two skills are loaded from the plugin cache.

## Install from Git

Install the immutable public RC tag:

```bash
codex plugin marketplace add sabinanfranz/validated-development-harness-marketplace --ref v0.1.0-rc.2
codex plugin add validated-development-harness@validated-harnesses
```

No GitHub account is required for a public clone. Use `main` only for development; keep shared installs pinned to a tag or commit.

## Choose a distribution path

- **Repository or team install:** use the pinned public Git marketplace commands above. This is the current RC distribution path.
- **Workspace sharing:** after installing the plugin in the ChatGPT desktop app, its owner can share it with selected workspace members or groups when workspace policy permits. See the official [Build plugins](https://learn.chatgpt.com/docs/build-plugins.md) guide.
- **Public Plugins Directory:** use the official submission flow only after publisher verification, listing assets, website/support/privacy/terms URLs, final skills, starter prompts, and reproducible tests are ready. The official guide requires five positive and three negative submission cases; this repository keeps that routing-case shape in `tests/fixtures/routing-cases.json`. See [Submit plugins](https://learn.chatgpt.com/docs/submit-plugins.md).

Public submission is a separate release decision. A successful local or Git install does not imply that the public listing requirements are complete.

## Use

Explicit invocation:

```text
$development-harness 이 작업을 R1-R6로 sizing하고 끝까지 실행해줘.
$validated-plan mode=plan_only 이 기능을 위한 검증 기반 계획을 만들어줘.
$validated-plan mode=resume 기존 run-state에서 이어서 진행해줘.
```

The skills can also trigger implicitly from requests that clearly match their descriptions. Small questions and one-off edits should not trigger either skill.

## Artifacts

Run artifacts live under a workspace-local directory such as:

```text
planning-runs/{task-slug}/
```

The workflow preserves these project artifacts across plugin upgrade and uninstall. The plugin never deletes them automatically.

## Update

The refresh step depends on how the marketplace was added.

For a local checkout, pull or replace the checkout first, then refresh the installed cache:

```bash
codex plugin remove validated-development-harness@validated-harnesses
codex plugin add validated-development-harness@validated-harnesses
```

For a Git marketplace, refresh its snapshot before reinstalling:

```bash
codex plugin marketplace upgrade validated-harnesses
codex plugin remove validated-development-harness@validated-harnesses
codex plugin add validated-development-harness@validated-harnesses
```

Confirm that `codex plugin list --json` reports the intended version and start a new Codex task. Local marketplaces are not refreshed by `marketplace upgrade`; that command refreshes configured Git snapshots only.

### Version and cache rule for maintainers

Never publish changed plugin bytes under an unchanged manifest version. For a tagged release, increment the semantic version. During local iteration, either increment the version or use Codex's `plugin-creator` cachebuster helper, which produces a version such as `0.1.0+codex.<token>`, before reinstalling. Remove that local-only suffix when promoting verified bytes to a uniquely tagged release version. A new task is still required after every reinstall.

The `+codex.<token>` suffix identifies a local verification build; it does not change the base release compatibility declared in [CHANGELOG.md](CHANGELOG.md) and must not be used as the immutable tagged release version.

Read [CHANGELOG.md](CHANGELOG.md) before resuming an artifact created by an older protocol version.

## Remove

```bash
codex plugin remove validated-development-harness@validated-harnesses
```

Removing the plugin must not remove workspace `planning-runs` artifacts or the marketplace source checkout.

Start a new Codex task after removal so an already-running task does not retain the old skill context.

To also forget this marketplace after removing the plugin, run this optional command:

```bash
codex plugin marketplace remove validated-harnesses
```

This removes the configured marketplace reference, not the source checkout or project artifacts.

## Compatibility

- Validated target: Codex CLI 0.141.0. Newer versions are expected to work only while their plugin manifest and skill behavior remain compatible; validate them before making a support claim.
- Codex desktop can consume the same marketplace; validate a release in a new task before claiming desktop support.
- Git and native delegation are optional.
- Unsupported or read-only execution environments fail closed with an actionable status rather than silently skipping evidence.

See [tests/release-checklist.md](tests/release-checklist.md) for the stable-release gate.

## License

Released under the [MIT License](LICENSE).
