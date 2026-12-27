# Evidence and comparison chart — Stage L / 2026-Q4

## Variables and authority
Variables: object/release, date, published change, claimed capability/behavior, analytic evidence consequence, provenance/source family, independent verification state, negative space. Method: descriptive authority appraisal + chronological comparison, no quantitative meta-analysis.

| Finding | Object | Publisher-described evidence | Research interpretation | Authority/directness | Independent reproduction | Temporal scope |
|---|---|---|---|---|---|---|
| F-L1 | O9 | Pandoc 3.12.1 adds FODT input/output and changes citeproc interpretation of structured surname particles, alongside several regression fixes. | A citation-provenance path depends on a named converter revision and reference semantics; apparently identical data may yield different derivative citations. | S9: direct release assertion; one origin | `UNKNOWN / NO_LOCAL_RUN` | 2026-10-08 |
| F-L2 | O10 | uv 0.13.0 announces Python 3.15 as its default stable Python, together with correctness and compatibility changes. | Environment resolution defaults are another independent clock for reproducible document generation; lock representation does not establish the realized interpreter. | S10: direct release assertion; one origin | `UNKNOWN / NO_LOCAL_RUN` | 2026-10-09 |

## Comparison across research objects
The selected objects share a **provenance boundary** but not a common experimental population, success metric or runtime. Changes between releases cannot be counted as continuous improvement. Different publishers are independent origins for their own releases, not independent corroboration of one release's correctness.

## Competing interpretation and negative-space chart
- Strong alternative: object selection exposes the provenance dimensions this study prioritizes; it is not representative sampling of the whole field.
- Unsupported: release announcements => independent conformity; public documentation => successful local reproduction; same vendor sources => independent confirmation.
- Missing: measured downstream adoption, release-by-release controlled output comparison, independent specialist review, `auto-doc-engine` runtime/contract audit.
- Schema/format/SDK changes can be incompatible or source-specific; no forced equivalence judgment.

## 2026-12-10 source-bounded continuation / 12 月 10 日现有证据

Inherited variables, extended with producer representation condition versus receiver admission condition; descriptive charting, one source family, no benchmark or matched replay

| Finding | Object / source | Extracted observation | Analytic consequence | Limit and negative control |
|---|---|---|---|---|
| F-L2-DEC-A | O11 / S11, S11a | Read path checks preview requirements before using frozen resolution | Dependency-choice identity is not sufficient evidence that the receiver can use that identity | Control: absent/disabled required preview vs enabled preview is a comparison design, not executed here |
| F-L2-DEC-B | O12 / S12, S12a, S12b | Writer records requirements based on omitted metadata or remaining variant wheels, not just flags supplied | A lock may need to disclose a representation feature, not its producer's entire configuration | Counterexample: enabled preview with no relevant serialized consequence need not change the lock bytes; no independent runtime confirmation |

Interpretation is restricted to the recorded release/source paths and does not reopen October findings or close Q4

## December 27 comparison

| Object | Compared boundary | Source-supported contrast and/or negative control | Validation |
| --- | --- | --- | --- |
| O-D27-01 | Plan versus applied lock/environment | Preview report distinguishes creation/replacement/update, dry-run is not actual write. | Source inspection only; no executed acceptance |
| O-D27-02 | Conditional continuation and complete representation | Weak ETag can revalidate but cannot prove byte-resume identity. | Source inspection only; no executed acceptance |
| O-D27-03 | Installed inventory and interpreter identity | Generated RECORD is a derived artifact, not original archive metadata. | Source inspection only; no executed acceptance |
| O-D27-04 | Resolved environment/path and cached file isolation | Redirect path does not identify independently isolated bytes; atomic replacement fixture. | Source inspection only; no executed acceptance |
| O-D27-05 | Ordered metadata and resource identity | Source tag metadata reader and default resource selection; association/ordering/actual output separate. | Source inspection only; no executed acceptance |
| O-D27-06 | Conditional content-addressed cache | One cited PR diverges from release tag; actual tag checked; aliases rejected when hashing. | Source inspection only; no executed acceptance |

Cross-check [specific conditions and longitudinal interpretation](MONTH_2026_12_RECONSTRUCTION.md), [fixed source identities](SOURCE_OBJECT_REGISTER.md#december-27-successor-source-register). No aggregate research-quality score, quantitative performance claim or independent reproduction. Earlier rows are retained as originally scoped.
