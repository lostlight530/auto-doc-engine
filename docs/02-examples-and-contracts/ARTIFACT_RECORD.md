> [!NOTE]
> **Current architecture interpretation — 2026-09-18**
> - **Subject class:** `CONTRACT`
> - **Role:** Current contract for artifact identity, derivative identity, declared context, and bounded reproducibility state
> - **Authority:** Current repository-native authority for the semantics explicitly owned by this file; current implementation and machine contracts remain the factual boundary for executable behavior
> - **Current meaning:** Read this subject as part of the `artifact identity → lineage/assertion basis → downstream claim/evidence handoff` architecture. It defines inspectable structure and provenance semantics without elevating generated documentation into scientific truth
> - **Evidence / implementation boundary:** Artifact identity is not semantic equivalence; lineage is caller-declared and does not inherit validity; assertion basis is not correctness; coverage is not quality or probability; process disclosure is not authorship proof; RO-Crate packaging is not reproduction
> - **Cross-document relation:** Architecture explains the integrated system; specialized contracts own their exact handoff vocabularies; current code and machine contracts bound implementation; `DOCUMENT_STATUS.md` routes current versus historical documentation
> - **Update trigger:** Update only when the owned architecture/contract semantics or implemented mechanics materially change, or when a confirmed current-authority conflict appears
> - **Preservation rule:** Existing technical explanation and stage-calibration material remains in place. Dated stage-close statements retain their historical scope and are not rewritten into current execution claims

# Artifact Record Contract — auto-doc-engine

## 中文技术对应 / Chinese technical reading

**实际对象 / Owning subject:** Artifact Record 的路径、字节摘要、断言依据、复现等级和元数据是不同字段，R3 声明不证明独立实验重放

**English document title:** Artifact Record Contract — auto-doc-engine

**运行与证据区分 / Evidence distinction:** 需要明确 producer/consumer 的 profile、源码版本、输入/sidecar bytes、实际命令与失败状态，静态参考与交付示例不能冒充真实三仓联调或外部科学验真 / Preserve exact source revision, profile, source bytes, commands and failures, a documentary contract is not a run receipt

| Source heading / 英文拥有者章节 | 中文阅读归属 / Chinese meaning |
| --- | --- |
| Purpose | 目标 |
| Stable identifier | 当前工程合同及其具体边界 |
| Canonical relationship | 当前工程合同及其具体边界 |
| Example shape | 当前工程合同及其具体边界 |
| Identity semantics | 身份语义 |
| Assertion-basis semantics | 断言依据语义 |
| Process disclosure | 当前工程合同及其具体边界 |
| Reference handling | 当前工程合同及其具体边界 |
| Dimensional audit coverage | 当前工程合同及其具体边界 |
| Diagnostics boundary | 当前工程合同及其具体边界 |
| Reproducibility levels | 当前工程合同及其具体边界 |
| Standalone use | 当前工程合同及其具体边界 |
| Relation to artifact lineage and RO-Crate | 当前工程合同及其具体边界 |

**保留 / Preservation:** 原始英文合同字段、sample payload、历史 Stage 和运行未知状态不被本翻译改变 / Source technical semantics and dated evidence are preserved


**Profile:** `auto-doc-engine/artifact-record`  
**Status:** implemented project-owned handoff contract  
**Calibrated:** 2026-08-31

## Purpose

The artifact record fills the gap between bounded document frontmatter and broader RO-Crate 1.3 packaging. It indexes one source research document plus declared/generated derivatives without pretending to be a truth, authorship, peer-review, source-credibility, or reproduction certificate

Current implemented surfaces include

```text
assertion_basis
audit_coverage
```

They answer how a value entered the record and which handoff dimensions are present. They do not answer whether the research is correct

## Stable identifier

```text
auto-doc-engine/artifact-record
```

Project-owned identifiers remain unversioned. This does not remove real external versions such as RO-Crate 1.3

## Canonical relationship

```text
Markdown frontmatter
        ↓
source document bytes
        ├─ frontmatter diagnostics
        ├─ process disclosure
        ├─ declared source refs
        ├─ derivative identities
        └─ execution/config references
        ↓
auto-doc-engine/artifact-record
        ├─ assertion basis
        ├─ reference-resolution states
        ├─ dimensional audit coverage
        ├─ optional artifact-lineage
        ├─ optional downstream handoff
        └─ optional RO-Crate 1.3 packaging as ordinary payload
```

## Example shape

```json
{
  "profile": "auto-doc-engine/artifact-record",
  "artifact_id": "analysis-042",
  "source_artifact": {
    "path": "analysis.md",
    "file_sha256": "sha256:...",
    "identity_basis": "runtime-observed-local-bytes"
  },
  "process_disclosure": {
    "basis": "document-frontmatter",
    "automatic_ai_detection_used": false
  },
  "assertion_basis": {},
  "audit_coverage": {
    "dimensions": {},
    "aggregate_score": null
  },
  "reproducibility": {"level": "R1"},
  "scientific_validity_claim": false
}
```

The record indexes identities/context; source prose is not embedded by default

## Identity semantics

`file_sha256` identifies recorded local bytes. `metadata_canonical_sha256` identifies the selected normalized metadata mapping

```text
byte identity != semantic equivalence
metadata identity != factual correctness
```

## Assertion-basis semantics

Implemented bases include

```text
document-frontmatter
runtime-observed-local-bytes
runtime-observed-local-filesystem
caller-declared
not_declared
```

Typical mapping

| Surface | Basis |
|---|---|
| source/derivative SHA-256 | runtime-observed local bytes |
| document metadata/authors/sources | document frontmatter |
| process disclosure | document frontmatter |
| `generated_with` | caller-declared when supplied |
| lineage refs | caller-declared with optional local resolution |

```text
assertion basis != external verification
assertion basis != truth
```

## Sync request and output evidence / 同步请求与产物证据

For records emitted by the sync engine, `lineage.execution_context.requested_targets` contains the effective requested list in its original order, whether supplied by the caller or selected by configuration. In contrast, `derivatives` describes only successful local outputs actually present on disk. For example, a `[docx, html, markdown]` request can produce just `html` and `markdown` when Pandoc is unavailable and HTML fallback is used. Per-target errors and warnings stay in the sync result, and no artifact record is emitted when there is no successful derivative.

同步引擎记录的是调用者传入或配置选定的完整目标列表，保留原顺序，失败或跳过的目标不会从 `requested_targets` 消失；`derivatives` 只描述实际存在的成功产物。例如没有 Pandoc 时，请求 `[docx, html, markdown]` 仍完整保留，但回退分支的产物仅为 HTML 和 Markdown；逐目标错误与警告仍由同步结果返回，没有成功产物时不生成记录

Keeping invocation inputs separate from output artifacts follows the distinction in [SLSA v1.2 Build Provenance](https://slsa.dev/spec/v1.2/build-provenance) between build parameters and output subjects. This local record is not a SLSA attestation, converter verification, or evidence of independent reproduction.

参照 [SLSA v1.2 Build Provenance](https://slsa.dev/spec/v1.2/build-provenance) 对调用参数与输出主体的区分；本地记录不是 SLSA 证明，也不证明转换器验证或独立复现

## Process disclosure

The record preserves

```text
ai_assistance: none | used | not_declared
ai_tools[]
human_review: reviewed | partial | not_reviewed | not_declared
disclosure_ref
```

The current path explicitly records

```json
{"automatic_ai_detection_used": false}
```

The repository does not infer AI use from prose

```text
AI disclosure != AI detection
AI disclosure != authorship adjudication
AI tool label != verified model provenance
human review != peer review
```

## Reference handling

- existing local files may be hashed and marked `local-file`
- URIs remain opaque and are not dereferenced
- unresolved strings remain explicit unresolved/opaque references

Local resolution is an observation about the current environment, not source credibility

## Dimensional audit coverage

The record may summarize

```text
derivative_count
declared_source_references: total / by_resolution / local_file_ratio
lineage_references: total / by_resolution / local_file_ratio
process_disclosure_declared_fields
frontmatter_error_count
frontmatter_warning_count
```

No aggregate quality score is computed

```json
{"aggregate_score": null}
```

```text
coverage != correctness
coverage ratio != probability
local_file_ratio != source credibility
reference presence != citation validity
```

## Diagnostics boundary

Embedded validation reflects only the bounded frontmatter validator

```text
frontmatter clean != factual correctness
frontmatter clean != source credibility
frontmatter clean != scientific validity
```

## Reproducibility levels

- **R0 Traceable** — source/artifact association recorded
- **R1 Replay-addressable** — declared input/config/tool identity addresses intended replay
- **R2 Environment-bounded** — important runtime/dependency assumptions bounded
- **R3 Reproduced** — a separate rerun actually occurred and was compared under a declared criterion

`artifact_record.py` can carry a caller-declared level but cannot self-award R3

## Standalone use

```bash
python core/artifact_record.py report.md \
  --derivative html=output/report.html \
  --generated-with auto-doc-engine/sync \
  --configuration-ref sync/targets.yaml \
  --reproducibility-level R1 \
  --output output/report.artifact.json
```

The writer rejects output paths that resolve to the source document, generated
derivatives, or locally resolved evidence references in the record. It uses a
unique, same-directory temporary file for atomic replacement, leaving any
pre-existing `<output>.tmp` file untouched. Rewriting a distinct existing
artifact-record output remains supported.

## Relation to artifact lineage and RO-Crate

```text
auto-doc-engine/artifact-record
        ↓ optional relation
auto-doc-engine/artifact-lineage
        ↓ optional packaging
RO-Crate 1.3
```

RO-Crate 1.3 is the external Research Object packaging target. Project records may be packaged as ordinary File payloads but remain project-owned contracts

## Cross-repository role

```text
auto-doc-engine/artifact-record
auto-doc-engine/artifact-lineage
        ↓
epistemic-pipeline/claim-verification
epistemic-pipeline/claim-transfer
epistemic-pipeline/evidence-envelope
        ↓
sci-render-kit/figure-claim-audit
sci-render-kit/figure-evidence
sci-render-kit/communication-transfer
```

No direct Python import is required and no scientific authority is inherited through a reference

## Document / stage status

This is a current authoritative specialized contract under `DOCUMENT_STATUS.md`

The August stage is closed as of 2026-08-31, but calendar/stage closure does not alter artifact-record scientific semantics or establish reproduction

## Hard boundaries

```text
Artifact record != Research Object standard
Artifact record != W3C PROV graph
Assertion basis != correctness
Coverage != quality
Coverage ratio != probability
Hash identity != semantic equivalence
Declared source != credible source by definition
Process disclosure != AI detection
Process disclosure != authorship proof
Human review != peer review
Metadata != independent reproduction
Calendar-month close != reproduction
Provenance != truth
```

## Caller-declared reproducibility is not executed reproduction

`core/artifact_record.py::build_artifact_record` checks `reproducibility_level` against `R0`, `R1`, `R2`, `R3`, but does not perform the independent reruns implied by a strong reproduction claim. Its own code explicitly allows `R3` only as **caller-declared metadata**. A reviewer must locate an independent execution record (revision, environment, command, fixture, result and reviewer identity) before treating that claim as achieved.

The same object mixes different assertion bases: local-file digests use bytes read from the filesystem; frontmatter author/source/AI assistance/human review fields are document declarations; URLs are retained without dereferencing. When a record reports no frontmatter diagnostic errors, that is a rule-set result, not a judgement that citations are genuine or that mathematical statements are true.

**Negative case:** `reproducibility_level="R3"` with no executed independent run can produce a structurally valid record. Its honest interpretation is `R3_DECLARED / REPRODUCTION_NOT_ESTABLISHED`; do not infer real execution from the enum or source file presence. Preserve the original declaration rather than silently downgrading its historical field, while labelling the evidence dimension separately.

## Byte capture coherence / 源文件读取的一致性边界

The source record reads document text and extracts/validates metadata, then constructs `source_artifact` with a separate `_file_record` call. In [`core/artifact_record.py`](../../core/artifact_record.py), that helper reopens the file through `file_sha256` and obtains `size_bytes` via a separate filesystem stat. Observed identities do not guarantee an atomic snapshot spanning text, metadata, hash and size when a locator changes during generation

| Read step | Observation basis | Distinct outcome if locator changes |
| --- | --- | --- |
| `source.read_text` | Text decoded from first read | Metadata and diagnostics describe first text |
| `file_sha256` | Chunks from separate file opening | Digest can identify later contents |
| `candidate.stat().st_size` | Filesystem metadata at stat time | Independently measured size, not count of hashed bytes |
| `canonical_sha256(core_metadata)` | Selected normalized metadata | May remain unchanged despite different byte digest |

This differs from the [artifact lineage input contract](./ARTIFACT_LINEAGE_CONTRACT.md): the latter captures the source-record sidecar bytes once for decoding, parsing and digest. Do not extend that sidecar property to the source-document record or its separately read derivatives

**Controlled boundary check — 2026-12-30:** executed the pinned source in CPython 3.12.16 with real frontmatter parser and mocked filesystem reads. The stable case returned the original title and digest; the interposed-read fixture returned old title metadata, the new byte digest and size, with unchanged metadata hash. Six assertions passed. This deliberately supplies different reads; it is not evidence of an observed production race or runtime repair

A consumer requiring a consistent packet should hold immutable source bytes, prevent mutation during generation or separately recheck the record against the retained byte sequence and extracted metadata. A second hash alone does not prove which bytes were parsed, and repeating the procedure after replacement cannot reconstruct the earlier record. The present format supplies separate observations and does not claim filesystem transaction isolation

**中文｜技术解释**：文档先读取文本并提取元数据和诊断，随后重新打开源文件计算摘要，再独立取得文件大小；每一步正常返回，仍不能把多时点观测解释为同一份原子快照；受控内存替身先返回旧标题文本，再返回新内容，元数据哈希未变而摘要、大小对应新内容；该实验核验源码读取边界，不是生产事故证据；需要一致证据时应保存不可变字节，确认解码、元数据和摘要是否来自同一份输入

当前实现与历史记录不变，不宣称新增锁、原子读取机制或独立科研复现
