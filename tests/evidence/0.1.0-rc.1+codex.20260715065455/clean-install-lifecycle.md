# Clean Install And Lifecycle Evidence

- Date: 2026-07-15
- Target: Codex CLI 0.141.0
- Plugin version: `0.1.0-rc.1+codex.20260715065455`
- Profiles: two isolated temporary `CODEX_HOME` directories

## Clean Install

Both profiles removed any earlier verification build, installed from the local `validated-harnesses` marketplace, and reported one enabled plugin at the exact target version.

For each profile:

- canonical plugin source versus installed cache: `diff -qr` exit 0;
- installed skill directory count: 2;
- installed skill names: `development-harness`, `validated-plan`;
- cache versions present after final install: only `0.1.0-rc.1+codex.20260715065455`.

Two fresh read-only Codex tasks independently reported the two plugin skills. One profile used bare names and the other used namespaced names; both resolved to the same two underlying skills. The second task printed a non-blocking model-list refresh timeout before completing the discovery response. Both discovery workspaces remained empty.

## Remove And Reinstall

A workspace sentinel was created outside the profiles at `planning-runs/sentinel.txt`.

| Checkpoint | Sentinel SHA-256 | Canonical plugin-tree SHA-256 |
|---|---|---|
| Before removal | `82f71eda7d3c597c791476c8d37a129263281e334921189eb5812f946d208be8` | `a1638195336f150d82fe51223395650bc7c80e972b472f9ddffbe7dfb67ec955` |
| After plugin and marketplace removal | same | same |
| After marketplace re-add and plugin reinstall | same | same |

After removal, the installed plugin list was empty, the configured marketplace list was empty, and the plugin cache was absent. Re-adding the local marketplace and plugin succeeded at the exact target version. The reinstalled cache again matched the canonical source byte-for-byte and contained exactly the two intended skills.

This proves the local-checkout install/remove/reinstall path. It does not prove a Git-hosted install, desktop sharing policy, or public-directory submission.
