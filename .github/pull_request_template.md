## Summary

What problem does this change address, and what changed?

## Change type

- [ ] implementation / bug fix
- [ ] tests / diagnostics / validation
- [ ] machine contract / Manifest
- [ ] research or artifact contract
- [ ] documentation / examples
- [ ] repository infrastructure / metadata
- [ ] maintenance / governance

## Affected surfaces

List the implementation, `MANIFEST.yaml`, active contracts, examples, documentation, or public metadata affected. Note related surfaces intentionally left unchanged.

## Contract and evidence impact

Describe inputs, outputs, failure behavior, compatibility, artifact identity, lineage, assertion basis, coverage, or reproducibility semantics affected.

## Verification performed

List exact commands, tests, scanners, exporters, schema checks, or external validators actually run and their observed results.

For a research verification claim, identify the reviewed commit and evidence receipt, the verification role, and the exact scope. Separate inspecting the inputs, converter revision and artifact lineage from independently rerunning the transformation or checking fidelity. Record independent acceptance only if it was actually performed; merge is a separate decision.

## Known limits / verification not performed

List relevant checks, optional tools, external validators, or environments not exercised. Do not present contract inspection or tool availability as an execution pass.

## Synchronization and historical impact

State which machine contracts, examples, current explanatory documents, or metadata must remain synchronized. Preserve dated/historical records when a current-document correction is sufficient.

## Security and privacy

Describe parser, converter, external-tool, input-data, permissions, or disclosure impact. Follow `SECURITY.md` for sensitive reports.

## Publication / metadata impact

State whether `CITATION.cff`, `codemeta.json`, `RELEASE_POLICY.md`, README, or other discovery surfaces must be updated.

## Rollback

Describe the smallest safe rollback.

## Review checklist

- [ ] The diff is limited to the stated purpose.
- [ ] Tests/checks described as passing were actually executed.
- [ ] Manifest/contracts/docs are synchronized where semantics changed.
- [ ] Structural or metadata success is not presented as scientific validation.
- [ ] Historical evidence was not silently rewritten to match later state.
- [ ] No credentials, private data, caches, or unrelated generated/local state is included.
