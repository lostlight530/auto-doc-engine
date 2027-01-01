# Source/Object Register — Stage L / 2026-Q4

- Repository: `lostlight530/auto-doc-engine`; register/access date: 2026-10-19; source cutoff: 2026-10-19
- Unit of analysis: **upstream release/version**, distinct from an independently reproduced experiment or downstream implementation.
- Object ID `O*` != source ID `S*`; a publisher's release description and tag are **one originating source family**.
- Status: `PARTIAL / QUARTER_OPEN`.

| Object | Canonical release | Release event date | Source | Source family | Decision | Provenance / authority limit |
|---|---|---|---|---|---|---|
| O9 | `jgm/pandoc@3.12.1` | 2026-10-08 | [S9](https://github.com/jgm/pandoc/releases/tag/3.12.1) | `jgm/pandoc` | `INCLUDE` | Official project release notice only; not local runtime or external replication |
| O10 | `astral-sh/uv@0.13.0` | 2026-10-09 | [S10](https://github.com/astral-sh/uv/releases/tag/0.13.0) | `astral-sh/uv` | `INCLUDE` | Official project release notice only; not local runtime or external replication |

## Same-origin duplication, correction, unresolved identity
Different tags are different versioned events, not independent corroborations of the same proposition. Upstream documentation rephrasing or mirrors are not additional object counts. No source-object identity conflict was found **within the selected records**; identities outside these records were not investigated. Versioned statements may later need correction without rewriting this register's time-bound observation.

## Not selected / source-selection boundary
- Every included month contains at least one source-backed selected event; completeness beyond these sources is not claimed.

## 2026-12-10 source-bounded continuation / 12 月 10 日现有证据

Append-only selection; October O9/O10 and S9/S10 retain their original cutoff. Dates from GitHub `published_at` below were converted independently to Shanghai. Two releases, one producer family, no independent reproduction

| Object | Version and release identity | Publication UTC → Shanghai | Source and directness | Decision and limit |
|---|---|---|---|---|
| O11 | `astral-sh/uv@0.13.11` Release 465260396 | `2026-12-01T18:57:58Z` → `2026-12-02T02:57:58+08:00` | [S11 release](https://github.com/astral-sh/uv/releases/tag/0.13.11), [S11a implementation and test diff #23382](https://github.com/astral-sh/uv/pull/23382) | INCLUDE: locked-resolution admission, including frozen; release and patch share origin |
| O12 | `astral-sh/uv@0.13.13` Release 469347524 | `2026-12-04T15:28:05Z` → `2026-12-04T23:28:05+08:00` | [S12 release](https://github.com/astral-sh/uv/releases/tag/0.13.13), [S12a omitted metadata #23385](https://github.com/astral-sh/uv/pull/23385), [S12b variant wheels #23383](https://github.com/astral-sh/uv/pull/23383) | INCLUDE: documented writer-side conditions; merge is not publication, neither is receiver replay |

Access: 2026-12-10 Asia/Shanghai. Same-origin sources may clarify different steps but cannot multiply evidence of external correctness. Neither object replaces the October uv object in its historical window. November supporting sources remain owned by the November narrative. See [the L2 supplement](L2_UV_0130.md) for exclusions and held claims

## December 27 successor source register

Continuation after the Dec10 original cutoff `2026-12-10T05:49:36Z` UTC; release-list readback `2026-12-27T03:01:23.994Z`–`2026-12-27T03:01:25.529Z` UTC. 6 newly selected version objects, preserving 2 original December objects and the October/November history. No independent runtime or acceptance receipt.

| Object | Release / fixed tag commit | Publication UTC / Shanghai | Evidence lens |
| --- | --- | --- | --- |
| O-D27-01 | [astral-sh/uv 0.13.14](https://github.com/astral-sh/uv/releases/tag/0.13.14) · Release 476871336 · [4cfccfead462cb297673f397d565449fd187d2e2](https://github.com/astral-sh/uv/commit/4cfccfead462cb297673f397d565449fd187d2e2) | 2026-12-10T15:16:26Z / 2026-12-10T23:16:26.000+08:00 | S-D27-01; Plan versus applied lock/environment |
| O-D27-02 | [astral-sh/uv 0.13.15](https://github.com/astral-sh/uv/releases/tag/0.13.15) · Release 479380592 · [4beab086383cda16c11141168a697f9ef11197db](https://github.com/astral-sh/uv/commit/4beab086383cda16c11141168a697f9ef11197db) | 2026-12-12T10:36:16Z / 2026-12-12T18:36:16.000+08:00 | S-D27-02; Conditional continuation and complete representation |
| O-D27-03 | [astral-sh/uv 0.13.16](https://github.com/astral-sh/uv/releases/tag/0.13.16) · Release 484236828 · [8787597ab4842eb878e819fd0620e74ea7188d1e](https://github.com/astral-sh/uv/commit/8787597ab4842eb878e819fd0620e74ea7188d1e) | 2026-12-16T03:51:36Z / 2026-12-16T11:51:36.000+08:00 | S-D27-03; Installed inventory and interpreter identity |
| O-D27-04 | [astral-sh/uv 0.13.17](https://github.com/astral-sh/uv/releases/tag/0.13.17) · Release 485496586 · [d5cdcc6f2ac75ce6eeb897bfa179389fd42a7dbe](https://github.com/astral-sh/uv/commit/d5cdcc6f2ac75ce6eeb897bfa179389fd42a7dbe) | 2026-12-16T21:39:26Z / 2026-12-17T05:39:26.000+08:00 | S-D27-04; Resolved environment/path and cached file isolation |
| O-D27-05 | [jgm/pandoc 3.15](https://github.com/jgm/pandoc/releases/tag/3.15) · Release 485980579 · [b9c90f7a582ebfc4ae4b5b8a9bd10c6e1ed92ab9](https://github.com/jgm/pandoc/commit/b9c90f7a582ebfc4ae4b5b8a9bd10c6e1ed92ab9) | 2026-12-17T07:29:50Z / 2026-12-17T15:29:50.000+08:00 | S-D27-05; Ordered metadata and resource identity |
| O-D27-06 | [astral-sh/uv 0.14.0](https://github.com/astral-sh/uv/releases/tag/0.14.0) · Release 487145169 · [5fa93ac02c84eea0a6dd6eb672562b94d79a75a6](https://github.com/astral-sh/uv/commit/5fa93ac02c84eea0a6dd6eb672562b94d79a75a6) | 2026-12-17T22:59:47Z / 2026-12-18T06:59:47.000+08:00 | S-D27-06; Conditional content-addressed cache |

### Constituent source checks (not additional release objects)

- S-D27-01: [official release detail](https://github.com/astral-sh/uv/releases/tag/0.13.14) and resolved tag, Plan versus applied lock/environment. Preview report distinguishes creation/replacement/update, dry-run is not actual write.
  - S-D27-01-23624: [change 23624 files](https://github.com/astral-sh/uv/pull/23624/files), [merge object](https://github.com/astral-sh/uv/commit/01c741359815a2cc7d00ff8bd93eb5fbc1394c8d), merged 2026-12-08T17:01:58Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-01-23627: [change 23627 files](https://github.com/astral-sh/uv/pull/23627/files), [merge object](https://github.com/astral-sh/uv/commit/bb710c9be5cf80211b8d19065534bbc437471993), merged 2026-12-08T17:44:21Z; merge-to-tag compare ahead with behind=0 (ancestor).
- S-D27-02: [official release detail](https://github.com/astral-sh/uv/releases/tag/0.13.15) and resolved tag, Conditional continuation and complete representation. Weak ETag can revalidate but cannot prove byte-resume identity.
  - S-D27-02-23695: [change 23695 files](https://github.com/astral-sh/uv/pull/23695/files), [merge object](https://github.com/astral-sh/uv/commit/c9f50bbab8dda4151c0dbcb314f0b82d29e56142), merged 2026-12-11T17:46:07Z; merge-to-tag compare ahead with behind=0 (ancestor).
- S-D27-03: [official release detail](https://github.com/astral-sh/uv/releases/tag/0.13.16) and resolved tag, Installed inventory and interpreter identity. Generated RECORD is a derived artifact, not original archive metadata.
  - S-D27-03-20569: [change 20569 files](https://github.com/astral-sh/uv/pull/20569/files), [merge object](https://github.com/astral-sh/uv/commit/7074605ee2964fb02129b42e5ffa1dad83037ed1), merged 2026-12-15T10:52:50Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-03-23634: [change 23634 files](https://github.com/astral-sh/uv/pull/23634/files), [merge object](https://github.com/astral-sh/uv/commit/5c61cc9be6c348c56bee442000bfec19e3cc8e8c), merged 2026-12-14T22:56:58Z; merge-to-tag compare ahead with behind=0 (ancestor).
- S-D27-04: [official release detail](https://github.com/astral-sh/uv/releases/tag/0.13.17) and resolved tag, Resolved environment/path and cached file isolation. Redirect path does not identify independently isolated bytes; atomic replacement fixture.
  - S-D27-04-23813: [change 23813 files](https://github.com/astral-sh/uv/pull/23813/files), [merge object](https://github.com/astral-sh/uv/commit/12d2b7188e12277a74b1cece0a5d15035d6af455), merged 2026-12-16T11:49:35Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-04-23947: [change 23947 files](https://github.com/astral-sh/uv/pull/23947/files), [merge object](https://github.com/astral-sh/uv/commit/17f1da518d4aa6b691ef6959165ff9c75308874a), merged 2026-12-16T19:25:03Z; merge-to-tag compare ahead with behind=0 (ancestor).
- S-D27-05: [official release detail](https://github.com/jgm/pandoc/releases/tag/3.15) and resolved tag, Ordered metadata and resource identity. Source tag metadata reader and default resource selection; association/ordering/actual output separate.
  - S-D27-05-fixed: tag source [Readers/Metadata.hs](https://github.com/jgm/pandoc/blob/b9c90f7a582ebfc4ae4b5b8a9bd10c6e1ed92ab9/src/Text/Pandoc/Readers/Metadata.hs) blob `050fc24c1c36b97c5acdb38a6b463a62876890a7`, [Data.hs](https://github.com/jgm/pandoc/blob/b9c90f7a582ebfc4ae4b5b8a9bd10c6e1ed92ab9/src/Text/Pandoc/Data.hs) blob `b389ff4b0097aef3fdbf343076cc636e7463b178`, [MANUAL.txt](https://github.com/jgm/pandoc/blob/b9c90f7a582ebfc4ae4b5b8a9bd10c6e1ed92ab9/MANUAL.txt) blob `e8a507571fce97de513762c3761595c8b311a586`; PR route 12046 HTTP 404 (not an absence claim).
- S-D27-06: [official release detail](https://github.com/astral-sh/uv/releases/tag/0.14.0) and resolved tag, Conditional content-addressed cache. One cited PR diverges from release tag; actual tag checked; aliases rejected when hashing.
  - S-D27-06-23819: [change 23819 files](https://github.com/astral-sh/uv/pull/23819/files), [merge object](https://github.com/astral-sh/uv/commit/bdb6b66cbb41c4c2e5b77ad4b795017abe1c15ae), merged 2026-12-14T21:15:09Z; release reference but merge-to-tag compare diverged (behind 16/ahead 148); not an ancestor claim, inspect tag code instead.
  - S-D27-06-23948: [change 23948 files](https://github.com/astral-sh/uv/pull/23948/files), [merge object](https://github.com/astral-sh/uv/commit/d40527609add1ec7dece7f56327ba4817d31303b), merged 2026-12-17T21:33:55Z; merge-to-tag compare ahead with behind=0 (ancestor).
  - S-D27-06-fixed: tag [distribution_database.rs](https://github.com/astral-sh/uv/blob/5fa93ac02c84eea0a6dd6eb672562b94d79a75a6/crates/uv-distribution/src/distribution_database.rs) blob `b5eec317069b798f5acec8b053fe681707a9b6c0`, [stream.rs](https://github.com/astral-sh/uv/blob/5fa93ac02c84eea0a6dd6eb672562b94d79a75a6/crates/uv-extract/src/stream.rs) blob `2635b7bd89393fd07bf448693c6de936b5cb952e`: validation-aware content addressing and conflicting path handling.

[December month-to-date analysis](MONTH_2026_12_RECONSTRUCTION.md) separates the predecessor and successor periods, directly observed source identity, source statement, counterexample interpretation and unperformed runtime checks. No source is made independent merely by multiple related URLs.

## 2027-01-01 end-window source reconciliation

The historical selected-source acquisition ended at `2026-12-27T03:01:25.529Z`. On 2027-01-01 Asia/Shanghai, after the calendar window closed, the connected GitHub read interface queried each named project's `GET /repos/{owner}/{repo}/releases?per_page=30&page=1` and each selected `/releases/tags/{tag}` record. The successor interval is strictly after that acquisition cutoff and before `2026-12-31T16:00:00Z` (2027-01-01 00:00 Asia/Shanghai, end exclusive). Each page returned 30 records and reached earlier than the cutoff; the selected stable, non-draft tag bodies were returned. No later stable release in a checked stream is not evidence of no commits, private/unlisted work or ecosystem activity. This is a bounded known-source publication check, not a comprehensive survey. The original source cutoffs are not overwritten.

| Known stream | Returned | Oldest publication UTC | Newest publication UTC | New eligible stable records |
| --- | ---: | --- | --- | ---: |
| [astral-sh/uv releases](https://github.com/astral-sh/uv/releases) | 30 | 2026-09-15T02:19:30Z | 2026-12-17T22:59:47Z | 0 |
| [jgm/pandoc releases](https://github.com/jgm/pandoc/releases) | 30 | 2024-05-11T21:11:19Z | 2026-12-17T07:29:50Z | 0 |

Exact release-by-tag metadata and nonempty release bodies were reread for 10/10 admitted version records, with stable/non-draft status. The 2 original October records and 8 December records remain identifiable; November monthly objects remain contextual, not newly admitted. No additional stable selected tag occurred in the named streams during the checked interval; existing register identities and counts remain unchanged.
