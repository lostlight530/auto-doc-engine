"""Regression coverage for artifact-record output and evidence preservation."""

import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from core.artifact_record import build_artifact_record, write_artifact_record
from core.ro_crate import write_ro_crate, sha256_file


ROOT = Path(__file__).resolve().parents[1]


class TestArtifactRecordOutput(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.source = self.root / "research.md"
        self.source.write_text("# Original research\n", encoding="utf-8")

    def test_configured_docx_reference_is_optional_and_resolvable(self):
        from core.sync import SyncEngine

        engine = SyncEngine(str(ROOT / "sync/targets.yaml"))
        self.assertIn("docx", engine.config["targets"])
        reference = engine.config.get("custom", {}).get("reference_doc")
        if reference:
            self.assertTrue((ROOT / reference).is_file(), reference)

    def test_sync_record_keeps_missing_requested_targets(self):
        from core.sync import SyncEngine

        engine = SyncEngine(str(self.root / "missing.yaml"))
        requested = ["docx", "markdown"]
        with patch.object(engine, "check_availability", side_effect=lambda target: target == "markdown"):
            results = engine.sync(
                str(self.source), requested, str(self.root / "mixed"),
                emit_artifact_record=True,
            )
        self.assertTrue(results["docx"].startswith("ERROR:"))
        self.assertEqual(requested, ["docx", "markdown"])
        record = json.loads(Path(results["artifact_record"]).read_text(encoding="utf-8"))
        context = record["lineage"]["execution_context"]
        self.assertEqual(context["requested_targets"], ["docx", "markdown"])
        self.assertFalse(context["fallback_used"])
        self.assertEqual([item["kind"] for item in record["derivatives"]], ["markdown"])

    def test_sync_fallback_record_preserves_configured_target_order(self):
        from core.sync import SyncEngine

        config = self.root / "targets.yaml"
        config.write_text("targets: [docx, html, markdown]\n", encoding="utf-8")
        engine = SyncEngine(str(config))
        with patch.object(engine, "check_availability", side_effect=lambda target: target == "markdown"):
            results = engine.sync_with_fallback(
                str(self.source), output_dir=str(self.root / "fallback"),
                emit_artifact_record=True,
            )
        self.assertTrue(results["docx"].startswith("WARN:"))
        record = json.loads(Path(results["artifact_record"]).read_text(encoding="utf-8"))
        context = record["lineage"]["execution_context"]
        self.assertEqual(context["requested_targets"], ["docx", "html", "markdown"])
        self.assertTrue(context["fallback_used"])
        self.assertEqual([item["kind"] for item in record["derivatives"]], ["html", "markdown"])

    def test_rejects_source_and_derivative_collisions(self):
        derivative = self.root / "research.html"
        derivative.write_text("<h1>Original derivative</h1>\n", encoding="utf-8")
        record = build_artifact_record(self.source, derivatives={"html": derivative})
        for evidence in (self.source, derivative):
            with self.subTest(evidence=evidence.name):
                original = evidence.read_bytes()
                with self.assertRaisesRegex(ValueError, "must not overwrite input evidence"):
                    write_artifact_record(record, output=evidence)
                self.assertEqual(evidence.read_bytes(), original)

    def test_rejects_local_reference_collisions(self):
        references = {
            key: self.root / f"{key}.txt"
            for key in ("configuration", "provenance", "validation", "source", "disclosure")
        }
        for file in references.values():
            file.write_text(f"Evidence for {file.stem}\n", encoding="utf-8")
        self.source.write_text(
            "---\n"
            f"sources: ['{references['source']}']\n"
            f"disclosure_ref: '{references['disclosure']}'\n"
            "---\n# Original research\n",
            encoding="utf-8",
        )
        record = build_artifact_record(
            self.source,
            configuration_ref=str(references["configuration"]),
            provenance_ref=str(references["provenance"]),
            validation_ref=str(references["validation"]),
        )
        for evidence in references.values():
            with self.subTest(evidence=evidence.name):
                original = evidence.read_bytes()
                with self.assertRaisesRegex(ValueError, "must not overwrite input evidence"):
                    write_artifact_record(record, output=evidence)
                self.assertEqual(evidence.read_bytes(), original)

    def test_existing_legacy_tmp_file_survives_successful_write(self):
        output = self.root / "research.artifact.json"
        old_temp = self.root / "research.artifact.json.tmp"
        old_temp.write_bytes(b"Unrelated evidence in legacy staging path")
        write_artifact_record(build_artifact_record(self.source), output=output)
        self.assertEqual(old_temp.read_bytes(), b"Unrelated evidence in legacy staging path")
        self.assertEqual(json.loads(output.read_text(encoding="utf-8"))["profile"],
                         "auto-doc-engine/artifact-record")

    def test_output_may_be_refreshed_when_not_an_input(self):
        output = self.root / "research.artifact.json"
        write_artifact_record(build_artifact_record(self.source), output=output)
        first = json.loads(output.read_text(encoding="utf-8"))
        self.source.write_text("# Updated research\n", encoding="utf-8")
        write_artifact_record(build_artifact_record(self.source), output=output)
        second = json.loads(output.read_text(encoding="utf-8"))
        self.assertNotEqual(first["source_artifact"]["file_sha256"],
                            second["source_artifact"]["file_sha256"])

    def test_symlink_to_source_is_rejected(self):
        alias = self.root / "alias.json"
        try:
            alias.symlink_to(self.source)
        except (OSError, NotImplementedError) as exc:
            self.skipTest(f"symlinks unavailable: {exc}")
        with self.assertRaisesRegex(ValueError, "must not overwrite input evidence"):
            write_artifact_record(build_artifact_record(self.source), output=alias)
        self.assertEqual(self.source.read_text(encoding="utf-8"), "# Original research\n")

    def test_hardlink_to_source_is_rejected(self):
        alias = self.root / "alias.json"
        try:
            os.link(self.source, alias)
        except OSError as exc:
            self.skipTest(f"hard links unavailable: {exc}")
        with self.assertRaisesRegex(ValueError, "must not overwrite input evidence"):
            write_artifact_record(build_artifact_record(self.source), output=alias)
        self.assertEqual(alias.read_text(encoding="utf-8"), "# Original research\n")

    def test_cli_rejects_source_output_without_changing_source(self):
        original = self.source.read_bytes()
        result = subprocess.run(
            [sys.executable, "-B", str(ROOT / "core" / "artifact_record.py"),
             str(self.source), "--output", str(self.source)],
            capture_output=True,
            text=True,
            check=False,
        )
        self.assertEqual(result.returncode, 1)
        self.assertIn("must not overwrite input evidence", result.stderr)
        self.assertEqual(self.source.read_bytes(), original)


class TestRoCratePayloadProtection(unittest.TestCase):
    def test_metadata_output_cannot_replace_payload_or_links(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payload = root / "source.md"
            payload.write_bytes(b"Original research payload\n")
            hardlink = root / "payload-hardlink.md"
            os.link(payload, hardlink)
            aliases = [payload, hardlink]
            symlink = root / "payload-symlink.md"
            try:
                symlink.symlink_to(payload)
            except (OSError, NotImplementedError):
                pass
            else:
                aliases.append(symlink)
            initial = payload.read_bytes()
            for output in aliases:
                with self.subTest(output=output), self.assertRaisesRegex(
                    ValueError, "must not overwrite an input payload"
                ):
                    write_ro_crate(root, [payload.name], name="Research",
                                   description="Test export", output=output)
                self.assertEqual(payload.read_bytes(), initial)

    def test_distinct_metadata_output_preserves_hashed_payload(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            payload = root / "source.md"
            payload.write_bytes(b"Original research payload\n")
            digest = sha256_file(payload)
            metadata = root / "other-metadata.json"
            output = write_ro_crate(root, [payload.name], name="Research",
                                    description="Test export", output=metadata)
            self.assertEqual(output, metadata)
            self.assertEqual(sha256_file(payload), digest)
            self.assertIn(digest, metadata.read_text(encoding="utf-8"))



    def test_metadata_output_does_not_follow_unrelated_symlink(self):
        with tempfile.TemporaryDirectory() as tmp:
            home = Path(tmp)
            root = home / "crate"
            root.mkdir()
            payload = root / "source.md"
            payload.write_text("source bytes", encoding="utf-8")
            unrelated = home / "unrelated.txt"
            unrelated.write_text("PRESERVE", encoding="utf-8")
            output = root / "custom-metadata.json"
            try:
                output.symlink_to(unrelated)
            except (OSError, NotImplementedError) as exc:
                self.skipTest(f"symbolic links unavailable: {exc}")

            written = write_ro_crate(
                root, [payload.name], name="Research",
                description="Test export", output=output,
            )
            self.assertEqual(written, output)
            self.assertEqual(unrelated.read_text(encoding="utf-8"), "PRESERVE")
            self.assertFalse(output.is_symlink())
            self.assertIn("@graph", json.loads(output.read_text(encoding="utf-8")))
            self.assertEqual(payload.read_text(encoding="utf-8"), "source bytes")


if __name__ == "__main__":
    unittest.main()
