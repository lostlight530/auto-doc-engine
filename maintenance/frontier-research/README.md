# Frontier Research Documentation

**Repository:** `lostlight530/auto-doc-engine`  
**Research layer:** longitudinal frontier research / non-normative to runtime  
**First-batch specification:** 2026-09-19  
**Default stage horizon:** one three-month research stage  
**Primary specification:** [FIRST_BATCH_SPECIFICATION.md](FIRST_BATCH_SPECIFICATION.md)

## Research, not a maintenance log

This directory contains research artifacts. Its purpose is to formulate questions, collect and discriminate evidence, preserve counterevidence, analyse change, synthesize findings, and support longitudinal interpretation.

The directory lives under `maintenance/` because frontier research must remain governable, dated, reviewable, and recoverable alongside repository maintenance. That location does **not** turn the contents into activity logs.

```text
research artifact != activity log
search record != research conclusion
source register != source-count metric
stage index != stage synthesis
stage close != final truth
```

No template has a target word count. Do not simplify a research structure merely to reduce tokens, file size, or review effort. Omit a section only when it is genuinely not applicable and state why.

## Repository research lens

This repository studies external research-engineering developments through: **research artifacts, document evidence, provenance, process disclosure, typed lineage, research objects, artifact durability, and multi-format research records.**

## First-batch document family

- [STAGE_BRIEF_TEMPLATE.md](STAGE_BRIEF_TEMPLATE.md) — research protocol / study design for a three-month stage
- [RESEARCH_PART_TEMPLATE.md](RESEARCH_PART_TEMPLATE.md) — one independently inspectable research question or bounded sub-study
- [SOURCE_OBJECT_REGISTER_TEMPLATE.md](SOURCE_OBJECT_REGISTER_TEMPLATE.md) — distinguishes research objects/events from the sources that report them
- [EVIDENCE_CHART_TEMPLATE.md](EVIDENCE_CHART_TEMPLATE.md) — structured extraction/charting across selected evidence
- [STAGE_SYNTHESIS_TEMPLATE.md](STAGE_SYNTHESIS_TEMPLATE.md) — whole-stage interpretation built from completed research parts
- [LONGITUDINAL_INDEX_TEMPLATE.md](LONGITUDINAL_INDEX_TEMPLATE.md) — chronology and routing across stages; not a research conclusion
- [LONGITUDINAL_SYNTHESIS_TEMPLATE.md](LONGITUDINAL_SYNTHESIS_TEMPLATE.md) — research across multiple stages
- [CORRECTION_RECONCILIATION_TEMPLATE.md](CORRECTION_RECONCILIATION_TEMPLATE.md) — forward correction without silent history rewrite
- [STAGE_HANDOFF_TEMPLATE.md](STAGE_HANDOFF_TEMPLATE.md) — bounded export to cross-repository/L3 synthesis without authority transfer
- [CONTRIBUTOR_STATEMENT_TEMPLATE.md](CONTRIBUTOR_STATEMENT_TEMPLATE.md) — research responsibility and contribution attribution separated from tool provenance
- [RESEARCH_REVIEW_TEMPLATE.md](RESEARCH_REVIEW_TEMPLATE.md) — method/evidence/synthesis review, including reviewer-independence status

## External method calibration

The first-batch specification was calibrated on 2026-09-19 against current public research-method guidance. These are informative precedents, not compliance claims:

- OSF Projects / Components — modular research organization and separately configurable components: https://help.osf.io/article/353-welcome-to-projects
- OSF preregistration/update guidance — timestamped plans and transparent later updates: https://help.osf.io/article/626-simplifying-the-preregistration-process and https://help.osf.io/article/330-welcome-to-registrations
- Cochrane Handbook Chapter 4 — planned searching, documented searches, source selection, and distinction between a study and multiple reports: https://training.cochrane.org/handbook/current/chapter-04
- PRISMA-Search (PRISMA-S) — reporting guidance for literature searches, including information sources, search strategies, limits, dates, and record-management transparency: https://www.prisma-statement.org/prisma-search
- PRISMA-ScR — explicit objectives, eligibility, sources, charting methods, results, limitations, and conclusions for scoping reviews: https://www.prisma-statement.org/scoping
- JBI Manual for Evidence Synthesis, Scoping Reviews — protocol, aligned questions/eligibility, searching, selection, extraction/charting, analysis, presentation, and summary: https://jbi-global-wiki.refined.site/space/MANUAL/355862497/10.%2BScoping%2Breviews%C2%A0
- W3C PROV — provenance as relations among entities, activities, and responsible agents: https://www.w3.org/TR/prov-overview/ and https://www.w3.org/TR/prov-primer/
- RO-Crate 1.3 — research-object metadata and provenance for creation/update actions: https://www.researchobject.org/ro-crate/specification/1.3/
- CRediT — contributor-role transparency; roles are contribution descriptors, not authorship rules: https://credit.niso.org/
- The Turing Way Research Compendia — keeping digital research parts together while separating methods/data/output and preserving a clear research structure: https://book.the-turing-way.org/reproducible-research/compendia/
- Cochrane living-review guidance — update frequency, update triggers, and method-review decisions should be explicit when a research product is maintained over time: https://www.cochrane.org/learn/courses-and-resources/interactive-learning/module-14-conducting-living-systematic-reviews

### Explicit non-claims

```text
three-month stage != external standard
this research family != PRISMA compliance
this research family != JBI scoping-review compliance
this research family != Cochrane systematic review
web search != exhaustive literature search
structured documentation != scientific validity
source count != evidence quality
```

## Repository-specific hard boundaries

- `lineage != truth`
- `supersedes != predecessor invalid`
- `hash identity != semantic equivalence`
- `assertion basis != correctness`
- `coverage != quality`
- `research-object packaging != independent reproduction`

These remain in force in every retrospective, live, longitudinal, correction, handoff, and review artifact.

## Versioning rule

Every instantiated stage records the specification/template version it used. Later template improvements do not retroactively change the method used by an earlier stage. Substantive historical corrections are additive and use correction/reconciliation records.

See [FIRST_BATCH_SPECIFICATION.md](FIRST_BATCH_SPECIFICATION.md) for the complete artifact relationships, completion rules, and authority boundaries.

<a id="stage-research-history"></a>
## A–L research history / A–L 阶段研究脉络

Read this as a guide to the recorded research, not a list of repository releases or independent reproductions. A–K link to their archived syntheses; L now links to the post-calendar partial synthesis, with its original brief retained. The 35 historical monthly reconstructions through November and the open December month-to-date record, source registers, reviews, and cross-year syntheses remain separately dated in the [longitudinal index](LONGITUDINAL_INDEX.md)

这是研究脉络导读，不是本仓发布日志，也不代表独立复现实验。A–K 指向已归档的综合，L 指向跨年后有边界的综合，原简报保留；截至 11 月的 35 份月度重建、选源、评审和跨年综合在[纵向索引](LONGITUDINAL_INDEX.md)保留各自日期

| Stage / 阶段 | What it records / 记录重点 | Status / 状态 |
| --- | --- | --- |
| [A · 2024-Q1](stage-a-2024-q1/STAGE_SYNTHESIS.md) | Typed research objects, computational manuscripts and publication lineage / 科研对象、计算型手稿与出版谱系 | Archived synthesis / 已归档综合 |
| [B · 2024-Q2](stage-b-2024-q2/STAGE_SYNTHESIS.md) | Workspace state, conversion graphs and structural fidelity / 工作区状态、转换图与结构保真 | Archived synthesis / 已归档综合 |
| [C · 2024-Q3](stage-c-2024-q3/STAGE_SYNTHESIS.md) | Environment lock, converter identity and build attestations / 环境锁、转换器身份与构建证明 | Archived synthesis / 已归档综合 |
| [D · 2024-Q4](stage-d-2024-q4/STAGE_SYNTHESIS.md) | Dependency declaration, synchronization, execution and release / 依赖声明、同步、执行与发布 | Archived synthesis / 已归档综合 |
| [E · 2025-Q1](stage-e-2025-q1/STAGE_SYNTHESIS.md) | Derivative identity, pylock and installation provenance / 派生产物身份、pylock 与安装溯源 | Archived synthesis / 已归档综合 |
| [F · 2025-Q2](stage-f-2025-q2/STAGE_SYNTHESIS.md) | PEP 770, Pandoc 3.7 and RO-Crate 1.2 evidence packaging / PEP 770、Pandoc 3.7 与 RO-Crate 1.2 证据封装 | Archived synthesis / 已归档综合 |
| [G · 2025-Q3](stage-g-2025-q3/STAGE_SYNTHESIS.md) | CodeMeta 3.0, immutable releases and XML AST interchange / CodeMeta 3.0、不可变发布与 XML AST 交换 | Archived synthesis / 已归档综合 |
| [H · 2025-Q4](stage-h-2025-q4/STAGE_SYNTHESIS.md) | CycloneDX 1.7, SLSA 1.2 and multi-input conversion / CycloneDX 1.7、SLSA 1.2 与多输入转换 | Archived synthesis / 已归档综合 |
| [I · 2026-Q1](stage-i-2026-q1/STAGE_SYNTHESIS.md) | Pandoc 3.9 WASM and the Typst-template correction / Pandoc 3.9 WASM 与 Typst 模板回归修正 | Archived synthesis / 已归档综合 |
| [J · 2026-Q2](stage-j-2026-q2/STAGE_SYNTHESIS.md) | CycloneDX serialization alignment and Pandoc writer defaults / CycloneDX 序列化对齐与 Pandoc 输出默认值 | Archived synthesis / 已归档综合 |
| [K · 2026-Q3](stage-k-2026-q3/STAGE_SYNTHESIS.md) | Pandoc patch, math and XML changes; CycloneDX schema / Pandoc 补丁、数学与 XML 语义及 CycloneDX 模式 | Archived synthesis / 已归档综合 |
| [L · 2026-Q4](stage-l-2026-q4/STAGE_SYNTHESIS.md) | Pandoc and uv: recorded resolution versus executable environment / Pandoc 与 uv：记录的解析与实际可执行环境 | Calendar closed; bounded documentary partial / 日历关闭，研究仍有边界 |

## Dated annual and cross-year synthesis route (added 2026-10-19)

The research classification (Stage Parts) and time aggregation (monthly reconstructions → quarterly Stage → annual/cross-year synthesis) are separate dimensions. A Stage is one three-month research project, not a month report or a calendar-year owner.

- [2025 annual longitudinal synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2025.md) — native Stage E–H and their dated month reconstructions; `SOURCE_BOUNDED`, not a new external systematic search.
- [2024 through 2025-Q4 synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2025_Q4.md) — additive extension after Stage H; earlier A→G synthesis preserved.
- The authoritative `LONGITUDINAL_INDEX.md` and original Stage artifacts are not rewritten by these narrative syntheses. A later A1/A2 owner may reconcile router/index links after checking current-state relations.
- No `Stage I / 2026-Q1` or subsequent native research completion is implied. Quarter Q4 2026 is not closed as of 2026-10-19.

## Native 2026 research continuation (dated 2026-10-19)

Subject-specific Research Parts **within** each quarter remain distinct from monthly chronology and the annual/cross-year synthesis layers. Stage I/J/K are retrospective, `SOURCE_BOUNDED` native documentary research, not independent experiments; Stage L remains open for Q4; October 19 is the original selected-source cutoff, while later dated continuations retain their own cutoffs.

- [Stage I / 2026-Q1](stage-i-2026-q1/STAGE_SYNTHESIS.md) · [Stage J / 2026-Q2](stage-j-2026-q2/STAGE_SYNTHESIS.md) · [Stage K / 2026-Q3](stage-k-2026-q3/STAGE_SYNTHESIS.md)
- [Stage L / Q4 OPEN brief](stage-l-2026-q4/STAGE_BRIEF.md) · [October reconstruction](stage-l-2026-q4/MONTH_2026_10_RECONSTRUCTION.md)
- [2026 year-to-date longitudinal synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-10-19.md)
- [2024 to 2026 year-to-date cross-year synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-10-19.md)
- [2026-10-19 stage-registry/index reconciliation](corrections/RECONCILIATION_2026-10-19_STAGE_I_TO_L.md)

Earlier index assertions `Stage I NOT_EVIDENCED` are **historical observations at their own as-of time**; this dated research adds new native artifacts but does not retroactively claim previously executed Stage I runs. `Source release announcement != repository execution`, `same-producer review != independent validation`, `Q4 month != completed quarter`.

## 2026 follow-on source-selection expansion (2026-10-19)

- [Supplementary uv installer/environment evidence for Stages I–K](annotations/expansion/2026-10-19_STAGE_I_K_UV_ENVIRONMENT_SOURCE_DELTA.md) — four issuer-dated release candidates outside the initial Pandoc/CycloneDX selection. This is a **dated research annex**, not a retroactive replacement of native Stage conclusions or proof of local vulnerability/execution.

## Independent-path documentary check of 2026 sources (dated 2026-10-19)

- [Stage I–L release identity and research-route audit](annotations/2026-10-19_STAGE_I_L_PRIMARY_RELEASE_AND_STRUCTURE_AUDIT.md) — 10/10 selected upstream tag dates, 39/39 source/aggregation routes, Q4/year OPEN, old Stage A–H unchanged **within an exact commit comparison**. This is a same-producer documentary check, not independent scientific review or runtime certification.

## 2026-10-26 current independent maintenance routing

The dated 2026-10-19 research and source-selection sections above remain historical as-of records; **they are not an assertion that Stage L ended on October 19**. For the latest merged October evidence custody, start with these existing owner files, not a newly invented Stage or a parallel research series:

- [2026-10-26 A1 — Stage A–L exact source custody](annotations/2026-10-26_A1_STAGE_SOURCE_CUSTODY.md) (merged [PR #173](https://github.com/lostlight530/auto-doc-engine/pull/173)): **October 1–25** source/object inventory and inherited evidence boundaries.
- [2026-10-26 A2 — Stage month/source/runtime relation](annotations/2026-10-26_A2_STAGE_MONTH_RELATION.md) (merged [PR #174](https://github.com/lostlight530/auto-doc-engine/pull/174)): **October 1–26**, after the ten-repository A1 merge barrier, including current source changes and explicit non-execution.

- The October calendar window and **Stage L / 2026-Q4 remain OPEN** on October 26. Stage transitions are trigger-/quarter-governed; do not create a daily Stage M or falsely seal the month.
- Original Stage research is attributed to its actual producer (Web GPT); Independent GPT A1/A2 are subsequent custody/relation layers, not native Stage reruns or independent scientific reproduction.
- `Git path exists` / `blob SHA matches` / `PR merged` / `checks ran` / `research claim validated` are different evidence predicates. The two linked maintenance records explicitly do **not** claim tests or scientific benchmark replay.
- Before a same-date maintenance write, inspect fresh `main`, open PRs and the exact owner path. If another agent has already merged the owner, verify it and report `NO_CHANGE_REQUIRED` instead of creating duplicate PRs; if a draft overlaps, coordinate before writing.
- Preserve October 19 source/review claims and older Stage artifacts as dated history. Any newly proven contradiction requires a forward correction with a source and a logical timestamp, never a retroactive author or quarter rewrite.

**Scope of this README update:** current navigation and collision-safe recovery only; no code, template, source register, stage synthesis, or underlying research result is changed.

## Retrospective continuation / 后续回顾

- [November 2026 reconstruction / 十一月历史重建](stage-l-2026-q4/MONTH_2026_11_RECONSTRUCTION.md) — `SOURCE_BOUNDED` retrospective prepared 2026-12-07; preserves the October selected-source register and does not close Stage L / 12 月 7 日回顾性重建，保留十月原始选源，不关闭 L 阶段 · [2024–2026 continuity / 跨年承接](stage-l-2026-q4/MONTH_2026_11_RECONSTRUCTION.md#longitudinal-continuity)

## 2026-12-10 source-bounded continuation / 12 月 10 日现有证据

 [December research, as of Dec 10 / 十二月研究截面](stage-l-2026-q4/L2_UV_0130.md#2026-12-10-bounded-follow-up) · [Stage L source register](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md) · [Evidence chart](stage-l-2026-q4/EVIDENCE_CHART.md) · [Review](stage-l-2026-q4/RESEARCH_REVIEW.md)

This is a non-scheduled December research continuation under Stage L; the November retrospective, October `2026-10-19` selection and frozen cross-year synthesis retain their original windows. December and Q4 are open. No build, runtime verification or quarterly handoff is implied

## December 27 MTD navigation / 十二月迄今研究导航

[December 2026 month-to-date research](stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) · [source register](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register) · [evidence chart](stage-l-2026-q4/EVIDENCE_CHART.md#december-27-comparison) · [review](stage-l-2026-q4/RESEARCH_REVIEW.md#december-27-documentary-self-review). 6 stable successor versions, actual date and cutoff retained separately; Stage L and December remain OPEN. The existing November retrospective and October cross-year synthesis retain their exact historical evidence scopes.

## December 30 as-of annual research route / 年内迄今研究

[2026 YTD continuation](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md) · [2024–2026 YTD continuation](longitudinal/LONGITUDINAL_SYNTHESIS_2024_TO_2026_YTD_2026-12-30.md). Both retain the December 27 selected-source cutoff and earlier October YTD as separate dated objects; year and Stage L remain OPEN. These are not new runtime or final research acceptance.

## 2027 directory handoff / 2027 年目录承接

**Archive boundary / 历史归档边界:** [2026 year-end evidence snapshot](https://github.com/lostlight530/auto-doc-engine/releases/tag/v2026.12-31-evidence-snapshot) is the fixed prior-year publication. Retain the A–L stage paths, source IDs, exact cutoff and evidence dispositions in the original records, including the [Stage L brief](stage-l-2026-q4/STAGE_BRIEF.md), [December reconstruction](stage-l-2026-q4/MONTH_2026_12_RECONSTRUCTION.md) and [2026 YTD synthesis](longitudinal/LONGITUDINAL_SYNTHESIS_2026_YTD_2026-12-30.md). A new calendar year does not turn these records into FINAL research or establish a new Stage. The next native Stage owner and scope require the actual [native specification](FIRST_BATCH_SPECIFICATION.md) and eligible evidence, not an invented quarter folder

**Current routing / 新记录路径:** The established directories are already year-independent; retain them and use the actual logical date in new file identities

| Surface / 对象 | Existing canonical location / 现有规范路径 | 2027 rule / 承接规则 |
| --- | --- | --- |
| Independent A1/A2 | `maintenance/frontier-research/annotations/` | Use the existing `YYYY-MM-DD_A1_SOURCE_CONTENT_REVIEW.md`, month-start `YYYY-MM-DD_A1_MONTH_START_SOURCE_CONTENT.md`, and `YYYY-MM-DD_A2_MONTH_RELATIONS.md` forms only after corresponding work; reset the month-to-date evidence window without rewriting prior dates |
| D7/D10/D14/D30 | `maintenance/frontier-research/annotations/` | Keep distinct original audit identities, actual cutoffs and existing naming; no pre-created audit receipts |
| Native Stage/Part and longitudinal work | `maintenance/frontier-research/` and `longitudinal/` | Follow the native owner and eligible trigger; preserve A–L history and do not use a calendar handoff as a Stage synthesis |
| Historical corrections and audits | [historical-audits index](../../historical-audits/INDEX.md) | Preserve its numbered subject categories and add only actual dated corrections to their appropriate owner; no annual copy or move |

The December [A1](annotations/2026-12-31_A1_SOURCE_CONTENT_REVIEW.md), [A2](annotations/2026-12-31_A2_MONTH_RELATIONS.md) and [D30 AS_OF](annotations/2026-12-30_D30_PERIODIC_AS_OF.md) remain separate retained evidence. ISO W53 of 2026 spans the new-year boundary through 2027-01-03; this handoff neither splits that identity nor declares a weekly close

The January 1 [A1 month-start source carryover](annotations/2027-01-01_A1_MONTH_START_SOURCE_CONTENT.md) and [A2 relationship review](annotations/2027-01-01_A2_MONTH_RELATIONS.md) are now retained at their existing paths. They distinguish the empty January A1 primary window from the readback of December evidence; the A2 review follows the accepted A1. These records do not establish a new January native execution or a Stage synthesis

Read the [maintenance cadence](../../docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md), [independent operating bridge](../../docs/03-maintenance-and-audit/independent-gpt/README.md), [machine configuration](../cadence.yaml), and [date-aware scanner](../../core/maintenance_cadence.py) before actual maintenance. The scanner already determines calendar-month status using the supplied year and month; no year-specific code change or new schedule is necessary. This handoff records no execution or new document source/derivative identity, conversion and lineage evidence

中文：保留 2026 归档与既有 A–L 阶段、来源身份、时间截点；2027 使用原有日期化目录与研究归属，实际任务发生且满足合同后才形成新文件。保留 2026-W53 跨年窗口；不提前生成 2027 日度、周度、月度或阶段产物，不将目录承接、软件发布或后续修正视为 文档来源与派生产物身份、转换及谱系证据 的新验证

## 2027-01-01 current closing routes

[Stage L partial documentary synthesis](stage-l-2026-q4/STAGE_SYNTHESIS.md) · [post-window register](stage-l-2026-q4/SOURCE_OBJECT_REGISTER.md#2027-01-01-end-window-source-reconciliation) · [annual documentary assessment](longitudinal/LONGITUDINAL_SYNTHESIS_2026_2027-01-01.md). The former OPEN remarks above refer to their historical cutoffs. Calendar 2026 has closed; evidence remains bounded.

### Evidence expansions and corrections

The expansion files are source candidates, parallel-proposal reconciliation and dated reviewer ledger supplements, triggered by actual additional evidence, not a periodic task or automatic native admission. Preserve their original producer, event date and source coverage.

- [2026-09-26_QI_STAGE_A_REGISTER_EXPANSION.md](annotations/expansion/2026-09-26_QI_STAGE_A_REGISTER_EXPANSION.md)
- [2026-10-19_SECOND_PASS_RELEASE_EVIDENCE_CANDIDATES.md](annotations/expansion/2026-10-19_SECOND_PASS_RELEASE_EVIDENCE_CANDIDATES.md)
- [2026-10-19_STAGE_I_K_UV_ENVIRONMENT_SOURCE_DELTA.md](annotations/expansion/2026-10-19_STAGE_I_K_UV_ENVIRONMENT_SOURCE_DELTA.md)
- [2026-10-19_UV_RELEASE_ADDITIONAL_SOURCE_CANDIDATES.md](annotations/expansion/2026-10-19_UV_RELEASE_ADDITIONAL_SOURCE_CANDIDATES.md)
- [stage-f-2025-q2_LEDGER.md](annotations/expansion/stage-f-2025-q2_LEDGER.md)
- [stage-g-2025-q3_LEDGER.md](annotations/expansion/stage-g-2025-q3_LEDGER.md)

Corrections record an actual factual, method or object-identity reconciliation; they are not routine daily research or historical overwrite.

- [2026-10-28_A1_A2_GIT_TREE_OBJECT_ID_ERRATUM.md](corrections/2026-10-28_A1_A2_GIT_TREE_OBJECT_ID_ERRATUM.md)
- [CORRECTION_2026-09-21_STAGE_A_METHOD_AMENDMENT.md](corrections/CORRECTION_2026-09-21_STAGE_A_METHOD_AMENDMENT.md)
- [RECONCILIATION_2026-10-19_STAGE_I_TO_L.md](corrections/RECONCILIATION_2026-10-19_STAGE_I_TO_L.md)

## Directory entry points

[Independent annotations](annotations/README.md) · [additional source candidates](annotations/expansion/README.md) · [corrections](corrections/README.md) · [longitudinal synthesis](longitudinal/README.md). Each Stage directory has its own landing page explaining its subject, Parts and original review state. [Operational maintenance](../README.md) remains separate.
