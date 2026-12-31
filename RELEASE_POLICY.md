# Release and Archival Policy

> **Bilingual documentation scope / 双语文档边界（2026-11-13）**  
> **中文**：Git main、版本标签、RO-Crate 元数据和归档 DOI 不能代替实际内容与验证记录；历史材料保留其原始截止时间与验证状态  
> **English**: Git main, release tags, RO-Crate metadata, and archive DOIs cannot replace actual content or validation evidence. Historical material retains its original cutoff and verification status


This repository treats `main` as the current repository state and release tags as immutable point-in-time snapshots.

## Policy

- Create a release or tag only from a reviewed and merged `main` revision.
- A release records a historical snapshot; it does not override later repository state, governance, contracts, or evidence.
- Release identifiers may be repository-specific. Do not invent a semantic version where the repository has not established one.
- Add `version`, `date-released`, DOI, SWHID, or other archival identifiers to citation metadata only after those identifiers actually exist.
- Do not rewrite historical tags or releases to reflect later corrections; publish a new release or correction record instead.
- Archive externally only after the release snapshot and its metadata have been validated.

For current repository truth, follow the repository's native implementation, evidence, governance, and recovery surfaces rather than citation or archival metadata.

## Initial archived software publication — 2026-09-16

The repository has a public Zenodo software publication dated **2026-09-16**.

- Software-family concept DOI: [`10.5281/zenodo.22791404`](https://doi.org/10.5281/zenodo.22791404)
- Initial archived version DOI: [`10.5281/zenodo.22791405`](https://doi.org/10.5281/zenodo.22791405) for `v2026.09-open-research-baseline`
- Code repository: `https://github.com/lostlight530/auto-doc-engine`

The concept DOI identifies the software family; the version DOI identifies the September 16 archival release. Neither identifies every later `main` revision. Later changes are part of a specific archive only when that archive explicitly includes them.

A future archived release should preserve this record as point-in-time publication history and use its own confirmed release metadata. DOI presence, citation metadata, or archival availability does not by itself establish artifact truth, semantic equivalence, scientific validity, or reproduction.

## Verified archived version lineage (2026-10-10)

The September 16 publication described above is the **initial archival snapshot**; it is not the only release now registered under this software concept. The citation/CodeMeta DOI `10.5281/zenodo.22791404` is the **concept DOI**, not the DOI for the latest specific release.

| Archived release | Published/release date | Immutable version DOI |
| --- | --- | --- |
| `v2026.09-open-research-baseline` | 2026-09-16 | [`10.5281/zenodo.22791405`](https://doi.org/10.5281/zenodo.22791405) |
| `v2026.09-natural-month-close` | 2026-09-30 | [`10.5281/zenodo.23068471`](https://doi.org/10.5281/zenodo.23068471) |
| `v2026.10-open-research-production-framework` | 2026-10-04 | [`10.5281/zenodo.23137215`](https://doi.org/10.5281/zenodo.23137215) |

The October GitHub release [`v2026.10-open-research-production-framework`](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.10-open-research-production-framework) reports `published_at=2026-10-04T13:00:32Z`. These identifiers are confirmed public release/DOI records, **not a claim that present `main` was frozen in that snapshot**. The existing `CITATION.cff` September 16 date remains a recorded archival baseline; do not silently rewrite it into a present-day retrieval or publication date. This documentation note creates **no new software release, DOI, prospective observation, or evidence of external research adoption**. The [independent identity audit](https://github.com/lostlight530/research-software-identity-audit) observes ten fixed software objects and remains an external control repository, not an eleventh research sample.

## Archived checkpoint — 2026-10-14

The fourth archived version is [v2026.10-fourteen-day-evidence-checkpoint](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.10-fourteen-day-evidence-checkpoint).

- Version DOI: [10.5281/zenodo.23365510](https://doi.org/10.5281/zenodo.23365510)
- GitHub `published_at`: `2026-10-14T11:14:54Z`
- Tagged source commit: [`6a471f0d2014d8b456066246ca7eb43b7870c942`](https://github.com/lostlight530/auto-doc-engine/tree/6a471f0d2014d8b456066246ca7eb43b7870c942)
- Software-family concept DOI: [10.5281/zenodo.22791404](https://doi.org/10.5281/zenodo.22791404)

Use the version DOI for this exact checkpoint and the concept DOI for the software family. `CITATION.cff` and CodeMeta retain the family identifier and recorded September 16 baseline date. Later changes to `main` belong to subsequent repository state; the checkpoint tag remains unchanged.

### Fixed publication, evolving provenance / 固定出版对象与持续演进

**中文**：软件家族 concept DOI `10.5281/zenodo.22791404` 与各次 version DOI 是不同引用层；`main` 可加入新的 AST、审计、lineage 和 RO-Crate 能力，但不会追溯改变旧 tag 的代码；完整复现需要准确源码 revision、输入／输出摘要、工具和 schema 版本、运行命令、实际结果及其限制，归档文件存在并不证明真实重现成功

**English**: Concept DOI `10.5281/zenodo.22791404` and specific version DOIs name different citation identities. `main` may evolve AST, audits, lineage and RO-Crate capabilities without changing archived tag contents. Reproduction requires exact revision, input/output digests, tool/schema versions, executed command, result and limitations. Archive presence alone does not prove a successful rerun

## Open-science reuse and research records

- Cite the software family through [CITATION.cff](CITATION.cff) or [CodeMeta](codemeta.json); cite the version DOI above when a result depends on this checkpoint.
- Use the linked tagged source commit for code inspection and retrieval, and record the revision, environment, procedure and observed result when performing a rerun.
- Follow [OPEN_RESEARCH.md](OPEN_RESEARCH.md) and the repository-native research contracts; use [RESEARCH_TEMPLATE.md](RESEARCH_TEMPLATE.md) for a new bounded research record where a more specific native template does not apply.
- Reuse repository-owned material under [LICENSE](LICENSE), preserve [authorship attribution](AUTHORS), and submit changes through [CONTRIBUTING.md](CONTRIBUTING.md).
- Keep later findings and corrections in new dated records so the archived checkpoint remains recoverable.


## Archived checkpoint — 2026-11-10

The November 10 archived repository snapshot is `v2026.11-ten-day-evidence-checkpoint`. See [current GitHub Releases](https://github.com/lostlight530/auto-doc-engine/releases) for newer tags; the GitHub release list does not by itself verify a Zenodo archive or version DOI.

- GitHub Release: [v2026.11-ten-day-evidence-checkpoint](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.11-ten-day-evidence-checkpoint)
- GitHub release published: `2026-11-10T14:40:43Z`
- Tagged source commit: [`9f9053330a7075826bb0a17156bfff6a39c4139b`](https://github.com/lostlight530/auto-doc-engine/commit/9f9053330a7075826bb0a17156bfff6a39c4139b)
- Zenodo exact-version record: [10.5281/zenodo.24112471](https://doi.org/10.5281/zenodo.24112471)
- Software-family concept DOI: [10.5281/zenodo.22791404](https://doi.org/10.5281/zenodo.22791404)

The Zenodo version record identifies the exact GitHub tag as its source reference. This is an immutable 2026-11-10 snapshot; subsequent changes on `main` are not part of this archive. The concept DOI remains the software-family identifier and is intentionally distinct from the version DOI.

## Additional archived versions (registry read 2026-12-31 UTC)

The [DataCite software-family record](https://api.datacite.org/dois/10.5281/zenodo.22791404) returns ten `HasVersion` relations, including the five additional checkpoint identities below. Each listed version record returned HTTP 200, identifies the same family with `IsVersionOf`, and links its named GitHub tree with `IsSupplementTo`. GitHub's tag-ref API independently returned the listed commit identity for each tag. The issue dates are DataCite `Issued` dates, not GitHub merge times.

| DataCite issued | GitHub release tag | Tagged source commit | Exact version DOI / registration metadata |
| --- | --- | --- | --- |
| 2026-10-30 | [`v2026.10-30-evidence-snapshot`](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.10-30-evidence-snapshot) | [`fef967f84c3c1c25a014ba5348ffdc268a6dc733`](https://github.com/lostlight530/auto-doc-engine/commit/fef967f84c3c1c25a014ba5348ffdc268a6dc733) | [`10.5281/zenodo.23811383`](https://doi.org/10.5281/zenodo.23811383) · [metadata](https://api.datacite.org/dois/10.5281/zenodo.23811383) |
| 2026-11-20 | [`v2026.11-twenty-day-evidence-checkpoint`](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.11-twenty-day-evidence-checkpoint) | [`815ad2dbf3489d3d11d51fc13b08fc15d7b4bf58`](https://github.com/lostlight530/auto-doc-engine/commit/815ad2dbf3489d3d11d51fc13b08fc15d7b4bf58) | [`10.5281/zenodo.24387210`](https://doi.org/10.5281/zenodo.24387210) · [metadata](https://api.datacite.org/dois/10.5281/zenodo.24387210) |
| 2026-11-30 | [`v2026.11-30-evidence-checkpoint`](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.11-30-evidence-checkpoint) | [`998d2701a522073ad9c7a51a122e945860261cc9`](https://github.com/lostlight530/auto-doc-engine/commit/998d2701a522073ad9c7a51a122e945860261cc9) | [`10.5281/zenodo.24683509`](https://doi.org/10.5281/zenodo.24683509) · [metadata](https://api.datacite.org/dois/10.5281/zenodo.24683509) |
| 2026-12-10 | [`v2026.12-10-d10-as-of-evidence-checkpoint`](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.12-10-d10-as-of-evidence-checkpoint) | [`9a723653db5c81a1aadea58b469ab7f14bff9588`](https://github.com/lostlight530/auto-doc-engine/commit/9a723653db5c81a1aadea58b469ab7f14bff9588) | [`10.5281/zenodo.25039095`](https://doi.org/10.5281/zenodo.25039095) · [metadata](https://api.datacite.org/dois/10.5281/zenodo.25039095) |
| 2026-12-20 | [`v2026.12-20-d20-as-of-evidence-checkpoint`](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.12-20-d20-as-of-evidence-checkpoint) | [`a7940dcf64dd467223ca4596459fc936499025ac`](https://github.com/lostlight530/auto-doc-engine/commit/a7940dcf64dd467223ca4596459fc936499025ac) | [`10.5281/zenodo.25440930`](https://doi.org/10.5281/zenodo.25440930) · [metadata](https://api.datacite.org/dois/10.5281/zenodo.25440930) |

The initial archive's [DataCite record](https://api.datacite.org/dois/10.5281/zenodo.22791405) also returned `IsVersionOf` for the concept DOI. The register reconciles published identifiers and tag references only; archive payload equality, actual scientific rerun and external adoption were not assessed. No publication, metadata change, traffic count or calendar-year closure is implied.

## December 31 archived release — registry follow-up

| DataCite issued | GitHub release tag | Tagged source commit | Exact version DOI / registration metadata |
| --- | --- | --- | --- |
| 2026-12-31 | [`v2026.12-31-evidence-snapshot`](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.12-31-evidence-snapshot) | [`f54627d6cc371bef39e614ec3907dae2becef102`](https://github.com/lostlight530/auto-doc-engine/commit/f54627d6cc371bef39e614ec3907dae2becef102) | [`10.5281/zenodo.25827191`](https://doi.org/10.5281/zenodo.25827191) · [metadata](https://api.datacite.org/dois/10.5281/zenodo.25827191) |

The version record identifies the existing concept family via `IsVersionOf` and the named GitHub tree via `IsSupplementTo`. The tag ref resolves to the commit above. This is registration navigation only; it neither changes the earlier registry observation nor claims archive payload equality or additional research execution.
