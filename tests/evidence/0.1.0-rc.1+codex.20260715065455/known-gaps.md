# Known Gaps And Release Decision

## Proven For This Build

- Local marketplace installation in two isolated profiles.
- Exact two-skill discovery in fresh tasks.
- Canonical source and both installed caches are byte-identical.
- Local plugin removal, marketplace removal, marketplace re-add, and reinstall preserve workspace artifacts and the source checkout.
- Direct non-Git `validated-plan` plan-only forward behavior, deterministic digests, no product/cache writes, and truthful degraded-review stop.
- No runtime reliance on OMC, MCP servers, external agent packages, Git, or separate Python/Node/Ruby/Perl protocol runtimes in the tested path.

## Still Required Before Stable Or Public Release

- Repository owner selects a license and real publisher identity.
- Repository URL, commit/tag, and remote publication are created; a fresh Git-ref install/update is tested.
- Resume compatibility, immutable-owner rejection, pending-write interruption recovery, incompatible-artifact migration, symlink/junction/reparse containment, dirty-overlap authority, full execute/gap closure, and harness-owned Level 3 paths receive forward tests.
- Full Korean/English routing matrix is run three fresh tasks per explicit, implicit, and negative case.
- Desktop workspace sharing and, if chosen, public Plugins Directory metadata/publisher/listing requirements are completed.

Decision: **GO for a controlled local-checkout pilot; NO-GO for stable, Git-distributed, or public-directory release.**
