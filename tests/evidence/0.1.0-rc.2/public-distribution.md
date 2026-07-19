# Public Git Distribution Evidence

- Date: 2026-07-20
- Codex CLI: `0.141.0`
- Repository: `sabinanfranz/validated-development-harness-marketplace`
- Visibility: public
- License: MIT (`SPDX: MIT`)
- Tag: `v0.1.0-rc.2`
- Annotated tag object: `17ab11c9de8fb1c7b7d2d0fb2a72100c45a09c8e`
- Peeled commit: `4d7ddddbcd10df29d9b8a71317e890b29de5c526`
- Plugin version: `0.1.0-rc.2`

## License And Release

The tagged repository snapshot contains the standard MIT License with:

```text
Copyright (c) 2026 sabinanfranz
```

GitHub reports the repository as `PUBLIC` and recognizes the root license as `MIT`. GitHub Release `v0.1.0-rc.2` is published as a non-draft prerelease.

## Anonymous Install

An empty `HOME` and empty `CODEX_HOME` were used with system Git configuration disabled, the credential helper cleared, and terminal credential prompts disabled. Without a GitHub account or token, the environment:

1. resolved public `main` and the annotated `v0.1.0-rc.2` tag;
2. added the tagged repository as a Codex Git marketplace;
3. installed `validated-development-harness@validated-harnesses`.

The marketplace snapshot and peeled tag both resolved to:

```text
4d7ddddbcd10df29d9b8a71317e890b29de5c526
```

The installed plugin reported version `0.1.0-rc.2`, contained one cache version, and exposed exactly these two skill directories:

```text
development-harness
validated-plan
```

The canonical plugin source and anonymous installed cache passed `diff -qr`. Their independently computed content digests both equaled:

```text
785371cf8e1f0dee9c95bd270406ced9ccfa5e3b4bbfb9ff9fef2682f97c04ae
```

Both skill directories are byte-identical to the previously verified `v0.1.0-rc.1` private pilot; `v0.1.0-rc.2` changes distribution licensing, documentation, and manifest version only.

## Decision Boundary

This evidence supports **GO for public Git RC installation under MIT**. It does not declare a stable release or complete the separate public Plugins Directory submission requirements.
