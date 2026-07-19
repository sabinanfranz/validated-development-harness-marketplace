# Private Git Distribution Evidence

> Historical note (2026-07-20): this file records the original private-pilot verification. Public MIT-licensed distribution follows as `v0.1.0-rc.2`; the immutable `v0.1.0-rc.1` tag remains unchanged.

- Date: 2026-07-15
- Codex CLI: `0.141.0`
- Repository: `sabinanfranz/validated-development-harness-marketplace`
- Visibility: private
- Tag: `v0.1.0-rc.1`
- Annotated tag object: `1e177d33fceab29721bde23b8afd87a728f73b94`
- Peeled commit: `20b46bad6e1f2b456a52b04391bac032cb73aba2`
- Plugin version: `0.1.0-rc.1`

## Exact Tag Install

A fresh `CODEX_HOME` added the repository with the immutable tag and installed the plugin:

```bash
codex plugin marketplace add sabinanfranz/validated-development-harness-marketplace --ref v0.1.0-rc.1
codex plugin add validated-development-harness@validated-harnesses
```

The marketplace snapshot `HEAD`, the locally peeled tag, and the remote peeled tag all resolved to the same release commit. `codex plugin list --json` reported one enabled plugin at version `0.1.0-rc.1` with a Git marketplace source.

The canonical plugin source and installed cache passed `diff -qr`. Their independently computed content digests both equaled:

```text
2cdd1e0e2d96cb6fc0475a24d8b199e2358d2197786adea2d3311ca6a7d04d19
```

The installed cache contained one version directory and exactly these two skill directories:

```text
development-harness
validated-plan
```

## Fresh-Task Discovery

A fresh read-only Codex task ran with a separate empty `HOME`, so no user skill directory or OMC installation was available. Before and after reinstall, it returned exactly:

```text
validated-development-harness:development-harness, validated-development-harness:validated-plan
```

The discovery run did not execute either skill. Its workspace was empty before the lifecycle check and gained no generated or cache files.

## Upgrade And Reinstall

The profile removed the plugin, refreshed the pinned Git marketplace, and reinstalled the plugin. The refreshed snapshot remained at the tagged commit, the cache again matched the canonical plugin source byte-for-byte, and only version `0.1.0-rc.1` was present.

A workspace sentinel under `planning-runs/` kept the same SHA-256 before and after removal, marketplace refresh, reinstall, and the second fresh-task discovery:

```text
2444f96064ff60b5ec920fcdc3617b9f694ac4e276a748ebd51d8ea999460783
```

## Decision Boundary

This evidence supports **GO for a controlled private Git RC pilot**. Recipients require repository access and working Git credentials.

It does not authorize a public or stable release. The repository has no owner-selected license, and the remaining routing, resume, interruption recovery, containment, dirty-overlap, full execute/gap-closure, desktop-sharing, and public-directory gates remain open.
