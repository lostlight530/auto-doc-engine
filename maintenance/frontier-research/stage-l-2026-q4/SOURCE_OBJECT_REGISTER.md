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
