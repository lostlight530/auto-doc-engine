"""Truth-contract checks for the Chinese README's evidence boundary."""

from pathlib import Path
import unittest


README_ZH = Path(__file__).resolve().parents[1] / "README_zh.md"


class ChineseReadmeContractTests(unittest.TestCase):
    def setUp(self):
        self.readme = README_ZH.read_text(encoding="utf-8")

    def test_capability_states_and_current_module_paths_are_explicit(self):
        for marker in ("已实现", "可选", "实验性", "未集成"):
            with self.subTest(marker=marker):
                self.assertIn(marker, self.readme)

        for path in (
            "core/renderer.py",
            "core/ast_engine.py",
            "core/incremental.py",
            "core/sync.py",
        ):
            with self.subTest(path=path):
                self.assertIn(path, self.readme)

    def test_readme_rejects_unsupported_or_obsolete_claims(self):
        for claim in ("彻底解决", "精准无损", "不可篡改", "一键分发"):
            with self.subTest(claim=claim):
                self.assertNotIn(claim, self.readme)

        self.assertNotIn(
            "├── incremental/",
            self.readme,
            "README must not claim a tracked incremental/ directory",
        )

class HomepageIllustrationTests(unittest.TestCase):
    def test_public_readme_map_and_source_links(self):
        import xml.etree.ElementTree as ET

        root = README_ZH.parent
        relative = "docs/01-source-and-explanation/document-artifact-map.svg"
        image = root / relative
        svg = ET.parse(image).getroot()
        ns = {"s": "http://www.w3.org/2000/svg"}
        self.assertEqual(svg.get("role"), "img")
        self.assertTrue(svg.findtext("s:title", namespaces=ns))
        self.assertTrue(svg.findtext("s:desc", namespaces=ns))
        texts = [item.text for item in svg.findall("s:text", ns)]
        for label in (
            "Document model", "Structural evidence", "Portable output",
            "JSON / CSV / YAML", "Jinja2 data binding", "Typed Markdown AST",
            "Structural changes", "Document graph + metadata", "Doctor + findings",
            "Rendered derivatives", "Artifact record + lineage", "RO-Crate 1.3",
            "Optional · artifact_record / artifact_lineage",
            "Optional · core/ro_crate.py",
        ):
            self.assertIn(label, texts)
        paths = (
            "core/renderer.py", "core/ast_engine.py", "core/doctor.py",
            "core/artifact_record.py", "core/artifact_lineage.py", "core/ro_crate.py",
        )
        for readme in (root / "README.md", README_ZH):
            with self.subTest(readme=readme.name):
                body = readme.read_text(encoding="utf-8")
                self.assertIn(f"]({relative})", body)
                self.assertIn("JSON / CSV / YAML", body)  # existing textual fallback
                for path in paths:
                    self.assertTrue((root / path).is_file())
                    self.assertIn(f"]({path})", body)
        navigation = image.parent / "README.md"
        self.assertIn(f"]({image.name})", navigation.read_text(encoding="utf-8"))



if __name__ == "__main__":
    unittest.main()

