> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `CONTRACT`
> - **Role:** Current contract for caller-declared artifact lineage and explicit non-inheritance
> - **Authority:** Current repository-native authority for the semantics explicitly owned by this file; current implementation and machine contracts remain the factual boundary for executable behavior
> - **Current meaning:** Read this subject as part of the `artifact identity → lineage/assertion basis → downstream claim/evidence handoff` architecture. It defines inspectable structure and provenance semantics without elevating generated documentation into scientific truth
> - **Evidence / implementation boundary:** Artifact identity is not semantic equivalence; lineage is caller-declared and does not inherit validity; assertion basis is not correctness; coverage is not quality or probability; process disclosure is not authorship proof; RO-Crate packaging is not reproduction
> - **Cross-document relation:** Architecture explains the integrated system; specialized contracts own their exact handoff vocabularies; current code and machine contracts bound implementation; `DOCUMENT_STATUS.md` routes current versus historical documentation
> - **Update trigger:** Update only when the owned architecture/contract semantics or implemented mechanics materially change, or when a confirmed current-authority conflict appears
> - **Preservation rule:** Existing technical explanation and stage-calibration material remains in place. Dated stage-close statements retain their historical scope and are not rewritten into current execution claims

# Artifact Lineage Contract — auto-doc-engine

## 中文技术对应 / Chinese technical reading

**实际对象 / Owning subject:** Lineage 的源 sidecar hash、关系类型、引用及外部消歧是不同对象，关系声明不证明真实执行依赖

**English document title:** Artifact Lineage Contract — auto-doc-engine

**运行与证据区分 / Evidence distinction:** 需要明确 producer/consumer 的 profile、源码版本、输入/sidecar bytes、实际命令与失败状态，静态参考与交付示例不能冒充真实三仓联调或外部科学验真 / Preserve exact source revision, profile, source bytes, commands and failures, a documentary contract is not a run receipt

| Source heading / 英文拥有者章节 | 中文阅读归属 / Chinese meaning |
| --- | --- |
| Purpose | 目标 |
| Stable profile | 当前工程合同及其具体边界 |
| Allowed relations | 允许的关系类型 |
| Input-type boundary | 当前工程合同及其具体边界 |
| Self-reference boundary | 当前工程合同及其具体边界 |
| Reference handling | 当前工程合同及其具体边界 |
| Assertion basis | 当前工程合同及其具体边界 |
| Coverage | 当前工程合同及其具体边界 |
| Non-inheritance rule | 当前工程合同及其具体边界 |
| CLI | 当前工程合同及其具体边界 |
| Cross-repository role | 当前工程合同及其具体边界 |
| Research calibration | 当前工程合同及其具体边界 |
| Document / stage status | 当前工程合同及其具体边界 |

**保留 / Preservation:** 原始英文合同字段、sample payload、历史 Stage 和运行未知状态不被本翻译改变 / Source technical semantics and dated evidence are preserved


**Status:** implemented project-owned handoff contract  
**Calibrated:** 2026-09-01  
**Implementation:** `core/artifact_lineage.py`

## Purpose

`auto-doc-engine/artifact-lineage` records how one existing artifact record is declared to relate to predecessor or related artifacts.

Long-lived research needs to preserve whether a later artifact derives from, revises, supersedes, uses, or is merely related to another artifact.

This is a lineage contract, not a scientific-validity or semantic-equivalence engine.

## Stable profile

```text
auto-doc-engine/artifact-lineage
```

Project-owned identifiers remain unversioned. Real external standard/runtime versions remain explicit when actually relevant.

## Allowed relations

```text
derived-from
revision-of
supersedes
uses
related-to
```

Semantics are deliberately bounded:

- `derived-from`: caller declares a derivation relationship; this is not proof of complete provenance;
- `revision-of`: caller declares revision history; this is not semantic equivalence;
- `supersedes`: caller declares replacement intent; history is not deleted and the predecessor is not automatically invalidated;
- `uses`: caller declares a dependency/use relationship; this is not evidence sufficiency;
- `related-to`: caller declares a weak relationship with no stronger implication.

## Input-type boundary

The source JSON must carry the expected `auto-doc-engine/artifact-record` profile.

A parseable but wrong-profile JSON input fails explicitly rather than being guessed into an artifact record.

The exact source artifact-record sidecar bytes are bound through SHA-256 in the emitted lineage record.

The source sidecar is read once as bytes; UTF-8 decoding, JSON parsing and the SHA-256 digest all use that same captured sequence. If the path is replaced after capture, the handoff still identifies the bytes actually parsed, not the later contents at the locator. This is bounded input identity, not a filesystem lock, an independent reproduction, or proof of a production race.

源 sidecar 只读取一次原始字节，UTF-8 解码、JSON 解析及 SHA-256 均基于同一份已捕获字节；若路径在采集后被替换，交付标识仍对应实际解析内容，而非定位路径的新内容；该机制仅约束输入身份，不等同于文件锁、独立复现或既往生产事故证明

## Self-reference boundary

As of 2026-09-01, a local lineage target that resolves to the source artifact-record sidecar itself fails explicitly.

```text
source artifact-record -> revision-of -> same source artifact-record
```

is not a meaningful lineage edge and is rejected rather than silently recorded as a self-loop.

This check is deliberately narrow. It does **not** infer whether two different files are semantically identical, duplicated, or revisions of one another.

## Reference handling

Local target files may be hashed with SHA-256. URI/opaque references are retained without network dereference.

The lineage output path must not resolve to an existing local target included in the relation list. The implementation rejects such an output before writing so the target bytes and the identity already observed for that target are preserved. This is path-collision protection, not verification of semantic equivalence or scientific validity.

`write_artifact_lineage` also checks the output against the resolved source artifact-record path before creating its same-directory temporary file and replacing the destination. For a resolved local target, `_reference` hashes the opened file and reads size separately through `stat`, unlike the captured source JSON byte sequence; this does not guarantee a coherent snapshot if a target changes concurrently. The existing `test_lineage_cli_never_overwrites_resolved_local_target` and `test_artifact_lineage_binds_parsed_bytes_during_source_replacement` distinguish the writer collision check from the single-capture source identity

写入端独立保护源 sidecar 与已解析的关系目标，目标摘要读取和大小读取不是同一次字节捕获；既有测试分别覆盖输出与目标相撞、解析后源文件被替换的身份边界


```text
local-file resolution != source credibility
hash match != semantic equivalence
reference existence != scientific validity
```

## Assertion basis

Artifact identity is runtime-observed from local bytes. Relation labels and targets are caller-declared.

```text
artifact_identity: runtime-observed-local-bytes
relations: caller-declared-with-optional-local-resolution
basis_inferred: false
```

The repository does not infer relationships from filenames, timestamps, prose similarity, Git history, or model output.

## Coverage

The lineage sidecar records relation counts, relation-vocabulary counts, reference-resolution counts, and a local-file ratio.

```text
aggregate_score: null
```

Coverage is descriptive only. It is not provenance soundness, novelty, reproducibility, correctness, or probability of validity.

## Non-inheritance rule

Every relation explicitly carries:

```text
scientific_validity_inherited: false
reproducibility_inherited: false
```

A successor artifact does not become scientifically valid because it references a predecessor, and a reproduced predecessor does not automatically make a modified successor reproduced.

## CLI

```bash
python core/artifact_lineage.py output/report.artifact.json \
  --relation revision-of=archive/report-v1.artifact.json \
  --relation uses=data/input-dataset.json \
  --output output/report.lineage.json
```

## Cross-repository role

Artifact lineage may travel with artifact-record references into the downstream evidence stack, but downstream repositories do not inherit scientific validity or reproduction status.

```text
auto-doc-engine/artifact-record
auto-doc-engine/artifact-lineage
  -> epistemic-pipeline/claim-verification
  -> epistemic-pipeline/claim-transfer
  -> epistemic-pipeline/evidence-envelope
```

## Research calibration

Current design is informed by work such as Praxist on solution/evidence lineage, ReproAgent on persistent contracts across long research trajectories, and scientific-agent evaluation showing that terminal success can hide intermediate structural defects.

The borrowed principle is narrow: identity, inheritance boundaries, and invalid structural relationships should remain explicit and inspectable.

These works do not certify this repository, define this contract, or establish scientific correctness.

## Document / stage status

This is a current authoritative specialized contract under `DOCUMENT_STATUS.md`.

The August research-infrastructure stage remains closed as of 2026-08-31. The 2026-09-01 repair hardens the closed-stage implementation and does not reopen or rewrite that stage.

## Hard boundaries

```text
Lineage != Truth
Reference != Inheritance of validity
Self-reference rejection != Complete cycle detection
Supersedes != History deletion
Revision != Semantic equivalence
Uses != Evidence sufficiency
Hash != Reproduction
Coverage != Quality score
Calendar-month close != Reproduction
```

## Resolvability, identity and actual derivation are distinct

In `core/artifact_lineage.py`, relations are limited to `derived-from`, `revision-of`, `supersedes`, `uses`, `related-to`. The code rejects empty targets and a local-file link to the source sidecar itself, and suppresses duplicate exact `(relation, target-string)` pairs. This is **not** a transitive-closure check, cycle detector, or external-source derivation proof.

For a local resolved file, the code captures SHA-256 bytes and file size; for a URI, it reports `opaque-uri-not-dereferenced` without network verification. A missing local/opaque reference remains unresolved. The `local_file_ratio` counts relations resolved to local files, not the percentage of true lineage. Different textual references to the same object are not automatically canonicalized into one entity.

**Counterexample:** an operator declares `derived-from:https://example.org/a`; the resulting edge can be structurally represented even if the remote resource is unavailable or unrelated. Preserve `relation_basis=caller-declared`, resolution status, origin artifact record digest, and the unresolved remote support question. Promoting this edge to scientific ancestry requires independent provenance/evidence, not a second copy of the declaration.
