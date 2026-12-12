# Upstream retirement and deletion readiness

## Current decision: keep upstream repositories until consumer migration is verified

The central consolidation preserves every tracked file at each of the eight selected source heads. It does not automatically transfer Git commit history, other branches/tags, issues/PRs/releases, repository settings, secrets, webhooks, Actions history or product adoption records. A successful central merge must not be presented as proof those dependencies disappeared.

Before deletion:

1. Run the central54-file snapshot/hash checks and verify the deployed standards links.
2. Export and retain any required Git histories, tags/releases, issue/PR records and repository settings privately. Do not publish unreviewed historical secrets or removed content.
3. Audit every consuming product's current default branch. Search URLs, raw URLs, owner/repository identifiers, pinned commits, workflow checkout/downloads, scripts and configuration validators. Search results are evidence, not proof that unindexed/private branches were scanned.
4. Migrate real consumers through their own reviewed PRs. A repository-only config field cannot silently become a folder URL. Preserve historical adoption evidence and validate the new immutable central reference.
5. Re-run the audit after consumers merge and confirm there are no active dependencies on repositories being deleted. Verify product checks and the central live site.
6. Record an explicit deletion-ready receipt with the evidence. Until then, retain the originals; making them read-only archives is the reversible retirement option.

Original repositories are not deleted or archived by this consolidation. The owner can delete them after this checklist is complete. Current snapshot provenance is in source-manifest.json; canonical folder routes are in reference-map.json.
