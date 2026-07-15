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
- The private Git tag and exact-ref install are now verified separately in `../0.1.0-rc.1/git-distribution.md`; a public repository and public redistribution rights remain unavailable until the owner selects a license.
- Resume compatibility, immutable-owner rejection, pending-write interruption recovery, incompatible-artifact migration, symlink/junction/reparse containment, dirty-overlap authority, full execute/gap closure, and harness-owned Level 3 paths receive forward tests.
- Full Korean/English routing matrix is run three fresh tasks per explicit, implicit, and negative case.
- Desktop workspace sharing and, if chosen, public Plugins Directory metadata/publisher/listing requirements are completed.

Decision: **GO for controlled local-checkout and private Git RC pilots; NO-GO for stable, public Git, or public-directory release.**
