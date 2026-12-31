"""Consumer-facing artifact identity, lineage, and publication metadata contracts.

Fixtures exercise real local producer functions, not downstream scientific truth
or third-party RO-Crate validation.
"""
import hashlib
import json
import tempfile
import unittest
from unittest.mock import patch
from pathlib import Path
from urllib.parse import unquote, urlsplit

import yaml

from core.artifact_record import build_artifact_record, write_artifact_record
from core.frontmatter import extract_research_metadata
from core.artifact_lineage import build_artifact_lineage
from core.ro_crate import build_ro_crate


ROOT = Path(__file__).resolve().parents[1]


class CrossRepositoryContract(unittest.TestCase):
    def test_artifact_lineage_binds_parsed_bytes_during_source_replacement(self):
        original = json.dumps({
            "profile": "auto-doc-engine/artifact-record", "artifact_id": "original-身份",
        }, ensure_ascii=False, indent=2).replace("\n", "\r\n").encode("utf-8")
        replacement = json.dumps({
            "profile": "auto-doc-engine/artifact-record", "artifact_id": "replacement",
        }).encode("utf-8")
        expected_digest = "sha256:" + hashlib.sha256(original).hexdigest()
        replacement_digest = "sha256:" + hashlib.sha256(replacement).hexdigest()
        real_loads = json.loads
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "source.json"
            alternate = Path(td) / "replacement.json"
            for replace_after_parse in (False, True):
                with self.subTest(replace_after_parse=replace_after_parse):
                    source.write_bytes(original)
                    alternate.write_bytes(replacement)

                    def load_then_replace(*args, **kwargs):
                        parsed = real_loads(*args, **kwargs)
                        if replace_after_parse:
                            alternate.replace(source)
                        return parsed

                    # Inject the replacement after parsing without mocking file I/O.
                    with patch("core.artifact_lineage.json.loads", side_effect=load_then_replace):
                        result = build_artifact_lineage(source, relations=[])
                    record = result["artifact_record"]
                    self.assertEqual(record["artifact_id"], "original-身份")
                    self.assertEqual(record["file_sha256"], expected_digest)
                    self.assertNotEqual(record["file_sha256"], replacement_digest)
                    self.assertEqual(source.read_bytes(), replacement if replace_after_parse else original)

    def test_artifact_record_source_identity_uses_parsed_bytes(self):
        original = "---\r\ntitle: Original 原始\r\n---\r\n# Research\r\n".encode("utf-8")
        replacement = b"---\ntitle: Other\n---\n# Replaced\n"
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "source.md"
            alternate = Path(td) / "replacement.md"
            source.write_bytes(original)
            alternate.write_bytes(replacement)

            def parse_then_replace(text):
                result = extract_research_metadata(text)
                alternate.replace(source)
                return result

            with patch("core.artifact_record.extract_research_metadata", side_effect=parse_then_replace):
                record = build_artifact_record(source)
            self.assertEqual(record["metadata"]["title"], "Original 原始")
            self.assertEqual(record["source_artifact"]["file_sha256"],
                             "sha256:" + hashlib.sha256(original).hexdigest())
            self.assertEqual(record["source_artifact"]["size_bytes"], len(original))
            self.assertEqual(source.read_bytes(), replacement)

    def test_ro_crate_relative_uri_paths_resolve_to_distinct_payloads(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            names = ["#notes 50%.md", "report one.md", "report%20one.md", "目录/中文.md"]
            for name in names:
                file = root / name
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_text(name, encoding="utf-8")
            crate = build_ro_crate(root, names, name="Handoff", description="Path test")
            graph = crate["@graph"]
            ids = [entry["@id"] for entry in graph if entry["@type"] == "File"]
            root_refs = next(entry for entry in graph if entry["@id"] == "./")["hasPart"]
            self.assertEqual(set(ids), {entry["@id"] for entry in root_refs})
            self.assertIn("%23notes%2050%25.md", ids)
            self.assertIn("report%20one.md", ids)
            self.assertIn("report%2520one.md", ids)
            self.assertEqual({unquote(item) for item in ids}, set(names))
            for item in ids:
                parsed = urlsplit(item)
                self.assertFalse(parsed.scheme or parsed.netloc or parsed.query or parsed.fragment)
                self.assertTrue((root / unquote(parsed.path)).is_file())

    def test_ro_crate_partial_metadata_does_not_assert_full_spec_conformance(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            (root / "report.md").write_text("Report", encoding="utf-8")
            partial = build_ro_crate(root, ["report.md"], name="Handoff", description="Draft")
            descriptor = next(item for item in partial["@graph"] if item["@id"] == "ro-crate-metadata.json")
            dataset = next(item for item in partial["@graph"] if item["@id"] == "./")
            self.assertEqual(partial["@context"], "https://w3id.org/ro/crate/1.3/context")
            self.assertNotIn("conformsTo", descriptor)
            self.assertNotIn("datePublished", dataset)
            self.assertNotIn("license", dataset)

            result = build_ro_crate(root, ["report.md"], name="Handoff", description="Published dataset",
                                    license_value="MIT", date_published="2026-12-27")
            descriptor = next(item for item in result["@graph"] if item["@id"] == "ro-crate-metadata.json")
            dataset = next(item for item in result["@graph"] if item["@id"] == "./")
            self.assertEqual(descriptor["conformsTo"], {"@id": "https://w3id.org/ro/crate/1.3"})
            self.assertEqual(dataset["datePublished"], "2026-12-27")
            self.assertEqual(dataset["license"], "MIT")

            for missing in ({"license_value": "MIT"}, {"date_published": "2026-12-27"}):
                with self.subTest(missing=missing):
                    item = build_ro_crate(root, ["report.md"], name="Handoff", description="Draft", **missing)
                    self.assertNotIn("conformsTo", item["@graph"][0])
            with self.assertRaises(ValueError):
                build_ro_crate(root, ["report.md"], name="Handoff", description="Draft",
                               license_value="MIT", date_published="2026-02-30")

    def test_ro_crate_shared_identity_entities_are_emitted_once(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            for name in ("a.md", "b.md"):
                (root / name).write_bytes(b"Same bytes")
            crate = build_ro_crate(root, ["a.md", "b.md"], name="Handoff", description="Identity test",
                                   authors=["Alice", " Alice "])
            graph = crate["@graph"]
            ids = [item["@id"] for item in graph]
            self.assertEqual(len(ids), len(set(ids)))
            files = [item for item in graph if item["@type"] == "File"]
            self.assertEqual(len(files), 2)
            self.assertEqual(files[0]["identifier"], files[1]["identifier"])
            root_entity = next(item for item in graph if item["@id"] == "./")
            self.assertEqual(len(root_entity["author"]), 1)

    def test_nonfinite_declared_metadata_cannot_receive_canonical_json_digest(self):
        with tempfile.TemporaryDirectory() as td:
            source = Path(td) / "source.md"
            source.write_text("---\ntitle: .nan\n---\n# Research\n", encoding="utf-8")
            with self.assertRaises(ValueError):
                build_artifact_record(source)

    def test_nonfinite_execution_context_cannot_replace_valid_json_record(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / "source.md"
            source.write_text("# Research\n", encoding="utf-8")
            output = root / "record.json"
            valid = build_artifact_record(source)
            write_artifact_record(valid, output=output)
            before = output.read_bytes()
            invalid = build_artifact_record(source, execution_context={"elapsed": float("inf")})
            with self.assertRaises(ValueError):
                write_artifact_record(invalid, output=output)
            self.assertEqual(output.read_bytes(), before)

    def test_document_producer_lineage_handoff_preserves_identity_not_truth(self):
        with tempfile.TemporaryDirectory() as td:
            root = Path(td)
            source = root / "source.md"
            source.write_text("# A declared document\n", encoding="utf-8")
            record = build_artifact_record(source, reproducibility_level="R1")
            self.assertEqual(record["profile"], "auto-doc-engine/artifact-record")
            self.assertFalse(record["scientific_validity_claim"])
            self.assertFalse(record["payloads_embedded"])

            sidecar = root / "record.json"
            sidecar.write_text(json.dumps(record), encoding="utf-8")
            lineage = build_artifact_lineage(sidecar, relations=[("uses", str(source))])
            self.assertEqual(lineage["profile"], "auto-doc-engine/artifact-lineage")
            self.assertEqual(lineage["artifact_record"]["source_profile"], record["profile"])
            self.assertEqual(
                lineage["artifact_record"]["file_sha256"],
                "sha256:" + hashlib.sha256(sidecar.read_bytes()).hexdigest(),
            )
            link = lineage["relations"][0]
            self.assertEqual(link["relation"], "uses")
            self.assertEqual(link["target"]["resolution"], "local-file")
            self.assertFalse(link["scientific_validity_inherited"])
            self.assertFalse(link["reproducibility_inherited"])

            crate = build_ro_crate(root, [source], name="Handoff", description="Structural test")
            self.assertEqual(crate["@context"], "https://w3id.org/ro/crate/1.3/context")
            self.assertTrue(any(x.get("@id") == "source.md" for x in crate["@graph"]))

    def test_codemeta_v4_citation_identity_stays_consistent(self):
        meta = json.loads((ROOT / "codemeta.json").read_text(encoding="utf-8"))
        cff = yaml.safe_load((ROOT / "CITATION.cff").read_text(encoding="utf-8"))
        self.assertEqual(meta["@context"], "https://w3id.org/codemeta/4.0")
        self.assertEqual(meta["@type"], "SoftwareSourceCode")
        self.assertEqual(meta["codeRepository"], cff["repository-code"])
        self.assertEqual(meta["identifier"], "https://doi.org/" + cff["identifiers"][0]["value"])
        self.assertNotIn("relatedSoftware", meta)


if __name__ == "__main__":
    unittest.main()
