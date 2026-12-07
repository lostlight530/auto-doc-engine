# 2026-12-01 document/code maintenance reconciliation

- Repository: auto-doc-engine
- Producer: Codex, maintainer-requested maintenance
- Base main: 998d2701a522073ad9c7a51a122e945860261cc9
- Logical date: 2026-12-01 Asia/Shanghai
- Scope: existing maintenance scanner and document/profile classification only
- Result: REPAIR / configured structural maintenance checks have zero errors
- Scientific result: NOT_ASSESSED_BY_THIS_MAINTENANCE

## Confirmed issue and correction
The decorative-project-version expression matched the repository segment of a genuine GitHub release URL, such as a date-tagged archived software release
A URL path is not an internal project profile counter; the corrected expression requires a standalone profile-token boundary
Existing current profile counters still remain errors

Frozen files under docs/03-maintenance-and-audit/history/ retain original content and terminology
Their matched historical profile counters are still reported, explicitly marked historical_evidence_only and informational instead of requiring a historical rewrite
Path-containment and symlink checks are unchanged; no history is deleted or exempted from path safety

## Actual configured verification
Executed locally in an isolated full-history copy at the base above:
- python -B core/maintenance_cadence.py daily --as-of 2026-12-01
- python -B core/maintenance_cadence.py weekly --as-of 2026-12-01
- python -B core/maintenance_cadence.py monthly --as-of 2026-12-01

Reports were directed outside the repository and not committed
Before correction: all three cadences exited 1 with decorative-version errors
After final correction: all three exited 0, error count 0, warning count 0, informational count 1
Manifest capability-calibration dates and their measured ages remain unchanged. The former stale-frontier warning used that capability date as though it were a maintenance deadline; it is corrected to manifest-capability-calibration-age informational context, consistent with existing temporal semantics
Missing or future dates remain warnings, current decorative profile counters remain errors, and historical matches remain visible under historical-profile-reference instead of active violations
The existing maintenance-cadence documentation now explains the distinction; no Manifest date or configured threshold was changed to suppress a genuine stale-source finding
No additional test framework or new test file is included; existing tests are unchanged
Full regression suite, external converters/backends/providers and independent scientific reproduction were not executed for this maintenance
GitHub execution status is checked at publication time separately, not inferred from local success

## Period and evidence boundaries
The scanner's as_of is a maintenance observation date, not new Stage research or proof that a natural-month research phase closed
Existing stage configuration and source dates are unchanged
A configured structural maintenance pass is not a scientific-quality verdict, truth adjudication, conformance certificate or independent reproduction
No Native Stage credit, A1/A2 audit credit, new research conclusion or experimental success is created by this record

## Preserved surfaces and rollback
No Actions, scheduling, dependencies, lockfiles, formal research data, historical documents or accepted experiment results changed
Real release links stay unchanged
Rollback is a normal revert of this bounded code/report commit, with historical evidence retained

## Dec05 follow-up — five-day maintenance evidence and targeted lexical control

ChatGPT cloud reviewer, 2026-12-05; continuation of original maintenance [#295](https://github.com/lostlight530/auto-doc-engine/pull/295), not a rewrite of its Dec01 execution. Prior cloud #302/#305 documented month relations and bounded acceptance; no new audit is created here.

| Logical date | Retained evidence and interpretation |
| --- | --- |
| Dec01 | Original report above: configured daily/weekly/monthly exit1 before correction, exit0 after; error0/warning0/info1. |
| Dec02 | [#299](https://github.com/lostlight530/auto-doc-engine/pull/299) preview reports three scans exit0; independent raw receipt UNKNOWN. |
| Dec03 | [#301](https://github.com/lostlight530/auto-doc-engine/pull/301) records configured daily/weekly/monthly scans exit0, error0/warning0/info1. |
| Dec04 | [#304](https://github.com/lostlight530/auto-doc-engine/pull/304) retains Dec01 repair and Stage L sources, no new Stage output; no additional scanner execution inferred from file custody. |
| Dec05 | [#307](https://github.com/lostlight530/auto-doc-engine/pull/307) reports daily --as-of 2026-12-05 exit0, stderr empty, error0/warning0/info1. |

Current pinned [scanner](https://github.com/lostlight530/auto-doc-engine/blob/958e76d3f8800cdad10a5a7e7451c5ac8644d0fa/core/maintenance_cadence.py) blob 90d2871d0218e2b1c5c1c41579777fafdc2755f2, [cadence configuration](https://github.com/lostlight530/auto-doc-engine/blob/958e76d3f8800cdad10a5a7e7451c5ac8644d0fa/maintenance/cadence.yaml) blob 6d91a878c1a6aae6e146e3d0e6aeb6abc8f1318a. The CLI exits 1 for error findings, not for every warning/info. Historical profile classification depends on the preserved history path; a caller-supplied as-of date is not an independent clock. Manifest calibration age is informational, not a daily heartbeat or fresh capability measurement. The configured August stage calendar is not Q4 Stage L closure.

Actual separate lexical control at 2026-12-05T06:29:53.433810Z, Python 3.13.5: transcribed the current shared expression r"(?<![\\w./:-])" + re.escape(prefix) + r"[A-Za-z0-9._/-]+(?:@\\d+|/v\\d+)\\b", using prefix auto-doc-engine/. This executes only Python regex search, not the repository scanner or path classification.

| Constructed input | Observed match |
| --- | --- |
| auto-doc-engine/fixture@1 | true |
| auto-doc-engine/fixture/v2 | true |
| https://github.com/lostlight530/auto-doc-engine/releases/tag/2026-08-31 | false |
| x-auto-doc-engine/fixture@1 | false |
| auto-doc-engine/fixture | false |
| backtick-quoted auto-doc-engine/fixture@1 | true |

Six assertions passed, process exit0. These are authored lexical examples, not exhaustive parser/path-containment verification. Shared expression across three repositories is one family of controls, not three independent scientific reproductions.

Artifact lineage boundary: the assertion-basis contract distinguishes artifact identity, declared lineage, claim support and coverage. A structurally valid generated document may drop a claim-to-source link while the maintenance scanner still exits zero. Proposed negative control: pin source input, Pandoc/uv/converter version, actual output bytes, sidecar and claim mapping; deliberately remove a required source link and measure retained mapping rather than mere file existence or a matching artifact digest. Converter behavior, output fidelity and scientific validity were not executed by this supplement. Owning [assertion-basis contract](https://github.com/lostlight530/auto-doc-engine/blob/958e76d3f8800cdad10a5a7e7451c5ac8644d0fa/docs/02-examples-and-contracts/ASSERTION_BASIS_AND_COVERAGE.md) blob 9cac554ad4b4e39998cba4f7904d4f6d35cf57e0.

Current disposition: original repair retained; no new confirmed code defect from this targeted control. Full scanner, Stage experiments, external toolchains and scientific verification NOT_EXECUTED in the cloud follow-up. No Manifest bump, new Stage, periodic acceptance or new A1/A2 credit. Preserve original failures, dates and original PR statistics.

## Dec07 follow-up — path continuation is not a standalone counter

This later maintenance review leaves the original Dec01 execution and Dec05 controls unchanged. The standalone prefix fix still reported a version-like directory as a profile token when a relative Markdown target began with the project name and continued to a child file. A valid release URL and two standalone counters were held constant in the same fixture.

- Baseline at `7c355e3595787861bd1344014394643d85ba827c`: the ordinary relative target produced a spurious additional match.
- Candidate: a version match immediately followed by a slash is recognized as an interior path segment rather than a terminal counter. Both standalone forms and the exclusion for genuine release URLs are retained.
- In Python 3.12.16, baseline and candidate each ran the scanner's `build_report` finding path for daily, weekly and monthly with controlled file/configuration inputs. The false match disappeared in all three, both real violations remained listed, and the error count remained one for the fixture file. Filesystem enumeration and configuration hashing were stubbed for this read-only differential; this was not a repository-wide scan or scientific validation.

The existing scanner test file now includes an end-to-end filesystem fixture for this exact regression. No calibration date, threshold, historical evidence, Actions or stage ownership changes.
