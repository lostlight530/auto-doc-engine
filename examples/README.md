# auto-doc-engine Examples

[简体中文](README_zh.md) · [Root README](../README.md) · [Artifact Record](../docs/02-examples-and-contracts/ARTIFACT_RECORD.md) · [Artifact Lineage](../docs/02-examples-and-contracts/ARTIFACT_LINEAGE_CONTRACT.md) · [Assertion Basis & Coverage](../docs/02-examples-and-contracts/ASSERTION_BASIS_AND_COVERAGE.md) · [Maintenance](../docs/03-maintenance-and-audit/MAINTENANCE_CADENCE.md) · [Document Status](../docs/03-maintenance-and-audit/DOCUMENT_STATUS.md)

These are operational examples, not GitHub workflow instructions or scientific-validation claims

## Render structured data

```python
from core.renderer import DataBindingEngine

engine = DataBindingEngine()
context = engine.load_data("data/research.yaml", strict=True)
print(engine.render("paper_summary.j2", context))
```

Supported sources: JSON, CSV, YAML/YML

## Parse normalized Markdown structure

```python
from core.ast_engine import MarkdownParser

parser = MarkdownParser()
root = parser.parse("# Evidence\n\n1. source\n2. result\n")
print(parser.render(root))
```

Normalized rendering preserves supported structure, not exact source bytes

## Structural change and diagnostics

```bash
python core/incremental.py
python core/cross_ref.py
python core/doctor.py path/to/docs --json
python core/sarif.py path/to/docs -o output/doctor.sarif
```

Structural diff is not merge

Doctor/SARIF output is not scientific-review certification

SARIF uses the real external 2.1.0 + Approved Errata 01 standard

## Frontmatter and process disclosure

```yaml
---
title: Evidence synthesis
status: draft
updated: 2026-08-31
authors: [lostlight530]
sources: [source-a, source-b]
artifact_id: synthesis-001
ai_assistance: used
ai_tools: [declared-tool-id]
human_review: reviewed
---
```

```text
AI tool identifier != independently verified provider identity
reviewed != peer reviewed
process disclosure != AI-text detection
```

## Generate an artifact record

```bash
python core/artifact_record.py report.md \
  --derivative html=output/report.html \
  --generated-with auto-doc-engine/sync \
  --configuration-ref sync/targets.yaml \
  --reproducibility-level R1 \
  --output output/report.artifact.json
```

A bounded excerpt can look like

```json
{
  "source_artifact": {
    "file_sha256": "sha256:...",
    "identity_basis": "runtime-observed-local-bytes"
  },
  "process_disclosure": {
    "basis": "document-frontmatter",
    "automatic_ai_detection_used": false
  },
  "assertion_basis": {
    "document_metadata": "document-frontmatter",
    "lineage_references": "caller-declared-with-optional-local-resolution"
  },
  "audit_coverage": {
    "dimensions": {
      "derivative_count": 2,
      "process_disclosure_declared_field_count": 3
    },
    "aggregate_score": null
  }
}
```

```text
runtime-observed-local-bytes = how identity was obtained, not correctness
process-disclosure basis = where declaration came from, not authorship proof
coverage = recorded-field/reference coverage, not scientific quality
```

## Generate artifact lineage

Given an existing artifact record

```bash
python core/artifact_lineage.py output/report.artifact.json \
  --relation revision-of=archive/report-v1.artifact.json \
  --relation uses=data/source.csv \
  --output output/report.lineage.json
```

The source JSON must carry the expected `auto-doc-engine/artifact-record` profile

Relations are explicit declarations

```text
revision-of != semantic equivalence
uses != evidence sufficiency
lineage != inherited scientific validity
```

See [artifact_lineage.md](artifact_lineage.md) for the dedicated example

## SyncEngine artifact record

```python
from core.sync import SyncEngine

results = SyncEngine().sync_with_fallback(
    "report.md",
    targets=["markdown", "html"],
    output_dir="output",
    emit_artifact_record=True,
)
print(results["artifact_record"])
```

R1 is local replay-addressable metadata, not independent reproduction

## RO-Crate 1.3

```bash
python core/ro_crate.py output report.md \
  --name "Research artifact set" \
  --description "One report with declared contextual metadata" \
  --author lostlight530 \
  --license MIT
```

For a local filename `report #50%.md`, pass the real filename (shell-quoted) to the CLI; metadata uses `report%20%2350%25.md` as its relative File identifier and `hasPart` target. A literal `%` in a filename is encoded, even when followed by hexadecimal digits. Two distinct files with identical bytes share a digest entity but retain separate File identifiers

The example above produces partial metadata in the 1.3 context. For a published crate, pass its actual `--date-published YYYY-MM-DD` with `--license`; only then is the descriptor's `conformsTo` emitted. Do not use the software-family publication date for a new crate

RO-Crate 1.3 is a real external standard target

File generation does not mean external-validator certification

## Artifact record + RO-Crate

```python
results = SyncEngine().sync_with_fallback(
    "report.md",
    targets=["markdown", "html"],
    output_dir="output",
    emit_artifact_record=True,
    emit_ro_crate=True,
)
```

The artifact record may be packaged as a normal crate File and is not relabelled as an RO-Crate standard profile

## Downstream handoff

Current cross-repository vocabulary

```text
auto-doc-engine/artifact-record
auto-doc-engine/artifact-lineage
  -> epistemic-pipeline/claim-verification
  -> epistemic-pipeline/claim-transfer
  -> epistemic-pipeline/evidence-envelope
  -> sci-render-kit/figure-claim-audit
  -> sci-render-kit/figure-evidence
  -> sci-render-kit/communication-transfer
```

Downstream consumers may use identity/basis/coverage/lineage context but do not inherit source credibility or scientific validity

## Daily / weekly / monthly maintenance

```bash
python core/maintenance_cadence.py daily
python core/maintenance_cadence.py weekly
python core/maintenance_cadence.py monthly --as-of 2026-08-31
```

For the closed August stage the report can identify

```text
calendar_month: calendar-month-close
stage: closed
```

The scanner is read-only and does not call GitHub, run tests, modify repository files, or validate science

Historical Day-N consolidation files are preserved as snapshots and are not current examples/contracts

The shipped paper, project-status and weekly templates emit an `updated` field only when the caller supplies a nonempty `generated_at` date. Missing or null generation dates remain undeclared; the weekly display says not declared. Historical demonstration dates do not become current output defaults.

## Example lifecycle

This folder owns current inspectable usage examples and synthetic fixtures. Update an example when a supported input/output or documented invocation changes, and verify it with the applicable test or actual local run. A generated output or user-provided data is separate from the checked-in example and its presence is not a successful execution receipt.
