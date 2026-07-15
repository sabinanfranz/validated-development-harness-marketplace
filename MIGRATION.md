# Migration from standalone skills

Codex does not merge skills that share a name. Installing this plugin while standalone copies remain enabled can produce duplicate selectors and nondeterministic routing.

## Before installation

Check the user and repository skill locations for these names:

```text
validated-plan
development-harness
validated-plan-only
```

Common locations include:

```text
~/.agents/skills/
~/.codex/skills/
<repository>/.agents/skills/
```

Back up or disable standalone copies before installing the plugin. Do not delete legacy project `.codex/plans` directories or new `planning-runs` directories; they contain workflow artifacts, not installed skill code.

Legacy copies that mention `.omc`, external role packages, or a separate planning-only skill are not compatible with this plugin's runtime contract.

### Detect enabled copies

From the repository where the plugin will be used, inspect these exact candidate directories. Missing paths are harmless:

```bash
ls -d \
  "$HOME/.codex/skills/validated-plan" \
  "$HOME/.codex/skills/development-harness" \
  "$HOME/.codex/skills/validated-plan-only" \
  "$HOME/.agents/skills/validated-plan" \
  "$HOME/.agents/skills/development-harness" \
  "$HOME/.agents/skills/validated-plan-only" \
  .codex/skills/validated-plan \
  .codex/skills/development-harness \
  .codex/skills/validated-plan-only \
  .agents/skills/validated-plan \
  .agents/skills/development-harness \
  .agents/skills/validated-plan-only \
  2>/dev/null
```

For each path printed, move the whole directory outside every active `skills/` directory and keep it as a backup. For example:

```bash
mkdir -p "$HOME/codex-skill-backups"
mv "$HOME/.codex/skills/validated-plan" "$HOME/codex-skill-backups/validated-plan"
```

Use a distinct backup name if that destination already exists. Do not merge files and do not delete the old copy until the plugin has passed a new-task smoke test. Repeat detection after moving; the command should print no path for all three legacy names.

### Detect copies on Windows PowerShell

```powershell
$names = @("validated-plan", "development-harness", "validated-plan-only")
$roots = @(
  (Join-Path $HOME ".codex\skills"),
  (Join-Path $HOME ".agents\skills"),
  (Join-Path (Get-Location) ".codex\skills"),
  (Join-Path (Get-Location) ".agents\skills")
)
$roots | ForEach-Object {
  $root = $_
  $names | ForEach-Object { Join-Path $root $_ }
} | Where-Object { Test-Path -LiteralPath $_ }
```

Move every printed directory outside an active `skills` directory and keep it as a backup. Use `Move-Item -LiteralPath <source> -Destination <unique-backup-path>`; never overwrite an existing backup.

### Detect another installed plugin that provides the same skill

Standalone paths are not the only collision source. First run:

```bash
codex plugin list --json
```

Then inspect installed plugin caches for another `skills/validated-plan` or `skills/development-harness` directory. On POSIX:

```bash
find "$HOME/.codex/plugins/cache" -type d \
  \( -path '*/skills/validated-plan' -o -path '*/skills/development-harness' \) \
  -print 2>/dev/null
```

On PowerShell:

```powershell
Get-ChildItem (Join-Path $HOME ".codex\plugins\cache") -Directory -Recurse -ErrorAction SilentlyContinue |
  Where-Object {
    $_.Parent.Name -eq "skills" -and
    $_.Name -in @("validated-plan", "development-harness")
  } |
  Select-Object -ExpandProperty FullName
```

The result may include this plugin's own installed cache. If any other installed plugin provides either name, remove the conflicting plugin with its exact `pluginId` from `codex plugin list --json`, or do not install this bundle. Do not delete cache folders by hand.

## Artifact compatibility

Each new run stores a protocol and schema version in `run-state.md`.

- Matching protocol/schema plus immutable identity, authority, goal/source digests, workspace, artifact path, and a valid state tuple: `mode=resume` may continue at the recorded action.
- Any protocol/schema or immutable-identity mismatch: stop at `migration_required`; do not guess or rewrite the old artifacts.
- No `run-state.md`: treat the directory as legacy evidence and start a new run directory unless the user explicitly approves a manual migration.

Artifacts from standalone or pre-`0.1.0` copies have no declared automatic compatibility. Preserve them as evidence and begin a new run directory unless a human performs and approves a field-by-field migration.

The plugin defaults new artifacts to `planning-runs/{slug}`. This avoids the project `.codex` path, which may be protected by the standard Codex workspace-write policy. Do not move a legacy run and call it compatible; begin a new run and cite the legacy directory as an input.

## Rollback

Removing this plugin leaves workspace artifacts intact. A rollback may re-enable a previous standalone skill, but do not run two enabled copies with the same skill name at once.
